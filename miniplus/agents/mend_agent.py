"""MendAgent: PlusAgent with the `mend` terminal UI (see miniplus/ui/mend.py for look and copy).

Interaction: confirm or yolo mode, risky commands always ask, Ctrl+C pauses, slash commands at every prompt.
"""

import re
import sys
from typing import Literal, NoReturn

from rich.console import Console
from rich.live import Live
from rich.rule import Rule
from rich.spinner import Spinner
from rich.text import Text

from miniplus.agents.plus_agent import PlusAgent, PlusAgentConfig
from miniplus.commands.todo import render as render_todos
from miniplus.hooks.builtin import DANGEROUS
from miniplus.ui import mend as ui
from minisweagent.exceptions import InterruptAgentFlow, Submitted, UserInterruption
from minisweagent.models.utils.content_string import get_content_string

TAG_STYLE = {
    "read": ui.INK, "search": ui.INK, "run": ui.GOLD, "edit": ui.VERMILION,
    "test": ui.CELADON, "web": ui.GOLD, "commit": ui.VERMILION,
}  # fmt: skip


class MendAgentConfig(PlusAgentConfig):
    mode: Literal["confirm", "yolo"] = "confirm"
    whitelist_actions: list[str] = []
    """Regexes of commands that never need confirmation."""
    confirm_exit: bool = True
    """When the agent finishes, offer to take a new task."""
    output_lines: int = 12
    """Lines of command output shown in the terminal (the model always sees the full output)."""
    ascii: bool | None = None
    """Plain ASCII art and spinner. None: decide from the terminal encoding."""


