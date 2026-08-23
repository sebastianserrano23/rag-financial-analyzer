"""
generate.py — Produce a cited answer from retrieved chunks, or abstain.

Design goals:
  - Grounded: the LLM answers ONLY from the retrieved chunks and must cite
    the filing + section it used.
  - Abstains: if no retrieved chunk supports an answer, return an explicit
    "not found in filings" rather than guessing. This is what makes the
    ungrounded-answer rate measurable.

Consumes: top chunks from retrieve.py
Returns:  { answer, citations (chunk_ids), grounded: bool }

Status: NOT YET IMPLEMENTED. Fill in as the generation milestone.
"""

# Swap to whichever you standardize on; both are cheap enough for this project.
LLM_MODEL = "gpt-4o-mini"  # or an Anthropic Claude model


def build_prompt(question: str, chunks: list[dict]) -> str:
    """Assemble a grounded, citation-required prompt from the chunks."""
    raise NotImplementedError


def generate_answer(question: str, chunks: list[dict]) -> dict:
    """Call the LLM; return answer + citations, or an abstention."""
    raise NotImplementedError


if __name__ == "__main__":
    raise NotImplementedError
