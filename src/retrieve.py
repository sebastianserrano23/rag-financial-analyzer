"""
retrieve.py — Retrieve the chunks most likely to answer a question.

Design goals:
  - Hybrid: run BM25 (lexical) and dense (pgvector) search, fuse the two
    rankings with Reciprocal Rank Fusion (RRF), return top ~20 candidates.
  - Rerank: a sentence-transformers cross-encoder (ms-marco-MiniLM-L-6-v2)
    reorders the 20 candidates; keep the top 5.
  - The naive baseline (dense-only, top-k, no rerank) also lives here behind
    a flag, so the eval harness can measure each layer's delta.

Consumes: the pgvector table + BM25 index (from embed_index.py)
Returns:  an ordered list of chunk dicts (with chunk_id) for a query.

Status: NOT YET IMPLEMENTED. Fill in as the retrieval milestone.
"""

RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
CANDIDATE_K = 20   # candidates before rerank
FINAL_K = 5        # chunks passed to the LLM (recall@5 target)


def dense_search(query: str, k: int = CANDIDATE_K) -> list[dict]:
    """Top-k dense retrieval from pgvector."""
    raise NotImplementedError


def bm25_search(query: str, k: int = CANDIDATE_K) -> list[dict]:
    """Top-k lexical retrieval from the BM25 index."""
    raise NotImplementedError


def rrf_fuse(dense: list[dict], lexical: list[dict], k: int = CANDIDATE_K) -> list[dict]:
    """Reciprocal Rank Fusion of the two candidate lists."""
    raise NotImplementedError


def rerank(query: str, candidates: list[dict], k: int = FINAL_K) -> list[dict]:
    """Cross-encoder rerank; return the top k."""
    raise NotImplementedError


def retrieve(query: str, mode: str = "hybrid_rerank") -> list[dict]:
    """
    End-to-end retrieval. mode in:
      'naive'        — dense-only, top FINAL_K (baseline)
      'hybrid'       — BM25 + dense + RRF
      'hybrid_rerank'— hybrid then cross-encoder rerank (full system)
    """
    raise NotImplementedError
