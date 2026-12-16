from pathlib import Path

from miniplus.agents.plus_agent import PlusAgent
from minisweagent.config import get_config_from_spec
from minisweagent.environments.local import LocalEnvironment
from minisweagent.models.test_models import DeterministicToolcallModel
from minisweagent.utils.serialize import recursive_merge
from tests.agents.test_default import make_tc_model

SUBMIT = [("Submit", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}])]


class RecordingModel(DeterministicToolcallModel):
    def query(self, messages, **kwargs):
        self.sent = [*getattr(self, "sent", []), list(messages)]
        return super().query(messages, **kwargs)


def summarize_by_count(agent, previous: str, messages: list[dict]) -> tuple[str, float]:
    return f"{previous}[{len(messages)} messages]", 0.5


def make_agent(tmp_path, script, **features) -> PlusAgent:
    config = recursive_merge(
        get_config_from_spec("mini.yaml")["agent"],
        get_config_from_spec("miniplus/config/base.yaml")["agent"],
        {"cost_limit": 0},
        features,
    )
    config.pop("agent_class")
    model = make_tc_model(script)
    model.__class__ = RecordingModel
    return PlusAgent(model, LocalEnvironment(cwd=str(tmp_path)), **config)


def test_long_output_is_spilled_to_file(tmp_path):
    spill = {"enabled": True, "dir": str(tmp_path / "out")}
    agent = make_agent(tmp_path, [("Big", [{"command": "seq 1 30000"}, {"command": "seq 1 3"}]), *SUBMIT], spill=spill)
    assert agent.run("task")["exit_status"] == "Submitted"
    big, small = [m for m in agent.messages if m["role"] == "tool"]
    full = "".join(f"{i}\n" for i in range(1, 30001))
    assert big["extra"]["spilled_to"] == f"{tmp_path}/out/step_1_0.txt"
    assert Path(big["extra"]["spilled_to"]).read_text() == full == big["extra"]["raw_output"]
    assert len(full) > 2 * 60_000 and len(big["content"]) < 10_000
    assert "saved to" in big["content"] and big["content"].count("\n1\n2\n3\n") == 1 and "30000" in big["content"]
    assert "spilled_to" not in small["extra"] and small["content"].count("\n") < 10


def test_todo_virtual_command(tmp_path):
    script = [
        ("Plan", [{"command": "todo add reproduce the bug"}, {"command": "todo add fix it"}]),
        ("Work", [{"command": "todo done 1"}, {"command": "echo working"}]),
        ("Misuse", [{"command": "todo done 9"}, {"command": "todo add x && echo y"}]),
        *SUBMIT,
    ]
    agent = make_agent(tmp_path, script, todo={"enabled": True})
    assert agent.run("task")["exit_status"] == "Submitted"
    assert "todo add <text>" in agent.messages[1]["content"]
    tools = [m for m in agent.messages if m["role"] == "tool"]
    assert tools[1]["content"].count("<todo>") == 0 and "2. [ ] fix it" in tools[1]["content"]
    assert "<todo>\n1. [x] reproduce the bug\n2. [ ] fix it\n</todo>" in tools[3]["content"]
    assert tools[4]["extra"]["returncode"] == 2 and tools[5]["extra"]["returncode"] == 127
    assert agent.serialize()["info"]["todos"] == [
        {"text": "reproduce the bug", "done": True},
        {"text": "fix it", "done": False},
    ]


def test_compaction_shortens_what_is_sent_but_keeps_trajectory(tmp_path):
    script = [(f"Step {i}", [{"command": f"printf '%0400d' {i}"}]) for i in range(8)] + SUBMIT
    compact = {
        "enabled": True,
        "trigger_tokens": 400,
        "keep_recent_steps": 2,
        "summarizer": "tests.miniplus.test_context.summarize_by_count",
    }
    agent = make_agent(tmp_path, script, compact=compact)
    assert agent.run("task")["exit_status"] == "Submitted"
    assert len(agent.messages) == 2 + 2 * 8 + 2
    assert [(c["step"], c["messages"]) for c in agent.compactions] == [(3, [2, 4]), (5, [4, 8]), (7, [8, 12])]
    assert agent._summary == "[2 messages][4 messages][4 messages]" and agent.cost == 9 + 3 * 0.5
    sent = agent.model.sent
    assert [len(s) for s in sent] == [2, 4, 6, 6, 8, 6, 8, 6, 8]
    assert sent[-1][2:] == agent.messages[12:-2] and sent[-1][2]["role"] == "assistant"
    assert "<context_summary>" in sent[-1][1]["content"] and "<context_summary>" not in agent.messages[1]["content"]
    assert agent.serialize()["info"]["compactions"] == agent.compactions
