# Todo list

On longer tasks the agent can keep a plan:

```text
todo add <text>
todo done <number>
todo list
```

The list lives in Juci, not in your files. While it has items, it is shown after every command's output, so the
plan stays in front of the model even in a long session. Type `/todo` at a prompt to see it yourself.

The list is saved in the trajectory under `info.todos`.
