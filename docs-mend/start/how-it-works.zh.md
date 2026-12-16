# Juci 如何工作

Juci 刻意保持简单。它建立在 [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) 之上，后者的核心
只有大约一百行 Python。

## 一个循环

```mermaid
sequenceDiagram
    participant Y as 你
    participant Juci
    participant M as 模型
    participant Shell
    Y->>Juci: 描述 bug
    loop 直到 agent 提交
        Juci->>M: 到目前为止的完整对话
        M-->>Juci: 思路 + shell 命令
        Juci->>Y: 执行吗？（除非 /y）
        Juci->>Shell: 在你的目录里执行命令
        Shell-->>Juci: 输出与退出码
    end
    Juci->>Y: 结果、花费，以及那只瓶子
```

- 模型只有一个工具：项目目录里的一个 bash shell。
- 每条命令和它的输出都会回到对话里，所以模型看到的和你看到的完全一样。
- agent 以打印 `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` 结束。随后 Juci 会问你要不要接着做新任务。

## 分层

| 层 | 是什么 | 在哪里 |
|---|---|---|
| agent 核心 | 上面那个循环，与 mini-swe-agent 完全相同 | `src/minisweagent/` |
| 扩展 | 可以逐个打开的功能：文档、MCP、待办、导航、hooks…… | `miniplus/` |
| 终端界面 | 印章、标签、进度标记、提示与快捷键 | `miniplus/agents/mend_agent.py`、`miniplus/ui/mend.py` |
| 命令 | `mend`：挑出适合本机的功能，启动界面 | `miniplus/run/mend.py` |

每个扩展默认关闭；全部关闭时，agent 的行为与 mini-swe-agent 完全一致。`mend` 会打开一组适合本机工作的功能，
见[开关功能](../configure/features.md)。

## 额外的命令

有些功能会给模型增加可调用的命令。大多数（如 `docs_search`、`todo`）根本不会进入 shell：Juci 认出它们，
自己作答。代码导航命令（`find_def`、`view` 等）则是装在 shell 能找到的位置的小脚本。完整列表见
[agent 可用的命令](../reference/agent-commands.md)。
