# Capabilities

Each capability is a switch. `mend` turns on the ones marked **on**; the others are one `-c` away
(see [Turning features on and off](../configure/features.md)).

| If you need to… | Use | In Juci | Read |
|---|---|---|---|
| check syntax, an API or a built-in before guessing | `docs_search`, `docs_read` | on | [Documentation library](knowledge-base.md) |
| look up a library you have no local docs for | `search_online`, `mcp_call` | on | [Online docs (MCP)](online-docs.md) |
| find definitions and uses in Python code | `find_def`, `find_refs`, `py_outline`, `view` | on | [Code navigation](navigation.md) |
| keep a plan on a long task | `todo` | on | [Todo list](todo.md) |
| survive huge outputs and long sessions | output spilling, compaction | on | [Long outputs and long sessions](context.md) |
| catch broken Python files as soon as they break | syntax check hook | on | [Checks (hooks)](checks.md) |
| search a large Python repository by meaning | `rag_search`, `rag_symbol`, `repo_map` | off | [Repository search and subagents](repository-features.md) |
| hand a big question to a helper | `subagent explore`, `subagent review` | off | [Repository search and subagents](repository-features.md) |

Commands in the second column are used **by the agent**, not typed by you. The model decides when to use them;
the instructions it receives describe each one.