class MendAgent(PlusAgent):
    def __init__(self, *args, config_class: type = MendAgentConfig, **kwargs):
        super().__init__(*args, config_class=config_class, **kwargs)
        self.console = Console(highlight=False)
        self.ascii = not ui.unicode_ok() if self.config.ascii is None else self.config.ascii
        self.phase, self.edited, self.reproduced, self.reported = "Observe", False, False, False
        self._said: set[str] = set()
        self._pending: list[tuple[str, str]] = []

    # ---- loop ----

    def run(self, task: str = "", **kwargs) -> dict:
        info = super().run(task, **kwargs)
        if not self.reported:
            self._report(info.get("exit_status", ""))
        return info

    def step(self) -> list[dict]:
        self.console.print(Rule(Text(f"step {self.n_calls + 1} · ${self.cost:.2f}", style=ui.DIM), style=ui.DIM))
        try:
            return super().step()
        except KeyboardInterrupt:
            self.console.print(Text(ui.say("paused"), style=f"bold {ui.GOLD}"))
            note = self._ask("Tell me what to change, Enter to keep going, /q to stop")
            self._interrupt(f"Interrupted by user: {note}" if note else "Temporary interruption caught.")

    def query(self) -> dict:
        spinner = Spinner("dots", Text(ui.status_word(self.phase), style=ui.GOLD), style=ui.GOLD)
        spinner.frames, spinner.interval = ui.SPINNER_ASCII if self.ascii else ui.SPINNER, 180
        with Live(spinner, console=self.console, transient=True, refresh_per_second=12):
            return super().query()

    def execute_actions(self, message: dict) -> list[dict]:
        self._confirm([a["command"] for a in message.get("extra", {}).get("actions", [])])
        try:
            return super().execute_actions(message)
        except Submitted as e:
            self._finish_or_new_task(e)

    # ---- rendering ----

    def add_messages(self, *messages: dict) -> list[dict]:
        for msg in messages:
            if self.messages and len(self.messages) >= 2:  # skip system and task prompts
                self._render(msg)
        return super().add_messages(*messages)

    def _render(self, msg: dict):
        extra = msg.get("extra", {})
        match msg.get("role"), extra.get("interrupt_type"):
            case "assistant", _:
                self._render_assistant(msg)
            case _ if "returncode" in extra:
                self._render_output(extra)
            case _, "FormatError":
                self._line(ui.say("tool_error"), ui.GOLD)
            case _, "UserInterruption" | "UserRejection" | "UserNewTask":
                self._line(get_content_string(msg), ui.DIM)

    def _render_assistant(self, msg: dict):
        content = get_content_string(msg)
        thought = re.sub(r"```.*?```", "", content, flags=re.S).strip()
        thought = re.sub(r"^THOUGHT:\s*", "", thought)
        if thought:
            self.console.print(Text(thought, style=ui.INK))
        if ui.says_cannot_reproduce(thought) and not self.reproduced:
            self._once("no_repro", ui.say("no_repro"), ui.GOLD)
        self._pending = []
        for action in msg.get("extra", {}).get("actions", []):
            label = ui.tool_label(action["command"])
            phase = ui.phase_of(action["command"], label, step=self.n_calls, edited=self.edited)
            if label == "edit" and not self.edited:
                self._once("located", ui.MOMENTS["located"], ui.VERMILION)
            self.edited |= label == "edit"
            self._set_phase(phase)
            self._pending.append((label, phase))
            if "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT" in action["command"]:
                continue
            tag = Text(f" {label} ", style=f"bold {TAG_STYLE[label]} reverse")
            self.console.print(Text.assemble(tag, " ", (action["command"], "bold")))

    def _render_output(self, extra: dict):
        label, phase = self._pending.pop(0) if self._pending else ("run", self.phase)
        if extra.get("exception_info") == "action was not executed":
            self.console.print(Text("skipped", style=ui.DIM))
            return
        output, code = str(extra.get("raw_output", "")), extra.get("returncode")
        lines = output.rstrip().splitlines()
        shown = lines[: self.config.output_lines]
        mark = ("✓" if code == 0 else "✗") if not self.ascii else ("ok" if code == 0 else "x")
        self.console.print(Text(f"{mark} exit {code}", style=ui.CELADON if code == 0 else ui.VERMILION))
        if shown:
            self.console.print(Text("\n".join(shown), style=ui.DIM))
        if len(lines) > len(shown):
            self.console.print(Text(f"… {len(lines) - len(shown)} more lines", style=ui.DIM))
        if extra.get("spilled_to"):
            self.console.print(Text(f"full output saved to {extra['spilled_to']}", style=ui.DIM))
        if extra.get("exception_info"):
            self._line(ui.say("tool_error"), ui.GOLD)
        elif label == "test" and self.edited:
            self._line(ui.MOMENTS["tests_pass"] if code == 0 else ui.say("retry"), ui.CELADON if code == 0 else ui.GOLD)
        elif phase == "Reproduce" and not self.reproduced and ui.looks_broken(output, code):
            self.reproduced = True
            self._line(ui.MOMENTS["reproduced"], ui.VERMILION)

    def _set_phase(self, phase: str):
        if phase != self.phase:
            self.phase = phase
            self.console.print(ui.progress(phase, self.ascii))

    def _line(self, text: str, color: str):
        self.console.print(Text(text, style=f"bold {color}"))

    def _once(self, key: str, text: str, color: str):
        if key not in self._said:
            self._said.add(key)
            self._line(text, color)

    def _report(self, exit_status: str):
        self.reported = True
        if exit_status == "Submitted":
            state, text, color = (
                ("full", ui.say("success"), ui.CELADON) if self.edited else ("crack", ui.say("not_a_bug"), ui.GOLD)
            )
        elif exit_status == "Paused":
            state, text, color = "staple" if self.edited else "crack", ui.say("paused"), ui.GOLD
        else:
            state, text, color = "staple" if self.edited else "crack", ui.say("needs_human"), ui.VERMILION
        art = ui.bottle(state, self.ascii)
        art[2] = Text.assemble(art[2], "   ", (text, f"bold {color}"))
        art[3] = Text.assemble(art[3], "   ", (f"{self.n_calls} steps · ${self.cost:.2f}", ui.DIM))
        self.console.print(Text("\n").join(art))

    # ---- user input ----

    @staticmethod
    def _interactive() -> bool:
        try:
            return sys.stdin is not None and sys.stdin.isatty()
        except (ValueError, OSError):
            return False

    def _interrupt(self, content: str, itype: str = "UserInterruption") -> NoReturn:
        # Tool-calling APIs require a result for every tool call: close unanswered ones as "not executed"
        last = self.messages[-1] if self.messages else {}
        if last.get("role") == "assistant" and last.get("extra", {}).get("actions"):
            self.add_messages(*self.model.format_observation_messages(last, [], self.get_template_vars()))
        raise UserInterruption({"role": "user", "content": content, "extra": {"interrupt_type": itype}})

    def _ask(self, prompt: str) -> str:
        from minisweagent.agents.utils.prompt_user import prompt_session

        while True:
            self.console.print(Text(prompt, style=ui.DIM))
            match answer := prompt_session.prompt("› ", key_bindings=ui.help_key(self.console)).strip():
                case _ if answer in ui.HELP_INPUTS:
                    self.console.print(ui.shortcuts())
                case "/y" | "/c":
                    self.config.mode = "yolo" if answer == "/y" else "confirm"
                    self._line(f"mode: {self.config.mode}", ui.GOLD)
                    return ""
                case "/cost":
                    self._line(f"{self.n_calls} steps · ${self.cost:.2f} · ~{self.context_tokens()} tokens", ui.DIM)
                case "/todo":
                    self.console.print(Text(render_todos(self.todos) if self.todos else "no todos yet", style=ui.DIM))
                case "/q":
                    raise InterruptAgentFlow(
                        {"role": "exit", "content": "Paused", "extra": {"exit_status": "Paused", "submission": ""}}
                    )
                case _:
                    return answer

    def _confirm(self, commands: list[str]):
        risky = any(re.search(p, c) for c in commands for p in DANGEROUS)
        ask = self.config.mode == "confirm" and not all(
            any(re.match(r, c) for r in self.config.whitelist_actions) for c in commands
        )
        if not commands or not (risky or ask) or not self._interactive():
            return
        question = ui.say("risky") if risky else "Run it?"
        if answer := self._ask(f"{question}  Enter to go · type to redirect · /h help"):
            self._interrupt(f"Commands not executed. The user said: {answer}", itype="UserRejection")

    def _finish_or_new_task(self, e: Submitted) -> NoReturn:
        if self.config.confirm_exit and self._interactive():
            self._report("Submitted")
            if task := self._ask("Anything else to mend? Type it, or press Enter to finish"):
                self.reported, self.edited, self.reproduced, self._said = False, False, False, set()
                self.phase = "Observe"
                self._interrupt(f"The user added a new task: {task}", itype="UserNewTask")
        raise e
