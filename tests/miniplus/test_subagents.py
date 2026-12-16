import subprocess

import pytest

from miniplus.agents.plus_agent import PlusAgent
from miniplus.subagents import block_writes
from minisweagent.config import get_config_from_spec
from minisweagent.environments.local import LocalEnvironment
from minisweagent.utils.serialize import recursive_merge
from tests.agents.test_default import make_tc_model
from tests.miniplus.test_tools import MODELS

SUBMIT = "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "models.py").write_text(MODELS)
    cmd = "git init -q && git add . && git -c user.name=t -c user.email=t@t commit -qm init"
    subprocess.run(cmd, shell=True, cwd=tmp_path, check=True)
    return tmp_path


def make_agent(repo, script, **features) -> PlusAgent:
    config = recursive_merge(
        get_config_from_spec("mini.yaml")["agent"],
        get_config_from_spec("miniplus/config/base.yaml")["agent"],
        {"cost_limit": 0, "subagent": {"enabled": True, "cost_limit": 0, "step_limit": 5}},
        features,
    )
    config.pop("agent_class")
    return PlusAgent(make_tc_model(script), LocalEnvironment(cwd=str(repo)), **config)


def test_explore_and_review_subagents(repo):
    script = [
        ("Ask", [{"command": "subagent explore 'Where is get_name defined?'"}]),
        ("  sub: look", [{"command": "grep -n 'def get_name' models.py"}]),
        ("  sub: try to write", [{"command": "echo x > models.py"}]),
        ("  sub: report", [{"command": f"{SUBMIT} && echo models.py:12 User.get_name"}]),
        ("Edit", [{"command": "echo '# fix' >> models.py"}]),
        ("Review", [{"command": "subagent review"}]),
        ("  reviewer", [{"command": f"{SUBMIT} && echo 'VERDICT: OK' && echo looks fine"}]),
        ("Submit", [{"command": f"{SUBMIT} && git diff"}]),
    ]
    agent = make_agent(repo, script)
    assert agent.run("Fix get_name")["exit_status"] == "Submitted"
    assert "`subagent explore <question>`" in agent.messages[1]["content"]
    explore, edit, review = [m["content"] for m in agent.messages if m["role"] == "tool"]
    assert "[subagent explore: 3 steps, $3.00, Submitted]\nmodels.py:12 User.get_name" in explore
    assert "WARNING" not in explore and "def get_name" in (repo / "models.py").read_text()
    assert "[subagent review: 1 steps, $1.00, Submitted]\nVERDICT: OK\nlooks fine" in review
    assert (agent.n_calls, agent.cost) == (8, 8.0)
    explorer, reviewer = agent.serialize()["info"]["subagents"]
    assert explorer["question"] == "Where is get_name defined?" and not explorer["modified_repo"]
    sub_tools = [m["content"] for m in explorer["trajectory"]["messages"] if m["role"] == "tool"]
    assert (
        "Command blocked" in sub_tools[1]
        and "Where is get_name defined?" in explorer["trajectory"]["messages"][1]["content"]
    )
    assert reviewer["question"].startswith("diff --git a/models.py")


def test_review_hook_blocks_once_then_accepts(repo):
    review = "miniplus.subagents.review_submission"
    hooks = {"enabled": True, "handlers": [{"event": "pre_submit", "function": review}]}
    script = [
        ("Edit", [{"command": "echo '# fix' >> models.py"}]),
        ("Submit", [{"command": f"{SUBMIT} && git diff"}]),
        ("  reviewer", [{"command": f"{SUBMIT} && echo 'VERDICT: CHANGES' && echo also fix fetch"}]),
        ("Insist", [{"command": f"{SUBMIT} && git diff"}]),
    ]
    agent = make_agent(repo, script, hooks=hooks, subagent={"enabled": False})
    assert agent.run("Fix get_name")["exit_status"] == "Submitted"
    rejected = [m for m in agent.messages if m["role"] == "tool"][1]
    assert rejected["extra"]["submission_rejected"] and "VERDICT: CHANGES\nalso fix fetch" in rejected["content"]
    assert len(agent.subagents) == 1 and agent.n_calls == 4


@pytest.mark.parametrize(
    ("command", "blocked"),
    [
        ("grep -rn foo . > /tmp/out.txt", False),
        ("python -c 'print(1 > 0)' 2>&1 | head", False),
        ("cat > /tmp/repro.py <<'EOF'\nopen('x', 'w').write('a > b')\nEOF", False),
        ("ls > /dev/null && git log -3", False),
        ("cp models.py /tmp/models_backup.py", False),
        ("echo x > models.py", True),
        ("sed -i 's/a/b/' models.py", True),
        ("git stash", True),
        ("rm models.py", True),
        ("pip install requests", True),
    ],
)
def test_block_writes(command, blocked):
    assert (block_writes(None, action={"command": command}) is not None) == blocked
