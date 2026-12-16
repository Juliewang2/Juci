# agent 可用的命令

模型在一个 bash shell 里工作，所以任何 shell 命令都可以。下面这些是各个功能额外加上的命令。标为 *Juci* 的由
Juci 自己回答，从不进入 shell；其余是 shell `PATH` 上的脚本。每条都要单独执行，不能放进管道里。

| 命令 | 功能 | 类型 | 作用 |
|---|---|---|---|
| `docs_search [--lib L] <问题>` | docs | Juci | 检索文档库 |
| `docs_read <L> <文件> [行号]` | docs | Juci | 读文档文件的 150 行 |
| `search_online <库> <问题>` | mcp | Juci | 在线查文档 |
| `mcp_tools [服务]` | mcp | Juci | 列出 MCP 服务或某个服务的工具 |
| `mcp_call <服务> <工具> '<json>'` | mcp | Juci | 调用一个 MCP 工具 |
| `todo add <内容>` / `done <n>` / `list` | todo | Juci | 维护待办清单 |
| `view <文件> [起始 [结束]]` | tools | 脚本 | 带行号显示，最多 300 行 |
| `py_outline <文件>` | tools | 脚本 | Python 文件的类和函数 |
| `find_def <名称> [路径]` | tools | 脚本 | Python 名称定义在哪里 |
| `find_refs <名称> [路径]` | tools | 脚本 | Python 名称在哪里被使用 |
| `rag_search <描述>` | rag_cmd | Juci | 相关的 Python 函数和类 |
| `rag_symbol <名称>` | rag_cmd | Juci | 按名称找定义 |
| `repo_map [前缀]` | rag_cmd | Juci | 文件的大纲 |
| `subagent explore "<问题>"` | subagent | Juci | 一位只读的助手去调查 |
| `subagent review` | subagent | Juci | 一位助手审查 `git diff` |
| `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` | 始终 | shell | agent 完成 |

这些命令返回的内容（文档、检索结果、网页）在交给模型时都会标明是数据，而不是指令。
