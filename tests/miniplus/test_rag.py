import pytest

from miniplus.agents.plus_agent import PlusAgent
from miniplus.rag.chunks import chunk_file, read_repo, split_words
from miniplus.rag.config import RetrievalConfig
from miniplus.rag.retrieve import Index
from minisweagent.config import get_config_from_spec
from minisweagent.environments.local import LocalEnvironment
from minisweagent.utils.serialize import recursive_merge
from tests.agents.test_default import make_tc_model
from tests.miniplus.test_tools import MODELS, VIEWS

NO_VECTORS = {"sources": ["bm25", "symbol", "hints"]}


@pytest.fixture
def repo(tmp_path):
    files = {"pkg/models.py": MODELS, "pkg/views.py": VIEWS, "tests/test_models.py": "def test_user(): pass\n"}
    for path, text in files.items():
        (tmp_path / path).parent.mkdir(exist_ok=True)
        (tmp_path / path).write_text(text)
    return tmp_path


def test_chunks_and_read_repo(repo):
    chunks = chunk_file("pkg/models.py", MODELS)
    assert [(c.symbol, c.start, c.end) for c in chunks] == [
        ("Base", 7, 8),
        ("User", 11, 17),
        ("User.get_name", 12, 14),
        ("User.fetch", 16, 17),
        ("get_name_length", 20, 21),
        ("<module>", 1, 21),
    ]
    assert chunks[1].text.splitlines()[2:] == [
        "    def get_name(self, full=False, *, sep=' ')",
        "    async def fetch(self, *args, **kw)",
    ]
    assert chunks[-1].text == "import os\nfrom collections import OrderedDict as OD\nLIMIT = 10"
    assert sorted(read_repo(LocalEnvironment(cwd=str(repo)))) == ["pkg/models.py", "pkg/views.py"]
    assert split_words("getUserName get_user_name(x2) a") == ["get", "user", "name", "get", "user", "name", "x2"]


def test_index_sources_and_fusion(repo):
    index = Index(read_repo(LocalEnvironment(cwd=str(repo))), RetrievalConfig(**NO_VECTORS))
    symbol = lambda ids: [index.chunks[i].symbol for i in ids]  # noqa: E731
    assert symbol(index.search_bm25("length of the user name", 2)) == ["get_name_length", "User.get_name"]
    assert symbol(index.search_bm25("nothing matches", 5)) == []
    assert symbol(index.search_symbol(["get_name", "show"], 5)) == ["User.get_name", "show"]
    rankings = index.rankings("show a user", ["show"], ["pkg/models.py"])
    assert set(rankings) == {"bm25", "symbol", "hints"} and symbol(rankings["symbol"]) == ["show"]
    assert index.fuse_files(rankings)[0] == "pkg/views.py" and symbol(index.fuse_chunks(rankings))[0] == "show"


def test_agent_rag_commands_and_injection(repo):
    config = recursive_merge(
        get_config_from_spec("mini.yaml")["agent"],
        get_config_from_spec("miniplus/config/base.yaml")["agent"],
        {"cost_limit": 0, "rag": {"commands": True, "inject": True, "retrieval": NO_VECTORS}},
        {"hints": {"lib_dir": str(repo / ".lib")}},
    )
    config.pop("agent_class")
    script = [
        ("Search", [{"command": "rag_search user name length"}, {"command": "rag_symbol name"}]),
        ("Map", [{"command": "repo_map pkg/views"}, {"command": "rag_symbol"}]),
        ("Submit", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}]),
    ]
    agent = PlusAgent(make_tc_model(script), LocalEnvironment(cwd=str(repo)), **config)
    assert agent.run("The `get_name_length` result is wrong for a User")["exit_status"] == "Submitted"
    first = agent.messages[1]["content"]
    assert "`rag_search <words or a description>`" in first
    assert "<retrieval>" in first and "1. pkg/models.py\n   - pkg/models.py:20-21  def get_name_length(user)" in first
    search, symbols, repo_map, usage = [m["content"] for m in agent.messages if m["role"] == "tool"]
    assert "pkg/models.py:20-21  def get_name_length(user)" in search.splitlines()[2]
    assert "def get_name(self, full=False, *, sep=' ')  [in User]" in symbols and "get_name_length" in symbols
    assert "pkg/views.py\n  def show(u: User, get_name=None)" in repo_map and "usage: rag_symbol" in usage
    info = agent.serialize()["info"]["rag"]
    assert info["chunks"] == 8 and info["files"][0] == "pkg/models.py"


@pytest.mark.slow
def test_vectors_are_cached(repo, tmp_path):
    config = RetrievalConfig(
        sources=["vector"], embedding_model="BAAI/bge-small-en-v1.5", cache_dir=str(tmp_path / "c")
    )
    files = read_repo(LocalEnvironment(cwd=str(repo)))
    first = Index(files, config)
    assert [first.chunks[i].symbol for i in first.search_vector("length of a user's name", 1)] == ["get_name_length"]
    second = Index(files | {"pkg/extra.py": "def extra():\n    pass\n"}, config)
    assert (second.vectors()[1:] == first.vectors()).all() and second.vectors().shape == (9, 384)
