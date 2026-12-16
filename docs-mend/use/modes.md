# Asking before acting

Juci runs commands in your real folder, on your real files. So by default it asks first.

## Confirm mode (default)

Before each step's commands run:

```text
 edit  sed -i 's/a - b/a + b/' calc.py
Run it?  Enter to go · type to redirect · /h help
›
```

- ++enter++ runs it.
- Typing a sentence refuses it. The agent is told the command did not run and reads your sentence, for example
  *use the existing helper in utils.py instead*.

## Go-ahead mode

Type `/y` at any prompt, or start with `mend -y`. Commands then run without asking. Type `/c` to go back.

To let some commands always through, add regular expressions to `agent.whitelist_actions`, for example
`-c 'agent.whitelist_actions=["^ls", "^cat "]'`.

## Risky commands always ask

Even with `/y`, these stop and ask *This change is risky. Go ahead?*:

| Pattern | Why |
|---|---|
| `git commit` | commits are yours to make |
| `git checkout .`, `git restore .` | throws away all changes |
| `git reset --hard` | throws away all changes |
| `rm -r` of `.`, `*`, `/` or the project root | deletes the project |

## Sandbox

`mend --sandbox` runs every command in a Docker container instead of on your machine:

- The container sees only the folder you started in, mounted as `/work`. Your home folder, keys and other
  projects are out of reach.
- Commands run as your user, not as root, so files the agent creates belong to you.
- The container is removed when Juci exits.

Changes inside `/work` are still real changes to your project; everything else the agent does (installing
packages, deleting files outside the project) stays in the throwaway container. This is the safe way to use `/y`.

The default image, `python:3.11`, has Python, git, gcc, g++, make and curl. Choose another with `--image`, for
example `--image swipl:latest` for Prolog or `--image node:22` for JavaScript. Docker must be installed; the
first start downloads the image.

The documentation library, online docs and the todo list work the same, because Juci answers those itself.

## Pausing

Press ++ctrl+c++ while the agent thinks or runs a command. Juci shows *Paused here. Pick up anytime.* and waits:

- ++enter++: carry on.
- A sentence: carry on with your note added.
- `/q`: stop. The trajectory is saved.

Commands that were interrupted are marked `skipped` and reported to the model as not run.

## When it finishes

Juci shows the result, then asks *Anything else to mend?*. Type a new task to continue in the same session, or
press ++enter++ to finish. Start with `--exit-immediately` to skip this question.

!!! note "Unattended runs"
    If Juci has no terminal to ask in (for example its input is redirected), it does not ask: it runs every
    command, risky ones included.
