import os
import subprocess
import sys
from pathlib import Path

import pytest

from miniplus.agents.plus_agent import PlusAgent
from minisweagent.config import get_config_from_spec
from minisweagent.environments.local import LocalEnvironment
from minisweagent.utils.serialize import recursive_merge
from tests.agents.test_default import make_tc_model

NAVTOOLS = Path("miniplus/tools_container/navtools.py").resolve()
MODELS = """import os
from collections import OrderedDict as OD

LIMIT = 10


class Base:
    pass


class User(Base):
    def get_name(self, full=False, *, sep=" "):
        # get_name in a comment
        return "get_name"

    async def fetch(self, *args, **kw):
        return self.get_name()


def get_name_length(user):
    return len(user.get_name(full=True))
"""
VIEWS = """from pkg.models import User, LIMIT


def show(u: User, get_name=None):
    return u.get_name()
"""


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "models.py").write_text(MODELS)
    (tmp_path / "pkg" / "views.py").write_text(VIEWS)
    (tmp_path / "pkg" / "broken.py").write_text("def get_name(:\n")
    return tmp_path


def nav(repo, *args) -> tuple[int, str]:
    r = subprocess.run([sys.executable, str(NAVTOOLS), *args], cwd=repo, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def test_py_outline(repo):
    assert nav(repo, "py_outline", "pkg/models.py") == (
        0,
        "    7  class Base\n"
        "   11  class User(Base)\n"
        "   12      def get_name(self, full=..., *, sep=...)\n"
        "   16      async def fetch(self, *args, **kw)\n"
        "   20  def get_name_length(user)\n",
    )


@pytest.mark.parametrize(
    ("symbol", "expected"),
    [
        ("User.get_name", "pkg/models.py:12: def get_name(self, full=..., *, sep=...)  [in User]\n"),
        ("get_name", "pkg/models.py:12: def get_name(self, full=..., *, sep=...)  [in User]\n"),
        ("LIMIT", "pkg/models.py:4: LIMIT = ...\n"),
        ("User", "pkg/models.py:11: class User(Base)\n"),
    ],
)
def test_find_def(repo, symbol, expected):
    assert nav(repo, "find_def", symbol) == (0, expected)


def test_find_refs_skips_comments_strings_and_longer_names(repo):
    assert nav(repo, "find_refs", "User.get_name") == (
        0,
        'pkg/models.py:12: def get_name(self, full=False, *, sep=" "):\n'
        "pkg/models.py:17: return self.get_name()\n"
        "pkg/models.py:21: return len(user.get_name(full=True))\n"
        "pkg/views.py:4: def show(u: User, get_name=None):\n"
        "pkg/views.py:5: return u.get_name()\n",
    )
    assert nav(repo, "find_refs", "OD", "pkg/models.py") == (
        0,
        "pkg/models.py:2: from collections import OrderedDict as OD\n",
    )
    assert nav(repo, "find_refs", "nothing_like_this")[0] == 1


def test_view(repo):
    assert nav(repo, "view", "pkg/views.py", "4", "5") == (
        0,
        "     4  def show(u: User, get_name=None):\n     5      return u.get_name()\n",
    )
    code, text = nav(repo, "view", "pkg/missing.py")
    assert code == 1 and "No such file" in text


def test_agent_installs_tools_and_documents_them(repo):
    config = recursive_merge(
        get_config_from_spec("mini.yaml")["agent"],
        get_config_from_spec("miniplus/config/base.yaml")["agent"],
        {"cost_limit": 0, "tools": {"enabled": True, "bin_dir": str(repo / "bin"), "lib_dir": str(repo / "lib")}},
    )
    config.pop("agent_class")
    script = [
        ("Find", [{"command": "find_def User.get_name"}, {"command": "py_outline pkg/views.py"}]),
        ("Submit", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}]),
    ]
    env = LocalEnvironment(cwd=str(repo), env={"PATH": f"{repo / 'bin'}:{os.environ['PATH']}"})
    agent = PlusAgent(make_tc_model(script), env, **config)
    assert agent.run("task")["exit_status"] == "Submitted"
    assert "`find_def <name or Class.method> [path]`" in agent.messages[1]["content"]
    found, outline = [m["content"] for m in agent.messages if m["role"] == "tool"]
    assert "pkg/models.py:12: def get_name" in found and "4  def show(u, get_name=...)" in outline
