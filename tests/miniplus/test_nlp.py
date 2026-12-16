from pathlib import Path

import pytest

from miniplus.agents.plus_agent import PlusAgent
from miniplus.nlp.hints import HintsConfig, build_hints, resolve_module, resolve_path
from miniplus.nlp.issue import parse_issue, queries
from minisweagent.config import get_config_from_spec
from minisweagent.environments.local import LocalEnvironment
from minisweagent.utils.serialize import recursive_merge
from tests.agents.test_default import make_tc_model
from tests.miniplus.test_tools import MODELS, VIEWS

ISSUE = (Path(__file__).parent / "issue_sample.txt").read_text()


@pytest.fixture
def repo(tmp_path):
    for path, text in {
        "pkg/models.py": MODELS,
        "pkg/views.py": VIEWS,
        "docs/index.rst": "",
        "tests/test_x.py": "",
    }.items():
        (tmp_path / path).parent.mkdir(exist_ok=True)
        (tmp_path / path).write_text(text)
    return tmp_path


def test_parse_issue():
    info = parse_issue(ISSUE)
    assert info.paths == ["pkg/models.py", "docs/index.rst"]
    assert info.frames == [
        ("/usr/lib/python3/site-packages/pkg/views.py", 5, "show"),
        ("/usr/lib/python3.8/json/__init__.py", 10, "dumps"),
    ]
    assert info.errors == ["TypeError", "ValidationError"]
    assert info.symbols == ["get_name_length", "QuerySet.filter", "User.get_name", "QuerySet", "ValidationError"]
    assert info.modules == ["pkg.models.User.get_name"]
    q = queries(ISSUE, info)
    assert q["symbols"] == info.symbols and q["natural"].startswith("QuerySet.filter() crashes with User.objects")
    assert {"filter", "user", "validation"} <= set(q["keywords"]) and not {"the", "usr", "site", "py"} & set(
        q["keywords"]
    )


@pytest.mark.parametrize(
    ("mention", "expected"),
    [
        ("/usr/lib/python3/site-packages/pkg/views.py", ["pkg/views.py"]),
        ("/testbed/pkg/models.py", ["pkg/models.py"]),
        ("./models.py", ["pkg/models.py"]),
        ("views.py", ["pkg/views.py"]),
        ("json/__init__.py", []),
    ],
)
def test_resolve_path(mention, expected):
    assert resolve_path(mention, {"pkg/models.py", "pkg/views.py", "docs/index.rst"}, 3) == expected


def test_resolve_module():
    files = {"pkg/__init__.py", "pkg/models.py", "pkg/sub/__init__.py"}
    assert resolve_module("pkg.models.User.get_name", files) == ("pkg/models.py", "User.get_name")
    assert resolve_module("pkg.sub.thing", files) == ("pkg/sub/__init__.py", "thing")
    assert resolve_module("other.models.X", files) is None


def test_build_hints(repo, tmp_path):
    text, data = build_hints(LocalEnvironment(cwd=str(repo)), ISSUE, HintsConfig(lib_dir=str(tmp_path / "lib")))
    assert data["paths"] == ["pkg/models.py", "docs/index.rst"]
    assert data["frames"] == [("pkg/views.py", 5, "show")]
    assert data["definitions"] == {
        "User.get_name": [("pkg/models.py", 12, "def get_name(self, full=..., *, sep=...)  [in User]")],
        "get_name_length": [("pkg/models.py", 20, "def get_name_length(user)")],
    }
    assert data["files"] == ["pkg/models.py", "docs/index.rst", "pkg/views.py"]
    assert text.startswith("\n<hints>\n") and text.endswith("</hints>") and "may be incomplete or wrong" in text
    assert "Traceback frames in this repository: pkg/views.py:5 in show" in text


def test_agent_puts_hints_into_first_message(repo, tmp_path):
    config = recursive_merge(
        get_config_from_spec("mini.yaml")["agent"],
        get_config_from_spec("miniplus/config/base.yaml")["agent"],
        {"hints": {"enabled": True, "lib_dir": str(tmp_path / "lib")}},
    )
    config.pop("agent_class")
    script = [("Submit", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}])]
    agent = PlusAgent(make_tc_model(script), LocalEnvironment(cwd=str(repo)), **config)
    assert agent.run(ISSUE)["exit_status"] == "Submitted"
    first = agent.messages[1]["content"]
    assert first.index(ISSUE.strip()[:40]) < first.index("<hints>") and "- User.get_name: pkg/models.py:12" in first
    assert agent.serialize()["info"]["hints"]["files"] == ["pkg/models.py", "docs/index.rst", "pkg/views.py"]
