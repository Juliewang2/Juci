"""Long outputs: save the full text in the environment, show the model head + tail + the file path."""

import base64

from pydantic import BaseModel

CHUNK_BYTES = 60_000  # base64 of a chunk must stay below Linux's 128 KiB limit for one argv string


class SpillConfig(BaseModel):
    enabled: bool = False
    threshold: int = 10_000
    """Outputs longer than this (characters) are spilled. Keep head + tail well below the template's 10k cut."""
    head: int = 3_000
    tail: int = 3_000
    max_saved_chars: int = 1_000_000
    dir: str = "/tmp/outputs"


def write_file(env, path: str, data: bytes) -> None:
    """Write `data` to `path` inside the environment, in chunks small enough for one command line."""
    commands = [f"mkdir -p $(dirname {path}) && : > {path}"]
    commands += [
        f"printf %s {base64.b64encode(data[i : i + CHUNK_BYTES]).decode()} | base64 -d >> {path}"
        for i in range(0, len(data), CHUNK_BYTES)
    ]
    for command in commands:
        if (output := env.execute({"command": command}))["returncode"] != 0:
            raise RuntimeError(f"Writing {path} failed: {output['output']}")


def spill(env, text: str, path: str, config: SpillConfig) -> str:
    write_file(env, path, text[: config.max_saved_chars].encode())
    saved = "" if len(text) <= config.max_saved_chars else f" (first {config.max_saved_chars} characters)"
    omitted = len(text) - config.head - config.tail
    return (
        f"{text[: config.head]}\n\n[... {omitted} characters omitted. The full output ({len(text)} characters) was saved"
        f" to {path}{saved}. Inspect it with grep, sed -n or tail instead of rerunning the command. ...]\n\n"
        f"{text[-config.tail :]}"
    )
