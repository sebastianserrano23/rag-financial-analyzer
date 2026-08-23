"""
embed_index.py — Embed chunks and build the retrieval indexes.

Design goals:
  - Dense: encode each chunk with a self-hosted sentence-transformers model
    (e.g. BAAI/bge-small-en) and store vectors + metadata in Postgres/pgvector.
  - Lexical: build a parallel BM25 index over the same chunks for the
    hybrid-retrieval milestone.
  - Idempotent: re-running should upsert, not duplicate.

Consumes: data/chunks.jsonl (from chunk.py)
Produces: populated pgvector table + a BM25 index artifact (git-ignored).

Status: NOT YET IMPLEMENTED. Fill in as the embedding/indexing milestone.
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CHUNKS_PATH = REPO_ROOT / "data" / "chunks.jsonl"

EMBED_MODEL = "BAAI/bge-small-en-v1.5"  # self-hosted; no per-call cost


def load_chunks(path: Path = CHUNKS_PATH) -> list[dict]:
    """Read chunks.jsonl into a list of chunk dicts."""
    raise NotImplementedError


def embed_chunks(chunks: list[dict]):
    """Encode chunk texts into dense vectors with EMBED_MODEL."""
    raise NotImplementedError


def upsert_pgvector(chunks: list[dict], vectors) -> None:
    """Write vectors + metadata into the pgvector table."""
    raise NotImplementedError


def build_bm25(chunks: list[dict]) -> None:
    """Build and persist the lexical BM25 index over the same chunks."""
    raise NotImplementedError


def main() -> None:
    raise NotImplementedError


if __name__ == "__main__":
    main()
