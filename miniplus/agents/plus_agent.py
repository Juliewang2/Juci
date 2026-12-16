"""PlusAgent: entry point for all miniplus features. With every feature disabled it behaves exactly like DefaultAgent.

Extension points: run() for pre-processing, query() for model-side hooks and context management,
execute_actions() for command-side hooks and virtual commands, serialize() for extra trajectory stats.
"""

import importlib
from collections.abc import Callable
from typing import Literal

from pydantic import BaseModel

from miniplus.commands import parse_simple
from miniplus.commands import todo as todo_command
from miniplus.context.compact import CompactConfig
from miniplus.context.spill import SpillConfig, spill
from miniplus.knowledge import docs
from miniplus.knowledge.config import DocsConfig, McpConfig
from miniplus.nlp.hints import HintsConfig, build_hints
from miniplus.rag.config import RagConfig
from miniplus.subagents import INSTRUCTIONS as SUBAGENT_INSTRUCTIONS
from miniplus.subagents import SubagentConfig, subagent
from miniplus.tools_container import INSTRUCTIONS as TOOLS_INSTRUCTIONS
from miniplus.tools_container import ToolsConfig, install
from minisweagent.agents.default import AgentConfig, DefaultAgent
from minisweagent.exceptions import Submitted

Event = Literal["session_start", "pre_query", "post_query", "pre_command", "post_command", "pre_submit", "session_end"]


class HookSpec(BaseModel):
    event: Event
    function: str
    """Dotted path of `f(agent, *, event, **payload, **kwargs) -> dict | None`.
    Result keys: `block` (pre_command, pre_submit), `command` (pre_command rewrite), `context` (post_command)."""
    kwargs: dict = {}


class HooksConfig(BaseModel):
    enabled: bool = False
    handlers: list[HookSpec] = []


class TodoConfig(BaseModel):
    enabled: bool = False


class PlusAgentConfig(AgentConfig):
    """Each feature adds one sub-config here, disabled by default."""

    hooks: HooksConfig = HooksConfig()
    spill: SpillConfig = SpillConfig()
    compact: CompactConfig = CompactConfig()
    todo: TodoConfig = TodoConfig()
    tools: ToolsConfig = ToolsConfig()
    hints: HintsConfig = HintsConfig()
    rag: RagConfig = RagConfig()
    subagent: SubagentConfig = SubagentConfig()
    docs: DocsConfig = DocsConfig()
    mcp: McpConfig = McpConfig()


def _load(path: str) -> Callable:
    module, _, name = path.rpartition(".")
    return getattr(importlib.import_module(module), name)


