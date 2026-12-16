# 文档库

agent 对某门语言的语法或某个库函数拿不准时，可以去读你电脑上的官方文档，而不是凭猜。

## 里面有什么

用一条命令下载（见下文）到 `~/.config/mend/docs`，每个库一个文件夹：

| 库 | 来源 | 文件数 |
|---|---|---|
| `python` | docs.python.org 纯文本版（最新 3.x） | 553 |
| `prolog` | SWI-Prolog 参考手册，每个谓词单独一节 | 44 |
| `javascript` | MDN 的 JavaScript 参考与指南 | 1350 |
| `typescript` | TypeScript 手册与参考 | 135 |
| `rust` | The Rust Book、Rust by Example、The Rust Reference | 431 |
| `c` | cppreference.com 的 C 参考 | 626 |
| `cpp` | cppreference.com 的 C++ 参考 | 6010 |
| `r` | R 手册，以及 base、stats、utils、graphics、grDevices、methods 的帮助页 | 1169 |

MATLAB 的文档不能下载，Juci 会[在线](online-docs.md)查。

## agent 怎么用

```text
docs_search [--lib <库>] <问题或关键词>
docs_read <库> <文件> [行号]
```

```text
$ docs_search --lib prolog findall
[prolog] builtin.md:11557  Built-in Predicates › Finding all Solutions to a Goal › findall/3(+Template, :Goal, -Bag)
##### findall/3(+Template, :Goal, -Bag)

Create a list of the instantiations Template gets successively on backtracking over Goal ...
```

- 每次最多返回 5 节，每节截取 900 个字符，从最匹配的那一行附近开始。
- `docs_read` 从指定行起显示文件的 150 行，带行号。
- 没有匹配，或者没有这个库时，回答里会建议改用 `search_online`（在线文档打开时）。
- agent 会被告知有哪些库。文件夹为空时，这两条命令根本不会提供。

## 添加或更新文档

```bash
python -m miniplus.knowledge.fetch                 # 列出所有来源
python -m miniplus.knowledge.fetch python cpp      # 下载或刷新其中几个
```

在 Juci 仓库里、用 Juci 的 Python 运行。每次运行会替换对应库的文件夹。

你自己的文档也可以：在 `~/.config/mend/docs/` 下建一个文件夹，放进 `.md`、`.rst` 或 `.txt` 文件，子目录随意。
文件夹名就是库名。

## 怎么检索

- 文件在标题处切开：Markdown 的 `#` 标题、reStructuredText 的下划线标题，以及 Sphinx 纯文本文档的下划线标题。
  ` ``` ` 代码块里的 `#` 不算标题。
- 页面开头 YAML 元数据里的 `title:` 作为顶层标题（MDN 的页面全都叫 `index.md`）。
- 超过约 1500 字符的段落会在空行处再切开。
- 用 BM25 检索文件路径、标题链和正文。`getUserName` 和 `get_user_name` 都能匹配 *get user name*。
- 每个会话里，某个库第一次被检索时才建索引（0.3 到 4 秒），之后复用。

!!! note "配置项"
    `agent.docs.dir`、`chunk_chars`、`max_results`、`result_chars`：见[配置项参考](../configure/reference.md#docs)。
