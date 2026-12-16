# How Juci works

Juci is deliberately simple. It is built on [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), whose
core is about a hundred lines of Python.

## One loop

```mermaid
sequenceDiagram
    participant You
    participant Juci
    participant Model
    participant Shell
    You->>Juci: describe the bug
    loop until the agent submits
        Juci->>Model: the whole conversation so far
        Model-->>Juci: reasoning + shell commands
        Juci->>You: Run it? (unless /y)
        Juci->>Shell: run the commands in your folder
        Shell-->>Juci: output and exit code
    end
    Juci->>You: result, cost, and the bottle
```

- The model has one tool: a bash shell in your project folder.
- Every command and its output goes back into the conversation, so the model sees exactly what you see.
- The agent finishes by printing `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`. Juci then offers to take a new task.

## Layers

| Layer | What it is | Where |
|---|---|---|
| Agent core | the loop above, unchanged from mini-swe-agent | `src/minisweagent/` |
| Extensions | features that can each be switched on: docs, MCP, todo, navigation, hooks, ... | `miniplus/` |
| Terminal UI | the seal, tags, progress marks, prompts and shortcuts | `miniplus/agents/mend_agent.py`, `miniplus/ui/mend.py` |
| Command | `mend`: picks the features suited to your machine and starts the UI | `miniplus/run/mend.py` |

Each extension is off unless turned on, and with all of them off the agent behaves exactly like mini-swe-agent.
`mend` turns on a set suited to local work: see [Turning features on and off](../configure/features.md).

## Extra commands

Some features add commands the model can call. Most, like `docs_search` or `todo`, never reach the shell: Juci
recognises them and answers them itself. The code navigation commands (`find_def`, `view`, ...) are small scripts
installed where the shell can find them. The full list is in
[Commands the agent can use](../reference/agent-commands.md).
