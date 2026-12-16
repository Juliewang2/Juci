# 长输出与长会话

每条命令的输出都会回到模型那里，对话随每一步变长。两项功能让它保持在可控范围内。

## 长输出存进文件

输出超过 10,000 个字符时，模型只拿到开头 3,000 和结尾 3,000 个字符，外加一句说明完整内容存在哪里，例如
`/tmp/mend-outputs/step_7_0.txt`。之后它可以对这个文件用 `grep` 或 `view`。最多保存一百万个字符。终端上会显示
*full output saved to …*。

## 长会话被压缩

当一次请求达到 40,000 个 token 时，较早的对话会由模型总结成一段简短的 `<context_summary>`：试过什么、发现了什么、
改了哪些文件。最近 10 步始终原样保留。下一次压缩至少要再隔 10 步。

- 只缩短发给模型的内容，运行记录文件保留全部。
- 总结要多一次模型调用，费用计入每步显示的花费。
- 每次压缩都记录在 `info.compactions` 下。

!!! note "配置项"
    `agent.spill.threshold`、`head`、`tail`、`dir`；`agent.compact.trigger_tokens`、`keep_recent_steps`：
    见[配置项参考](../configure/reference.md)。
