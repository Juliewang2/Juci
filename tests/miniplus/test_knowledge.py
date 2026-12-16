import os
from pathlib import Path

import pytest
import yaml

from miniplus.agents.plus_agent import PlusAgent
from miniplus.knowledge import docs, fetch
from miniplus.knowledge.config import DocsConfig, McpConfig, McpServer
from miniplus.knowledge.mcp_client import headers
from minisweagent.environments.local import LocalEnvironment
from tests.agents.test_default import make_tc_model

PROLOG_MD = """# SWI-Prolog manual

Intro text.

## Dynamic predicates

Use `:- dynamic foo/1.` before calling assert/1 or retract/1 on foo.

## Lists

append/3 joins two lists. nth0/3 indexes from zero.
"""

PYTHON_RST = """Built-in Functions
==================

The Python interpreter has built-in functions.

enumerate
---------

Return an enumerate object yielding (index, value) pairs.
"""


@pytest.fixture
def docs_dir(tmp_path):
    (tmp_path / "prolog").mkdir()
    (tmp_path / "prolog" / "manual.md").write_text(PROLOG_MD)
    (tmp_path / "python" / "library").mkdir(parents=True)
    (tmp_path / "python" / "library" / "functions.rst").write_text(PYTHON_RST)
    (tmp_path / "python" / "image.png").write_bytes(b"\x89PNG")
    return tmp_path


def test_sections_follow_markdown_and_rst_headings():
    md = docs.sections("prolog", "manual.md", PROLOG_MD, 1500)
    assert [(s.line, s.title) for s in md] == [
        (1, "SWI-Prolog manual"),
        (5, "SWI-Prolog manual › Dynamic predicates"),
        (9, "SWI-Prolog manual › Lists"),
    ]
    rst = docs.sections("python", "functions.rst", PYTHON_RST, 1500)
    assert [(s.line, s.title) for s in rst] == [(1, "Built-in Functions"), (6, "Built-in Functions › enumerate")]
    assert "assert/1" in md[1].text and "Lists" not in md[1].text


def test_long_sections_are_split_at_blank_lines():
    text = "\n\n".join(f"paragraph {i} " + "word " * 40 for i in range(10))
    pieces = docs.sections("lib", "notes.txt", text, 500)
    assert len(pieces) > 2 and all(len(p.text) < 800 for p in pieces)
    assert pieces[0].title == "notes" and pieces[1].line > pieces[0].line
    assert "".join(p.text for p in pieces).count("paragraph") == 10


def test_index_search_filters_by_library(docs_dir):
    index = docs.DocsIndex(DocsConfig(dir=str(docs_dir)))
    assert list(index.libraries) == ["prolog", "python"]
    assert index.search("assert retract dynamic")[0].title.endswith("Dynamic predicates")
    assert index.search("enumerate index", "python")[0].path == "library/functions.rst"
    assert index.search("assert retract dynamic", "python") == []
    assert index.search("zzz unknown words") == []


def _agent(tmp_path, docs_dir, **extra):
    config = yaml.safe_load(Path("src/minisweagent/config/mini.yaml").read_text())["agent"]
    config |= {"docs": {"enabled": True, "dir": str(docs_dir)}, **extra}
    return PlusAgent(model=make_tc_model([]), env=LocalEnvironment(cwd=str(tmp_path)), **config)


def test_docs_commands(tmp_path, docs_dir):
    agent = _agent(tmp_path, docs_dir)
    assert "Local documentation is available for: prolog, python" in agent.config.instance_template
    text, code = agent.virtual_commands["docs_search"](agent, ["--lib", "prolog", "dynamic", "assert"])
    assert code == 0 and text.startswith("[prolog] manual.md:5  SWI-Prolog manual › Dynamic predicates")
    assert "search_online" not in text
    assert agent.virtual_commands["docs_search"](agent, ["--lib", "rust", "traits"])[0].startswith(
        "No local documentation for 'rust' (available: prolog, python)"
    )
    text, code = agent.virtual_commands["docs_read"](agent, ["prolog", "manual.md", "9"])
    assert code == 0 and text.splitlines()[0] == "9: ## Lists"
    assert agent.virtual_commands["docs_read"](agent, ["prolog", "../python/library/functions.rst"])[1] == 1


def test_missing_docs_point_to_online_search_when_mcp_is_on(tmp_path, docs_dir):
    agent = _agent(tmp_path, docs_dir, mcp={"enabled": True})
    assert {"search_online", "mcp_tools", "mcp_call"} <= set(agent.virtual_commands)
    text, code = agent.virtual_commands["docs_search"](agent, ["--lib", "rust", "traits"])
    assert code == 1 and text.endswith('search_online rust "<question>"')
    assert agent.virtual_commands["mcp_call"](agent, ["context7", "x", "{not json"])[1] == 2
    assert agent.virtual_commands["mcp_tools"](agent, [])[0] == "context7: https://mcp.context7.com/mcp"


