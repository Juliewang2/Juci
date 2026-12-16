"""Built-in hooks. Signature: `hook(agent, *, event, **payload) -> dict | None` (see HookSpec)."""

import re
import shlex

SYNTAX_CHECK = """python3 -c 'import ast, sys
for f in sys.argv[1:]:
    try:
        ast.parse(open(f, "rb").read(), f)
    except SyntaxError as e:
        print("%s:%s: %s" % (f, e.lineno, e.msg))
    except (OSError, ValueError):
        pass'"""

TEST_FILE = re.compile(r"(^|/)tests?/|(^|/)test_[^/]*\.py$|_tests?\.py$|(^|/)conftest\.py$")

DANGEROUS = {
    r"\bgit\s+commit(\s|$)": "do not commit, the patch is collected with `git diff`.",
    r"\bgit\s+(checkout|restore)\s+(--\s+)?\.(\s|;|&|\||$)": "this discards all your changes.",
    r"\bgit\s+reset\s+--hard\b": "this discards all your changes.",
    r"\brm\s+(-\w+\s+)*-\w*[rR]\w*\s+(-\w+\s+)*(/testbed|/|\.|\*)/?(\s|;|&|\||$)": "this deletes the repository.",
}


def patch_files(patch: str) -> list[str]:
    return sorted(set(re.findall(r"^(?:\+\+\+ b|--- a)/(\S+)", patch, re.M)))


def syntax_errors(agent, files: list[str]) -> str:
    if not files:
        return ""
    return agent.env.execute({"command": f"{SYNTAX_CHECK} {' '.join(map(shlex.quote, files))}"})["output"].strip()


def syntax_check(agent, **_) -> dict | None:
    """post_command: report syntax errors in modified tracked .py files."""
    cmd = f"git diff --name-only -z -- '*.py' 2>/dev/null | xargs -0 -r {SYNTAX_CHECK}"
    if errors := agent.env.execute({"command": cmd})["output"].strip():
        return {"context": f"<syntax_check>\nSyntax errors in modified files:\n{errors}\n</syntax_check>"}
    return None


def check_submission(agent, *, submission: str, **_) -> dict | None:
    """pre_submit: reject empty patches, patches touching tests, and patches with syntax errors."""
    if not submission.strip():
        return {"block": "The patch is empty. Write it with `git diff -- <files> > patch.txt` before submitting."}
    files = patch_files(submission)
    problems = []
    if tests := [f for f in files if TEST_FILE.search(f)]:
        problems.append(f"The patch modifies test files, which is not allowed: {', '.join(tests)}")
    if errors := syntax_errors(agent, [f for f in files if f.endswith(".py")]):
        problems.append(f"Modified files have syntax errors:\n{errors}")
    if problems:
        return {"block": "\n".join(problems)}
    return None


def block_dangerous(agent, *, action: dict, **_) -> dict | None:
    """pre_command: block commands that commit or throw away the work."""
    for pattern, reason in DANGEROUS.items():
        if re.search(pattern, action["command"]):
            return {"block": f"`{action['command']}`: {reason}"}
    return None


def shell(agent, *, event: str, command: str, **_) -> dict | None:
    """Any event: run `command` in the environment; a nonzero exit blocks (pre_*) or adds context (others)."""
    output = agent.env.execute({"command": command})
    if output["returncode"] != 0:
        return {"block" if event.startswith("pre_") else "context": output["output"]}
    return None
