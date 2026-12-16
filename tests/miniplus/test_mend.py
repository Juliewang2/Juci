import re
import shutil
from pathlib import Path

import pytest
import yaml

from miniplus.agents.mend_agent import MendAgent
from miniplus.agents.plus_agent import PlusAgent
from miniplus.ui import mend as ui
from minisweagent.environments.local import LocalEnvironment
from tests.agents.test_default import make_tc_model
from tests.miniplus.test_plus_agent import _strip_timestamps


@pytest.mark.parametrize(
    ("command", "label"),
    [
        ("cat src/a.py", "read"),
        ("sed -n '1,20p' a.py", "read"),
        ("grep -rn foo .", "search"),
        ("find_def Foo", "search"),
        ("sed -i 's/a/b/' a.py", "edit"),
        ("cat > fix.py <<'EOF'\nx\nEOF", "edit"),
        ("python -m pytest tests/test_a.py", "test"),
        ("./runtests.py forms", "test"),
        ("curl https://example.com", "web"),
        ("git commit -am wip", "commit"),
        ("python reproduce.py > /dev/null", "run"),
    ],
)
def test_tool_label(command, label):
    assert ui.tool_label(command) == label


@pytest.mark.parametrize(
    ("command", "step", "edited", "phase"),
    [
        ("ls", 1, False, "Observe"),
        ("grep -rn foo .", 5, False, "Locate"),
        ("git log -3 a.py", 5, False, "Understand"),
        ("python reproduce_bug.py", 4, False, "Reproduce"),
        ("sed -i 's/a/b/' a.py", 6, False, "Mend"),
        ("python reproduce_bug.py", 7, True, "Verify"),
        ("pytest", 3, False, "Verify"),
    ],
)
def test_phase_of(command, step, edited, phase):
    assert ui.phase_of(command, ui.tool_label(command), step=step, edited=edited) == phase


@pytest.mark.parametrize(
    ("hour", "start"), [(7, "Good morning"), (13, "Good afternoon"), (20, "Good evening"), (2, "Still up?")]
)
def test_greeting(hour, start):
    assert ui.greeting(hour).startswith(start)


def test_progress_and_art_have_ascii_fallback():
    assert all(ord(ch) < 128 for ch in ui.progress("Mend", ascii_only=True).plain)
    assert all(ord(ch) < 128 for line in ui.bottle("crack", ascii_only=True) for ch in line.plain)
    assert ui.progress("Verify").plain.count("≈") == 1 and "verify" in ui.progress("Verify").plain


def test_mend_agent_keeps_trajectory_and_tells_the_story(tmp_path, capsys):
    (tmp_path / "a.py").write_text("x = 1\n")
    script = [
        ("Look", [{"command": "cat a.py"}]),
        ("Fix", [{"command": "sed -i 's/1/2/' a.py"}]),
        ("Test", [{"command": "echo pytest passed"}]),
        ("Done", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}]),
    ]
    config = yaml.safe_load(Path("src/minisweagent/config/mini.yaml").read_text())["agent"] | {"cost_limit": 0}
    plus = PlusAgent(model=make_tc_model(script), env=LocalEnvironment(cwd=str(tmp_path)), **config)
    plus.run("fix a")
    (tmp_path / "a.py").write_text("x = 1\n")
    mend = MendAgent(model=make_tc_model(script), env=LocalEnvironment(cwd=str(tmp_path)), **config, ascii=True)
    assert mend.run("fix a")["exit_status"] == "Submitted"
    assert _strip_timestamps(mend.messages) == _strip_timestamps(plus.messages)
    out = capsys.readouterr().out
    assert " read " in out and " edit " in out and " test " in out and "COMPLETE_TASK" not in out
    assert ui.MOMENTS["located"] in out and ui.MOMENTS["tests_pass"] in out
    assert any(s in out for s in ui.RESULT["success"]) and "4 steps" in out
    assert (tmp_path / "a.py").read_text() == "x = 2\n"


def test_shortcut_list_covers_every_slash_command():
    handled = {
        cmd
        for path in ("miniplus/run/mend.py", "miniplus/agents/mend_agent.py")
        for line in Path(path).read_text().splitlines()
        if line.lstrip().startswith("case ")  # slash commands are dispatched in match statements
        for cmd in re.findall(r"[\"'](/[a-z]+)[\"']", line)
    }
    listed = " ".join(keys for rows in ui.SHORTCUTS.values() for keys, _ in rows)
    assert {"/model", "/key", "/cost", "/todo", "/q", "/y", "/c"} <= handled
    assert handled - set(ui.HELP_INPUTS) <= set(listed.replace("<", " ").split())
    assert "F1" in listed and "Ctrl+C" in listed


class RejectFirst(MendAgent):
    """Stands in for a user who types feedback at the first "Run it?" prompt."""

    def _confirm(self, commands):
        if self.n_calls == 1:
            self._interrupt("Commands not executed. The user said: use grep", itype="UserRejection")


