"""Navigation commands (view, py_outline, find_def, find_refs) installed into the environment at the start of a run."""

from pathlib import Path

from pydantic import BaseModel

from miniplus.context.spill import write_file

COMMANDS = ["view", "py_outline", "find_def", "find_refs"]
INSTRUCTIONS = """
## Code navigation commands

These commands are available in addition to the usual shell tools:
- `view <file> [start [end]]`: show lines with line numbers (at most 300 at a time)
- `py_outline <file>`: classes and functions of a Python file, with signatures and line numbers
- `find_def <name or Class.method> [path]`: where a class, function, method or module-level variable is defined
- `find_refs <name> [path]`: lines where an identifier is used in code (comments and strings are ignored)"""


class ToolsConfig(BaseModel):
    enabled: bool = False
    bin_dir: str = "/usr/local/bin"
    """Must be on the environment's PATH."""
    lib_dir: str = "/opt/miniplus"


def install_lib(env, lib_dir: str) -> str:
    """Only the script (used internally, e.g. by hints), without the documented commands."""
    write_file(env, script := f"{lib_dir}/navtools.py", (Path(__file__).parent / "navtools.py").read_bytes())
    return script


def install(env, config: ToolsConfig) -> None:
    script = install_lib(env, config.lib_dir)
    for name in COMMANDS:
        write_file(env, f"{config.bin_dir}/{name}", f'#!/bin/sh\nexec python3 {script} {name} "$@"\n'.encode())
    env.execute({"command": " ".join(["chmod +x", *(f"{config.bin_dir}/{n}" for n in COMMANDS)])})
