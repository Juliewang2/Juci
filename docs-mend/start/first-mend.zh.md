# 第一次修补

## 设置密钥

在任意目录启动 Juci，在提示符后输入 `/key`。输入时密钥会被隐藏，保存在 `~/.config/mend/.env`，并立刻用一个
单 token 的请求测试。

```text
› /key
ANTHROPIC_API_KEY (input hidden): ****************
Saved. anthropic/claude-haiku-4-5-20251001 accepts this key ✓
```

`/key` 会按模型的提供商选对变量名：`ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY`，或
`<提供商>_API_KEY`。换模型就输入 `/model <名称>`，例如 `/model anthropic/claude-sonnet-4-5`。第一次启动时，
Juci 也可能先用一段简短的问答让你填写模型和密钥。

## 准备一个要修的东西

把项目放在 git 里，任何改动都能用 `git checkout .` 撤回。

```powershell
mkdir E:\mend-demo; cd E:\mend-demo; git init
Set-Content calc.py "def average(xs):`n    return sum(xs) / len(xs)`n`nprint(average([]))"
mend
```

## 描述裂缝

在 `›` 后面，像写 issue 一样写清楚：什么出错了，怎么触发，你期望什么。

```text
› python3 calc.py crashes with ZeroDivisionError. An empty list should average to 0.
```

带堆栈的长报告可以放进文件，然后只说一句 `read issue.txt and fix what it describes`。

## 看它工作

每一步先显示模型的思路，再显示它要执行的命令，命令前带一个标签，如 ` read `、` edit `、` test `。默认情况下，
Juci 执行任何命令前都会先问你：

```text
 run  python3 calc.py
Run it?  Enter to go · type to redirect · /h help
›
```

按 ++enter++ 执行；输入一句话则表示拒绝，并告诉 agent 改做什么。输入 `/y` 之后就不再逐条询问（危险命令仍会问）。
完成时，你会再次看到那只瓶子，里面盛满了水：

```text
  ╭─╮
 ╭╯ ╰╮
 │≈≈≈│    Mended. No leaks.
 │███│    6 steps · $0.03
 ╰───╯
```

用 `git diff` 查看改动。每次运行的完整记录也会保存在 `~/.config/mend/last_mend_run.traj.json`。

!!! tip "下一步"
    [终端界面](../use/terminal.md)解释屏幕上的每一样东西；[快捷键](../use/shortcuts.md)列出所有按键。
