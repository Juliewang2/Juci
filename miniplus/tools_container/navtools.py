"""Code navigation commands installed into the task environment. Stdlib only, must run on Python 3.6.

view <file> [start [end]]     numbered lines
py_outline <file>             classes and functions with signatures
find_def <symbol> [path]      definitions of a name or Class.method
find_refs <symbol> [path]     uses of an identifier (code only, no comments or strings)
"""

import ast
import io
import os
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", "build", "dist", ".tox", ".eggs", "venv", ".venv"}
MAX_RESULTS = 100
MAX_VIEW_LINES = 300
out = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")


def read_lines(path):
    with open(path, "rb") as f:
        return f.read().decode("utf-8", errors="replace").splitlines()


def parse(path):
    with open(path, "rb") as f:
        source = f.read()
    try:
        return ast.parse(source, path)
    except (SyntaxError, ValueError):
        return None


def py_files(root, needle):
    if Path(root).is_file():
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.endswith(".egg-info"))
        for name in sorted(filenames):
            path = str(Path(dirpath) / name)
            if name.endswith(".py"):
                with open(path, "rb") as f:
                    if needle.encode() in f.read():
                        yield os.path.relpath(path)


def signature(node):
    a = node.args
    positional = list(a.args)
    defaults = [None] * (len(positional) - len(a.defaults)) + list(a.defaults)
    parts = [arg.arg + ("=..." if d is not None else "") for arg, d in zip(positional, defaults)]
    if a.vararg:
        parts.append("*" + a.vararg.arg)
    elif a.kwonlyargs:
        parts.append("*")
    parts += [arg.arg + ("=..." if d is not None else "") for arg, d in zip(a.kwonlyargs, a.kw_defaults)]
    if a.kwarg:
        parts.append("**" + a.kwarg.arg)
    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    return "{} {}({})".format(prefix, node.name, ", ".join(parts))


def describe(node):
    if isinstance(node, ast.ClassDef):
        bases = [dotted(b) if isinstance(b, (ast.Name, ast.Attribute)) else "..." for b in node.bases]
        return "class {}{}".format(node.name, "({})".format(", ".join(bases)) if bases else "")
    return signature(node)


def dotted(node):
    if isinstance(node, ast.Attribute):
        return dotted(node.value) + "." + node.attr
    return getattr(node, "id", "?")


DEFS = (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)


def walk_lines(node, line=0):
    """All nodes with their line; nodes without one (alias, keyword before 3.9/3.10) get their parent's."""
    line = getattr(node, "lineno", line)
    yield node, line
    for child in ast.iter_child_nodes(node):
        yield from walk_lines(child, line)


def walk_defs(node, scope=()):
    for child in ast.iter_child_nodes(node):
        if isinstance(child, DEFS):
            yield scope, child
            yield from walk_defs(child, scope + (child.name,))
        elif not isinstance(child, ast.Lambda):
            yield from walk_defs(child, scope)


def view(path, start="1", end=None):
    lines = read_lines(path)
    start = max(int(start), 1)
    end = min(int(end) if end else start + MAX_VIEW_LINES - 1, len(lines), start + MAX_VIEW_LINES - 1)
    for i in range(start, end + 1):
        out.write(f"{i:6d}  {lines[i - 1]}\n")
    if end < len(lines):
        out.write(f"[{end - start + 1} of {len(lines)} lines shown; use view {path} {end + 1} <end> for more]\n")


def py_outline(path):
    tree = parse(path)
    if tree is None:
        sys.exit(f"cannot parse {path}")
    for scope, node in walk_defs(tree):
        out.write(f"{node.lineno:5d}  {'    ' * len(scope)}{describe(node)}\n")


def find_def(symbol, root="."):
    *outer, name = symbol.split(".")
    n = 0
    for path in py_files(root, name):
        tree = parse(path)
        if tree is None:
            continue
        hits = [
            (s, d) for s, d in walk_defs(tree) if d.name == name and list(s[-len(outer) :] if outer else []) == outer
        ]
        if not outer:
            hits += [((), t) for t in tree.body if isinstance(t, ast.Assign) and name in [dotted(x) for x in t.targets]]
        for scope, node in hits:
            what = describe(node) if isinstance(node, DEFS) else f"{name} = ..."
            where = f"  [in {'.'.join(scope)}]" if scope else ""
            out.write(f"{path}:{node.lineno}: {what}{where}\n")
            n += 1
    if not n:
        sys.exit(f"no definition of {symbol} found")


def find_refs(symbol, root="."):
    name = symbol.split(".")[-1]
    hits = []
    for path in py_files(root, name):
        tree = parse(path)
        if tree is None:
            continue
        lines = set()
        for node, line in walk_lines(tree):
            if (
                (isinstance(node, ast.Name) and node.id == name)
                or (isinstance(node, ast.Attribute) and node.attr == name)
                or (isinstance(node, ast.alias) and name in (node.name.split(".")[-1], node.asname))
                or (isinstance(node, ast.arg) and node.arg == name)
                or (isinstance(node, ast.keyword) and node.arg == name)
                or (isinstance(node, DEFS) and node.name == name)
            ):
                lines.add(line)
        source = read_lines(path)
        hits += [(path, i, source[i - 1].strip()) for i in sorted(lines)]
    for path, i, text in hits[:MAX_RESULTS]:
        out.write(f"{path}:{i}: {text}\n")
    if len(hits) > MAX_RESULTS:
        out.write(f"[{len(hits) - MAX_RESULTS} more results; narrow the search with a path argument]\n")
    if not hits:
        sys.exit(f"no references to {symbol} found")


COMMANDS = {
    "view": (view, 1, 3),
    "py_outline": (py_outline, 1, 1),
    "find_def": (find_def, 1, 2),
    "find_refs": (find_refs, 1, 2),
}

if __name__ == "__main__":
    func, lo, hi = COMMANDS[sys.argv[1]]
    if not lo <= len(sys.argv) - 2 <= hi:
        sys.exit(__doc__)
    try:
        func(*sys.argv[2:])
    except (OSError, ValueError) as e:
        sys.exit(f"{sys.argv[1]}: {e}")
    finally:
        out.flush()
