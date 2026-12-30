# RAG evaluation release

Code, reports, frozen result JSON/Markdown, checks, and manifests from the RAG evaluation programme (definitions v3/v3.1, rounds P2R-2 to P2R-38 (including early pilots)).

## Not included
- arXiv corpus SQLite snapshots / embedding DBs (22 files, ~407 MB): binary caches; one indexed a document containing an old credential fragment. Rebuild corpora from upstream sources under their terms.
- Third-party model weights (`models/`, ~1.7 GB), screenshots, logs, bytecode.

## Scope
All results are exploratory (`confirmatory_supported = 0`). Retrieval coverage is not answer correctness; LLM-judge scores are unanchored. See the RAG paper in the separate `submissions/rag` package.

Verify with `python -X utf8 verify.py`.
