# 模型与密钥

Juci 通过 [LiteLLM](https://docs.litellm.ai/docs/providers) 调用模型，所以大多数提供商都能用。模型名里带着
提供商：`anthropic/claude-haiku-4-5-20251001`、`openai/gpt-5.4`、`gemini/<模型>`。

## 选择模型

| 方式 | 有效期 |
|---|---|
| 在开场提示符处输入 `/model <名称>` | 保存为默认 |
| `mend -m <名称>` | 仅本次 |
| `~/.config/mend/.env` 里的 `MSWEA_MODEL_NAME` | 默认 |

## 密钥

在开场提示符处输入 `/key`。Juci 会询问与当前模型提供商对应的变量，输入时隐藏，并去掉复制时带进来的空格和换行，
保存到 `~/.config/mend/.env`，再用一个单 token 的请求测试：

| 你看到 | 含义 |
|---|---|
| `Saved. … accepts this key ✓` | 可以用了 |
| `Saved, but … rejected this key` | 密钥不对：再输一次 `/key` |
| `Saved. Could not test it: …` | 与密钥无关：模型名、余额或网络的问题 |

通过 `/key` 输入的密钥不会进入输入历史。

## 花费

每一步的分隔线上显示目前的花费；`/cost` 还会显示上下文大小。默认花到 **3 美元**就停下（*This crack runs deep*）。
用 `mend -l 5` 修改，`mend -l 0` 表示不设上限。步数没有上限。

价格来自 LiteLLM 的价格表。对它不认识的模型，加上 `-c model.cost_tracking=ignore_errors`。
