"""Rule-based issue parsing (no model calls): paths, symbols, traceback frames, error types, search queries."""

import builtins
import re
from collections import Counter
from dataclasses import dataclass, field

FILE_EXTS = "py|pyi|rst|txt|html|js|css|cfg|toml|ini|json|ya?ml|po|jinja2?|tex|sty"
PATH = re.compile(rf"(?<![\w/.-])((?:[\w.-]+/)*[\w.-]+\.(?:{FILE_EXTS}))\b")
FRAME = re.compile(r'File "([^"]+)", line (\d+), in (\S+)')
ERROR = re.compile(r"\b([A-Z]\w*(?:Error|Exception|Warning))\b")
BACKTICK = re.compile(r"`+([^`\n]+?)`+")
DOTTED = re.compile(r"\b([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+)\b")
CAMEL = re.compile(r"\b([A-Z][a-z0-9]+(?:[A-Z][a-z0-9]*)+)\b")
IDENT = re.compile(r"^[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*$")
CALL = re.compile(r"\b([A-Za-z_][\w.]*)\(")
URL = re.compile(r"https?://\S+")
BLOB_PATH = re.compile(r"/(?:blob|tree)/[^/\s]+/([^\s#?)\]>]+)")
DIRECTIVE = re.compile(r"^\s*\.\. (?:[\w-]+:)?([a-z][\w-]*)::", re.M)
STOPWORDS = set(
    "a an and are as at be been but by can could did do does for from had has have how i if in into is it its may "
    "me my no not of on or our should so some such than that the their then there these this to too use used using "
    "was we were what when where which while who why will with would you your also just like get set new one two "
    "issue bug error problem expected actual behavior behaviour example following code case work works working "
    "py file line usr lib site packages traceback most recent call last return init self none true false".split()
)
NOT_SYMBOLS = {
    "Django",
    "Python",
    "GitHub",
    "JavaScript",
    "TypeScript",
    "PyPI",
    "MacOS",
    "PostgreSQL",
    "MySQL",
    "SQLite",
}


@dataclass
class IssueInfo:
    paths: list[str] = field(default_factory=list)
    frames: list[tuple[str, int, str]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    symbols: list[str] = field(default_factory=list)
    """Most promising first: dotted names and code spans, then CamelCase names by frequency."""
    modules: list[str] = field(default_factory=list)
    strings: list[str] = field(default_factory=list)
    """Names that may only appear as string literals in code (rst directives, config values, registrations)."""


def split_identifier(name: str) -> list[str]:
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name.replace(".", " ").replace("_", " ")).lower().split()
    return [w for w in words if len(w) > 1]


def parse_issue(text: str) -> IssueInfo:
    url_paths = [m for url in URL.findall(text) for m in BLOB_PATH.findall(url)]
    text = URL.sub(" ", text)
    frames = [(path, int(line), func) for path, line, func in FRAME.findall(text)]
    frame_paths = {f[0] for f in frames}
    paths = list(
        dict.fromkeys([*url_paths, *(p for p in PATH.findall(text) if p not in frame_paths and not p[0].isdigit())])
    )
    spans = [s.strip() for s in BACKTICK.findall(text)]
    code = [m for s in spans for m in [*CALL.findall(s), s] if IDENT.match(m)] + CALL.findall(text)
    dotted = [d for d in DOTTED.findall(text) if not PATH.fullmatch(d) and not re.fullmatch(r"[\d.]+", d)]
    modules = [d for d in dotted if d.count(".") >= 2 and d.split(".")[0].islower()]
    ranked = Counter()
    for d in [*code, *dotted]:
        parts = d.split(".")
        candidate = ".".join(parts[-2:]) if len(parts) > 1 and parts[-2][:1].isupper() else parts[-1]
        ranked[candidate] += 3
    for name in CAMEL.findall(text):
        ranked[name] += 1
    methods = {s.split(".")[1] for s in ranked if "." in s}
    symbols = [
        s
        for s, _ in ranked.most_common()
        if s not in NOT_SYMBOLS and s not in methods and not hasattr(builtins, s)
        if s.lower() not in STOPWORDS and len(s) > 2 and ("_" in s or "." in s or not s.islower())
    ]
    return IssueInfo(
        paths=paths,
        frames=frames,
        errors=list(dict.fromkeys(ERROR.findall(text))),
        symbols=symbols,
        modules=list(dict.fromkeys(modules)),
        strings=list(dict.fromkeys([*DIRECTIVE.findall(text), *(s for s in symbols if "_" in s and "." not in s)])),
    )


def queries(text: str, info: IssueInfo | None = None) -> dict[str, list[str] | str]:
    """Three query types for retrieval: keywords (BM25), natural language (vector search), symbols (exact match)."""
    info = info or parse_issue(text)
    words = [w for token in re.findall(r"[A-Za-z_][\w.]*", text) for w in split_identifier(token)]
    keywords = [w for w, _ in Counter(w for w in words if w not in STOPWORDS).most_common(30)]
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n\s*\n", BACKTICK.sub(r"\1", text)) if s.strip()]
    natural = " ".join([*sentences[:2], *info.errors[:2]])[:500]
    return {"keywords": keywords, "natural": natural, "symbols": info.symbols[:10]}
