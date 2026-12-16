# Troubleshooting

## `mend` is not recognised

PowerShell reads its profile only when a window opens: open a new window. If it still fails, use the `.cmd`
shortcut from [Install](../start/install.md), which needs no profile.

## The model rejected the API key

```text
The model rejected the API key for anthropic/claude-haiku-4-5-20251001.
Run mend again and type /key to set a new one.
```

- Use an API key from the provider's console (for Anthropic: console.anthropic.com, *API Keys*). A login token
  from a chat subscription will not work, and the account needs credit.
- Type `/key` and paste it. Line breaks picked up while copying are removed.

## `Saved. Could not test it`

The key was saved but the test failed for another reason, shown after the colon: usually the model name, an
empty balance, or the network.

## Juci works in the wrong folder

The `working in …` line shows the folder. Quit with `/q`, `cd` to your project, start Juci again. Typing
`cd …` as the task does not move it; Juci tells you so.

## Typing shows `****`

This happened after `/key` in early versions. Quit with `/q` and start Juci again.

## Online docs: `MCP error`

The service was unreachable, slow (60 s limit) or rate-limited. The agent sees the error and carries on. A free
Context7 key raises the limits: see [Online docs](../capabilities/online-docs.md#keys-and-limits).

## ++f1++ does nothing

Some terminals keep ++f1++ for themselves. Type `?` or `/h` instead.

## Strange characters instead of the bottle

The terminal is not using UTF-8. Start with `mend --ascii`, or switch the terminal to UTF-8.

## `This crack runs deep. Can you take a look?`

The run reached its cost limit ($3 unless changed). Start again with `-l` and a higher limit, or with a smaller
task.
