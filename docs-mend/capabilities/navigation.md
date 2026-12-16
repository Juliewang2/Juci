# Code navigation

Four commands for reading code, installed for the shell when Juci starts (into `~/.local/share/mend/bin`, which
Juci puts on the shell's `PATH`). They need `python3`.

| Command | What it shows |
|---|---|
| `view <file> [start [end]]` | numbered lines, at most 300 at a time; works on any text file |
| `py_outline <file>` | classes and functions of a Python file, with signatures and line numbers |
| `find_def <name or Class.method> [path]` | where a class, function, method or module-level variable is defined |
| `find_refs <name> [path]` | lines where an identifier is used in code; comments and strings are ignored |

```text
$ find_def add
calc.py:1: def add(a, b)
```

`py_outline`, `find_def` and `find_refs` parse Python with the standard `ast` module, so they understand code
rather than text: `find_refs` skips a name that only appears in a comment, which `grep` would not. For other
languages the agent uses `grep` and `view`.

Results are capped (100 references) to keep the conversation small.
