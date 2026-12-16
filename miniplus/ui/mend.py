"""Mend: look, copy and classifiers for the terminal UI. No agent logic here."""

import random
import re
import sys
from datetime import datetime

from prompt_toolkit.application import run_in_terminal
from prompt_toolkit.key_binding import KeyBindings
from rich.console import Console
from rich.table import Table
from rich.text import Text

VERMILION, GOLD, CELADON, INK, DIM = "#E34234", "#D4A017", "#7FB3A0", "#E8E4DA", "grey50"
NAME, SLOGAN = "Juci", "Broken? Don't toss it. Mend it."
SPINNER, SPINNER_ASCII = ["◇", "◈", "◆", "◈"], ["-", "\\", "|", "/"]
PHASES = ["Observe", "Reproduce", "Locate", "Understand", "Mend", "Verify"]

STATUS = {
    "Observe": ["Looking at what broke…", "Reading the error…", "Checking the logs…", "Getting the full picture…",
                "Something's off…"],
    "Reproduce": ["Following the steps…", "Making it break again…", "One more try…"],
    "Locate": ["Finding the crack…", "Following the trail…", "Line by line…", "Narrowing it down…"],
    "Understand": ["Why did it crack?", "Digging deeper…", "Was it a recent change?"],
    "Mend": ["Mending…", "Sealing the crack…", "Careful now…", "One fix at a time…"],
    "Verify": ["Running tests…", "Any leaks?", "Double-checking…"],
}  # fmt: skip
MOMENTS = {
    "reproduced": "Got it to crack!",
    "located": "Found it, right here.",
    "understood": "Ah, that's why.",
    "tests_pass": "No leaks ✓",
    "verified": "All good ✓",
}
RESULT = {
    "success": ["Mended. No leaks.", "Done. Good as new.", "Stronger than before."],
    "retry": ["Not quite. Trying again."],
    "no_repro": ["I can't make it crack. How do you trigger it?"],
    "tool_error": ["A tool slipped. Retrying."],
    "needs_human": ["This crack runs deep. Can you take a look?"],
    "risky": ["This change is risky. Go ahead?"],
    "paused": ["Paused here. Pick up anytime."],
    "not_a_bug": ["That's not a crack. It's part of the design."],
}


def unicode_ok() -> bool:
    return "utf" in (sys.stdout.encoding or "").lower()


def say(kind: str) -> str:
    return random.choice(RESULT[kind])


def status_word(phase: str) -> str:
    return random.choice(STATUS[phase])


def greeting(hour: int | None = None) -> str:
    hour = datetime.now().hour if hour is None else hour
    if 5 <= hour < 12:
        return "Good morning. Fresh eyes find cracks faster."
    if 12 <= hour < 18:
        return "Good afternoon. What needs mending?"
    if 18 <= hour < 23:
        return "Good evening. What's broken?"
    return "Still up? The crack will still be there tomorrow."


def seal(ascii_only: bool = False) -> Text:
    return Text(" M " if ascii_only else " 补 ", style=f"bold {INK} on {VERMILION}")


# Bottle states follow the mending: a crack, then staples across it, then water poured in to check for leaks.
_BOTTLE = {
    "crack": ["  ╭─╮  ", " ╭╯ ╰╮ ", " │ ╱ │ ", " │╱  │ ", " ╰───╯ "],
    "staple": ["  ╭─╮  ", " ╭╯ ╰╮ ", " │ ┼ │ ", " │┼  │ ", " ╰───╯ "],
    "full": ["  ╭─╮  ", " ╭╯ ╰╮ ", " │≈≈≈│ ", " │███│ ", " ╰───╯ "],
}
_BOTTLE_ASCII = {
    "crack": ["  .-.  ", " /   \\ ", " | / | ", " |/  | ", " '---' "],
    "staple": ["  .-.  ", " /   \\ ", " | + | ", " |+  | ", " '---' "],
    "full": ["  .-.  ", " /   \\ ", " |~~~| ", " |###| ", " '---' "],
}
_BOTTLE_STYLE = {"crack": VERMILION, "staple": GOLD, "full": CELADON}


def bottle(state: str, ascii_only: bool = False) -> list[Text]:
    rows = (_BOTTLE_ASCII if ascii_only else _BOTTLE)[state]
    return [Text(r, style=_BOTTLE_STYLE[state]) for r in rows]


def progress(phase: str, ascii_only: bool = False) -> Text:
    """crack -> staples -> water: one mark per phase, filled up to the current one."""
    marks = "/+~" if ascii_only else "╱┼≈"
    current = PHASES.index(phase)
    out = Text()
    for i, p in enumerate(PHASES):
        mark = marks[0] if i < 4 else marks[1] if i == 4 else marks[2]
        style = (VERMILION if i < 4 else GOLD if i == 4 else CELADON) if i <= current else DIM
        out.append(f"{mark} {p.lower()}", style=f"bold {style}" if i == current else style)
        if i < len(PHASES) - 1:
            out.append("  ", style=DIM)
    return out


