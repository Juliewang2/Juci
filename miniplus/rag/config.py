"""RAG configs, kept free of heavy imports so PlusAgent loads without bm25s / fastembed installed."""

from pydantic import BaseModel


class RetrievalConfig(BaseModel):
    sources: list[str] = ["bm25", "symbol", "hints"]
    """Add "vector" for embeddings (fastembed, CPU: ~17 min to embed a fresh Django checkout, then cached)."""
    embedding_model: str = "jinaai/jina-embeddings-v2-base-code"
    cache_dir: str = "~/.cache/miniplus"
    rrf_k: int = 60
    depth: int = 100
    """Chunks taken from each source before fusion."""


class RagConfig(BaseModel):
    commands: bool = False
    """Mode A: virtual commands rag_search / rag_symbol / repo_map."""
    inject: bool = False
    """Mode B: top files and their key functions appended to the first message."""
    retrieval: RetrievalConfig = RetrievalConfig()
    inject_files: int = 5
    chunks_per_file: int = 3
    max_results: int = 10
    map_chars: int = 8_000
