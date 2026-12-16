"""Virtual commands: run on the host instead of in the environment. Signature: `f(agent, args) -> (output, returncode)`."""

import shlex

OPERATOR_CHARS = set("();<>|&")


def parse_simple(command: str) -> list[str] | None:
    """Tokens of a single simple command, or None if it uses shell operators or cannot be parsed."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return None
    if not tokens or any(set(t) <= OPERATOR_CHARS for t in tokens) or "\n" in command.strip():
        return None
    return tokens