def test_rejected_tool_calls_still_get_results(tmp_path):
    script = [("Look", [{"command": "cat a.py"}, {"command": "ls"}]), ("Done", [{"command": "echo hi"}])]
    config = yaml.safe_load(Path("src/minisweagent/config/mini.yaml").read_text())["agent"] | {"step_limit": 2}
    agent = RejectFirst(model=make_tc_model(script), env=LocalEnvironment(cwd=str(tmp_path)), **config)
    agent.run("look")
    calls = [a["tool_call_id"] for m in agent.messages if m["role"] == "assistant" for a in m["extra"]["actions"]]
    answered = [m["tool_call_id"] for m in agent.messages if m["role"] == "tool"]
    assert calls == answered == ["call_0_0", "call_0_1", "call_1_0"]
    rejected = agent.messages[3:6]
    assert [m["role"] for m in rejected] == ["tool", "tool", "user"]
    assert rejected[0]["extra"]["exception_info"] == "action was not executed"
    assert rejected[2]["extra"]["interrupt_type"] == "UserRejection"


def test_local_profile_features_work_on_a_plain_folder(tmp_path):
    import os

    from miniplus.run.mend import LOCAL_PROFILE, active_features
    from minisweagent.utils.serialize import recursive_merge

    (tmp_path / "docs" / "prolog").mkdir(parents=True)
    (tmp_path / "docs" / "prolog" / "db.md").write_text(
        "# Database\n\n## dynamic/1\n\nDeclare with :- dynamic foo/1.\n"
    )
    (tmp_path / "work").mkdir()
    (tmp_path / "work" / "calc.py").write_text("def add(a, b):\n    return a - b\n")
    bin_dir = tmp_path / "share" / "bin"
    local = {
        "tools": {"bin_dir": str(bin_dir), "lib_dir": str(tmp_path / "share")},
        "docs": {"dir": str(tmp_path / "docs")},
    }
    base = yaml.safe_load(Path("miniplus/config/base.yaml").read_text())
    mini = yaml.safe_load(Path("src/minisweagent/config/mini.yaml").read_text())
    config = recursive_merge(mini, base, LOCAL_PROFILE, {"agent": local | {"cost_limit": 0}})["agent"]
    assert active_features(config) == ["docs", "mcp", "todo", "tools", "spill", "compact", "hooks"]
    config.pop("agent_class")
    script = [
        ("Find it", [{"command": "find_def add"}]),
        ("Check docs", [{"command": "docs_search --lib prolog dynamic"}]),
        ("Break it", [{"command": "printf 'def add(a, b)\\n' > calc.py"}]),
        ("Done", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}]),
    ]
    env = LocalEnvironment(cwd=str(tmp_path / "work"), env={"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"})
    env.execute({"command": "git init -q && git add . && git -c user.name=t -c user.email=t@t commit -qm init"})
    agent = MendAgent(model=make_tc_model(script), env=env, **config, ascii=True)
    assert agent.run("fix add")["exit_status"] == "Submitted"
    outputs = [m["extra"]["raw_output"] for m in agent.messages if m["role"] == "tool"]
    assert outputs[0].startswith("calc.py:1: def add(a, b)")
    assert "<syntax_check>" in outputs[2] and "calc.py:1" in outputs[2]
    assert outputs[1].startswith("[prolog] db.md:3  Database › dynamic/1")
    assert "find_def" in agent.messages[1]["content"] and "docs_search" in agent.messages[1]["content"]


@pytest.mark.slow
@pytest.mark.skipif(shutil.which("docker") is None, reason="needs Docker")
def test_sandbox_sees_only_the_project_and_writes_as_the_user(tmp_path):
    import os

    from miniplus.run.mend import LOCAL_PROFILE, sandbox_config
    from minisweagent.environments.docker import DockerEnvironment
    from minisweagent.utils.serialize import recursive_merge

    (tmp_path / "calc.py").write_text("def add(a, b):\n    return a - b\n")
    mini = yaml.safe_load(Path("src/minisweagent/config/mini.yaml").read_text())
    base = yaml.safe_load(Path("miniplus/config/base.yaml").read_text())
    config = recursive_merge(mini, base, LOCAL_PROFILE, sandbox_config("python:3.11", tmp_path))
    env_config = config["environment"] | {}
    env_config.pop("environment_class")
    agent_config = config["agent"] | {"cost_limit": 0, "docs": {"enabled": False}, "mcp": {"enabled": False}}
    agent_config.pop("agent_class")
    script = [
        ("Where", [{"command": "pwd && id -u"}]),
        ("Find", [{"command": "find_def add"}]),
        ("Write", [{"command": "touch made.txt && ls"}]),
        ("Escape?", [{"command": f"test -e {Path.home()} && echo visible || echo hidden"}]),
        ("Done", [{"command": "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"}]),
    ]
    env = DockerEnvironment(**env_config)
    try:
        agent = MendAgent(model=make_tc_model(script), env=env, **agent_config, ascii=True)
        assert agent.run("look around")["exit_status"] == "Submitted"
    finally:
        env.cleanup()
    outputs = [m["extra"]["raw_output"] for m in agent.messages if m["role"] == "tool"]
    assert outputs[0].split() == ["/work", str(os.getuid())]
    assert outputs[1].startswith("calc.py:1: def add(a, b)")
    assert "made.txt" in outputs[2] and (tmp_path / "made.txt").stat().st_uid == os.getuid()
    assert outputs[3].strip() == "hidden"
