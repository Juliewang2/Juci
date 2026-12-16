# Repository search and subagents

These features were built for large Python repositories and benchmark runs. They are off in Juci; turn them on
when they fit your project.

## Repository search (RAG)

`mend -c rag_cmd` indexes the repository's Python code (tests excluded) when the run starts and gives the agent:

| Command | Answers |
|---|---|
| `rag_search <words or a description>` | the most relevant functions and classes, ranked |
| `rag_symbol <name>` | functions, methods and classes whose name matches |
| `repo_map [path prefix]` | classes and functions per file |

`mend -c rag_inject` instead adds the five most relevant files, with their key functions, to the task before
the agent starts. Search combines BM25, symbol names and hints from the issue text. Only `.py` files are indexed.

## Issue hints

`mend -c hints` reads your task text for file paths, stack frames, error messages and identifiers, finds where
those identifiers are defined, and adds the findings to the task as `<hints>`.

## Subagents

`mend -c subagent` lets the agent hand a question to a helper with a fresh context:

```text
subagent explore "Where is the username length limit set?"
subagent review
```

`explore` investigates read-only and reports back; `review` reads the current `git diff` against the task. A
helper has up to 30 steps and $0.50, which count towards the main run's cost. Its writes are blocked, and if it
changes files anyway the report says so.

!!! note "Automatic review"
    `-c review` makes a reviewer read every submitted patch. In Juci the agent submits without a patch, so this
    does nothing; ask the agent to run `subagent review` instead.
