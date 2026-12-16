# 执行前确认

Juci 在你真实的目录里、对你真实的文件执行命令。所以默认情况下，它先问。

## 确认模式（默认）

每一步的命令执行之前：

```text
 edit  sed -i 's/a - b/a + b/' calc.py
Run it?  Enter to go · type to redirect · /h help
›
```

- ++enter++：执行。
- 输入一句话：拒绝执行。agent 会被告知这条命令没有执行，并读到你的话，例如 *改用 utils.py 里现成的函数*。

## 放手模式

在任何提示符处输入 `/y`，或用 `mend -y` 启动，之后命令就不再询问直接执行。输入 `/c` 恢复询问。

想让某些命令永远直接放行，可以把正则表达式加进 `agent.whitelist_actions`，例如
`-c 'agent.whitelist_actions=["^ls", "^cat "]'`。

## 危险命令总会询问

即使开了 `/y`，下面这些也会停下来问 *This change is risky. Go ahead?*：

| 模式 | 原因 |
|---|---|
| `git commit` | 提交应当由你来做 |
| `git checkout .`、`git restore .` | 丢弃全部改动 |
| `git reset --hard` | 丢弃全部改动 |
| `rm -r` 删除 `.`、`*`、`/` 或项目根目录 | 删除整个项目 |

## 沙箱

`mend --sandbox` 让每条命令都在 Docker 容器里执行，而不是直接在你的机器上：

- 容器只看得到你启动时所在的目录，挂载为 `/work`。你的主目录、密钥和其他项目都碰不到。
- 命令以你的用户身份运行，而不是 root，所以 agent 新建的文件归你所有。
- Juci 退出时，容器随之删除。

`/work` 里的改动仍然是对项目的真实改动；agent 做的其他事（安装软件、删除项目以外的文件）都只留在这个用完即弃的
容器里。这是放心使用 `/y` 的方式。

默认镜像 `python:3.11` 带有 Python、git、gcc、g++、make 和 curl。用 `--image` 换别的镜像，例如 Prolog 项目用
`--image swipl:latest`，JavaScript 用 `--image node:22`。需要已安装 Docker；第一次启动会下载镜像。

文档库、在线文档和待办清单照常工作，因为它们由 Juci 自己处理。

## 暂停

在 agent 思考或执行命令时按 ++ctrl+c++。Juci 显示 *Paused here. Pick up anytime.* 并等待：

- ++enter++：继续。
- 一句话：带着你的话继续。
- `/q`：停止，运行记录会保存。

被中断的命令会标为 `skipped`，并告诉模型它们没有执行。

## 完成时

Juci 显示结果，然后问 *Anything else to mend?*。输入新任务即在同一个会话里继续，按 ++enter++ 结束。用
`--exit-immediately` 启动可以跳过这个问题。

!!! note "无人值守的运行"
    如果 Juci 没有终端可以询问（例如输入被重定向），它就不问了：所有命令都会直接执行，危险命令也不例外。
