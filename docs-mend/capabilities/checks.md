# Checks (hooks)

Hooks are small functions that run at fixed moments and can add a note for the model or stop an action.

## On in Juci: syntax check

After every command, Juci looks at the Python files changed according to `git diff` and parses them. If one no
longer parses, the model sees it at once:

```text
<syntax_check>
Syntax errors in modified files:
calc.py:1: expected ':'
</syntax_check>
```

This only works inside a git repository.

## Events

| Event | When | A hook can |
|---|---|---|
| `session_start` / `session_end` | around the whole run | record things |
| `pre_query` / `post_query` | around each model call | record things |
| `pre_command` | before a command runs | block it, or rewrite it |
| `post_command` | after a command ran | add a note to its output |
| `pre_submit` | when the agent submits | refuse the submission once, with reasons |

## Built-in hooks

| Hook | Event | What it does |
|---|---|---|
| `miniplus.hooks.builtin.syntax_check` | post_command | the check above |
| `miniplus.hooks.builtin.block_dangerous` | pre_command | blocks `git commit`, `git checkout .`, `git reset --hard`, `rm -r` of the project |
| `miniplus.hooks.builtin.check_submission` | pre_submit | refuses empty patches, patches to tests, patches with syntax errors |
| `miniplus.subagents.review_submission` | pre_submit | a reviewer reads the patch first |
| `miniplus.hooks.builtin.shell` | any | runs a shell command you give; a failure blocks (pre_ events) or becomes a note |

`block_dangerous`, `check_submission` and `review_submission` are written for benchmark runs, where the result is
a patch. In Juci you are asked before risky commands anyway ([Asking before acting](../use/modes.md)).

## Your own hooks

```yaml
agent:
  hooks:
    enabled: true
    handlers:
      - {event: post_command, function: miniplus.hooks.builtin.syntax_check}
      - {event: post_command, function: miniplus.hooks.builtin.shell, kwargs: {command: "ruff check --quiet ."}}
```

A hook is any importable function `f(agent, *, event, **payload) -> dict | None`. Return `{"block": "reason"}`,
`{"command": "new command"}` (pre_command) or `{"context": "note"}` (post_command), or `None` to do nothing.
Every hook result is recorded under `info.hooks`.
