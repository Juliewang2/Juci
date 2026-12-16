"""Replay the smoke run's commands in its real Docker env with DefaultAgent and PlusAgent; both must behave the same.

Command output text is not compared: it is nondeterministic even for the same agent (e.g. parallel test runners
piped into `tail`). How output is turned into observations is checked exactly in test_plus_agent.py.
"""

import json
from pathlib import Path

import pytest

from miniplus.agents.plus_agent import PlusAgent
from minisweagent.agents.default import DefaultAgent
from minisweagent.environments.docker import DockerEnvironment
from minisweagent.models.test_models import DeterministicToolcallModel, make_toolcall_output
from tests.miniplus.test_plus_agent import _strip_timestamps

TRAJ = Path("eval/runs/smoke/django__django-11790/django__django-11790.traj.json")


def _comparable(messages: list[dict]) -> list[dict]:
    return [
        m | {"content": None, "extra": {"returncode": m["extra"]["returncode"]}} if m["role"] == "tool" else m
        for m in _strip_timestamps(messages)
    ]


def _replay(agent_class: type, traj: dict, task: str) -> DefaultAgent:
    config = traj["info"]["config"]
    outputs = [
        make_toolcall_output(None, m["tool_calls"], m["extra"]["actions"]) | {"extra": m["extra"]}
        for m in traj["messages"]
        if m["role"] == "assistant"
    ]
    model = DeterministicToolcallModel(outputs=outputs, observation_template=config["model"]["observation_template"])
    agent = agent_class(model, DockerEnvironment(**config["environment"]), **config["agent"])
    agent.run(task)
    return agent


@pytest.mark.slow
@pytest.mark.skipif(not TRAJ.exists(), reason="needs the smoke run (eval/infer.py smoke) and Docker")
def test_replay_plus_agent_matches_default_agent():
    traj = json.loads(TRAJ.read_text())
    default = _replay(DefaultAgent, traj, traj["instance_id"])
    plus = _replay(PlusAgent, traj, traj["instance_id"])
    assert (
        plus.messages[-1]["extra"]["submission"]
        == default.messages[-1]["extra"]["submission"]
        == traj["info"]["submission"]
    )
    assert (plus.n_calls, len(plus.messages)) == (default.n_calls, len(default.messages)) == (88, len(traj["messages"]))
    assert (plus.cost, plus.messages[-1]["extra"]["exit_status"]) == (default.cost, "Submitted")
    assert _comparable(plus.messages) == _comparable(default.messages)