def test_no_docs_folder_means_no_docs_commands(tmp_path):
    agent = _agent(tmp_path, tmp_path / "missing")
    assert "docs_search" not in agent.virtual_commands and "documentation" not in agent.config.instance_template
    assert agent.serialize()["info"].get("mcp") is None


def test_headers_drop_unset_variables():
    server = McpServer(url="u", headers={"A": "$MINIPLUS_TEST_KEY", "B": "fixed"})
    os.environ.pop("MINIPLUS_TEST_KEY", None)
    assert headers(server) == {"B": "fixed"}
    os.environ["MINIPLUS_TEST_KEY"] = "k"
    assert headers(server) == {"A": "k", "B": "fixed"}
    del os.environ["MINIPLUS_TEST_KEY"]


@pytest.mark.slow
def test_search_online_against_context7(tmp_path, docs_dir):
    agent = _agent(tmp_path, docs_dir, mcp=McpConfig(enabled=True).model_dump())
    text, code = agent.virtual_commands["search_online"](agent, ["swi-prolog", "how", "to", "declare", "dynamic"])
    assert code == 0, text
    assert text.startswith("Online documentation for swi-prolog (/") and "dynamic" in text.lower()
    assert agent.mcp_log[0]["tool"] == "search_online" and agent.mcp_log[0]["ok"]
    assert agent.serialize()["info"]["mcp"] == agent.mcp_log


def test_unreachable_mcp_server_fails_fast_as_a_command_error(tmp_path, docs_dir):
    dead = {
        "enabled": True,
        "timeout": 2,
        "servers": {"dead": {"url": "http://10.255.255.1/mcp"}},
        "docs_server": "dead",
    }
    agent = _agent(tmp_path, docs_dir, mcp=dead)
    text, code = agent.virtual_commands["search_online"](agent, ["python", "enumerate"])
    assert code == 1 and text.startswith("MCP error:")
    assert agent.mcp_log[0]["seconds"] < 10 and not agent.mcp_log[0]["ok"]


def test_titles_from_front_matter_and_underlines_and_code_fences_are_not_headings():
    mdn = "---\ntitle: Array.prototype.map()\nslug: x\n---\n\nIntro.\n\n## Syntax\n\n```js\n# not a heading\n```\n"
    assert [(s.line, s.title) for s in docs.sections("js", "array/map/index.md", mdn, 1500)] == [
        (1, "Array.prototype.map()"),
        (8, "Array.prototype.map() › Syntax"),
    ]
    txt = "Built-in Functions\n******************\n\nintro\n\nenumerate\n=========\n\nReturn pairs.\n"
    assert [s.title for s in docs.sections("python", "functions.txt", txt, 1500)] == [
        "Built-in Functions",
        "Built-in Functions › enumerate",
    ]


def test_snippet_starts_near_the_matching_line():
    text = "\n".join([f"filler line {i} " + "x" * 50 for i in range(30)] + ["enumerate(iterable, start=0)", "  Return"])
    offset, shown = docs.snippet(text, "enumerate start", 300)
    assert offset == 28 and "enumerate(iterable, start=0)" in shown and len(shown) <= 300
    assert docs.snippet("short", "x", 300) == (0, "short")


def test_converters():
    tex = "\\section{Database}\n\\predicate[ISO]{assert}{1}{+Term}\nAdds \\arg{Term}.\n\\begin{code}\nfoo({X}).\n\\end{code}\n"
    md = fetch.tex_to_md(tex)
    assert "## Database" in md and "##### assert/1(+Term)" in md and "Adds `Term`." in md and "foo({X})." in md
    rd = "\\name{lapply}\n\\title{Apply a Function}\n\\usage{lapply(X, FUN, \\dots)}\n\\arguments{\n\\item{X}{a \\code{list}.}\n}\n"
    md = fetch.rd_to_md(rd)
    assert md.startswith("# lapply: Apply a Function") and "lapply(X, FUN, ...)" in md and "- X: a `list`." in md
    page = '<div class="t-navbar"><div>Containers</div><br>menu</div><h1>push_back</h1><p>Appends.</p><pre>v.push_back(1);</pre>'
    md = fetch.html_to_md(page)
    assert md.startswith("# push_back") and "Appends." in md and "```\nv.push_back(1);\n```" in md
    assert "Containers" not in md and "menu" not in md
    assert "## Lists" in fetch.texi_to_md("@node Lists\n@section Lists\nUse @code{list()}.\n")
