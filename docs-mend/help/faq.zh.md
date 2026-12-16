# 常见问题

**Juci 会改我的文件吗？**
会，这正是它的工作。但只改启动时所在的目录，而且要等你按 ++enter++（除非你选了 `/y`）。用 git 检查和撤回。

**它能处理哪些语言？**
任何语言：agent 用的是 shell。文档库覆盖 Python、SWI-Prolog、JavaScript、TypeScript、Rust、C、C++ 和 R；
代码导航命令只理解 Python。

**能换别的模型吗？**
能。`/model openai/gpt-5.4`、`/model gemini/<模型>` 等等，然后 `/key`。

**修一个 bug 要花多少钱？**
取决于模型和 bug。用小模型修一个小问题，通常几美分。分隔线和 `/cost` 会实时显示，默认花到 3 美元就停下。

**能加入我自己的文档吗？**
能。在 `~/.config/mend/docs/` 下建一个文件夹，放进 `.md`、`.rst` 或 `.txt` 文件。

**Juci 和 mini-swe-agent 是什么关系？**
Juci 建立在它之上。agent 的循环就是 mini-swe-agent 的，没有改动；Juci 加上了可选的功能和自己的终端界面。
所有功能都关闭时（`mend --bare`），agent 的行为和 mini-swe-agent 一样。

**为什么是瓷器？**
因为活儿是一样的：找到裂缝，用尽量少的东西补上，再确认它盛得住水。
