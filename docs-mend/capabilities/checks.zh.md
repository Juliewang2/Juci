# 检查（hooks）

Hook 是在固定时刻运行的小函数，可以给模型补一句说明，或者拦下某个动作。

## Juci 中默认打开：语法检查

每条命令执行之后，Juci 查看 `git diff` 中改动过的 Python 文件并解析它们。一旦哪个文件解析不了，模型立刻就会看到：

```text
<syntax_check>
Syntax errors in modified files:
calc.py:1: expected ':'
</syntax_check>
```

只在 git 仓库里生效。

## 事件

| 事件 | 时机 | hook 可以 |
|---|---|---|
| `session_start` / `session_end` | 整个运行的首尾 | 记录 |
| `pre_query` / `post_query` | 每次模型调用前后 | 记录 |
| `pre_command` | 命令执行前 | 拦下它，或改写它 |
| `post_command` | 命令执行后 | 给输出补一句说明 |
| `pre_submit` | agent 提交时 | 附上理由，拒绝一次提交 |

## 内置 hooks

| Hook | 事件 | 作用 |
|---|---|---|
| `miniplus.hooks.builtin.syntax_check` | post_command | 上面的语法检查 |
| `miniplus.hooks.builtin.block_dangerous` | pre_command | 拦下 `git commit`、`git checkout .`、`git reset --hard`、对项目的 `rm -r` |
| `miniplus.hooks.builtin.check_submission` | pre_submit | 拒绝空补丁、改了测试的补丁、有语法错误的补丁 |
| `miniplus.subagents.review_submission` | pre_submit | 先让一位审查者读补丁 |
| `miniplus.hooks.builtin.shell` | 任意 | 运行你给的 shell 命令；失败时拦截（pre_ 事件）或成为说明 |

`block_dangerous`、`check_submission` 和 `review_submission` 是为评测而写的，那里的结果是一份补丁。在 Juci 里，
危险命令本来就会先问你（[执行前确认](../use/modes.md)）。

## 自己写 hook

```yaml
agent:
  hooks:
    enabled: true
    handlers:
      - {event: post_command, function: miniplus.hooks.builtin.syntax_check}
      - {event: post_command, function: miniplus.hooks.builtin.shell, kwargs: {command: "ruff check --quiet ."}}
```

hook 就是任何可以导入的函数 `f(agent, *, event, **payload) -> dict | None`。返回 `{"block": "理由"}`、
`{"command": "新命令"}`（pre_command）或 `{"context": "说明"}`（post_command），返回 `None` 表示什么都不做。
每个 hook 的结果都记录在 `info.hooks` 下。
