# Your first mend

## Set a key

Start Juci anywhere and type `/key` at the prompt. The key is hidden as you type, saved to
`~/.config/mend/.env`, and tested right away with a one-token request.

```text
› /key
ANTHROPIC_API_KEY (input hidden): ****************
Saved. anthropic/claude-haiku-4-5-20251001 accepts this key ✓
```

`/key` picks the variable from the model's provider: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`,
or `<PROVIDER>_API_KEY`. To change models, type `/model <name>`, for example
`/model anthropic/claude-sonnet-4-5`. The first time Juci starts it may instead ask for a model and a key in a
short setup dialogue.

## Make something to mend

Keep your project in git, so any change can be undone with `git checkout .`.

```powershell
mkdir E:\mend-demo; cd E:\mend-demo; git init
Set-Content calc.py "def average(xs):`n    return sum(xs) / len(xs)`n`nprint(average([]))"
mend
```

## Describe the crack

After the `›` prompt, write it like an issue: what fails, how to trigger it, what you expect.

```text
› python3 calc.py crashes with ZeroDivisionError. An empty list should average to 0.
```

Long reports with stack traces can go in a file. Then just say `read issue.txt and fix what it describes`.

## Watch it work

Each step shows the model's reasoning, then the command it wants to run with a tag such as ` read `, ` edit `
or ` test `. By default Juci asks before running anything:

```text
 run  python3 calc.py
Run it?  Enter to go · type to redirect · /h help
›
```

Press ++enter++ to run it, or type a sentence to refuse and tell the agent what to do instead. Type `/y` to stop
being asked (risky commands still ask). When it is done you see the bottle again, full of water:

```text
  ╭─╮
 ╭╯ ╰╮
 │≈≈≈│    Mended. No leaks.
 │███│    6 steps · $0.03
 ╰───╯
```

Check the change with `git diff`. Every run is also saved to `~/.config/mend/last_mend_run.traj.json`.

!!! tip "Next"
    [The terminal](../use/terminal.md) explains everything on the screen. [Shortcuts](../use/shortcuts.md)
    lists every key.
