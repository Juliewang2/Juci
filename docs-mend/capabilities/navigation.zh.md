# 代码导航

四条读代码的命令，在 Juci 启动时为 shell 装好（装在 `~/.local/share/mend/bin`，Juci 会把它加进 shell 的 `PATH`）。
需要 `python3`。

| 命令 | 显示什么 |
|---|---|
| `view <文件> [起始 [结束]]` | 带行号的内容，一次最多 300 行；任何文本文件都可以 |
| `py_outline <文件>` | Python 文件里的类和函数，带签名和行号 |
| `find_def <名称或 Class.method> [路径]` | 类、函数、方法或模块级变量定义在哪里 |
| `find_refs <名称> [路径]` | 代码中用到某个标识符的行；注释和字符串里的不算 |

```text
$ find_def add
calc.py:1: def add(a, b)
```

`py_outline`、`find_def` 和 `find_refs` 用标准库的 `ast` 模块解析 Python，所以它们理解的是代码而不是文本：
一个名字若只出现在注释里，`find_refs` 不会算它，`grep` 却会。其他语言，agent 用 `grep` 和 `view`。

结果有上限（引用最多 100 条），以免对话膨胀。
