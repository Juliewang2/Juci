<div align="center"><a name="readme-top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/banner-dark.svg">
  <img src="assets/readme/banner-light.svg" alt="Juci: Broken, not discarded. Mended, not hidden." width="100%">
</picture>

<b>English</b> · <a href="README.zh.md">中文</a> · <a href="README.fr.md">Français</a> · <a href="docs-mend/index.md">Documentation</a> · <a href="docs-mend/story.md">The story</a>

<img src="https://img.shields.io/badge/python-3.10%2B-1e3a6e?style=flat-square&logo=python&logoColor=white&labelColor=0e1626" alt="Python 3.10+">
<img src="https://img.shields.io/badge/license-MIT-2b4c7e?style=flat-square&labelColor=0e1626" alt="MIT License">
<img src="https://img.shields.io/badge/built%20on-mini--swe--agent-3d5a8c?style=flat-square&labelColor=0e1626" alt="Built on mini-swe-agent">
<img src="https://img.shields.io/badge/sandbox-Docker-5f7fa8?style=flat-square&logo=docker&logoColor=white&labelColor=0e1626" alt="Docker sandbox">
<img src="https://img.shields.io/badge/docs-EN%20%C2%B7%20%E4%B8%AD%E6%96%87%20%C2%B7%20FR-6f9a9a?style=flat-square&labelColor=0e1626" alt="Docs in English, Chinese and French">
<img src="https://img.shields.io/badge/status-first%20version-8a9bb0?style=flat-square&labelColor=0e1626" alt="First version">

<sub>A coding agent for your terminal, named after 锔瓷 (<i>jū cí</i>), the old Chinese craft of mending porcelain with staples.</sub>

<br><br>

<img src="assets/readme/terminal.svg" alt="A Juci session: it reads the code, reproduces the bug, makes one small edit, and the tests pass." width="92%">

</div>

<details>
<summary><kbd>Table of contents</kbd></summary>

- [The bowl](#the-bowl)
- [What it does](#what-it-does)
- [Start](#start)
- [Documentation](#documentation)
- [Known limitations](#known-limitations)
- [Help mend Qinglian](#help-mend-qinglian)

</details>

## The bowl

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

The bowl has a name, Qinglian (青莲, *blue lotus*), and a history: born in the imperial kilns of Jingdezhen
around 1430, cracked in the fall of Beijing in 1644, saved by a wandering mender. [Read its story](docs-mend/story.md).

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-back%20to%20top-1e3a6e?style=flat-square" alt="Back to top"></a></div>

## What it does

<table>
<tr>
<td width="50%" valign="top">

<b>问 &nbsp;Asks before it acts</b><br>
Every command waits for <kbd>Enter</kbd>. Type a sentence instead to redirect it. Risky commands always ask, and
<kbd>Ctrl</kbd>+<kbd>C</kbd> pauses at any moment.

</td>
<td width="50%" valign="top">

<b>书 &nbsp;Reads the manual first</b><br>
Official documentation for Python, SWI-Prolog, JavaScript, TypeScript, Rust, C, C++ and R lives on your machine.
The agent checks it before it guesses.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<b>网 &nbsp;Looks it up online</b><br>
For anything not on your machine, such as MATLAB, it asks Context7 through MCP and reads the current
documentation.

</td>
<td width="50%" valign="top">

<b>箱 &nbsp;Works in a sandbox</b><br>
With <code>--sandbox</code>, every command runs in a Docker container that sees only your project. Let it work
on its own without worry.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<b>键 &nbsp;One key for everything</b><br>
<kbd>F1</kbd> lists every shortcut. <code>/model</code> switches models, <code>/key</code> stores a key and tests
it, <code>/docs</code> shows the library.

</td>
<td width="50%" valign="top">

<b>钉 &nbsp;Small, honest repairs</b><br>
It reproduces the bug, follows it to its cause, changes as little as it can, and runs the tests. Every step is
on screen.

</td>
</tr>
</table>

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-back%20to%20top-1e3a6e?style=flat-square" alt="Back to top"></a></div>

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

At the `›` prompt, type `/key` to save your API key, then describe what is broken. Run the installer again to
update.

<details>
<summary>More ways to start</summary>

```bash
mend --sandbox          # commands run in a Docker container that sees only this folder
mend -y                 # do not ask before each command (risky ones still ask)
mend -t "pytest fails in tests/test_dates.py, fix it"
mend -m openai/gpt-5.4  # another model for this run
```

The [Install](docs-mend/start/install.md) page explains what the installer does, and how to install by hand.

</details>

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-back%20to%20top-1e3a6e?style=flat-square" alt="Back to top"></a></div>

## Documentation

<table>
<tr>
<td width="50%" align="center"><img src="assets/readme/docs-home-light.png" alt="Documentation home page, porcelain theme"><br><sub>Porcelain by day</sub></td>
<td width="50%" align="center"><img src="assets/readme/docs-story-dark.png" alt="The story page, night glaze theme"><br><sub>Night glaze, with warm and cold chapters</sub></td>
</tr>
</table>

The documentation is in [`docs-mend/`](docs-mend/), in English, Chinese and French: install, every shortcut, every
capability, every setting, and the story of the bowl. It reads as plain Markdown, or as a website:

```bash
~/.local/share/juci/venv/bin/pip install mkdocs-material mkdocs-static-i18n
~/.local/share/juci/venv/bin/mkdocs serve -f mkdocs.mend.yml
```

Then open <http://localhost:8000> and switch language at the top right.

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-back%20to%20top-1e3a6e?style=flat-square" alt="Back to top"></a></div>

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

## Help mend Qinglian

This is a first version, and I will keep mending it. Contributions are warmly welcome: open an issue when
something breaks, or a pull request when you have a staple to add. Let's mend Qinglian together, and one day
make it as whole as on the morning it left the kiln.

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-back%20to%20top-1e3a6e?style=flat-square" alt="Back to top"></a></div>

---

<div align="center"><sub>

Juci is built on [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) by Kilian Lieret, Carlos E. Jimenez
and contributors · [MIT License](LICENSE.md) · [original README](UPSTREAM_README.md)

</sub></div>
