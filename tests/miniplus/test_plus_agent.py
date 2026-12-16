from pathlib import Path

import pytest
import yaml

from miniplus.agents.plus_agent import PlusAgent, PlusAgentConfig
from minisweagent.agents.default import DefaultAgent
from minisweagent.environments.local import LocalEnvironment
from tests.agents.test_default import make_tc_model

SCRIPT = [
    ("Look around", [{"command": "echo 'hello world'"}]),
    ("Fail once", [{"command": "exit 3"}]),
    ("Finish", [{"command": "echo 'COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT'\necho 'the patch'"}]),
]


def _strip_timestamps(obj):
    if isinstance(obj, dict):
        return {k: _strip_timestamps(v) for k, v in obj.items() if k != "timestamp"}
    if isinstance(obj, list):
        return [_strip_timestamps(v) for v in obj]
    return obj


def _run(agent_class: type, **overrides) -> tuple[DefaultAgent, dict]:
    config = yaml.safe_load(Path("src/minisweagent/config/mini.yaml").read_text())["agent"] | overrides
    agent = agent_class(model=make_tc_model(SCRIPT), env=LocalEnvironment(), **config)
    return agent, agent.run("Echo, fail, then submit")


@pytest.mark.parametrize(("overrides", "exit_status"), [({}, "Submitted"), ({"step_limit": 2}, "LimitsExceeded")])
def test_plus_agent_matches_default_agent(overrides, exit_status):
    default, default_info = _run(DefaultAgent, **overrides)
    plus, plus_info = _run(PlusAgent, **overrides)
    assert plus_info == default_info
    assert plus_info["exit_status"] == exit_status
    assert _strip_timestamps(plus.messages) == _strip_timestamps(default.messages)
    assert (plus.n_calls, plus.cost) == (default.n_calls, default.cost)
    assert isinstance(plus.config, PlusAgentConfig)
    assert plus.serialize()["info"]["config"]["agent_type"] == "miniplus.agents.plus_agent.PlusAgent"
