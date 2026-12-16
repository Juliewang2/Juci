---
hide:
  - navigation
  - toc
---

<div class="mend-hero" markdown>
![Juci seal](assets/seal.svg)
<div markdown>
# Juci
<p class="mend-slogan">Broken, not discarded. Mended, not hidden.</p>
<p class="mend-inscription">Where the vessel cracks, it is kept.<br>The line is followed, the gap is stapled,<br>and water is poured to prove it holds.</p>
</div>
</div>

<div class="grid cards mend-four" markdown>

-   :material-download-outline: **Get started**

    ---

    Install Juci, set a key, and fix your first bug.

    [:octicons-arrow-right-24: Install](start/install.md)

-   :material-keyboard-outline: **Shortcuts and commands**

    ---

    Every key and slash command, in one table. Or press ++f1++ inside Juci.

    [:octicons-arrow-right-24: Shortcuts](use/shortcuts.md)

-   :material-bookshelf: **Documentation library**

    ---

    Official docs for eight languages on your machine, searched before the agent guesses.

    [:octicons-arrow-right-24: Library](capabilities/knowledge-base.md)

-   :material-tune-variant: **Configure**

    ---

    Which features are on, how to change them, and every setting.

    [:octicons-arrow-right-24: Configure](configure/index.md)

</div>

## The bowl and the mender

<div class="mend-prologue" markdown>
A bowl breaks. The mender does not hide it.<br>
He follows the fracture to its end, sets his staples across it, one by one,<br>
and fills the bowl with water.

Nothing seeps through. The bowl returns to the table, the crack still there,<br>
now part of its story.

**Juci** treats code the same way.
</div>

Juci is a coding agent for your terminal. It reads the crack, makes it crack again to be sure, closes it with as
few changes as it can, and runs the tests. You see every step. [Read its story](story.md).

```mermaid
flowchart LR
    A[Observe<br/>read the error] --> B[Reproduce<br/>make it crack again]
    B --> C[Locate<br/>find the crack]
    C --> D[Understand<br/>why it cracked]
    D --> E[Mend<br/>small edits]
    E --> F[Verify<br/>pour in water]
    F -- leaks --> C
```

## What it can do

| You want to | Juci uses | Read |
|---|---|---|
| fix a bug or a failing test | the agent loop, with your confirmation before each command | [Your first mend](start/first-mend.md) |
| check a language's syntax or an API | the local documentation library | [Documentation library](capabilities/knowledge-base.md) |
| look up a library you don't have docs for | online docs through MCP (Context7) | [Online docs](capabilities/online-docs.md) |
| move around a large Python codebase | `find_def`, `find_refs`, `view`, `py_outline` | [Code navigation](capabilities/navigation.md) |
| keep long sessions affordable | output spilling and context compaction | [Long outputs and long sessions](capabilities/context.md) |

## Start in one line

=== "PowerShell"

    ```powershell
    cd E:\path\to\your\project
    mend
    ```

=== "WSL / Linux"

    ```bash
    cd ~/your/project
    mend
    ```

Then describe what's broken after the `›` prompt.

---

Juci is built on [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) (MIT License).
