"""`todo add <text>`, `todo done <number>`, `todo list`: a task list kept on the host."""

INSTRUCTIONS = """
## Todo list

For longer tasks, keep a todo list with `todo add <text>`, `todo done <number>` and `todo list`.
Run each todo command as its own tool call, not combined with other commands.
The current list is shown after the output of your commands."""

USAGE = "usage: todo add <text> | todo done <number> | todo list"


def render(todos: list[dict]) -> str:
    return "\n".join(f"{i}. [{'x' if t['done'] else ' '}] {t['text']}" for i, t in enumerate(todos, 1))


def todo(agent, args: list[str]) -> tuple[str, int]:
    match args:
        case ["add", *words] if words:
            agent.todos.append({"text": " ".join(words), "done": False})
        case ["done", n] if n.isdigit() and 1 <= int(n) <= len(agent.todos):
            agent.todos[int(n) - 1]["done"] = True
        case ["list"]:
            pass
        case _:
            return USAGE, 2
    return render(agent.todos) or "(empty)", 0
