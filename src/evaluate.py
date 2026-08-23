"""
evaluate.py — The eval harness. This is the core of the project.

Reads the labeled eval set (data/eval_set.csv), runs each question through
the pipeline at a chosen retrieval mode, and scores the results against the
ground truth. Writes a metrics report into results/eval_runs/.

Metrics:
  - recall@k        : is the correct chunk (source_chunk_id) in the top k?
  - MRR             : how high did the correct chunk rank?
  - answer_accuracy : does the final answer match the ground-truth answer?
  - ungrounded_rate : % of answers with no supporting retrieved chunk
  - p95_latency / cost (optional)

The measurement loop (run this at each mode, record the delta):
    naive  ->  hybrid  ->  hybrid_rerank   (+ chunking-tuning variants)

CRITICAL: keep a held-out test split you never tune against — that split is
what makes the final before/after numbers defensible.

Status: NOT YET IMPLEMENTED. Fill in as the eval milestone (build FIRST,
before the retrieval code it scores).
"""

import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
EVAL_SET_PATH = REPO_ROOT / "data" / "eval_set.csv"
RESULTS_DIR = REPO_ROOT / "results" / "eval_runs"


def load_eval_set(path: Path = EVAL_SET_PATH) -> list[dict]:
    """Read the labeled eval set."""
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def recall_at_k(retrieved_ids: list[str], gold_id: str, k: int) -> int:
    """1 if gold_id is in the top-k retrieved chunk ids, else 0."""
    raise NotImplementedError


def reciprocal_rank(retrieved_ids: list[str], gold_id: str) -> float:
    """1 / (rank of gold_id) if present, else 0."""
    raise NotImplementedError


def run_eval(mode: str = "hybrid_rerank", k: int = 5) -> dict:
    """Run the whole eval set through the pipeline and aggregate metrics."""
    raise NotImplementedError


def main() -> None:
    raise NotImplementedError


if __name__ == "__main__":
    main()
