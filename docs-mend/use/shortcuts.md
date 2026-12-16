# Shortcuts and commands

Press ++f1++ at any `›` prompt (or type `/h` or `?`) to print this list inside mend. Pressing ++f1++ keeps what
you have typed so far.

## Anytime at the › prompt

| Keys | What it does |
|---|---|
| ++f1++ &nbsp; `/h` &nbsp; `?` | show the list of shortcuts |
| ++enter++ | send what you typed |
| ++arrow-up++ / ++arrow-down++ | browse earlier inputs |
| ++ctrl+r++ | search earlier inputs |

## Before the task starts

| Keys | What it does |
|---|---|
| `/model` | show the current model |
| `/model <name>` | switch model and save it as the default, e.g. `/model anthropic/claude-sonnet-4-5` |
| `/key` | set the API key for the current model's provider; hidden, saved, tested right away |
| `/docs` | show the documentation libraries and whether local and online docs are on |
| `/q` &nbsp; ++ctrl+c++ &nbsp; ++ctrl+d++ | quit |

Anything else you type is the task.

## While the agent works

| Keys | What it does |
|---|---|
| ++ctrl+c++ | pause; then ++enter++ keeps going, text redirects it, `/q` stops |
| ++enter++ | when asked *Run it?*: run the command |
| any text | when asked: don't run it, and tell the agent what to do instead |
| `/y` | stop asking before each command (risky ones still ask) |
| `/c` | ask before every command again |
| `/cost` | steps, cost and context size so far |
| `/todo` | show the agent's todo list |
| `/q` | stop here |

## When the agent is done

| Keys | What it does |
|---|---|
| any text | give it a new task in the same session; it keeps what it learned |
| ++enter++ | finish |

## Command line

The same choices can be made when starting mend. See [The `mend` command](../reference/cli.md).

| Start with | Effect |
|---|---|
| `mend -t "..."` | skip the prompt, start on this task |
| `mend -y` | start without asking before commands |
| `mend -m <model>` | use another model for this run |
| `mend --bare` | every extra feature off |
| `mend --sandbox` | commands run in a Docker container |