def splash(ascii_only: bool = False) -> Text:
    side = [
        Text.assemble(seal(ascii_only), "  ", (NAME, f"bold {INK}")),
        Text(""),
        Text(SLOGAN, style=GOLD),
        Text(""),
        Text(greeting(), style=DIM),
    ]
    return Text("\n").join(Text.assemble(b, "   ", s) for b, s in zip(bottle("crack", ascii_only), side))


# ---- classifying commands ----

_TOOL_RULES = [
    ("commit", r"\bgit\s+commit\b"),
    ("test", r"\b(pytest|py\.test|tox|nosetests|runtests\.py|unittest)\b|manage\.py\s+test\b|\bmake\s+test"),
    ("web", r"\b(curl|wget|lynx)\b|https?://"),
    ("edit", r"\bsed\s+-i|\bperl\s+-p?i|>\s*(?!/dev/null|&)[\w./-]+\.\w+|\btee\b|\bpatch\b|\bgit\s+apply\b"
             r"|\.write_text\(|open\([^)]*['\"][wa]['\"]"),
    ("search", r"^\s*(grep|rg|ag|find|git\s+grep|rag_search|rag_symbol|repo_map|find_def|find_refs|locate)\b"),
    ("read", r"^\s*(cat|head|tail|less|more|nl|view|py_outline|ls|tree|wc|sed\s+-n|awk|git\s+"
             r"(diff|log|show|blame|status))\b"),
]  # fmt: skip
_UNDERSTAND = r"\bgit\s+(log|blame|show)\b"
_REPRO = r"\bpython[\d.]*\s+(\S*repro\S*|-c\b)"


def tool_label(command: str) -> str:
    return next((label for label, rx in _TOOL_RULES if re.search(rx, command)), "run")


def phase_of(command: str, label: str, *, step: int, edited: bool) -> str:
    if label in ("edit", "commit"):
        return "Mend"
    if label == "test" or (edited and label == "run"):
        return "Verify"
    if label == "run" and re.search(_REPRO, command):
        return "Reproduce"
    if re.search(_UNDERSTAND, command):
        return "Understand"
    if label == "search":
        return "Locate"
    return "Observe" if step <= 2 else "Understand" if label == "read" else "Reproduce"


def says_cannot_reproduce(text: str) -> bool:
    return bool(re.search(r"\b(can ?not|can't|unable to|could not|couldn't)\s+reproduce", text, re.I))


def looks_broken(output: str, returncode: int | None) -> bool:
    return bool(returncode) or "Traceback (most recent call last)" in output


# ---- shortcuts ----

HELP_INPUTS = ("/h", "/help", "?")
SHORTCUTS = {
    "Anytime at the › prompt": [
        ("F1  /h  ?", "show this list"),
        ("Enter", "send what you typed"),
        ("Up / Down", "browse earlier inputs"),
        ("Ctrl+R", "search earlier inputs"),
    ],
    "Before the task starts": [
        ("/model", "show the current model"),
        ("/model <name>", "switch model and save it as default"),
        ("/key", "set the API key for the current model (hidden, tested right away)"),
        ("/docs", "show the documentation libraries and whether local / online docs are on"),
        ("/q  Ctrl+C  Ctrl+D", "quit"),
    ],
    "While the agent works": [
        ("Ctrl+C", "pause it; then Enter keeps going, text redirects it, /q stops"),
        ("Enter", "when asked: run the command"),
        ("any text", "when asked: don't run it, tell the agent what to do instead"),
        ("/y", "stop asking before each command (risky ones still ask)"),
        ("/c", "ask before every command again"),
        ("/cost", "steps, cost and context size so far"),
        ("/todo", "show the agent's todo list"),
        ("/q", "stop here"),
    ],
    "When the agent is done": [
        ("any text", "give it a new task in the same session"),
        ("Enter", "finish"),
    ],
}


def shortcuts() -> Table:
    table = Table(show_header=False, box=None, padding=(0, 2, 0, 0))
    table.add_column(style=f"bold {GOLD}", no_wrap=True)
    table.add_column(style=INK)
    for i, (section, rows) in enumerate(SHORTCUTS.items()):
        table.add_row(Text(section, style=f"bold {VERMILION}"), "", end_section=False)
        for keys, what in rows:
            table.add_row(f"  {keys}", what)
        if i < len(SHORTCUTS) - 1:
            table.add_row("", "")
    return table


def help_key(console: Console) -> KeyBindings:
    """F1 prints the shortcut list above the prompt without touching what is being typed."""
    bindings = KeyBindings()

    @bindings.add("f1")
    def _(event):
        run_in_terminal(lambda: console.print(shortcuts()))

    return bindings
