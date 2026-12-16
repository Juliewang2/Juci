# Long outputs and long sessions

Every command's output goes back to the model, and the conversation grows with each step. Two features keep it
in check.

## Long outputs are spilled to a file

When an output is longer than 10,000 characters, the model gets the first 3,000 and the last 3,000 characters and
a note saying where the full text is, for example `/tmp/mend-outputs/step_7_0.txt`. It can then `grep` or `view`
that file. Up to one million characters are saved. The terminal shows *full output saved to …*.

## Long sessions are compacted

When a request reaches 40,000 tokens, the older part of the conversation is summarised by the model into a short
`<context_summary>`: what was tried, what was found, which files changed. The last 10 steps are always kept word
for word. The next compaction waits at least another 10 steps.

- Only what is sent to the model is shortened. The trajectory file keeps everything.
- The summary costs one extra model call; it is added to the cost shown in the step line.
- Each compaction is recorded under `info.compactions`.

!!! note "Settings"
    `agent.spill.threshold`, `head`, `tail`, `dir`; `agent.compact.trigger_tokens`, `keep_recent_steps`:
    see the [Settings reference](../configure/reference.md).
