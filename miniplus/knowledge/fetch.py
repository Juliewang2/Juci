"""Download official documentation into the knowledge base, converted to Markdown / text.

python -m miniplus.knowledge.fetch python prolog javascript typescript rust c cpp r   (no names: list sources)

Runs on your machine (git, curl), not inside the agent. Re-running a source replaces its folder.
"""

import html
import re
import shutil
import subprocess
import tempfile
import zipfile
from html.parser import HTMLParser
from pathlib import Path

import typer

from miniplus.knowledge.config import DocsConfig

app = typer.Typer(add_completion=False)


def sh(*args: str, cwd: Path | None = None):
    subprocess.run(args, cwd=cwd, check=True)


def sparse_clone(repo: str, paths: list[str], dest: Path) -> Path:
    sh("git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", f"https://github.com/{repo}", str(dest))
    sh("git", "-C", str(dest), "sparse-checkout", "set", *paths)
    return dest


def download(url: str, dest: Path) -> Path:
    sh("curl", "-sSfL", "-o", str(dest), url)
    return dest


def copy_tree(src: Path, out: Path, suffixes: set[str], convert=None, rename=None):
    for f in sorted(src.rglob("*")):
        if f.is_file() and f.suffix.lower() in suffixes:
            target = out / (rename(f.relative_to(src)) if rename else f.relative_to(src))
            target.parent.mkdir(parents=True, exist_ok=True)
            text = f.read_text(errors="replace")
            target.write_text(convert(text) if convert else text)


# ---- converters ----

_TEX_HEADINGS = {"chapter": "#", "section": "##", "subsection": "###", "subsubsection": "####"}


