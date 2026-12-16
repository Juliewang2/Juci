# Safety and fairness

## Your files

- Juci runs commands **in your folder, on your real files**. Work in a git repository so that `git diff` shows
  every change and `git checkout .` undoes them.
- By default it asks before each command. Risky commands (commit, discarding changes, deleting the project)
  ask even after `/y`. See [Asking before acting](use/modes.md).
- Without a terminal to ask in, Juci does not ask at all. Do not run it unattended on files you care about.
- `mend --sandbox` runs commands in a Docker container that sees only the project folder. Use it whenever you
  let the agent run on its own. See [Sandbox](use/modes.md#sandbox).

## Your keys

- Keys are saved in `~/.config/mend/.env`, readable only by you.
- `/key` hides what you type and keeps it out of the input history.
- Never paste a key into the task text: the task is sent to the model provider.

## What leaves your machine

| Goes to | What |
|---|---|
| the model provider | your task, the agent's commands and their outputs, i.e. the parts of your code it reads |
| Context7 (online docs) | library names and short questions |

Turn online docs off with `mend -c agent.mcp.enabled=false`. Everything else stays local: the documentation
library, the indexes, the todo list.

## Text that is not an instruction

Documentation, search results, hints and online answers can contain text written by anyone. Juci labels them as
data, not instructions, when it hands them to the model.

## Benchmark runs

Juci was developed with SWE-bench experiments. Those runs do not use the `mend` command and start with every
feature off, so the baseline is the original agent. Each feature is measured by switching on only that feature.
Online docs must stay **off** in benchmark runs, because a web search can find the published fix. The agent is
given only the issue text, never hints or the reference patch.
