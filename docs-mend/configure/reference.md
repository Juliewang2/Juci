# Settings reference

All settings live under `agent.` (or `model.`). Defaults are those of the code; **Juci** marks a different value
set by `mend`'s local profile.

## Agent and screen

| Setting | Default | Meaning |
|---|---|---|
| `mode` | `confirm` | `confirm` asks before commands, `yolo` does not (`-y`, `/y`) |
| `whitelist_actions` | `[]` | regular expressions of commands never asked about |
| `confirm_exit` | `true` | offer a new task when done (`--exit-immediately` turns it off) |
| `output_lines` | `12` | output lines shown per command; the model sees all |
| `ascii` | auto | plain ASCII art and spinner (`--ascii`) |
| `cost_limit` | `3` | dollars; `0` for none (`-l`) |
| `step_limit` | `0` | model calls; `0` for none |

## docs

| Setting | Default | Meaning |
|---|---|---|
| `docs.enabled` | `false` (**Juci**: `true`) | the documentation library |
| `docs.dir` | `~/.config/mend/docs` | one sub-folder per library |
| `docs.chunk_chars` | `1500` | longer sections are split at blank lines |
| `docs.max_results` | `5` | sections per search |
| `docs.result_chars` | `900` | characters shown per section |

## mcp

| Setting | Default | Meaning |
|---|---|---|
| `mcp.enabled` | `false` (**Juci**: `true`) | `search_online`, `mcp_tools`, `mcp_call` |
| `mcp.servers` | `context7` | name → `url` and `headers` |
| `mcp.docs_server` | `context7` | the server behind `search_online` |
| `mcp.max_chars` | `6000` | longest answer passed to the model |
| `mcp.timeout` | `60` | seconds per call, connecting included |

## todo, tools

| Setting | Default | Meaning |
|---|---|---|
| `todo.enabled` | `false` (**Juci**: `true`) | the `todo` command |
| `tools.enabled` | `false` (**Juci**: `true`) | `view`, `py_outline`, `find_def`, `find_refs` |
| `tools.bin_dir` | `/usr/local/bin` (**Juci**: `~/.local/share/mend/bin`) | where the commands go; must be on `PATH` |
| `tools.lib_dir` | `/opt/miniplus` (**Juci**: `~/.local/share/mend`) | where their script goes |

## spill, compact

| Setting | Default | Meaning |
|---|---|---|
| `spill.enabled` | `false` (**Juci**: `true`) | save long outputs to files |
| `spill.threshold` | `10000` | characters above which an output is spilled |
| `spill.head` / `spill.tail` | `3000` / `3000` | characters kept in the conversation |
| `spill.max_saved_chars` | `1000000` | characters saved to the file |
| `spill.dir` | `/tmp/outputs` (**Juci**: `/tmp/mend-outputs`) | where the files go |
| `compact.enabled` | `false` (**Juci**: `true`) | summarise old steps |
| `compact.trigger_tokens` | `40000` | request size that triggers a summary |
| `compact.keep_recent_steps` | `10` | steps always kept in full |
| `compact.summarizer_kwargs` | `{}` | e.g. `{model_name: ...}` to summarise with a cheaper model |

## hooks

| Setting | Default | Meaning |
|---|---|---|
| `hooks.enabled` | `false` (**Juci**: `true`) | run hooks |
| `hooks.handlers` | `block_dangerous`, `syntax_check`, `check_submission` (**Juci**: `syntax_check`) | list of `{event, function, kwargs}` |

## hints, rag, subagent

| Setting | Default | Meaning |
|---|---|---|
| `hints.enabled` | `false` | hints from the task text |
| `hints.max_symbols` / `max_defs` / `max_path_matches` | `10` / `3` / `3` | limits on what is hinted |
| `rag.commands` | `false` | `rag_search`, `rag_symbol`, `repo_map` |
| `rag.inject` | `false` | relevant files added to the task |
| `rag.inject_files` / `chunks_per_file` | `5` / `3` | size of the injected list |
| `rag.max_results` | `10` | results per `rag_search` |
| `rag.retrieval.sources` | `[bm25, symbol, hints]` | add `vector` for embeddings (slow without a GPU) |
| `subagent.enabled` | `false` | `subagent explore` / `review` |
| `subagent.step_limit` / `cost_limit` | `30` / `0.5` | per helper |
