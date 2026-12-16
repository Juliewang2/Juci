<div align="center">

[English](README.md) · **中文** · [Français](README.fr.md)

<pre>
  ╭─╮
 ╭╯ ╰╮      补   锔瓷 Juci
 │ ╱ │
 │╱  │      破而不弃，补而不掩。
 ╰───╯
</pre>

</div>

> 碗碎了，匠人不藏其伤。
>
> 顺着裂纹，一枚枚锔钉横过；
> 再注满清水。
>
> 不渗，便重回案上——裂痕仍在，
> 成了它的来历。
>
> **锔瓷** 这样对待代码。

锔瓷，是用细小的锔钉修补破碎瓷器的老手艺。读一读[它的故事](docs-mend/story.zh.md)。

## 开始

下载或克隆本仓库，然后：

| 系统 | 操作 |
|---|---|
| **Windows** | 双击 **`install.bat`**（需要 [WSL](https://learn.microsoft.com/zh-cn/windows/wsl/install)；没有的话安装程序会告诉你怎么装） |
| **Linux、macOS、WSL** | 在终端里运行 **`./install.sh`** |

安装程序会准备好一切，并询问是否下载文档库。之后在任意项目目录里输入：

```bash
mend
```

在 `›` 提示符后输入 `/key` 保存 API 密钥，然后描述哪里坏了。按 `F1` 查看全部快捷键。加上 `--sandbox`，agent 的命令
就只在 Docker 容器里执行。想更新时，再运行一次安装程序。

[安装](docs-mend/start/install.zh.md)页说明了安装程序做了什么，以及如何手动安装。

## 当前的不足

锔瓷还年轻，它身上也有几道没补好的裂。

- **对话过长时，终端难以阅读。** 每一步都会打印思路、命令和输出，会话一长，屏幕就被大段文字淹没，很难跟上。
- **代码搜索和对任务的理解还需改进。** 一次小测试中，锔瓷报告已经修好的代码仍然有错误。原因还不清楚：可能是它搜索
  代码的方式、理解任务的方式，也可能是模型本身；可能需要更好的提示词，或者微调。
- **尚未在真实会话中测试：**
  - **RAG**（仓库检索）：检索效果做过离线评测，但还没有在完整的会话里配合模型验证。
  - **MCP**（在线文档）：单独调用可以工作，但还没有在真实的修复中试过。
  - **记忆管理**（长对话压缩）：还没有用真实模型跑过。
- **还没有评测结果。** 计划中针对每个功能的 SWE-bench 评测尚未进行。

这只是第一个版本，我会不断改进它。也非常欢迎大家一起贡献：遇到问题请提 issue，有想补上的地方，欢迎提 pull request。
让我们一起修好青莲，甚至让它完好如初，如同出窑的那个清晨。

## 阅读文档

技术文档在 [`docs-mend/`](docs-mend/) 里，可以直接当 Markdown 阅读。想以网页浏览（中、英、法三语可切换）：

```bash
~/.local/share/juci/venv/bin/pip install mkdocs-material mkdocs-static-i18n
~/.local/share/juci/venv/bin/mkdocs serve -f mkdocs.mend.yml
```

然后打开 <http://localhost:8000>，右上角可切换语言。`mkdocs build -f mkdocs.mend.yml` 会把静态网站生成到
`site-mend/`。

---

锔瓷基于 [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)，原作者为 Kilian Lieret、Carlos E. Jimenez
及其他贡献者（MIT 许可证，见 [LICENSE.md](LICENSE.md)）。原项目的 README 保留在 [UPSTREAM_README.md](UPSTREAM_README.md)。
