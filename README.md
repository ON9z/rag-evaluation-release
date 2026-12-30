# RAG Evaluation Release: Coverage Is Not Answer Correctness

**English** | [中文](README.zh.md) | [日本語](README.ja.md)

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-exploratory-orange)

Retrieval scores are often read as if they measured answer quality. This repository keeps a small RAG evaluation fixed in place to see when that reading holds and when it misleads.

The corpora are frozen document snapshots of 77–255 arXiv-style documents (the specific snapshots are listed in the result manifests and reports). Evidence is annotated at the unit level; retrieval arms are chunk-level dense MiniLM, BM25, RRF, and a BGE cross-encoder reranker; the answer layer uses an LLM judge with no human calibration. All results are exploratory, and the ledger records `confirmatory_supported = 0`.

## What the numbers show
- Over 228 retrieval-arm rows, three links hold by definition. `all_required_units@5 ⇒ doc_represented@5` holds with 80 supporting rows and 0 counterexamples; `all_required_units@5 ⇒ candidate_all@100` is 80/0; `any_unit@5 = 0 ⇒ all_required_units@5 = 0` is 27/0. These are implementation checks, not evidence that a retriever is good.
- On 126 H1 judge rows the 2×2 table is: fully covered, 44 with score 2 and 3 below 2; not fully covered, 31 with score 2 and 48 below 2 (44/47 vs 31/79). Coverage is associated with the judge label but is neither sufficient nor necessary for it. A constructed oracle context still scored below 2 on 6/42 rows.
- `doc_represented@5` can be satisfied by a title-only chunk: BASE 2/76, RERANK 5/76, FUSE 3/76. Removing title-only chunks from the index moves `all@5` up in some banks and down in others.
- Judge scores move with the judge family, whether context is visible, the rubric, and repeated runs; one same-prompt repeat changed 17/48 items.

Files are grouped by type: Markdown notes in `docs/`, JSON/JSONL results in `results/`, Python/shell scripts in `scripts/`, prompt sets in `prompts/`, with key definitions left at the root.

## What is inside
- Definitions and checks: `definitions_v3.py`, `definitions_spec.md`, the metric registry, audit and recompute scripts.
- Frozen results: JSON and Markdown for P2R-2 through P2R-38, self-checks, and manifests.
- Package check: `python -X utf8 verify.py` (Python 3.10+, standard library only) checks the manifest hashes, forbidden file types/paths, and secret/PII patterns. It prints a JSON result (`ok: true`, file count, byte count, errors). It does not recompute retrieval metrics or judge scores; the green badge means the package is intact, not that the science has been independently replicated.

The release does not include the arXiv corpus SQLite/embedding stores (22 files, about 407 MB), model weights (about 1.7 GB), screenshots, or logs. The corpus must be rebuilt from the original sources under their terms. Code is MIT; documentation is CC BY 4.0.

## What you can and cannot reuse
You can inspect the definitions, result files, and failure cases, and run the package check. You cannot reproduce retrieval or judge runs from this repository alone: the corpora, model weights, and judge API are not included. This is an exploratory measurement study, not a benchmark leaderboard or a validated RAG method. Coverage, document representation, and judge-defined adequacy are different quantities.

Related releases: [FinAgent](https://github.com/ON9z/finagent-paper-release) · [factor-falsification](https://github.com/ON9z/factor-falsification-release) · [PandaAI](https://github.com/ON9z/pandaai-mining-release). Paper: arXiv submission pending (needs an endorser).
