"""Context compaction: old steps are replaced by a structured summary in what is sent to the model only."""

import litellm
from jinja2 import StrictUndefined, Template
from pydantic import BaseModel


class CompactConfig(BaseModel):
    enabled: bool = False
    trigger_tokens: int = 40_000
    """Compact when the last request's prompt + completion tokens reach this."""
    keep_recent_steps: int = 10
    """Most recent model turns (with their outputs) that are never compacted."""
    summarizer: str = "miniplus.context.compact.llm_summary"
    """Dotted path of `f(agent, previous_summary, messages, **kwargs) -> (summary, cost)`."""
    summarizer_kwargs: dict = {}


SUMMARY_PROMPT = """You are compressing the history of a software engineering agent that works in a shell.
Write a summary that lets the agent continue the task without the original history. Use exactly these sections:

## Task goal
## Confirmed facts (relevant files, functions, line numbers, how the bug manifests)
## Files modified so far (path and what was changed)
## Current hypothesis
## Next steps

Keep exact paths, symbol names and commands. Do not invent anything that is not in the history.
{% if previous %}
<previous_summary>
{{ previous }}
</previous_summary>
{% endif %}
<history>
{{ transcript }}
</history>"""


def render_transcript(messages: list[dict], max_output_chars: int = 2_000) -> str:
    parts = []
    for m in messages:
        if m["role"] == "assistant":
            commands = "\n".join(f"$ {a['command']}" for a in m.get("extra", {}).get("actions", []))
            parts.append(f"[agent]\n{m.get('content') or ''}\n{commands}".strip())
        else:
            text = str(m.get("content") or "")
            if len(text) > max_output_chars:
                text = f"{text[: max_output_chars // 2]}\n[...]\n{text[-max_output_chars // 2 :]}"
            parts.append(f"[{m['role']}]\n{text}")
    return "\n\n".join(parts)


def llm_summary(
    agent, previous: str, messages: list[dict], *, model_name: str = "", model_kwargs: dict | None = None
) -> tuple[str, float]:
    prompt = Template(SUMMARY_PROMPT, undefined=StrictUndefined).render(
        previous=previous, transcript=render_transcript(messages)
    )
    response = litellm.completion(
        model=model_name or agent.model.config.model_name,
        messages=[{"role": "user", "content": prompt}],
        **({"num_retries": 3} | (model_kwargs or {})),
    )
    return response.choices[0].message.content, litellm.completion_cost(response)
