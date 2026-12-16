# 终端界面

## 开场

```text
  ╭─╮      补   Juci
 ╭╯ ╰╮
 │ ╱ │    Broken? Don't toss it. Mend it.
 │╱  │
 ╰───╯    Good afternoon. What needs mending?
working in /mnt/e/project · anthropic/claude-haiku-4-5-20251001 · F1 for shortcuts
features: docs · mcp · todo · tools · spill · compact · hooks
›
```

- 裂开的瓶子，和朱砂色的 <span class="mend-seal">补</span> 字印章。
- 随时间变化的问候：早上、下午、晚上，深夜十一点以后是 "Still up?"。
- **working in**：agent 将要读写的目录。如果不对，退出，`cd` 过去，再启动。
- **features**：当前打开的功能。见[开关功能](../configure/features.md)。

## 每一步

```text
──────────────────────── step 3 · $0.02 ────────────────────────
add() subtracts instead of adding. Fix it.
Found it, right here.
╱ observe  ╱ reproduce  ╱ locate  ╱ understand  ┼ mend  ≈ verify
 edit  sed -i 's/a - b/a + b/' calc.py
✓ exit 0
```

| 标记 | 含义 |
|---|---|
| `step 3 · $0.02` | 到目前为止的模型调用次数和花费 |
| 普通文字 | 模型的思路 |
| ` edit ` 等标签 | 后面这条命令属于哪一类（见下表） |
| `╱ … ┼ … ≈` 一行 | 修补进行到哪个阶段；阶段变化时才显示 |
| `✓ exit 0` / `✗ exit 1` | 命令的退出码 |
| 灰色文字 | 输出的前 12 行；更长时显示 `… N more lines`。模型始终能看到完整输出 |
| `skipped` | 没有执行的命令：被你拒绝，或你按了暂停 |

### 标签

| 标签 | 对应的命令 |
|---|---|
| ` read ` | 查看文件：`cat`、`head`、`sed -n`、`ls`、`git diff`、`view`…… |
| ` search ` | 查找：`grep`、`find`、`rg`、`find_def`、`rag_search`…… |
| ` edit ` | 修改文件：`sed -i`、`cat > 文件`、`tee`、`patch`、Python 写文件 |
| ` test ` | 跑测试：`pytest`、`tox`、`runtests.py`、`manage.py test`…… |
| ` web ` | 访问网络：`curl`、`wget`、网址 |
| ` commit ` | `git commit` |
| ` run ` | 其他一切 |

### 阶段

这一行把修补画成一只正在修的碗：观察时是裂纹（`╱`），修改时是锔钉（`┼`），验证时是水（`≈`）。阶段是根据命令推测的，
只是参考，不是定论。

| 阶段 | 通常出现在 agent |
|---|---|
| Observe 观察 | 刚开始执行命令时 |
| Reproduce 复现 | 运行复现脚本时（`python repro.py`、`python -c ...`） |
| Locate 定位 | 搜索代码时 |
| Understand 理解 | 阅读文件或历史时（`git log`、`git blame`） |
| Mend 修补 | 修改文件时 |
| Verify 验证 | 跑测试，或修改之后再运行任何东西时 |

### 模型思考时

一个金色的符号 `◇ ◈ ◆ ◈` 转动着，旁边是当前阶段的一句短语，例如 *Finding the crack…*、*Any leaks?*。

### 短句

| 提示 | 出现时机 |
|---|---|
| Got it to crack! | 复现脚本按 bug 描述的那样失败了 |
| Found it, right here. | 第一次修改文件 |
| No leaks ✓ | 修改之后测试通过 |
| Not quite. Trying again. | 修改之后测试失败 |
| A tool slipped. Retrying. | 命令超时，或模型的回复格式不对 |
| I can't make it crack. How do you trigger it? | 模型说它复现不了这个 bug |

## 结束

```text
  ╭─╮
 ╭╯ ╰╮
 │≈≈≈│    Done. Good as new.
 │███│    6 steps · $0.03
 ╰───╯
```

| 瓶子 | 提示 | 时机 |
|---|---|---|
| 盛满水 | Mended. No leaks. / Done. Good as new. / Stronger than before. | 改动之后提交 |
| 仍是裂的 | That's not a crack. It's part of the design. | 一处都没改就提交 |
| 钉着锔钉 | Paused here. Pick up anytime. | 你用 `/q` 停下了它 |
| 钉着锔钉或仍是裂的 | This crack runs deep. Can you take a look? | 达到了步数或花费上限 |

## 简陋的终端

如果终端显示不了这些字符，Juci 会改用 ASCII 图案和 `- \ | /` 转动符号。也可以用 `mend --ascii` 强制使用。