class PlusAgent(DefaultAgent):
    def __init__(self, *args, config_class: type = PlusAgentConfig, **kwargs):
        super().__init__(*args, config_class=config_class, **kwargs)
        c = self.config
        self._hooks = [(h, _load(h.function)) for h in c.hooks.handlers] if c.hooks.enabled else []
        self.hook_log: list[dict] = []
        self._rejected_submissions: set[tuple] = set()
        self.virtual_commands: dict[str, Callable] = {"todo": todo_command.todo} if c.todo.enabled else {}
        self.todos: list[dict] = []
        if c.todo.enabled:
            c.instance_template += todo_command.INSTRUCTIONS
        if c.tools.enabled:
            c.instance_template += TOOLS_INSTRUCTIONS
        if c.hints.enabled:
            c.instance_template += "{{ hints }}"
        self.hints: dict = {}
        self.rag_info: dict = {}
        if c.rag.commands:
            from miniplus.rag.agent import COMMANDS, INSTRUCTIONS

            self.virtual_commands |= COMMANDS
            c.instance_template += INSTRUCTIONS
        if c.rag.inject:
            c.instance_template += "{{ retrieval }}"
        self.subagents: list[dict] = []
        if c.subagent.enabled:
            self.virtual_commands["subagent"] = subagent
            c.instance_template += SUBAGENT_INSTRUCTIONS
        self.docs_index = None
        if c.docs.enabled and (libs := docs.libraries(c.docs)):
            self.virtual_commands |= docs.COMMANDS
            c.instance_template += docs.INSTRUCTIONS.format(libraries=", ".join(libs))
        self.mcp_log: list[dict] = []
        if c.mcp.enabled:
            from miniplus.knowledge import mcp_client

            self.virtual_commands |= mcp_client.COMMANDS
            c.instance_template += mcp_client.INSTRUCTIONS.format(servers=", ".join(c.mcp.servers))
        self._summarize = _load(c.compact.summarizer) if c.compact.enabled else None
        self.compactions: list[dict] = []
        self._summary, self._cut, self._compacted_at = "", 2, 0
        self._custom_execute = bool(self._hooks or self.virtual_commands or c.spill.enabled)

    def fire(self, event: str, **payload) -> list[dict]:
        results = []
        for spec, func in self._hooks:
            if spec.event == event and (result := func(self, event=event, **payload, **spec.kwargs)):
                self.hook_log.append({"event": event, "hook": spec.function, "step": self.n_calls, **result})
                results.append(result)
        return results

    def run(self, task: str = "", **kwargs) -> dict:
        if self.config.tools.enabled:
            install(self.env, self.config.tools)
        if self.config.hints.enabled:
            kwargs["hints"], self.hints = build_hints(self.env, task, self.config.hints)
        if self.config.rag.commands or self.config.rag.inject:
            from miniplus.rag.agent import setup

            kwargs["retrieval"] = setup(self, task)
        self.fire("session_start", task=task)
        info = super().run(task, **kwargs)
        self.fire("session_end", info=info)
        return info

    # ---- model side: context compaction ----

    def query(self) -> dict:
        self.fire("pre_query")
        self._maybe_compact()
        view = self.context_view()
        if view is self.messages:
            message = super().query()
        else:  # query on the compacted view, then put new messages back onto the full history
            full, n_view, self.messages = self.messages, len(view), view
            try:
                message = super().query()
            finally:
                self.messages = full + self.messages[n_view:]
        self.fire("post_query", message=message)
        return message

    def context_view(self) -> list[dict]:
        """Messages sent to the model. `self.messages` always keeps the full trajectory."""
        if not self._summary:
            return self.messages
        system, instance = self.messages[:2]
        summary = f"\n\n<context_summary>\nSummary of your earlier steps:\n{self._summary}\n</context_summary>"
        return [system, instance | {"content": instance["content"] + summary}, *self.messages[self._cut :]]

    def context_tokens(self) -> int:
        """Size of the last request (from the API's usage); falls back to characters / 4."""
        last = next((m for m in reversed(self.messages) if m["role"] == "assistant"), {})
        if usage := last.get("extra", {}).get("response", {}).get("usage"):
            return usage["prompt_tokens"] + usage["completion_tokens"]
        return sum(len(str(m.get("content") or "")) for m in self.context_view()) // 4

    def _maybe_compact(self):
        c = self.config.compact
        # Compact in batches: at least keep_recent_steps calls (and so a fresh usage reading) since the last one
        if (
            not c.enabled
            or self.n_calls < self._compacted_at + max(c.keep_recent_steps, 1)
            or (tokens := self.context_tokens()) < c.trigger_tokens
        ):
            return
        turns = [i for i, m in enumerate(self.messages) if m["role"] == "assistant" and i >= self._cut]
        if len(turns) <= c.keep_recent_steps:
            return
        cut = turns[-c.keep_recent_steps]
        summary, cost = self._summarize(self, self._summary, self.messages[self._cut : cut], **c.summarizer_kwargs)
        self.cost += cost
        self.compactions.append(
            {
                "step": self.n_calls,
                "tokens_before": tokens,
                "messages": [self._cut, cut],
                "cost": cost,
                "summary": summary,
            }
        )
        self._summary, self._cut, self._compacted_at = summary, cut, self.n_calls

    # ---- command side: hooks, virtual commands, long outputs ----

    def execute_actions(self, message: dict) -> list[dict]:
        if not self._custom_execute:
            return super().execute_actions(message)
        outputs = []
        for i, action in enumerate(message.get("extra", {}).get("actions", [])):
            outputs.append(self._execute(action, i))
            if outputs[-1].get("extra", {}).get("submission_rejected"):
                break
        if self.todos and outputs and not outputs[-1].get("extra", {}).get("virtual"):
            outputs[-1] = outputs[-1] | {
                "output": f"{outputs[-1]['output']}\n<todo>\n{todo_command.render(self.todos)}\n</todo>"
            }
        return self.add_messages(*self.model.format_observation_messages(message, outputs, self.get_template_vars()))

    def _execute(self, action: dict, index: int) -> dict:
        for result in self.fire("pre_command", action=action):
            if "block" in result:
                return {"output": f"Command blocked: {result['block']}", "returncode": -1, "exception_info": ""}
            action = action | {"command": result.get("command", action["command"])}
        if (tokens := parse_simple(action["command"])) and tokens[0] in self.virtual_commands:
            text, returncode = self.virtual_commands[tokens[0]](self, tokens[1:])
            return {"output": text, "returncode": returncode, "exception_info": "", "extra": {"virtual": True}}
        try:
            output = self.env.execute(action)
        except Submitted as e:
            return self._check_submission(e)
        context = [r["context"] for r in self.fire("post_command", action=action, output=output) if "context" in r]
        if context:
            output = output | {"output": "\n".join([output["output"], *context])}
        if self.config.spill.enabled and len(output["output"]) > self.config.spill.threshold:
            path = f"{self.config.spill.dir}/step_{self.n_calls}_{index}.txt"
            extra = output.get("extra", {}) | {"raw_output": output["output"], "spilled_to": path}
            output = output | {"output": spill(self.env, output["output"], path, self.config.spill), "extra": extra}
        return output

    def _check_submission(self, e: Submitted) -> dict:
        submission = e.messages[0]["extra"]["submission"]
        reasons = tuple(r["block"] for r in self.fire("pre_submit", submission=submission) if "block" in r)
        if not reasons or (submission, reasons) in self._rejected_submissions:
            raise e
        self._rejected_submissions.add((submission, reasons))
        return {
            "output": "Submission rejected by pre-submit checks:\n"
            + "\n".join(reasons)
            + "\nFix the problems and submit again. If you are sure the patch is right, submitting the exact same"
            " patch again will be accepted.",
            "returncode": 1,
            "exception_info": "",
            "extra": {"submission_rejected": True},
        }

    def serialize(self, *extra_dicts) -> dict:
        c = self.config
        extras = [
            {"info": {"hooks": self.hook_log}} if self._hooks else {},
            {"info": {"compactions": self.compactions}} if c.compact.enabled else {},
            {"info": {"todos": self.todos}} if c.todo.enabled else {},
            {"info": {"hints": self.hints}} if c.hints.enabled else {},
            {"info": {"rag": self.rag_info}} if self.rag_info else {},
            {"info": {"subagents": self.subagents}} if self.subagents else {},
            {"info": {"mcp": self.mcp_log}} if self.mcp_log else {},
        ]
        return super().serialize(*extras, *extra_dicts)
