# The `mend` command

```text
mend [OPTIONS]
```

| Option | Default | Meaning |
|---|---|---|
| `-t`, `--task TEXT` | ask | start on this task without the opening prompt |
| `-m`, `--model NAME` | saved default | model for this run |
| `-y`, `--yolo` | off | run commands without asking; risky ones still ask |
| `-l`, `--cost-limit DOLLARS` | `3` | stop at this cost; `0` for no limit |
| `-c`, `--config SPEC` | none | add settings: a feature name, a YAML file, or `key=value`; repeatable |
| `--bare` | off | start with every extra feature off |
| `--sandbox` | off | run the agent's commands in a Docker container that sees only this folder |
| `--image NAME` | `python:3.11` | the container image for `--sandbox` |
| `-o`, `--output PATH` | `~/.config/mend/last_mend_run.traj.json` | where the run record is written |
| `--ascii` / `--unicode` | auto | force plain ASCII, or force Unicode art |
| `--exit-immediately` | off | do not offer a new task when done |
| `--help` | | show the options |

## Examples

```bash
mend                                            # the usual way
mend -t "pytest tests/test_dates.py fails, fix it" -y
mend -m openai/gpt-5.4 -l 1
mend -c rag_cmd -c agent.mcp.enabled=false
mend --bare --ascii
mend --sandbox -y                               # let it run on its own, safely
mend --sandbox --image swipl:latest             # a Prolog project
```

## Environment variables

| Variable | Effect |
|---|---|
| `MSWEA_GLOBAL_CONFIG_DIR` | settings folder; Juci uses `~/.config/mend` unless this is set |
| `MSWEA_MODEL_NAME` | default model (also kept in the settings folder's `.env`) |
| `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, ... | provider keys |
| `CONTEXT7_API_KEY` | optional key for online docs |
| `MSWEA_COST_TRACKING=ignore_errors` | allow models without a known price |
