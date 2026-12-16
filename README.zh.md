<div align="center"><a name="readme-top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/banner-dark.svg">
  <img src="assets/readme/banner-light.svg" alt="锔瓷 Juci：破而不弃，补而不掩。" width="100%">
</picture>

<a href="README.md">English</a> · <b>中文</b> · <a href="README.fr.md">Français</a> · <a href="docs-mend/index.zh.md">文档</a> · <a href="docs-mend/story.zh.md">故事</a>

<img src="https://img.shields.io/badge/python-3.10%2B-1e3a6e?style=flat-square&logo=python&logoColor=white&labelColor=0e1626" alt="Python 3.10+">
<img src="https://img.shields.io/badge/license-MIT-2b4c7e?style=flat-square&labelColor=0e1626" alt="MIT 许可证">
<img src="https://img.shields.io/badge/built%20on-mini--swe--agent-3d5a8c?style=flat-square&labelColor=0e1626" alt="基于 mini-swe-agent">
<img src="https://img.shields.io/badge/sandbox-Docker-5f7fa8?style=flat-square&logo=docker&logoColor=white&labelColor=0e1626" alt="Docker 沙箱">
<img src="https://img.shields.io/badge/docs-EN%20%C2%B7%20%E4%B8%AD%E6%96%87%20%C2%B7%20FR-6f9a9a?style=flat-square&labelColor=0e1626" alt="中、英、法三语文档">
<img src="https://img.shields.io/badge/status-first%20version-8a9bb0?style=flat-square&labelColor=0e1626" alt="第一个版本">

<sub>一个在终端里工作的编程 agent，以锔瓷为名：用细小的锔钉修补破碎瓷器的中国老手艺。</sub>

<br><br>

<img src="assets/readme/terminal.svg" alt="一次锔瓷会话：读代码，复现 bug，做一处小改动，测试通过。" width="92%">

</div>

<details>
<summary><kbd>目录</kbd></summary>

- [碗](#碗)
- [它能做什么](#它能做什么)
- [开始](#开始)
- [文档](#文档)
- [当前的不足](#当前的不足)
- [一起修好青莲](#一起修好青莲)

</details>

## 碗

> 碗碎了，匠人不藏其伤。
>
> 顺着裂纹，一枚枚锔钉横过；
> 再注满清水。
>
> 不渗，便重回案上——裂痕仍在，
> 成了它的来历。
>
> **锔瓷** 这样对待代码。

这只碗有名字，叫青莲；也有来历：约一四三〇年生于景德镇御窑，一六四四年京城陷落时在逃难路上碎裂，后来被一位
走街串巷的锔匠救起。[读它的故事](docs-mend/story.zh.md)。

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-%E5%9B%9E%E5%88%B0%E9%A1%B6%E9%83%A8-1e3a6e?style=flat-square" alt="回到顶部"></a></div>

## 它能做什么

<table>
<tr>
<td width="50%" valign="top">

<b>问 &nbsp;先问，再动手</b><br>
每条命令都等你按 <kbd>Enter</kbd>。输入一句话，就能让它改做别的。危险命令总会询问，
<kbd>Ctrl</kbd>+<kbd>C</kbd> 随时暂停。

</td>
<td width="50%" valign="top">

<b>书 &nbsp;先读说明书</b><br>
Python、SWI-Prolog、JavaScript、TypeScript、Rust、C、C++ 和 R 的官方文档就放在你的电脑上，
agent 先查，再下判断。

</td>
</tr>
<tr>
<td width="50%" valign="top">

<b>网 &nbsp;上网查文档</b><br>
本地没有的（比如 MATLAB），它通过 MCP 向 Context7 查询最新的文档。

</td>
<td width="50%" valign="top">

<b>箱 &nbsp;在沙箱里工作</b><br>
加上 <code>--sandbox</code>，每条命令都在只看得到项目目录的 Docker 容器里执行。放手让它自己跑，也不用担心。

</td>
</tr>
<tr>
<td width="50%" valign="top">

<b>键 &nbsp;一个键，看全部</b><br>
<kbd>F1</kbd> 列出所有快捷键。<code>/model</code> 换模型，<code>/key</code> 保存并测试密钥，<code>/docs</code>
查看文档库。

</td>
<td width="50%" valign="top">

<b>钉 &nbsp;小而坦诚的修补</b><br>
先复现 bug，顺着它找到原因，用尽量少的改动补上，再跑测试。每一步都摆在屏幕上。

</td>
</tr>
</table>

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-%E5%9B%9E%E5%88%B0%E9%A1%B6%E9%83%A8-1e3a6e?style=flat-square" alt="回到顶部"></a></div>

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

在 `›` 提示符后输入 `/key` 保存 API 密钥，然后描述哪里坏了。想更新时，再运行一次安装程序。

<details>
<summary>更多启动方式</summary>

```bash
mend --sandbox          # 命令在只看得到当前目录的 Docker 容器里执行
mend -y                 # 执行命令前不再逐条询问（危险命令仍会问）
mend -t "pytest fails in tests/test_dates.py, fix it"
mend -m openai/gpt-5.4  # 本次使用另一个模型
```

[安装](docs-mend/start/install.zh.md)页说明了安装程序做了什么，以及如何手动安装。

</details>

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-%E5%9B%9E%E5%88%B0%E9%A1%B6%E9%83%A8-1e3a6e?style=flat-square" alt="回到顶部"></a></div>

## 文档

<table>
<tr>
<td width="50%" align="center"><img src="assets/readme/docs-home-light.png" alt="文档首页，瓷白主题"><br><sub>白昼的瓷</sub></td>
<td width="50%" align="center"><img src="assets/readme/docs-story-dark.png" alt="故事页，夜釉主题"><br><sub>夜釉，暖章与冷章交替</sub></td>
</tr>
</table>

文档在 [`docs-mend/`](docs-mend/) 里，中、英、法三语：安装、每一个快捷键、每一项能力、每一个配置项，以及那只碗的
故事。可以直接当 Markdown 阅读，也可以作为网站浏览：

```bash
~/.local/share/juci/venv/bin/pip install mkdocs-material mkdocs-static-i18n
~/.local/share/juci/venv/bin/mkdocs serve -f mkdocs.mend.yml
```

然后打开 <http://localhost:8000>，在右上角切换语言。

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-%E5%9B%9E%E5%88%B0%E9%A1%B6%E9%83%A8-1e3a6e?style=flat-square" alt="回到顶部"></a></div>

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

## 一起修好青莲

这只是第一个版本，我会不断改进它。也非常欢迎大家一起贡献：遇到问题请提 issue，有想补上的地方，欢迎提 pull request。
让我们一起修好青莲，甚至让它完好如初，如同出窑的那个清晨。

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-%E5%9B%9E%E5%88%B0%E9%A1%B6%E9%83%A8-1e3a6e?style=flat-square" alt="回到顶部"></a></div>

---

<div align="center"><sub>

锔瓷基于 [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)，原作者为 Kilian Lieret、Carlos E. Jimenez
及其他贡献者 · [MIT 许可证](LICENSE.md) · [原项目 README](UPSTREAM_README.md)

</sub></div>
