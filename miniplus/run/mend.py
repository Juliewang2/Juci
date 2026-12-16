"""`mend`: run the agent locally with the Mend terminal UI.

mend [-t TASK] [-y] [-c rag_cmd -c my.yaml -c agent.mcp.enabled=false ...] [--bare]   (-c adds to the local defaults)
"""

import os
from pathlib import Path

# Set before minisweagent is imported: our splash replaces mini's banner, and mend keeps its own settings
os.environ.setdefault("MSWEA_SILENT_STARTUP", "1")
os.environ.setdefault("MSWEA_GLOBAL_CONFIG_DIR", str(Path.home() / ".config" / "mend"))

import litellm  # noqa: E402
import typer
from dotenv import set_key
from prompt_toolkit import prompt
from rich.console import Console
from rich.text import Text

from miniplus.ui import mend as ui
from minisweagent import global_config_dir, global_config_file
from minisweagent.agents import get_agent
from minisweagent.agents.utils.prompt_user import prompt_session
from minisweagent.config import builtin_config_dir, get_config_from_spec
from minisweagent.environments import get_environment
from minisweagent.models import get_model
from minisweagent.run.utilities.config import configure_if_first_time
from minisweagent.utils.serialize import UNSET, recursive_merge

litellm.suppress_debug_info = True
BASE = Path(__file__).parents[1] / "config" / "base.yaml"
DEFAULT_CONFIGS = [str(builtin_config_dir / "mini.yaml"), str(BASE)]
KEY_NAMES = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY", "gemini": "GEMINI_API_KEY"}


LOCAL_HOME = Path.home() / ".local" / "share" / "mend"
# Features that suit work on your own machine. Benchmark-oriented ones stay off: hints and RAG assume a Python
# repository and index it up front; subagents and review add model calls. Add them with -c, or drop all with --bare.
LOCAL_PROFILE = {
    "agent": {
        "docs": {"enabled": True},
        "mcp": {"enabled": True},
        "todo": {"enabled": True},
        "spill": {"enabled": True, "dir": "/tmp/mend-outputs"},
        "compact": {"enabled": True},
        "tools": {"enabled": True, "bin_dir": str(LOCAL_HOME / "bin"), "lib_dir": str(LOCAL_HOME)},
        "hints": {"lib_dir": str(LOCAL_HOME)},  # stays off; used by -c hints and RAG, /opt is not writable here
        "hooks": {
            "enabled": True,
            "handlers": [{"event": "post_command", "function": "miniplus.hooks.builtin.syntax_check"}],
        },
    }
}
FEATURES = ["docs", "mcp", "todo", "tools", "spill", "compact", "hooks", "hints", "subagent"]
SANDBOX_IMAGE = "python:3.11"
SANDBOX_DIR = "/work"


def sandbox_config(image: str, folder: Path) -> dict:
    """Commands run in a container that sees only `folder` (as /work), as your user rather than root, so files the
    agent creates stay yours. Features handled by mend itself (docs, MCP, todo) are unaffected."""
    return {
        "environment": {
            "environment_class": "docker",
            "image": image,
            "cwd": SANDBOX_DIR,
            "run_args": ["--rm", "-v", f"{folder}:{SANDBOX_DIR}", "--user", f"{os.getuid()}:{os.getgid()}"],
            "env": {
                "HOME": "/tmp",
                "PATH": "/tmp/mend/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin",
            },
            "interpreter": ["bash", "-c"],  # a login shell would reset PATH
        },
        "agent": {"tools": {"bin_dir": "/tmp/mend/bin", "lib_dir": "/tmp/mend"}, "hints": {"lib_dir": "/tmp/mend"}},
    }


def resolve_spec(spec: str) -> str:
    """A bare feature name (`docs`) means miniplus/config/docs.yaml."""
    return str(feature) if (feature := BASE.parent / f"{spec}.yaml").is_file() and "/" not in spec else spec


def active_features(agent_config: dict) -> list[str]:
    rag = agent_config.get("rag", {})
    on = [f for f in FEATURES if agent_config.get(f, {}).get("enabled")]
    return on + [name for name, key in [("rag_cmd", "commands"), ("rag_inject", "inject")] if rag.get(key)]


app = typer.Typer(rich_markup_mode="rich", add_completion=False)


