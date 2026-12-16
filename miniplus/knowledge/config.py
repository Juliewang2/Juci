"""Knowledge configs, kept free of heavy imports so PlusAgent loads without bm25s / mcp installed."""

from pydantic import BaseModel


class DocsConfig(BaseModel):
    enabled: bool = False
    dir: str = "~/.config/mend/docs"
    """One sub-folder per library (e.g. docs/python, docs/prolog) holding .md / .rst / .txt files."""
    chunk_chars: int = 1500
    max_results: int = 5
    result_chars: int = 900
    """Characters shown per result; `docs_read` shows the rest."""


class McpServer(BaseModel):
    url: str
    """Streamable HTTP endpoint."""
    headers: dict[str, str] = {}
    """Values may use $ENV_VARS; a header whose variables are unset is left out."""


class McpConfig(BaseModel):
    enabled: bool = False
    servers: dict[str, McpServer] = {
        "context7": McpServer(url="https://mcp.context7.com/mcp", headers={"CONTEXT7_API_KEY": "$CONTEXT7_API_KEY"})
    }
    docs_server: str = "context7"
    """Server behind `search_online`; it needs a library lookup tool and a docs query tool, as Context7 has."""
    max_chars: int = 6000
    timeout: float = 60
