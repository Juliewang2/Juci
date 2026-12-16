#!/usr/bin/env bash
# Install Juci and its `mend` command. Run it again to update.
#   ./install.sh            ask whether to download the documentation library
#   ./install.sh --docs     download it without asking
#   ./install.sh --no-docs  skip it
# JUCI_HOME (default ~/.local/share/juci) and JUCI_BIN (default ~/.local/bin) choose where things go.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
home="${JUCI_HOME:-$HOME/.local/share/juci}"
bin="${JUCI_BIN:-$HOME/.local/bin}"
docs="${1:-ask}"

say() { printf '\033[38;2;43;76;126m%s\033[0m\n' "$*"; }
fail() { printf '\033[38;2;200;55;45m%s\033[0m\n' "$*" >&2; exit 1; }

say "补  Juci · installing from $repo"

python=""
for candidate in python3.13 python3.12 python3.11 python3.10 python3; do
    if command -v "$candidate" >/dev/null && "$candidate" -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
        python="$candidate"
        break
    fi
done
[ -n "$python" ] || fail "Python 3.10 or newer is needed. On Ubuntu: sudo apt install python3 python3-venv"
"$python" -c 'import venv, ensurepip' 2>/dev/null || fail "Python's venv module is missing. On Ubuntu: sudo apt install python3-venv"

say "1/3  Python environment in $home"
"$python" -m venv "$home/venv"
log="$home/install.log"
if ! { "$home/venv/bin/python" -m pip install --upgrade pip && "$home/venv/bin/python" -m pip install "$repo[miniplus]"; } >"$log" 2>&1; then
    tail -n 20 "$log" >&2
    fail "Installing the Python packages failed; the full log is in $log"
fi

say "2/3  the mend command in $bin"
mkdir -p "$bin"
ln -sf "$home/venv/bin/mend" "$bin/mend"

if [ "$docs" = ask ]; then
    if [ -t 0 ]; then
        read -r -p "3/3  Download the documentation library (about 84 MB)? [Y/n] " answer
        case "$answer" in [nN]*) docs=--no-docs ;; *) docs=--docs ;; esac
    else
        docs=--no-docs
    fi
fi
if [ "$docs" = --docs ]; then
    command -v git >/dev/null && command -v curl >/dev/null || fail "Downloading documentation needs git and curl."
    say "3/3  documentation library (a few minutes)"
    "$home/venv/bin/python" -m miniplus.knowledge.fetch python prolog javascript typescript rust c cpp r
else
    say "3/3  documentation library skipped (later: $home/venv/bin/python -m miniplus.knowledge.fetch python ...)"
fi

say ""
say "Done. Start Juci in a project folder with:  mend"
case ":$PATH:" in
    *":$bin:"*) ;;
    *) say "($bin is not on your PATH yet: open a new terminal, or add it to PATH, or run $bin/mend)" ;;
esac
