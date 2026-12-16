<div align="center">

**English** · [中文](README.zh.md) · [Français](README.fr.md)

<pre>
  ╭─╮
 ╭╯ ╰╮      补   Juci
 │ ╱ │
 │╱  │      Broken, not discarded. Mended, not hidden.
 ╰───╯
</pre>

</div>

> A bowl breaks. The mender does not hide it.
>
> He follows the fracture to its end,
> sets his staples across it, one by one,
> and fills the bowl with water.
>
> Nothing seeps through.
> The bowl returns to the table, the crack still there,
> now part of its story.
>
> **Juci** treats code the same way.

*Juci* (锔瓷, *jū cí*) is the old craft of mending porcelain with staples. Read [its story](docs-mend/story.md).

## Start

Download or clone this repository, then:

| On | Do |
|---|---|
| **Windows** | double-click **`install.bat`** (it needs [WSL](https://learn.microsoft.com/windows/wsl/install); the installer tells you if it is missing) |
| **Linux, macOS, WSL** | run **`./install.sh`** in a terminal |

The installer sets everything up and offers to download the documentation library. Then, in any project folder:

```bash
mend
```

At the `›` prompt, type `/key` to save your API key, then describe what is broken. Press `F1` for every shortcut.
Add `--sandbox` to keep the agent's commands inside a Docker container. Run the installer again to update.

The [Install](docs-mend/start/install.md) page explains what the installer does, and how to install by hand.

## Known limitations

Juci is young, and some of its cracks are still open.

- **Long conversations clutter the terminal.** Every step prints its reasoning, command and output, so a long
  session scrolls into a wall of text that is hard to follow.
- **Code search and understanding of the task need work.** In a small trial, code that Juci reported as fixed still
  had errors. The cause is not known yet: it may be how it searches the code, how it reads the task, or the model
  itself, and may call for better prompts or fine-tuning.
- **Not yet tested in real sessions:**
  - **RAG** (repository search): its retrieval was measured offline, but not in a full session with a model.
  - **MCP** (online documentation): the calls work on their own, but have not been tried in a real fix.
  - **Memory management** (compacting long conversations): not yet run with a real model.
- **No benchmark results yet.** The planned SWE-bench evaluation of each feature has not been run.

This is a first version, and I will keep mending it. Contributions are warmly welcome: open an issue when
something breaks, or a pull request when you have a staple to add. Let's mend Qinglian together, and one day
make it as whole as on the morning it left the kiln.

## Read the documentation

The technical documentation is in [`docs-mend/`](docs-mend/), readable as plain Markdown. To browse it as a
website:

```bash
~/.local/share/juci/venv/bin/pip install mkdocs-material mkdocs-static-i18n
~/.local/share/juci/venv/bin/mkdocs serve -f mkdocs.mend.yml
```

Then open <http://localhost:8000>; switch language at the top right. `mkdocs build -f mkdocs.mend.yml` writes a static copy to `site-mend/`.

---

Juci is built on [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) by Kilian Lieret, Carlos E. Jimenez
and contributors (MIT License, see [LICENSE.md](LICENSE.md)). Its original README is kept in
[UPSTREAM_README.md](UPSTREAM_README.md).
