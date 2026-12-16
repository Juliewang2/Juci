"""Read the repository out of the environment and split Python files into function / class / module chunks."""

import ast
import base64
import io
import re
import tarfile
from dataclasses import dataclass

from miniplus.hooks.builtin import TEST_FILE

MAX_CHUNK_CHARS = 4_000
EXPORT = "find . -name '*.py' -not -path './.git/*' -size -1000k | tar -czf - -T - 2>/dev/null | base64 -w0"


@dataclass
class Chunk:
    path: str
    symbol: str
    """`Class.method`, `function`, `Class` or `<module>`."""
    start: int
    end: int
    signature: str
    text: str


def read_repo(env, include_tests: bool = False) -> dict[str, str]:
    """Python sources in the environment's working directory (at base_commit for SWE-bench), as {path: text}."""
    output = env.execute({"command": EXPORT}, timeout=300)["output"]
    files = {}
    with tarfile.open(fileobj=io.BytesIO(base64.b64decode(output)), mode="r:gz") as tar:
        for member in tar.getmembers():
            path = member.name.removeprefix("./")
            if member.isfile() and (include_tests or not TEST_FILE.search(path)):
                files[path] = tar.extractfile(member).read().decode("utf-8", errors="replace")
    return files


def signature(node: ast.AST) -> str:
    if isinstance(node, ast.ClassDef):
        bases = ", ".join(ast.unparse(b) for b in node.bases)
        return f"class {node.name}({bases})" if bases else f"class {node.name}"
    prefix = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
    return f"{prefix} {node.name}({ast.unparse(node.args)})"


def chunk_file(path: str, source: str) -> list[Chunk]:
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return []
    lines = source.splitlines()
    chunks, covered = [], set()

    def add(node, symbol, text=None):
        covered.update(range(node.lineno, node.end_lineno + 1))
        body = text or "\n".join(lines[node.lineno - 1 : node.end_lineno])
        chunks.append(Chunk(path, symbol, node.lineno, node.end_lineno, signature(node), body[:MAX_CHUNK_CHARS]))

    defs = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            methods = [n for n in node.body if isinstance(n, defs)]
            outline = [signature(node), f'    """{ast.get_docstring(node) or ""}"""']
            outline += [f"    {signature(m)}" for m in methods]
            outline += [f"    {lines[n.lineno - 1].strip()}" for n in node.body if isinstance(n, ast.Assign)]
            add(node, node.name, "\n".join(outline))
            for m in methods:
                add(m, f"{node.name}.{m.name}")
        elif isinstance(node, defs):
            add(node, node.name)
    rest = [line for i, line in enumerate(lines, 1) if i not in covered and line.strip()]
    if rest:
        chunks.append(Chunk(path, "<module>", 1, len(lines), "", "\n".join(rest)[:MAX_CHUNK_CHARS]))
    return chunks


def split_words(text: str) -> list[str]:
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", re.sub(r"[^A-Za-z0-9]+", " ", text)).lower().split()
    return [w for w in words if len(w) > 1 and not w.isdigit()]