def tex_to_md(text: str) -> str:
    """SWI-Prolog manual sources (.plx): LaTeX with \\predicate{name}{arity}{args} per predicate."""
    text = re.sub(r"\\begin\{code\}(.*?)\\end\{code\}", lambda m: f"\n```prolog{m.group(1)}```\n", text, flags=re.S)
    text = re.sub(r"\\begin\{pre\}(.*?)\\end\{pre\}", lambda m: f"\n```{m.group(1)}```\n", text, flags=re.S)
    text = re.sub(
        r"^\\(chapter|section|subsection|subsubsection)\*?\{(.+?)\}.*$",
        lambda m: f"{_TEX_HEADINGS[m.group(1)]} {m.group(2)}",
        text,
        flags=re.M,
    )
    text = re.sub(
        r"\\(?:predicate|function|directive|prefixop|infixop|dcg)(?:\[[^\]]*\])?\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}",
        lambda m: f"\n##### {m.group(1)}/{m.group(2)}" + (f"({m.group(3)})" if m.group(3) else "") + "\n",
        text,
    )
    text = re.sub(r"\\(?:arg|const|term|file|exam|op|functor|var|atom|pred|code|type)\{([^}]*)\}", r"`\1`", text)
    text = re.sub(r"\\(?:emph|bf|it|tt|jargon|idx|index)\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\(?:label|cite|secref|ref|begin|end|item|newcommand)\{[^}]*\}|\\item", "", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", "", text)
    unbrace = lambda s: re.sub(r"\{([^{}\n]*)\}", r"\1", re.sub(r"\{([^{}\n]*)\}", r"\1", s))  # noqa: E731
    return "```".join(part if i % 2 else unbrace(part) for i, part in enumerate(text.split("```")))  # code kept


_TEXI_HEADINGS = {
    "chapter": "#", "unnumbered": "#", "appendix": "#", "section": "##", "unnumberedsec": "##",
    "appendixsec": "##", "subsection": "###", "unnumberedsubsec": "###", "subsubsection": "####",
}  # fmt: skip


def texi_to_md(text: str) -> str:
    """R manuals (.texi)."""
    text = re.sub(r"^@example\n(.*?)^@end example", lambda m: f"```r\n{m.group(1)}```", text, flags=re.S | re.M)
    text = re.sub(r"^@(\w+) (.+)$", lambda m: f"{_TEXI_HEADINGS[m.group(1)]} {m.group(2)}" if m.group(1) in _TEXI_HEADINGS
                  else ("" if m.group(1) in ("node", "cindex", "findex", "vindex", "kindex", "set", "anchor", "menu") else m.group(0)),
                  text, flags=re.M)  # fmt: skip
    text = re.sub(r"@(?:code|samp|kbd|command|env|file|var|option)\{([^}]*)\}", r"`\1`", text)
    text = re.sub(r"@\w+\{([^}]*)\}", r"\1", text)
    return re.sub(r"^@\w+.*$", "", text, flags=re.M).replace("@@", "@").replace("@{", "{").replace("@}", "}")


_RD_SECTIONS = {
    "description": "Description", "usage": "Usage", "arguments": "Arguments", "details": "Details",
    "value": "Value", "note": "Note", "seealso": "See Also", "examples": "Examples", "format": "Format",
}  # fmt: skip


def rd_to_md(text: str) -> str:
    """R help pages (.Rd): one page per function or topic."""
    names = re.findall(r"^\\(?:name|alias)\{([^}]*)\}", text, flags=re.M)
    title = re.search(r"^\\title\{(.*?)\}\s*$", text, flags=re.M | re.S)
    head = f"# {', '.join(dict.fromkeys(names))}: {title.group(1).strip() if title else ''}\n"
    text = re.sub(r"^%.*$|^\\(?:name|alias|title|keyword|concept|docType|encoding)\{.*\}\s*$", "", text, flags=re.M)
    text = re.sub(r"^\\(\w+)\{", lambda m: f"## {_RD_SECTIONS[m.group(1)]}\n" if m.group(1) in _RD_SECTIONS else m.group(0),
                  text, flags=re.M)  # fmt: skip
    text = re.sub(r"\\section\{([^}]*)\}\{", r"## \1\n", text)
    text = re.sub(r"\\item\{([^}]*)\}\{", r"- \1: ", text)
    text = re.sub(r"\\(?:code|sQuote|dQuote|samp|file|env|option|var)\{([^{}]*)\}", r"`\1`", text)
    text = re.sub(
        r"\\(?:link|linkS4class|emph|strong|bold|pkg|dfn|acronym|url)(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", text
    )
    text = re.sub(r"\\(?:dontrun|donttest|dontshow|method|S4method|S3method)", "", text)
    text = re.sub(r"\\(?:dots|ldots)\b(?:\{\})?", "...", text)
    text = re.sub(r"\\[a-zA-Z]+", "", text).replace("\\%", "%")
    prose, examples = (text.split("## Examples", 1) + [""])[:2]  # braces in examples are R code
    prose = re.sub(r"\}+[ \t]*$", "", re.sub(r"\{([^{}\n]*)\}", r"\1", prose), flags=re.M)
    text = prose + ("## Examples" + examples if examples else "")
    return head + re.sub(r"\n{3,}", "\n\n", re.sub(r"(?m)^\s*\}\s*$", "", text))


class _HtmlToMd(HTMLParser):
    SKIP = {"script", "style", "nav", "head"}
    # site chrome on cppreference pages: navigation bar, breadcrumbs, table of contents, footer
    SKIP_MARKS = ("t-navbar", "siteSub", "contentSub", "toc", "printfooter", "catlinks", "editsection", "footer")
    VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "col", "area", "base", "source"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.pre = [], 0, False
        self.depth, self.skip_from = 0, None

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.depth += 1
            marks = " ".join(v or "" for k, v in attrs if k in ("class", "id"))
            if self.skip_from is None and any(m in marks.split() for m in self.SKIP_MARKS):
                self.skip_from = self.depth
        if self.skip_from is not None:
            return
        if tag in self.SKIP:
            self.skip += 1
        elif m := re.fullmatch(r"h([1-6])", tag):
            self.out.append("\n\n" + "#" * int(m.group(1)) + " ")
        elif tag == "pre":
            self.pre = True
            self.out.append("\n```\n")
        elif tag in ("p", "div", "br", "tr", "li", "dt", "dd", "table"):
            self.out.append("\n")
        elif tag == "td":
            self.out.append(" | ")

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        self.depth -= 1
        if self.skip_from is not None:
            if self.depth < self.skip_from:
                self.skip_from = None
            return
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif re.fullmatch(r"h[1-6]", tag):
            self.out.append("\n")
        elif tag == "pre":
            self.pre = False
            self.out.append("\n```\n")

    def handle_data(self, data):
        if not self.skip and self.skip_from is None:
            self.out.append(data if self.pre else re.sub(r"\s+", " ", data))


def html_to_md(text: str) -> str:
    parser = _HtmlToMd()
    parser.feed(text)
    md = "".join(parser.out)
    md = re.sub(r"^(#+) +(.*?)\s*\n", lambda m: f"{m.group(1)} {m.group(2).strip()}\n", md, flags=re.M)
    return html.unescape(re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", md)).strip() + "\n"


# ---- sources: name -> fetch(tmp dir, output dir) ----


def python_docs(tmp: Path, out: Path):
    page = subprocess.run(["curl", "-sSfL", "https://docs.python.org/3/download.html"], capture_output=True, text=True)
    name = re.search(r"archives/(python-[\d.]+-docs-text)\.zip", page.stdout).group(1)
    zipfile.ZipFile(download(f"https://docs.python.org/3/archives/{name}.zip", tmp / "py.zip")).extractall(tmp)
    copy_tree(tmp / name, out, {".txt"})


def prolog_docs(tmp: Path, out: Path):
    repo = sparse_clone("swi-prolog/swipl-devel", ["man"], tmp / "swipl")
    copy_tree(repo / "man", out, {".plx"}, tex_to_md, lambda p: p.with_suffix(".md"))


def javascript_docs(tmp: Path, out: Path):
    repo = sparse_clone("mdn/content", ["files/en-us/web/javascript"], tmp / "mdn")
    copy_tree(repo / "files/en-us/web/javascript", out, {".md"})


def typescript_docs(tmp: Path, out: Path):
    repo = sparse_clone("microsoft/TypeScript-Website", ["packages/documentation/copy/en"], tmp / "ts")
    copy_tree(repo / "packages/documentation/copy/en", out, {".md"})


def rust_docs(tmp: Path, out: Path):
    for repo, name in [
        ("rust-lang/book", "book"),
        ("rust-lang/rust-by-example", "by-example"),
        ("rust-lang/reference", "reference"),
    ]:
        copy_tree(sparse_clone(repo, ["src"], tmp / name) / "src", out / name, {".md"})


def _cppreference(tmp: Path) -> Path:
    if not (root := tmp / "cppreference").exists():
        url = "https://github.com/PeterFeicht/cppreference-doc/releases/download/v20250209/html-book-20250209.zip"
        root.mkdir()
        zipfile.ZipFile(download(url, tmp / "cppref.zip")).extractall(root)
    return next(p for p in root.rglob("en") if (p / "cpp").is_dir())


def c_docs(tmp: Path, out: Path):
    copy_tree(_cppreference(tmp) / "c", out, {".html"}, html_to_md, lambda p: p.with_suffix(".md"))


def cpp_docs(tmp: Path, out: Path):
    copy_tree(_cppreference(tmp) / "cpp", out, {".html"}, html_to_md, lambda p: p.with_suffix(".md"))


R_PACKAGES = ["base", "stats", "utils", "graphics", "grDevices", "methods"]


def r_docs(tmp: Path, out: Path):
    repo = sparse_clone("wch/r-source", ["doc/manual", *(f"src/library/{p}/man" for p in R_PACKAGES)], tmp / "r")
    copy_tree(repo / "doc/manual", out / "manuals", {".texi"}, texi_to_md, lambda p: p.with_suffix(".md"))
    for package in R_PACKAGES:
        copy_tree(repo / f"src/library/{package}/man", out / package, {".rd"}, rd_to_md, lambda p: p.with_suffix(".md"))


SOURCES = {
    "python": (python_docs, "docs.python.org plain-text docs (latest 3.x)"),
    "prolog": (prolog_docs, "SWI-Prolog reference manual (swipl-devel/man)"),
    "javascript": (javascript_docs, "MDN JavaScript reference and guide"),
    "typescript": (typescript_docs, "TypeScript handbook and reference"),
    "rust": (rust_docs, "The Rust Book, Rust by Example, The Rust Reference"),
    "c": (c_docs, "cppreference.com C reference (offline book, 2025-02)"),
    "cpp": (cpp_docs, "cppreference.com C++ reference (offline book, 2025-02)"),
    "r": (r_docs, "R manuals: An Introduction to R, R Language Definition, ..."),
}


@app.command()
def main(names: list[str] = typer.Argument(None), docs_dir: str = DocsConfig().dir):
    if not names:
        for name, (_, about) in SOURCES.items():
            print(f"{name:12} {about}")
        return
    if unknown := [n for n in names if n not in SOURCES]:
        raise typer.BadParameter(f"unknown: {', '.join(unknown)} (known: {', '.join(SOURCES)})")
    root = Path(docs_dir).expanduser()
    with tempfile.TemporaryDirectory() as tmp:
        for name in names:
            out = root / name
            shutil.rmtree(out, ignore_errors=True)
            print(f"{name}: downloading ...", flush=True)
            SOURCES[name][0](Path(tmp), out)
            files = [f for f in out.rglob("*") if f.is_file()]
            print(f"{name}: {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.1f} MB -> {out}")


if __name__ == "__main__":
    app()
