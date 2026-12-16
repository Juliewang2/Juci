# The terminal

## Opening

```text
  ╭─╮      补   Juci
 ╭╯ ╰╮
 │ ╱ │    Broken? Don't toss it. Mend it.
 │╱  │
 ╰───╯    Good afternoon. What needs mending?
working in /mnt/e/project · anthropic/claude-haiku-4-5-20251001 · F1 for shortcuts
features: docs · mcp · todo · tools · spill · compact · hooks
›
```

- The cracked bottle and the vermilion <span class="mend-seal">补</span> seal (*to mend*).
- A greeting that follows the clock: morning, afternoon, evening, and "Still up?" after 11 pm.
- **working in**: the folder the agent will read and change. If it is the wrong one, quit, `cd`, start again.
- **features**: what is switched on. See [Turning features on and off](../configure/features.md).

## Each step

```text
──────────────────────── step 3 · $0.02 ────────────────────────
add() subtracts instead of adding. Fix it.
Found it, right here.
╱ observe  ╱ reproduce  ╱ locate  ╱ understand  ┼ mend  ≈ verify
 edit  sed -i 's/a - b/a + b/' calc.py
✓ exit 0
```

| Mark | Meaning |
|---|---|
| `step 3 · $0.02` | model calls so far and the money spent |
| plain text | the model's reasoning |
| ` edit ` and other tags | what kind of command follows (table below) |
| `╱ … ┼ … ≈` line | the phase of the mend; printed when it changes |
| `✓ exit 0` / `✗ exit 1` | the command's exit code |
| grey text | the first 12 lines of output; `… N more lines` if longer. The model always sees all of it |
| `skipped` | a command that was not run, because you refused it or paused |

### Tags

| Tag | Given to commands that |
|---|---|
| ` read ` | show files: `cat`, `head`, `sed -n`, `ls`, `git diff`, `view`, ... |
| ` search ` | look for things: `grep`, `find`, `rg`, `find_def`, `rag_search`, ... |
| ` edit ` | change files: `sed -i`, `cat > file`, `tee`, `patch`, Python writes |
| ` test ` | run tests: `pytest`, `tox`, `runtests.py`, `manage.py test`, ... |
| ` web ` | reach the network: `curl`, `wget`, URLs |
| ` commit ` | `git commit` |
| ` run ` | anything else |

### Phases

The marks show the mend as a bowl being repaired: cracks (`╱`) while looking, a staple (`┼`) while editing,
water (`≈`) while checking. Juci guesses the phase from the commands, so it is a guide, not a guarantee.

| Phase | Usually when the agent |
|---|---|
| Observe | runs its first commands |
| Reproduce | runs a reproduction script (`python repro.py`, `python -c ...`) |
| Locate | searches the code |
| Understand | reads files, or the history (`git log`, `git blame`) |
| Mend | edits files |
| Verify | runs tests, or runs anything after an edit |

### While the model thinks

A gold spinner turns `◇ ◈ ◆ ◈` next to a phrase for the current phase, such as *Finding the crack…* or
*Any leaks?*.

### Short messages

| Message | When |
|---|---|
| Got it to crack! | a reproduction failed the way the bug says |
| Found it, right here. | the first edit |
| No leaks ✓ | tests pass after an edit |
| Not quite. Trying again. | tests fail after an edit |
| A tool slipped. Retrying. | a command timed out, or the model's reply was malformed |
| I can't make it crack. How do you trigger it? | the model says it cannot reproduce the bug |

## The end

```text
  ╭─╮
 ╭╯ ╰╮
 │≈≈≈│    Done. Good as new.
 │███│    6 steps · $0.03
 ╰───╯
```

| Bottle | Message | When |
|---|---|---|
| full of water | Mended. No leaks. / Done. Good as new. / Stronger than before. | submitted after editing |
| still cracked | That's not a crack. It's part of the design. | submitted without changing anything |
| stapled | Paused here. Pick up anytime. | you stopped it with `/q` |
| stapled or cracked | This crack runs deep. Can you take a look? | it hit the step or cost limit |

## Plain terminals

If the terminal cannot show these characters, Juci switches to ASCII art and a `- \ | /` spinner. Force it with
`mend --ascii`.
