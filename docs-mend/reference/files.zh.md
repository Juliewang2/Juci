# 文件与目录

| 路径 | 存放 |
|---|---|
| `~/.config/mend/.env` | 默认模型、API 密钥（只有你能读） |
| `~/.config/mend/docs/<库>/` | 文档库 |
| `~/.config/mend/interactive_history.txt` | 你在提示符处输入过的内容（不含密钥） |
| `~/.config/mend/last_mend_run.traj.json` | 最近一次运行的记录（用 `-o` 修改） |
| `~/.local/share/mend/` | 代码导航脚本，命令在 `bin/` 里 |
| `/tmp/mend-outputs/` | 超长的命令输出 |

在 Windows 上，这些都在 WSL 里。在资源管理器里打开 `\\wsl.localhost\Ubuntu\home\<你>\.config\mend` 就能看到。

## 运行记录

运行记录文件里有发给模型、来自模型的每一条消息，后面是 `info`：

| 键 | 内容 |
|---|---|
| `exit_status`、`submission` | 运行如何结束 |
| `model_stats` | 花费和模型调用次数 |
| `config` | 使用的配置 |
| `hooks`、`compactions`、`todos`、`hints`、`rag`、`subagents`、`mcp` | 各功能做了什么（打开时才有） |

## 仓库里

| 路径 | 存放 |
|---|---|
| `miniplus/run/mend.py` | `mend` 命令及其本机配置 |
| `miniplus/agents/mend_agent.py`、`miniplus/ui/mend.py` | 终端界面及其文案 |
| `miniplus/agents/plus_agent.py` | 各功能接入 agent 的地方 |
| `miniplus/config/*.yaml` | 每个功能一个开关 |
| `miniplus/knowledge/` | 文档库、MCP 客户端、文档下载器 |
| `src/minisweagent/` | 基础 agent，与 mini-swe-agent 完全相同 |
