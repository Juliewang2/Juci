# Documentation library

When the agent is unsure about a language's syntax or a library call, it can read the official documentation on
your machine instead of guessing.

## What is in it

Downloaded with one command (see below) into `~/.config/mend/docs`, one folder per library:

| Library | Source | Files |
|---|---|---|
| `python` | docs.python.org, plain-text edition (latest 3.x) | 553 |
| `prolog` | SWI-Prolog reference manual, one section per predicate | 44 |
| `javascript` | MDN JavaScript reference and guide | 1350 |
| `typescript` | TypeScript handbook and reference | 135 |
| `rust` | The Rust Book, Rust by Example, The Rust Reference | 431 |
| `c` | cppreference.com C reference | 626 |
| `cpp` | cppreference.com C++ reference | 6010 |
| `r` | R manuals and the help pages of base, stats, utils, graphics, grDevices, methods | 1169 |

MATLAB's documentation cannot be downloaded; Juci finds it [online](online-docs.md).

## How the agent uses it

```text
docs_search [--lib <library>] <question or keywords>
docs_read <library> <file> [line]
```

```text
$ docs_search --lib prolog findall
[prolog] builtin.md:11557  Built-in Predicates › Finding all Solutions to a Goal › findall/3(+Template, :Goal, -Bag)
##### findall/3(+Template, :Goal, -Bag)

Create a list of the instantiations Template gets successively on backtracking over Goal ...
```

- Up to 5 sections per search, each cut to 900 characters, starting near the line that matches best.
- `docs_read` shows 150 numbered lines from a file, from the given line on.
- When nothing matches, or the library is missing, the answer suggests `search_online` (if online docs are on).
- The agent is told which libraries exist. With an empty folder, the commands are not offered at all.

## Add or update documentation

```bash
python -m miniplus.knowledge.fetch                 # list the sources
python -m miniplus.knowledge.fetch python cpp      # download or refresh some
```

Run it from the Juci repository with Juci's Python. Each run replaces that library's folder.

Your own documents work too: make a folder in `~/.config/mend/docs/` and put `.md`, `.rst` or `.txt` files in
it, in any sub-folders. The folder name becomes the library name.

## How it is searched

- Files are cut at headings: Markdown `#` headings, reStructuredText underlined titles, and the underlined titles
  of plain-text Sphinx docs. A heading inside a ` ``` ` code block is not a heading.
- A page's YAML front-matter `title:` names its top section (MDN pages are all called `index.md`).
- Sections longer than about 1500 characters are split at blank lines.
- Search is BM25 over the file path, the heading trail and the text. `getUserName` and `get_user_name` both match
  *get user name*.
- An index is built the first time a library is searched in a session (0.3 to 4 seconds), then reused.

!!! note "Settings"
    `agent.docs.dir`, `chunk_chars`, `max_results`, `result_chars`: see the [Settings reference](../configure/reference.md#docs).
