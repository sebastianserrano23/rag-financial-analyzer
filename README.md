# RAG-Based Financial Filings Analyzer

An eval-driven retrieval-augmented QA system over SEC 10-K filings.
Ask single-fact questions ("What was NVIDIA's total revenue in FY2024?")
and get answers grounded in the filings, with citations back to source.

The point of this project is not "build a RAG system" — it's to produce a
**defensible, measured improvement** in retrieval quality on a held-out
evaluation set: establish a baseline, layer improvements (hybrid retrieval,
reranking, better chunking), and quantify each delta.

## MVP scope

- **Query type:** single-fact lookup
- **Companies:** NVIDIA, Microsoft, Alphabet, Palantir, Micron
- **Stack:** pgvector + open embeddings (self-hosted `sentence-transformers`)

## Two separate bodies of data (don't mix these up)

| | What it is | In git? |
|---|---|---|
| **Corpus** | The raw 10-Ks the pipeline retrieves from | **No** — regenerable via `src/ingest.py` |
| **Eval set** | The hand-labeled answer key that grades the pipeline | **Yes** — `data/eval_set.csv` |

The pipeline retrieves from the **corpus**. The **eval set** never enters the
pipeline — it sits outside and scores it. The eval set's `source_chunk_id`
points *into* the corpus, but the pipeline never reads the eval set. Letting
the pipeline see the answer key would be like giving a student the answer key
during the exam.

## Repo layout

```
rag-financial-analyzer/
├── data/
│   ├── filings_manifest.csv   # committed: which 10-Ks to pull (CIK, FY)
│   ├── corpus/                # GIT-IGNORED: raw 10-Ks land here
│   └── eval_set.csv           # committed: the hand-labeled answer key
├── src/
│   └── ingest.py              # pulls filings from EDGAR  ← this milestone
├── results/eval_runs/         # committed: metrics over time
└── requirements.txt
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Ingestion — pull the corpus

SEC requires a real contact email in the request User-Agent.

```bash
python src/ingest.py --email "you@example.com"
```

Filings download into `data/corpus/` (git-ignored). The manifest at
`data/filings_manifest.csv` is the committed recipe — anyone cloning the repo
rebuilds the identical corpus by running the command above.

> **Verify before labeling:** `ingest.py` pulls the most recent 10-K per
> ticker. Confirm each downloaded filing is the fiscal year you actually want
> before filling in answers — fiscal years don't align across these companies
> (NVIDIA ends in Jan, Microsoft in Jun, Micron in Aug/Sep; Alphabet and
> Palantir are calendar-year).

## Status

- [x] Eval set skeleton (120 questions / 40 unique facts)
- [x] Filings manifest + ingestion script (`src/ingest.py` — working)
- [~] Chunking (`src/chunk.py` — stub)
- [~] Embedding + pgvector index (`src/embed_index.py` — stub)
- [~] Hybrid retrieval + reranking (`src/retrieve.py` — stub)
- [~] Generation with citations (`src/generate.py` — stub)
- [~] Eval harness (`src/evaluate.py` — stub; build FIRST, before retrieval)

`[~]` = file exists with the intended interface documented; logic not yet
written. Each stub's docstring states its inputs, outputs, and design intent.

## Pipeline order

```
ingest.py → chunk.py → embed_index.py → retrieve.py → generate.py
                                              ↑
                                        evaluate.py  (scores the whole thing
                                                      against data/eval_set.csv)
```
```
