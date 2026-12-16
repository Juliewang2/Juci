# `mend` 命令

```text
mend [选项]
```

| 选项 | 默认 | 含义 |
|---|---|---|
| `-t`、`--task 文本` | 提问 | 跳过开场提示，直接开始这个任务 |
| `-m`、`--model 名称` | 已保存的默认 | 本次使用的模型 |
| `-y`、`--yolo` | 关 | 执行命令前不询问；危险命令仍会问 |
| `-l`、`--cost-limit 美元` | `3` | 花到这个数就停；`0` 表示不限 |
| `-c`、`--config 配置` | 无 | 叠加配置：功能名、YAML 文件或 `key=value`；可重复 |
| `--bare` | 关 | 关闭所有额外功能启动 |
| `--sandbox` | 关 | agent 的命令在只能看到当前目录的 Docker 容器里执行 |
| `--image 名称` | `python:3.11` | `--sandbox` 使用的镜像 |
| `-o`、`--output 路径` | `~/.config/mend/last_mend_run.traj.json` | 运行记录写到哪里 |
| `--ascii` / `--unicode` | 自动 | 强制纯 ASCII，或强制 Unicode 图案 |
| `--exit-immediately` | 关 | 完成后不询问新任务 |
| `--help` | | 显示选项 |

## 示例

```bash
mend                                            # 最常用的方式
mend -t "pytest tests/test_dates.py fails, fix it" -y
mend -m openai/gpt-5.4 -l 1
mend -c rag_cmd -c agent.mcp.enabled=false
mend --bare --ascii
mend --sandbox -y                               # 放心让它自己跑
mend --sandbox --image swipl:latest             # Prolog 项目
```

## 环境变量

| 变量 | 作用 |
|---|---|
| `MSWEA_GLOBAL_CONFIG_DIR` | 配置目录；未设置时 Juci 使用 `~/.config/mend` |
| `MSWEA_MODEL_NAME` | 默认模型（也保存在配置目录的 `.env` 里） |
| `ANTHROPIC_API_KEY`、`OPENAI_API_KEY`…… | 各提供商的密钥 |
| `CONTEXT7_API_KEY` | 在线文档的可选密钥 |
| `MSWEA_COST_TRACKING=ignore_errors` | 允许使用价格未知的模型 |
