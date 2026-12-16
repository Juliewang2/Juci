import subprocess

import pytest

from miniplus.agents.plus_agent import PlusAgent
from miniplus.hooks.builtin import block_dangerous, check_submission, patch_files
from minisweagent.config import get_config_from_spec
from minisweagent.environments.local import LocalEnvironment
from minisweagent.utils.serialize import recursive_merge
from tests.agents.test_default import make_tc_model

SUBMIT = "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && git diff"
SCRIPT = [
    ("Commit", [{"command": "echo z = 0 >> a.py && git commit -am x"}]),
    ("Break a.py", [{"command": "echo 'def f(:' >> a.py"}]),
    ("Submit broken", [{"command": SUBMIT}, {"command": "echo never runs"}]),
    (
        "Fix a.py, touch a test",
        [{"command": "git checkout a.py && echo x = 1 >> a.py && echo y = 2 >> tests/test_a.py"}],
    ),
    ("Submit with test change", [{"command": SUBMIT}]),
    ("Insist", [{"command": SUBMIT}]),
]


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "tests").mkdir()
    (tmp_path / "a.py").write_text("")
    (tmp_path / "tests" / "test_a.py").write_text("")
    cmd = "git init -q && git add . && git -c user.name=t -c user.email=t@t commit -qm init"
    subprocess.run(cmd, shell=True, cwd=tmp_path, check=True)
    return tmp_path


def make_agent(repo, script, enabled=True) -> PlusAgent:
    config = recursive_merge(
        get_config_from_spec("mini.yaml")["agent"],
        get_config_from_spec("miniplus/config/base.yaml")["agent"],
        {"hooks": {"enabled": enabled}, "cost_limit": 0},
    )
    config.pop("agent_class")
    return PlusAgent(make_tc_model(script), LocalEnvironment(cwd=str(repo)), **config)


def test_hooks_block_check_and_reject_until_insisted(repo):
    agent = make_agent(repo, SCRIPT)
    info = agent.run("task")
    assert info["exit_status"] == "Submitted"
    assert patch_files(info["submission"]) == ["a.py", "tests/test_a.py"]
    tools = [m for m in agent.messages if m["role"] == "tool"]
    assert "Command blocked" in tools[0]["content"] and tools[0]["extra"]["returncode"] == -1
    assert "<syntax_check>" in tools[1]["content"] and "a.py:1:" in tools[1]["content"]
    assert tools[2]["extra"]["submission_rejected"] and "syntax errors" in tools[2]["content"]
    assert tools[3]["extra"]["exception_info"] == "action was not executed"
    assert "<syntax_check>" not in tools[4]["content"]
    assert "test files" in tools[5]["content"] and "syntax" not in tools[5]["content"]
    assert [(e["event"], e["step"]) for e in agent.hook_log] == [
        ("pre_command", 1),
        ("post_command", 2),
        ("pre_submit", 3),
        ("pre_submit", 5),
        ("pre_submit", 6),
    ]
    assert agent.serialize()["info"]["hooks"] == agent.hook_log
    assert (
        subprocess.run("git log --oneline", shell=True, cwd=repo, capture_output=True, text=True).stdout.count("\n")
        == 1
    )


def test_disabled_hooks_do_nothing(repo):
    agent = make_agent(repo, SCRIPT[:3], enabled=False)
    assert agent.run("task")["exit_status"] == "Submitted"
    assert agent.hook_log == [] and "hooks" not in agent.serialize()["info"]
    assert (
        subprocess.run("git log --oneline", shell=True, cwd=repo, capture_output=True, text=True).stdout.count("\n")
        == 2
    )


@pytest.mark.parametrize(
    ("command", "blocked"),
    [
        ("git commit -m fix", True),
        ("cd /testbed && git checkout .", True),
        ("git checkout -- . && ls", True),
        ("git reset --hard HEAD", True),
        ("rm -rf /testbed", True),
        ("rm -fr . ", True),
        ("git checkout -- django/db/models.py", False),
        ("git stash && python t.py; git stash pop", False),
        ("git log --format=%H | head -1", False),
        ("rm -rf /testbed/build ./reproduce.py", False),
        ("rm -rf /tmp/x", False),
        ("grep -rn 'git commit' docs/", False),
    ],
)
def test_block_dangerous(command, blocked):
    assert (block_dangerous(None, action={"command": command}) is not None) == blocked


def test_check_submission_empty_and_tests(repo):
    agent = make_agent(repo, [])
    assert "empty" in check_submission(agent, submission="\n")["block"]
    patch = "--- a/tests/test_a.py\n+++ b/tests/test_a.py\n@@ -0,0 +1 @@\n+y = 2\n--- /dev/null\n+++ b/a.py\n"
    assert check_submission(agent, submission=patch)["block"].endswith("tests/test_a.py")
    assert check_submission(agent, submission=patch.replace("tests/test_a.py", "b.py")) is None