# fmt: off
@app.command(help=f"{ui.NAME}: {ui.SLOGAN}")
def main(
    task: str | None = typer.Option(None, "-t", "--task", help="What needs mending", show_default=False),
    model_name: str | None = typer.Option(None, "-m", "--model", help="Model to use"),
    yolo: bool = typer.Option(False, "-y", "--yolo", help="Run without asking (risky commands still ask)"),
    cost_limit: float | None = typer.Option(None, "-l", "--cost-limit", help="Cost limit. Set to 0 to disable."),
    config_spec: list[str] = typer.Option([], "-c", "--config", help="Added on top of the defaults, in order: a feature name (docs, mcp, todo, ...), a yaml file, or key=value"),
    output: Path = typer.Option(global_config_dir / "last_mend_run.traj.json", "-o", "--output", help="Trajectory file"),
    ascii_only: bool | None = typer.Option(None, "--ascii/--unicode", help="Force plain ASCII art", show_default=False),
    exit_immediately: bool = typer.Option(False, "--exit-immediately", help="Don't offer a new task when done"),
    bare: bool = typer.Option(False, "--bare", help="Start with every miniplus feature off (plain mini agent, mend UI)"),
    sandbox: bool = typer.Option(False, "--sandbox", help="Run the agent's commands in a Docker container that sees only this folder"),
    image: str = typer.Option(SANDBOX_IMAGE, "--image", help="Docker image for --sandbox"),
):
    # fmt: on
    configure_if_first_time()
    console = Console(highlight=False)
    use_ascii = not ui.unicode_ok() if ascii_only is None else ascii_only
    console.print(ui.splash(use_ascii), "")
    os.environ["PATH"] = f"{LOCAL_HOME / 'bin'}{os.pathsep}{os.environ.get('PATH', '')}"  # where `tools` installs
    defaults = [get_config_from_spec(s) for s in DEFAULT_CONFIGS] + ([] if bare else [LOCAL_PROFILE])
    defaults += [sandbox_config(image, Path.cwd())] if sandbox else []
    config = recursive_merge(*defaults, *[get_config_from_spec(resolve_spec(s)) for s in config_spec], {
        "agent": {
            "agent_class": "miniplus.agents.mend_agent.MendAgent",
            "mode": "yolo" if yolo else UNSET,
            "cost_limit": cost_limit if cost_limit is not None else UNSET,
            "confirm_exit": False if exit_immediately else UNSET,
            "ascii": use_ascii,
            "output_path": output,
        },
        "model": {"model_name": model_name or UNSET},
    })
    model_config = config.setdefault("model", {})
    model = get_model(config=model_config)
    console.print(Text(f"working in {Path.cwd()} · {model.config.model_name} · F1 for shortcuts", style=ui.DIM))
    console.print(Text(f"features: {' · '.join(active_features(config['agent'])) or 'none'}", style=ui.DIM))
    if sandbox:
        console.print(Text(f"sandbox: {image} · the agent sees only this folder, as {SANDBOX_DIR}", style=ui.CELADON))
    while not task:
        try:
            task = prompt_session.prompt("› ", key_bindings=ui.help_key(console)).strip()
        except (KeyboardInterrupt, EOFError):
            raise typer.Exit()
        match task.split(maxsplit=1):
            case [first] if first in ui.HELP_INPUTS:
                console.print(ui.shortcuts())
            case ["/q"]:
                raise typer.Exit()
            case ["/model"]:
                console.print(Text(f"model: {model.config.model_name}", style=ui.GOLD))
            case ["/model", name]:
                model_config["model_name"] = name
                model = get_model(config=model_config)
                save_setting("MSWEA_MODEL_NAME", name)
                console.print(Text(f"model: {name} (saved as default)", style=ui.GOLD))
            case ["/key"]:
                set_api_key(console, model.config.model_name)
            case ["/docs"]:
                show_docs(console, config.get("agent", {}))
            case ["cd", *_]:
                console.print(Text("Describe the problem here. To work on another folder, cd there first, then run mend.", style=ui.GOLD))
            case _:
                continue
        task = ""
    agent = get_agent(model, get_environment(config.get("environment", {}), default_type="local"), config.get("agent", {}))
    try:
        agent.run(task)
    except litellm.exceptions.AuthenticationError:
        console.print(Text(f"The model rejected the API key for {model.config.model_name}.", style=f"bold {ui.VERMILION}"))
        console.print(Text("Run mend again and type /key to set a new one.", style=ui.INK))
        raise typer.Exit(1)
    console.print(Text(f"trajectory saved to {output}", style=ui.DIM))


def show_docs(console: Console, agent_config: dict):
    from miniplus.knowledge.config import DocsConfig, McpConfig
    from miniplus.knowledge.docs import SUFFIXES, libraries

    docs, mcp = DocsConfig(**agent_config.get("docs", {})), McpConfig(**agent_config.get("mcp", {}))
    libs = libraries(docs)
    lines = [f"local docs: {'on' if docs.enabled else 'off (start with: mend -c docs)'} · folder {docs.dir}"]
    lines += [f"  {name}: {sum(f.suffix.lower() in SUFFIXES for f in root.rglob('*'))} files" for name, root in libs.items()]
    lines += [] if libs else ["  (empty: add one sub-folder per library with .md / .rst / .txt files)"]
    lines.append(f"online docs: {'on via ' + mcp.docs_server if mcp.enabled else 'off (start with: mend -c mcp)'}")
    console.print(Text("\n".join(lines), style=ui.DIM))

def save_setting(name: str, value: str):
    set_key(global_config_file, name, value)
    global_config_file.chmod(0o600)  # holds API keys
    os.environ[name] = value


def key_name(model_name: str) -> str:
    provider = model_name.split("/")[0]
    return KEY_NAMES.get(provider, f"{provider.upper()}_API_KEY")


def set_api_key(console: Console, model_name: str):
    name = key_name(model_name)
    # Keys copied from a browser often carry line breaks or spaces; no provider key contains whitespace
    # A one-off prompt: hidden, and kept out of the shared input history
    if not (value := "".join(prompt(f"{name} (input hidden): ", is_password=True).split())):
        return
    save_setting(name, value)
    try:
        litellm.completion(model=model_name, messages=[{"role": "user", "content": "hi"}], api_key=value, max_tokens=1)
    except litellm.exceptions.AuthenticationError:
        console.print(Text(f"Saved, but {model_name} rejected this key. Check it and try /key again.", style=ui.VERMILION))
    except Exception as e:  # anything else is not about the key (model name, quota, network); show it
        console.print(Text(f"Saved. Could not test it: {type(e).__name__}: {str(e)[:200]}", style=ui.GOLD))
    else:
        console.print(Text(f"Saved. {model_name} accepts this key ✓", style=ui.CELADON))


if __name__ == "__main__":
    app()
