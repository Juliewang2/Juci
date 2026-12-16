# Commands the agent can use

The model works in a bash shell, so any shell command is possible. The features below add commands of their own.
Those marked *Juci* are answered by Juci itself and never reach the shell; the others are scripts on the shell's
`PATH`. Each is run as its own command, not inside a pipe.

| Command | Feature | Kind | Does |
|---|---|---|---|
| `docs_search [--lib L] <question>` | docs | Juci | search the documentation library |
| `docs_read <L> <file> [line]` | docs | Juci | read 150 lines of a documentation file |
| `search_online <library> <question>` | mcp | Juci | look up documentation online |
| `mcp_tools [server]` | mcp | Juci | list MCP servers or a server's tools |
| `mcp_call <server> <tool> '<json>'` | mcp | Juci | call an MCP tool |
| `todo add <text>` / `done <n>` / `list` | todo | Juci | keep a task list |
| `view <file> [start [end]]` | tools | script | numbered lines, up to 300 |
| `py_outline <file>` | tools | script | classes and functions of a Python file |
| `find_def <name> [path]` | tools | script | where a Python name is defined |
| `find_refs <name> [path]` | tools | script | where a Python name is used |
| `rag_search <description>` | rag_cmd | Juci | relevant Python functions and classes |
| `rag_symbol <name>` | rag_cmd | Juci | definitions by name |
| `repo_map [prefix]` | rag_cmd | Juci | outline of files |
| `subagent explore "<question>"` | subagent | Juci | a read-only helper investigates |
| `subagent review` | subagent | Juci | a helper reviews `git diff` |
| `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` | always | shell | the agent is finished |

What these commands return (documentation, search results, web pages) is marked as data for the model, not as
instructions.
