---
hide:
  - navigation
  - toc
---

<div class="mend-hero" markdown>
![Juci 印章](assets/seal.svg)
<div markdown>
# 锔瓷 Juci
<p class="mend-slogan">破而不弃，补而不掩。</p>
<p class="mend-inscription">器有裂，不弃。<br>循其纹，钉其隙，<br>注水以验，复归于案。</p>
</div>
</div>

<div class="grid cards mend-four" markdown>

-   :material-download-outline: **开始**

    ---

    安装 Juci，设置密钥，修好第一个 bug。

    [:octicons-arrow-right-24: 安装](start/install.md)

-   :material-keyboard-outline: **快捷键与命令**

    ---

    所有按键和斜杠命令，一张表看全。在 Juci 里按 ++f1++ 也能随时调出。

    [:octicons-arrow-right-24: 快捷键](use/shortcuts.md)

-   :material-bookshelf: **文档库**

    ---

    八种语言的官方文档就放在你的电脑上，agent 先查，再动手。

    [:octicons-arrow-right-24: 文档库](capabilities/knowledge-base.md)

-   :material-tune-variant: **配置**

    ---

    哪些功能开着、怎样增减，以及每一个配置项。

    [:octicons-arrow-right-24: 配置](configure/index.md)

</div>

## 碗与锔匠

<div class="mend-prologue" markdown>
碗碎了，匠人不藏其伤。<br>
顺着裂纹，一枚枚锔钉横过；<br>
再注满清水。

不渗，便重回案上——裂痕仍在，<br>
成了它的来历。

**Juci** 这样对待代码。
</div>

Juci 是一个在终端里工作的编程 agent。它先读懂裂缝，再让它重新裂一次以确认，用尽量少的改动补上，最后跑一遍测试。
每一步你都看得见。[读它的故事](story.md)。

```mermaid
flowchart LR
    A[观察<br/>读懂报错] --> B[复现<br/>让它再裂一次]
    B --> C[定位<br/>找到裂缝]
    C --> D[理解<br/>为什么会裂]
    D --> E[修补<br/>小而准的改动]
    E --> F[验证<br/>注水验漏]
    F -- 仍漏 --> C
```

## 它能做什么

| 你想要 | Juci 用的是 | 阅读 |
|---|---|---|
| 修一个 bug 或一个失败的测试 | agent 主循环，每条命令执行前征得你同意 | [第一次修补](start/first-mend.md) |
| 查一门语言的语法或某个 API | 本地文档库 | [文档库](capabilities/knowledge-base.md) |
| 查一个本地没有文档的库 | 通过 MCP（Context7）在线查文档 | [在线文档](capabilities/online-docs.md) |
| 在大型 Python 代码库里穿行 | `find_def`、`find_refs`、`view`、`py_outline` | [代码导航](capabilities/navigation.md) |
| 让长会话不失控、不昂贵 | 长输出落盘、上下文压缩 | [长输出与长会话](capabilities/context.md) |

## 一行启动

=== "PowerShell"

    ```powershell
    cd E:\path\to\your\project
    mend
    ```

=== "WSL / Linux"

    ```bash
    cd ~/your/project
    mend
    ```

然后在 `›` 后面描述哪里坏了。

---

Juci 基于 [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)（MIT 许可证）。
