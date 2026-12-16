# Install

Juci runs on Linux. On Windows it runs inside WSL, and a small shortcut lets you start it from PowerShell.

## The installer

Download or clone the repository, then:

=== "Windows"

    Double-click **`install.bat`**, or run it in a terminal.

    It checks that WSL is ready (if not, it tells you to run `wsl --install`), installs Juci inside WSL, and creates
    `%LOCALAPPDATA%\Microsoft\WindowsApps\mend.cmd`, so `mend` works in any new PowerShell or cmd window.

=== "Linux, macOS, WSL"

    ```bash
    ./install.sh            # asks about the documentation library
    ./install.sh --docs     # downloads it without asking
    ./install.sh --no-docs  # skips it
    ```

Both do the same three things:

1. create a Python environment in `~/.local/share/juci/venv` and install Juci into it;
2. put the `mend` command in `~/.local/bin`;
3. download the documentation library, if you want it (about 84 MB, a few minutes).

Run the installer again to update. `JUCI_HOME` and `JUCI_BIN` change where things go.

## By hand

The steps below do what the installer does, one at a time.

### 1. Get the code and a Python environment

You need Python 3.10 or newer and `git`.

```bash
git clone <your Juci repository> juci
cd juci
python3 -m venv ~/.local/share/juci/venv
~/.local/share/juci/venv/bin/pip install -e ".[miniplus]"
```

The `miniplus` extra adds the two packages the optional features use: `bm25s` (search) and `mcp` (online docs).

Check it:

```bash
~/.local/share/juci/venv/bin/mend --help
```

### 2. Make `mend` start from PowerShell (Windows)

Pick one; the second also works in `cmd`.

=== "PowerShell profile"

    Add this line to the file named by `$PROFILE.CurrentUserAllHosts` (create it if needed):

    ```powershell
    function mend { wsl.exe --cd "$((Get-Location).ProviderPath)" -e /home/<you>/.local/share/juci/venv/bin/mend @args }
    ```

=== "A .cmd file on PATH"

    Save as `%LOCALAPPDATA%\Microsoft\WindowsApps\mend.cmd`:

    ```bat
    @wsl.exe --cd "%CD%" -e /home/<you>/.local/share/juci/venv/bin/mend %*
    ```

Open a new PowerShell window and type `mend`. Juci works in the folder you start it from: a Windows folder like
`E:\project` is seen inside WSL as `/mnt/e/project`.

### 3. Download the documentation library (optional)

```bash
cd juci
~/.local/share/juci/venv/bin/python -m miniplus.knowledge.fetch python prolog javascript typescript rust c cpp r
```

This puts about 84 MB of official documentation in `~/.config/mend/docs`. Run it again later to update.
See [Documentation library](../capabilities/knowledge-base.md).

!!! tip "Next"
    [Your first mend](first-mend.md): set your API key and fix a bug.
