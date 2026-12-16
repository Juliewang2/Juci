# 仓库检索与子 agent

这些功能是为大型 Python 仓库和评测而做的。在 Juci 中默认关闭；适合你的项目时再打开。

## 仓库检索（RAG）

`mend -c rag_cmd` 在运行开始时为仓库的 Python 代码（不含测试）建索引，并给 agent 这些命令：

| 命令 | 回答 |
|---|---|
| `rag_search <关键词或描述>` | 最相关的函数和类，按相关度排序 |
| `rag_symbol <名称>` | 名字匹配的函数、方法和类 |
| `repo_map [路径前缀]` | 每个文件里的类和函数 |

`mend -c rag_inject` 则是在 agent 开始之前，把最相关的五个文件连同其中的关键函数附在任务后面。检索结合了 BM25、
符号名和从问题文本中提取的线索。只索引 `.py` 文件。

## 问题线索

`mend -c hints` 会从你的任务文本里找出文件路径、堆栈帧、错误信息和标识符，查到这些标识符定义在哪里，再把结果以
`<hints>` 的形式附在任务后面。

## 子 agent

`mend -c subagent` 让 agent 可以把一个问题交给一位上下文全新的助手：

```text
subagent explore "Where is the username length limit set?"
subagent review
```

`explore` 只读地调查并汇报；`review` 对照任务审查当前的 `git diff`。每位助手最多 30 步、0.5 美元，计入主运行的
花费。它的写操作会被拦下；如果它仍然改了文件，报告里会注明。

!!! note "自动审查"
    `-c review` 会让一位审查者读每一份提交的补丁。在 Juci 中，agent 提交时并不附带补丁，所以它不会起作用；
    请让 agent 运行 `subagent review`。
