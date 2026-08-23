"""
chunk.py — Split each 10-K in the corpus into retrievable chunks.

Design goals (from the design doc):
  - Section-aware: keep Item 1 (Business), Item 7 (MD&A), and the financial
    statements as distinct regions so retrieval can target them.
  - Table-aware: keep financial-statement tables intact as single chunks —
    splitting a table mid-row is what makes numbers unretrievable.
  - Every chunk carries metadata: company, ticker, fiscal_year, section,
    and a stable chunk_id. That chunk_id is what eval_set.csv's
    source_chunk_id column points at.

Output: a chunks file (e.g. data/chunks.jsonl) — one JSON object per chunk —
that embed_index.py consumes next.

Status: NOT YET IMPLEMENTED. Fill in as the chunking milestone.
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = REPO_ROOT / "data" / "corpus"
CHUNKS_PATH = REPO_ROOT / "data" / "chunks.jsonl"


def load_filing(path: Path) -> str:
    """Read one downloaded 10-K (HTML/text) into a string."""
    raise NotImplementedError


def split_into_sections(raw: str) -> list[dict]:
    """Split a filing into labeled sections (Item 1, Item 7, financials, ...)."""
    raise NotImplementedError


def chunk_section(section: dict, ticker: str, fiscal_year: int) -> list[dict]:
    """
    Split one section into chunks, keeping tables intact.
    Each returned chunk dict should include:
        chunk_id, ticker, company, fiscal_year, section, text
    """
    raise NotImplementedError


def main() -> None:
    raise NotImplementedError


if __name__ == "__main__":
    main()
