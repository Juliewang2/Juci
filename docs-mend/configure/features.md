# Turning features on and off

## What `mend` turns on

| Feature | Setting | Why it is on |
|---|---|---|
| docs | `agent.docs.enabled` | official documentation before guessing |
| mcp | `agent.mcp.enabled` | online docs for what is not local |
| todo | `agent.todo.enabled` | a plan for long tasks, costs nothing |
| tools | `agent.tools.enabled` | code navigation, installed in your home folder |
| spill | `agent.spill.enabled` | huge outputs saved to `/tmp/mend-outputs` |
| compact | `agent.compact.enabled` | long sessions stay within the model's context |
| hooks | `agent.hooks.enabled` | the Python syntax check |

Off: `hints`, `rag` and `subagent`. The first two index a Python repository when the run starts; subagents add
model calls. The line `features: …` under the opening shows what is on.

## Change it for one run

```bash
mend -c rag_cmd                        # add a feature by name
mend -c agent.mcp.enabled=false        # remove one
mend -c my-settings.yaml               # a file of settings
mend --bare                            # everything off: the plain agent with the Juci screen
```

Feature names are the files in `miniplus/config/`: `compact`, `docs`, `hints`, `hooks`, `mcp`, `rag_cmd`,
`rag_inject`, `review`, `spill`, `subagent`, `todo`, `tools`.

## Change it for every run

Put your settings in a file and use it each time, for example in the PowerShell shortcut:

```yaml
# ~/mend.yaml
agent:
  mcp:
    enabled: false
  output_lines: 20
  whitelist_actions: ["^ls", "^cat ", "^git diff"]
```

```powershell
function mend { wsl.exe --cd "$((Get-Location).ProviderPath)" -e /home/<you>/.local/share/juci/venv/bin/mend -c /home/<you>/mend.yaml @args }
```

## Order

Settings are merged in this order; later wins:

1. `src/minisweagent/config/mini.yaml`: prompts and limits of the base agent
2. `miniplus/config/base.yaml`: every feature, off
3. Juci's local profile (skipped with `--bare`)
4. each `-c`, in the order given
5. options such as `-y`, `-l`, `-m`
