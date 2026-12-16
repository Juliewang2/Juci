# 故障排查

## 找不到 `mend` 命令

PowerShell 只在窗口打开时读取配置文件：新开一个窗口。还不行的话，用[安装](../start/install.md)里的 `.cmd`
快捷方式，它不依赖配置文件。

## 模型拒绝了 API 密钥

```text
The model rejected the API key for anthropic/claude-haiku-4-5-20251001.
Run mend again and type /key to set a new one.
```

- 请使用提供商控制台里的 API 密钥（Anthropic 是 console.anthropic.com 的 *API Keys*）。聊天订阅的登录凭证不能用，
  账户里也需要有余额。
- 输入 `/key` 并粘贴。复制时带进来的换行会被去掉。

## `Saved. Could not test it`

密钥已经保存，但测试因为别的原因失败了，原因写在冒号后面：通常是模型名、余额为零或网络。

## Juci 在错误的目录里工作

`working in …` 那一行显示了目录。用 `/q` 退出，`cd` 到你的项目，再启动。把 `cd …` 当成任务输入并不会切换目录；
Juci 会提醒你。

## 输入显示成 `****`

这是早期版本在 `/key` 之后的问题。用 `/q` 退出，再重新启动。

## 在线文档：`MCP error`

服务连不上、太慢（60 秒上限）或被限流。agent 看得到这个错误，会继续往下做。免费的 Context7 密钥可以提高限额：
见[在线文档](../capabilities/online-docs.md)。

## 按 ++f1++ 没有反应

有些终端自己占用了 ++f1++。改用 `?` 或 `/h`。

## 瓶子显示成乱码

终端没有使用 UTF-8。用 `mend --ascii` 启动，或把终端切换到 UTF-8。

## `This crack runs deep. Can you take a look?`

这次运行达到了花费上限（默认 3 美元）。用 `-l` 设一个更高的上限再启动，或者把任务拆小。
