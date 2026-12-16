# 开关功能

## `mend` 打开了什么

| 功能 | 配置项 | 为什么打开 |
|---|---|---|
| docs | `agent.docs.enabled` | 动手前先查官方文档 |
| mcp | `agent.mcp.enabled` | 本地没有的，上网查 |
| todo | `agent.todo.enabled` | 长任务有个计划，不花钱 |
| tools | `agent.tools.enabled` | 代码导航，装在你自己的主目录里 |
| spill | `agent.spill.enabled` | 超长输出存到 `/tmp/mend-outputs` |
| compact | `agent.compact.enabled` | 长会话不超出模型的上下文 |
| hooks | `agent.hooks.enabled` | Python 语法检查 |

关闭的：`hints`、`rag` 和 `subagent`。前两个会在运行开始时给 Python 仓库建索引；子 agent 会增加模型调用。
开场画面下方的 `features: …` 一行显示当前打开了什么。

## 只改这一次

```bash
mend -c rag_cmd                        # 按名称加一个功能
mend -c agent.mcp.enabled=false        # 关掉一个
mend -c my-settings.yaml               # 一个配置文件
mend --bare                            # 全部关闭：原版 agent 加上 Juci 的界面
```

功能名就是 `miniplus/config/` 里的文件名：`compact`、`docs`、`hints`、`hooks`、`mcp`、`rag_cmd`、`rag_inject`、
`review`、`spill`、`subagent`、`todo`、`tools`。

## 每次都这样

把配置写进一个文件，每次都带上它，例如写进 PowerShell 快捷方式：

```yaml
# ~/mend.yaml
agent:
  mcp:
    enabled: false
  output_lines: 20
  whitelist_actions: ["^ls", "^cat ", "^git diff"]
```

```powershell
function mend { wsl.exe --cd "$((Get-Location).ProviderPath)" -e /home/<你>/.local/share/juci/venv/bin/mend -c /home/<你>/mend.yaml @args }
```

## 合并顺序

配置按下面的顺序合并，后面的覆盖前面的：

1. `src/minisweagent/config/mini.yaml`：基础 agent 的提示词和上限
2. `miniplus/config/base.yaml`：所有功能，全部关闭
3. Juci 的本机配置（`--bare` 时跳过）
4. 每个 `-c`，按给出的顺序
5. `-y`、`-l`、`-m` 等选项
