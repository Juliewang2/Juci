"""Hybrid code retrieval over chunks: BM25, embeddings, exact symbols, issue hints; fused with reciprocal rank fusion."""

import hashlib
import os
from pathlib import Path

import bm25s
import numpy as np

from miniplus.rag.chunks import Chunk, chunk_file, split_words
from miniplus.rag.config import RetrievalConfig


class Index:
    def __init__(self, files: dict[str, str], config: RetrievalConfig):
        self.config = config
        self.chunks: list[Chunk] = [c for path in sorted(files) for c in chunk_file(path, files[path])]
        self.bm25 = bm25s.BM25()
        self.bm25.index([split_words(f"{c.path} {c.symbol} {c.text}") for c in self.chunks], show_progress=False)
        self._vectors = None

    # ---- single sources: chunk indices, best first ----

    def search_bm25(self, query: str, k: int) -> list[int]:
        vocab = self.bm25.vocab_dict
        tokens = [t for t in split_words(query) if t in vocab]
        if not tokens or not self.chunks:
            return []
        ids, scores = self.bm25.retrieve([tokens], k=min(k, len(self.chunks)), show_progress=False)
        return [int(i) for i, s in zip(ids[0], scores[0]) if s > 0]

    def search_vector(self, query: str, k: int) -> list[int]:
        if not self.chunks:
            return []
        q = next(iter(self._model().query_embed([query[:2000]])))
        scores = self.vectors() @ (q / np.linalg.norm(q))
        return [int(i) for i in np.argsort(-scores)[:k]]

    def search_symbol(self, symbols: list[str], k: int) -> list[int]:
        ranked = []
        for symbol in symbols:
            ranked += [i for i, c in enumerate(self.chunks) if c.symbol == symbol or c.symbol.endswith("." + symbol)]
        return list(dict.fromkeys(ranked))[:k]

    # ---- embeddings, cached by chunk text across commits ----

    def _model(self):
        from fastembed import TextEmbedding  # heavy import, only when vectors are used

        if not hasattr(self, "_embedder"):
            self._embedder = TextEmbedding(self.config.embedding_model)
        return self._embedder

    def vectors(self) -> np.ndarray:
        if self._vectors is not None:
            return self._vectors
        texts = [f"{c.path}\n{c.signature}\n{c.text}"[:2000] for c in self.chunks]
        keys = [hashlib.sha1(t.encode()).hexdigest() for t in texts]
        cache_file = (
            Path(self.config.cache_dir).expanduser() / f"emb-{self.config.embedding_model.replace('/', '_')}.npz"
        )
        cache = dict(np.load(cache_file)) if cache_file.exists() else {}
        missing = [i for i, key in enumerate(keys) if key not in cache]
        if missing:
            for i, v in zip(missing, self._model().passage_embed([texts[i] for i in missing], batch_size=32)):
                cache[keys[i]] = (v / np.linalg.norm(v)).astype(np.float32)
            cache_file.parent.mkdir(parents=True, exist_ok=True)
            tmp = cache_file.with_suffix(f".{os.getpid()}.npz")  # atomic replace: parallel workers share the cache
            np.savez(tmp, **cache)
            tmp.replace(cache_file)
        self._vectors = np.stack([cache[key] for key in keys])
        return self._vectors

    # ---- fusion ----

    def rankings(self, query: str, symbols: list[str], hint_files: list[str]) -> dict[str, list[int]]:
        """Chunk rankings per source. Hint files rank all chunks of a hinted file at the file's position."""
        d, out = self.config.depth, {}
        if "bm25" in self.config.sources:
            out["bm25"] = self.search_bm25(query, d)
        if "vector" in self.config.sources:
            out["vector"] = self.search_vector(query, d)
        if "symbol" in self.config.sources:
            out["symbol"] = self.search_symbol(symbols, d)
        if "hints" in self.config.sources:
            by_file = {f: [i for i, c in enumerate(self.chunks) if c.path == f] for f in hint_files}
            out["hints"] = [i for f in hint_files for i in by_file[f]][:d]
        return out

    def fuse_chunks(self, rankings: dict[str, list[int]]) -> list[int]:
        scores = {}
        for ranking in rankings.values():
            for rank, i in enumerate(ranking):
                scores[i] = scores.get(i, 0) + 1 / (self.config.rrf_k + rank + 1)
        return sorted(scores, key=lambda i: -scores[i])

    def fuse_files(self, rankings: dict[str, list[int]]) -> list[str]:
        """RRF over per-source file rankings, a file ranking by its best chunk in that source."""
        scores = {}
        for ranking in rankings.values():
            files = list(dict.fromkeys(self.chunks[i].path for i in ranking))
            for rank, f in enumerate(files):
                scores[f] = scores.get(f, 0) + 1 / (self.config.rrf_k + rank + 1)
        return sorted(scores, key=lambda f: -scores[f])
