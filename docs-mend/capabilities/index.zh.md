# 能力

每一项能力都是一个开关。`mend` 打开了标为**开**的那些，其余的加一个 `-c` 就能打开（见[开关功能](../configure/features.md)）。

| 如果你需要…… | 用 | 在 Juci 中 | 阅读 |
|---|---|---|---|
| 动手前先查语法、API 或内置函数 | `docs_search`、`docs_read` | 开 | [文档库](knowledge-base.md) |
| 查一个本地没有文档的库 | `search_online`、`mcp_call` | 开 | [在线文档（MCP）](online-docs.md) |
| 在 Python 代码里找定义和用法 | `find_def`、`find_refs`、`py_outline`、`view` | 开 | [代码导航](navigation.md) |
| 长任务里保持一份计划 | `todo` | 开 | [待办清单](todo.md) |
| 扛住超长输出和长会话 | 长输出落盘、上下文压缩 | 开 | [长输出与长会话](context.md) |
| Python 文件一写坏就立刻发现 | 语法检查 hook | 开 | [检查（hooks）](checks.md) |
| 按含义检索大型 Python 仓库 | `rag_search`、`rag_symbol`、`repo_map` | 关 | [仓库检索与子 agent](repository-features.md) |
| 把一个大问题交给助手 | `subagent explore`、`subagent review` | 关 | [仓库检索与子 agent](repository-features.md) |

第二列的命令是 **agent** 用的，不是你输入的。用不用、何时用，由模型自己决定；它收到的说明里介绍了每一条命令。
