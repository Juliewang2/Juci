# FAQ

**Does Juci change my files?**
Yes, that is its job, but only in the folder it was started in, and only after you press ++enter++ (unless you
chose `/y`). Use git to review and undo.

**Which languages does it handle?**
Any: the agent uses the shell. The documentation library covers Python, SWI-Prolog, JavaScript, TypeScript, Rust,
C, C++ and R; the code navigation commands understand Python only.

**Can I use another model?**
Yes. `/model openai/gpt-5.4`, `/model gemini/<model>`, and so on, then `/key`.

**What does a fix cost?**
It depends on the model and the bug. A small fix with a small model is usually a few cents. The step line and
`/cost` show it live, and a run stops at $3 unless you change the limit.

**Can I add my own documentation?**
Yes. Make a folder under `~/.config/mend/docs/` with `.md`, `.rst` or `.txt` files.

**How is Juci related to mini-swe-agent?**
Juci is built on it. The agent loop is mini-swe-agent's, unchanged; Juci adds optional features and its own
terminal. With every feature off (`mend --bare`) the agent behaves as mini-swe-agent does.

**Why the porcelain?**
Because the job is the same: find the crack, close it with as little as possible, and check that it holds.
