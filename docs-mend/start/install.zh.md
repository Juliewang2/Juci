# 安装

Juci 运行在 Linux 上。在 Windows 上它运行在 WSL 里，再配一个小小的快捷方式，就能从 PowerShell 直接启动。

## 安装程序

下载或克隆仓库，然后：

=== "Windows"

    双击 **`install.bat`**，或在终端里运行它。

    它会检查 WSL 是否就绪（没有的话，会告诉你运行 `wsl --install`），在 WSL 里装好 Juci，并生成
    `%LOCALAPPDATA%\Microsoft\WindowsApps\mend.cmd`，之后在任何新开的 PowerShell 或 cmd 窗口里都能输入 `mend`。

=== "Linux、macOS、WSL"

    ```bash
    ./install.sh            # 询问是否下载文档库
    ./install.sh --docs     # 直接下载
    ./install.sh --no-docs  # 跳过
    ```

两者做的是同样三件事：

1. 在 `~/.local/share/juci/venv` 建一个 Python 环境，把 Juci 装进去；
2. 把 `mend` 命令放进 `~/.local/bin`；
3. 按你的选择下载文档库（约 84 MB，几分钟）。

想更新时再运行一次。用 `JUCI_HOME` 和 `JUCI_BIN` 可以改变安装位置。

## 手动安装

下面几步就是安装程序做的事，一步一步来。

### 1. 获取代码，准备 Python 环境

需要 Python 3.10 或更新版本，以及 `git`。

```bash
git clone <你的 Juci 仓库地址> juci
cd juci
python3 -m venv ~/.local/share/juci/venv
~/.local/share/juci/venv/bin/pip install -e ".[miniplus]"
```

`miniplus` 这组可选依赖会装上两个包：`bm25s`（检索）和 `mcp`（在线文档）。

验证一下：

```bash
~/.local/share/juci/venv/bin/mend --help
```

### 2. 让 `mend` 能从 PowerShell 启动（Windows）

二选一；第二种在 `cmd` 里也能用。

=== "PowerShell 配置文件"

    把下面这一行加进 `$PROFILE.CurrentUserAllHosts` 指向的文件（没有就新建）：

    ```powershell
    function mend { wsl.exe --cd "$((Get-Location).ProviderPath)" -e /home/<你>/.local/share/juci/venv/bin/mend @args }
    ```

=== "PATH 上的 .cmd 文件"

    保存为 `%LOCALAPPDATA%\Microsoft\WindowsApps\mend.cmd`：

    ```bat
    @wsl.exe --cd "%CD%" -e /home/<你>/.local/share/juci/venv/bin/mend %*
    ```

新开一个 PowerShell 窗口，输入 `mend`。Juci 在你启动它的那个目录里工作：Windows 目录 `E:\project` 在 WSL 里
就是 `/mnt/e/project`。

### 3. 下载文档库（可选）

```bash
cd juci
~/.local/share/juci/venv/bin/python -m miniplus.knowledge.fetch python prolog javascript typescript rust c cpp r
```

这会把约 84 MB 的官方文档放进 `~/.config/mend/docs`。以后再运行一次即可更新。详见[文档库](../capabilities/knowledge-base.md)。

!!! tip "下一步"
    [第一次修补](first-mend.md)：设置 API 密钥，修一个 bug。
