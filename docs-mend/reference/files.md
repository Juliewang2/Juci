# Files and folders

| Path | Holds |
|---|---|
| `~/.config/mend/.env` | default model, API keys (readable only by you) |
| `~/.config/mend/docs/<library>/` | the documentation library |
| `~/.config/mend/interactive_history.txt` | what you typed at prompts (not keys) |
| `~/.config/mend/last_mend_run.traj.json` | the record of the last run (`-o` to change) |
| `~/.local/share/mend/` | the code navigation script, and its commands in `bin/` |
| `/tmp/mend-outputs/` | long command outputs |

On Windows these are inside WSL. Open `\\wsl.localhost\Ubuntu\home\<you>\.config\mend` in Explorer to see them.

## The run record

The trajectory file has every message sent to and from the model, then `info` with:

| Key | Contents |
|---|---|
| `exit_status`, `submission` | how the run ended |
| `model_stats` | cost and number of model calls |
| `config` | the settings used |
| `hooks`, `compactions`, `todos`, `hints`, `rag`, `subagents`, `mcp` | what each feature did, when it was on |

## Inside the repository

| Path | Holds |
|---|---|
| `miniplus/run/mend.py` | the `mend` command and its local profile |
| `miniplus/agents/mend_agent.py`, `miniplus/ui/mend.py` | the terminal interface and its wording |
| `miniplus/agents/plus_agent.py` | where every feature plugs into the agent |
| `miniplus/config/*.yaml` | one switch per feature |
| `miniplus/knowledge/` | documentation library, MCP client, documentation downloader |
| `src/minisweagent/` | the base agent, unchanged from mini-swe-agent |
