# RAG Evaluation: Retrieval Coverage Is Not Answer Correctness

English | [中文](README.zh.md) | [日本語](README.ja.md)

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#license)
[![Verify](https://github.com/ON9z/rag-evaluation-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/rag-evaluation-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.5-blue)
![Status](https://img.shields.io/badge/status-exploratory-orange)

Lifecycle: research release v0.2.5 (2027-01-01; dates in UTC+8). Frozen, errata only. Author: Jiadong Lin (林嘉栋), independent researcher; please use GitHub issues for corrections.

> The question. Retrieval-augmented generation (RAG) systems fetch document chunks and pass them to a language model to answer a question. RAG evaluations often report how much of the required evidence was retrieved, for example, whether the top-k chunks contain the required evidence units (quotes or keywords an answer needs), and then read that score as if it measured answer quality. This study asks whether that reading holds up: when coverage is complete, does an LLM judge score the answer as adequate, and when coverage is missing, does the judge mark it down?

Short answer from these data: coverage makes an adequate judge score more likely, but it is neither necessary nor sufficient for it. A document-presence metric can even be satisfied by a chunk that contains only the document title. And the judge itself moves with its model family, its rubric, whether it sees the generated context, and a plain repeat of the same prompt.

The release packages a small exploratory RAG evaluation built around those counterexamples: exact metric definitions, frozen results for rounds P2R-2 through P2R-38, the stopped and corrupted runs, and a package verifier.

Who this is for: readers checking how far retrieval-coverage metrics can be trusted, and people designing small LLM-judge evaluations. Repository size: about 85 MB unpacked (3,177 files).

![RAG evaluation counts overview](assets/overview.svg)

## TL;DR

- **What was tested.** 228 retrieval rows (76 bank questions across six banks × 3 arms) and 126 LLM-judge rows in the headline 2×2 (42 questions × 3 arms; H1 judge, Hy4.1 flash); the release also ships other judge runs for variability checks. The three arms are BASE (reciprocal-rank fusion of dense MiniLM and BM25), RERANK (BGE cross-encoder re-ordering the BASE candidates), and FUSE (reciprocal-rank fusion of the BASE and RERANK rankings). The banks are arXiv-style document snapshots of 77–255 documents in the reported rounds (the audited six-bank stack uses 150–255-document snapshots).
- **What we found.**
  - Coverage and the judge label are associated but not deterministic (H1, 126 rows): fully covered, 44 scored 2, 3 scored below 2 (44/47); not fully covered, 31 scored 2, 48 scored below 2 (31/79). A constructed oracle context (`ORACLE2`) still scored below 2 on 6/42 rows.
  - `doc_represented@5` can be satisfied by a title-only chunk (a chunk containing only the document title) alone: BASE 2/76, RERANK 5/76, FUSE 3/76.
  - Judge scores move with judge family, context visibility, rubric wording, and repetition; one same-prompt repeat changed 17/48 items.
  - Three assumed links between coverage metrics hold by definition (implementation checks, not evidence about retriever quality): `all_required_units@5 ⇒ doc_represented@5` (80 premise-true rows / 0 counterexamples), `all_required_units@5 ⇒ candidate_all@100` (80/0), and `any_unit@5 = 0 ⇒ all_required_units@5 = 0` (27/0).
- **What this does not show.** That any retriever or RAG system is validated; that coverage can stand in for answer correctness; or that any count here is confirmatory. All results are exploratory, and `confirmatory_supported = 0` throughout.

## Why this matters

A RAG evaluation usually produces two kinds of numbers: retrieval metrics (did the top-k chunks contain the gold document or the required evidence units?) and generation metrics (was the answer judged adequate?). They are reported side by side and often read as if the first supports the second. This study asks a narrower question: what do the retrieval definitions actually entail, what do they fail to entail, and how stable is the answer-side label? The programme is small and sequential, banks have 8–24 questions, and several banks reuse documents and facts, so the results are useful for definitional bookkeeping and for locating failure modes, not for confirmatory claims about retrievers or generators.

## Key findings

### 1. Three links hold by definition (six banks × 3 arms = 228 rows)

| Relation | Premise-true rows | Counterexamples | Status |
|---|---:|---:|---|
| `all_required_units@5` ⇒ `doc_represented@5` | 80 | 0 | implementation check |
| `all_required_units@5` ⇒ `candidate_all@100` | 80 | 0 | implementation check |
| `any_unit@5 = 0` ⇒ `all_required_units@5 = 0` | 27 | 0 | implementation check |

These follow from the metric definitions, not from retrievers being good. Source: `results/p2r32_results.json` → `retrieval.*.implications`; `docs/p2r32_report.md`.

### 2. Coverage and the judge label are associated, but neither necessary nor sufficient (H1, 126 rows)

| | Judge score = 2 | Judge score < 2 | Row total |
|---|---:|---:|---:|
| All required units covered (`all_required_units@5 = 1`) | 44 | 3 | 47 |
| Not fully covered (`all_required_units@5 = 0`) | 31 | 48 | 79 |

- **Agreement:** 92 of 126 rows follow coverage (44 scored 2 and covered; 48 below 2 and not covered); 34 disagree (3 + 31). The overview chart footnote repeats these counts.
- **Sufficiency counterexamples:** 3 of 47 fully covered rows scored below 2 (all `HQ36`, one per arm in P2R-23C).
- **Necessity counterexamples:** 31 of 79 rows that were not fully covered still scored 2.
- **Oracle check:** `ORACLE2`, a constructed context covering both required units, scored 2 on 36/42 rows and below 2 on 6/42 (H1).
- A second judge (D1) on the same 126 rows gives 47/0 vs 37/42 (fully covered: 47 score 2, 0 below; not fully covered: 37 score 2, 42 below; recomputed from the same file, `judges.D1`).

### 3. `doc_represented@5` can be satisfied by a title-only chunk

| Arm | Rows where `doc_represented@5` is satisfied by a title-only chunk alone |
|---|---:|
| BASE | 2/76 |
| RERANK | 5/76 |
| FUSE | 3/76 |

A title-only chunk is a chunk whose normalized text equals the document heading; in the 255-document snapshot, 253 of 255 documents have one. When title-only chunks are removed from the index (body-only indexing, P2R-37), `all@5` moves in different directions across six banks: BASE 5 up / 1 tie / 0 down, RERANK 3 up / 2 tie / 1 down, FUSE 3 up / 2 tie / 1 down. Body-only indexing is therefore a corpus-construction repair candidate, not an established fix.

### 4. Judge scores move with the judge, the rubric, and repetition

- **Judge family:** H1 vs D1 on the same 120 items agree exactly on 109/120 (QWK 0.875, P2R-21). On 48 items from P2R-18B, DeepSeek vs Hy4.1 agree exactly on 34/48 (QWK 0.4079, P2R-19).
- **Context visibility:** giving the judge the generation-time passages shifted scores (P2R-20: 48/48 identical scores between two context-aware rubric variants, but 18 up / 30 same / 0 down when context was added under the earlier rubric; mean +0.6875).
- **Same-prompt repeat:** one repeat changed 17/48 items (P2R-20: exact 31/48, QWK 0.4088). In P2R-22, three repeats under the same condition agreed on 114–119/120 (D1) and 106–108/120 (H1).
- **No human calibration:** judges are LLMs with no human anchor and no human κ; in several runs the generator, the reference answers, and one judge share a model family.

Sources: `results/p2r20_results.json`, `results/p2r21_results.json`, `results/p2r22_results.json`, `results/p2r19_results.json`, `results/p2r33_results.json`; reports in `docs/p2r19_report.md` … `p2r22_report.md`, `p2r33_report.md`.

## How the study works

```mermaid
flowchart LR
    Q[Question + 2 required evidence units] --> B[BASE: RRF of dense MiniLM + BM25]
    B --> X[RERANK: BGE cross-encoder]
    B --> F[FUSE: RRF of BASE + RERANK]
    X --> F
    B --> M[Coverage metrics @5 / @100]
    X --> M
    F --> M
    M --> G[Generator: DeepSeek v4 flash]
    G --> J[LLM judge: 0 / 1 / 2 rubric]
    J --> T[Compare coverage vs score 2]
```

1. Document banks. Six frozen question banks (8–24 questions each; the answer-layer 2×2 uses 42 questions from three banks). Each question carries two required evidence units drawn from two documents. Some earlier exploratory snapshots outside the reported range also exist (e.g. 55, 330, 480 documents); the audited six-bank stack uses the 255- and 150-document snapshots.
2. Evidence units. A unit is an anchor (required quote or gold keyword) tied to a singleton allowed-document set. Matching uses the v3 normalizer: NFKC → casefold → remove all Unicode whitespace. Definitions live in `definitions_spec.md`, `definitions_v3.py`, and `metric_registry.md`.
3. Retrieval arms (candidate depth B = 100). Dense candidates come from `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (max sequence length 256, cosine top-100); BM25 uses jieba tokens over heading + text (`k1 = 1.5`, `b = 0.75`, top-100).
   - **BASE** = reciprocal rank fusion (RRF, k = 60) of the dense and BM25 top-100 lists.
   - **RERANK** = `BAAI/bge-reranker-base` cross-encoder (max length 512) scoring the BASE candidates and re-ordering them.
   - **FUSE** = RRF (k = 60) of the BASE ranking and the RERANK ranking.
   The frozen six-bank tables report these three arms; the dense-only and BM25-only lists are intermediate inputs.
   - **Generation note.** `definitions_spec.md` §2 defines `dense_B` with BGE-small-zh-v1.5 on the earlier `rag_expanded_bge_v2.db` line; the reported P2R rounds instead use `paraphrase-multilingual-MiniLM-L12-v2` (max sequence length 256) and re-encode the chunk texts at retrieval time (`scripts/eval_p2r28_retrieval.py:24-28`; query–chunk similarity at `:57`). The BGE embeddings stored in the corpus SQLite files by the builder scripts are not used by these runs.
4. Metrics. `all_required_units@k`: both required units appear in the top-k chunks. `any_unit@k`: at least one does. `doc_represented@k`: both gold documents appear in the top k (any chunk). `candidate_all@B`: both units are within the depth-B candidate pool.
5. Answer layer. Answers are generated by DeepSeek v4 flash and scored on a rubric with `score` 0/1/2 and six fields (both_sides, difference_correct, hallucinated_or_unsupported, refusal_or_empty, missing_key_points, reason); judge replies carry 8 JSON keys including `jid`. `score 2` means the judge found the answer adequate under the rubric — it is not answer accuracy or fact correctness. Judges include Hy4.1 flash (H-series), DeepSeek v4 flash (D-series; the same family as the generator), and a local Qwen2.5-3B-Instruct single-number probe (P2R-33).
6. Rounds. Results are labelled P2R-2 … P2R-38 (plus a pilot and several pre-P2R artifacts); the repository does not expand the acronym P2R. Stopped runs and protocol failures are kept as records (P2R-17, 17B, 18, 23, 23B, 35, 36), and P2R-38 is a closure audit that re-checks 96 summary fields against their source files (0 mismatches — a transcription check, not a replication).

## Repository map

Files are grouped by type; key definitions stay at the root.

| Path | What it holds | Start here if you… |
|---|---|---|
| `definitions_spec.md`, `definitions_v3.py`, `metric_registry.md` | Operational definitions, v3 normalizer, metric registry | want the exact metric formulas |
| `results/` (715 top-level entries = 709 files + 6 subfolders; 762 files in total) | Frozen JSON/JSONL results, per-round manifests, preflights and self-checks; `p2r32_results.json` holds the 228-row and 126-row tables; `p2r38_claims_audit.json` links 96 summary numbers to source fields | want to re-derive the numbers above |
| `docs/` (1,392 files, mostly Markdown) | Per-round reports, preregistrations, stop reports, audits, advisor prompts/replies, and the frozen claims ledger `claims_ledger_v3_1.md` + closure report `p2r38_closure_report.md`. The 21 external prompt/reply logs (`docs/ext_answerability_*`, three sealed-b author logs) are in the Release attachment `rag-eval-ext-logs.zip` | want the narrative, the limits, and what was retracted |
| `scripts/` (449 files) | Prompt builders, validators, retrieval/rerank evaluators, judge runners, manifest/preflight/self-check scripts | want to see how a round was produced |
| `prompts/` (560 files, 62 folders) | Author, audit, judge, and translation prompt sets per round | want the exact prompts |
| `verify.py`, `MANIFEST.json` | Stdlib-only package integrity check and per-file SHA-256 manifest | want a one-command check |

Suggested reading order: `definitions_spec.md` → `docs/p2r32_report.md` → `docs/p2r38_closure_report.md` → `docs/claims_ledger_v3_1.md`.

## Quick start

The package check works from this repository alone (Python 3.10+, standard library only; CI uses 3.12):

```bash
python -X utf8 verify.py
```

Expected output:

```json
{
  "ok": true,
  "package": "rag",
  "files": 3177,
  "bytes": 83887015,
  "errors": [],
  "error_count": 0
}
```

What it checks: every file against `MANIFEST.json` (SHA-256), forbidden path fragments and file types, and credential/PII text patterns. What it does not do: it does not recompute retrieval metrics or judge scores. A passing check means the package is intact, not that the study has been independently replicated. On the 2027-01-01 audit machine this took about 26 s for 3,177 files (time is machine-dependent). The helper `scripts/check_overview_svg.py` recomputes the chart numbers from the frozen results and is run in CI.

To recompute the first table straight from the frozen source file:

```bash
python -X utf8 -c "import json; d=json.load(open('results/p2r32_results.json', encoding='utf-8')); imp=d['retrieval']; print({r: sum(v['implications'][r][0] for v in imp.values()) for r in ['all5_implies_docrep','all5_implies_cand_all','any0_implies_all0']})"
# {'all5_implies_docrep': 80, 'all5_implies_cand_all': 80, 'any0_implies_all0': 27}
```

## What you can and cannot reproduce

| You can… | You cannot… |
|---|---|
| Read the exact definitions and the metric registry | Re-run retrieval, reranking, generation, or judging from this repo alone |
| Re-derive the 228-row and 126-row tables from `results/p2r32_results.json` | Rebuild the corpora: the SQLite/embedding databases (22 files, ~407 MB) are excluded |
| Read every stop record and the claims ledger | Load model weights (~1.7 GB) or call the judge APIs — excluded |
| Run `verify.py` to confirm package integrity | Treat `verify.py` as a scientific replication |

Corpora must be rebuilt from the original arXiv sources under their terms. The builder scripts are published under `scripts/`: `scripts/build_arxiv_public_corpus.py` reads the raw abstracts shipped at `results/arxiv_public_corpus_raw.json` (run it from a directory containing that file named `arxiv_public_corpus_raw.json`), chunks them (500 chars, 100 overlap, min 10, heading-only chunks skipped) and embeds them into a SQLite store; `scripts/build_corpus.py`, `scripts/build_chunkmatched.py` and `scripts/build_p2_fresh_corpus.py` build the earlier corpora (some expect files under a local source checkout). All need sentence-transformers weights that are not shipped (~1.7 GB); a GPU is recommended; the 22 excluded databases total ~407 MB.

## Scope and limitations

- **Exploratory only.** Rounds are sequential, banks are small and non-independent, and later choices were informed by earlier results. Results are descriptive counts; the claims ledger records status `frozen_no_confirmatory`, and the closure report records `confirmatory_supported = 0`.
- **Not a benchmark, not a leaderboard, not a validated RAG method.** The three structural implications are implementation checks.
- **Three different quantities.** Unit coverage (`all_required_units@k`), document representation (`doc_represented@k`), and judge-defined adequacy (`score 2`) should be reported separately.
- **The judge is uncalibrated.** No human anchor, no human κ; blinding is to arm labels only.
- **Body-only indexing is a candidate fix, not an established one.** It moved `all@5` both up and down across banks.
- **Stopped runs are part of the record.** P2R-35 and P2R-36 produced no results and are kept as stop records.

## Glossary

| Term | Meaning |
|---|---|
| BASE / RERANK / FUSE | The three reported retrieval arms: RRF(dense, BM25); cross-encoder rerank of the BASE candidates; RRF(BASE, RERANK) |
| RRF | Reciprocal rank fusion: `score(c) = Σ 1 / (60 + rank(c))` across the rankings being fused |
| QWK | Quadratic weighted kappa, a descriptive agreement statistic between two judges (no human anchor) |
| `all_required_units@k` | Both required evidence units are covered by the top-k chunks |
| `any_unit@5` | At least one required unit is in the top 5 |
| `doc_represented@5` | Both gold documents appear in the top 5 (any chunk) |
| `candidate_all@100` | Both required units are inside the depth-100 candidate pool |
| Title-only chunk | A chunk whose normalized text equals the normalized document heading |
| `score 2` | LLM-judge rubric label for adequate-under-the-rubric; not accuracy |
| H1 / D1 | Judge settings used in the answer-layer runs (Hy4.1 flash / DeepSeek v4 flash); labels are as recorded in the frozen result files |
| `ORACLE2` | Constructed context with the acceptable chunks for both required units (2 chunks; not an equal-budget upper bound) |
| P2R | Round label prefix (P2R-2 … P2R-38); not expanded in the repo |
| BM25 | Lexical keyword ranking (term matching); one of the two rankings fused into BASE |
| Cross-encoder | A model that scores a query–chunk pair jointly and re-ranks candidates (the RERANK arm); slower than a bi-encoder |
| Dense bi-encoder | Embeds queries and chunks independently into vectors and retrieves by similarity (the dense side of BASE) |
| MiniLM | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, the query-time dense encoder in the reported P2R retrieval scripts (max sequence length 256) and the default model of `scripts/build_corpus.py`; weights and embedding DBs are excluded |

## FAQ

<details>
<summary><b>Is this a RAG benchmark or leaderboard?</b></summary>

No. It is an exploratory measurement study. Banks are small (8–24 questions) and sequential, there are no confirmatory results, and the repository does not rank retrievers.
</details>

<details>
<summary><b>Why list 80/0, 80/0, 27/0 as results if they are tautologies?</b></summary>

They are implementation checks. The paper reports them precisely to separate what follows from the definitions from what is an empirical observation.
</details>

<details>
<summary><b>What does "score 2" mean?</b></summary>

A label from the LLM-judge rubric (`score` 0/1/2 plus six fields), meaning the answer is adequate under the stated rubric. It is not answer accuracy, and the judge has no human calibration.
</details>

<details>
<summary><b>What is a title-only chunk and why does it matter?</b></summary>

A chunk whose normalized text equals its document's heading. It counts as "the document appears" for `doc_represented@5` without carrying any body evidence; in the 255-document snapshot, 253 of 255 documents have such a chunk. BASE 2/76, RERANK 5/76, FUSE 3/76 rows are satisfied by a title-only chunk alone.
</details>

<details>
<summary><b>Can I rerun the retrieval or the judge?</b></summary>

Not from this repository alone. Corpora (22 databases, ~407 MB), model weights (~1.7 GB), screenshots, logs, and judge API credentials are excluded. Only `verify.py` runs out of the box.
</details>

<details>
<summary><b>Why do judge numbers change between runs?</b></summary>

Same-prompt repeats changed 17/48 items in P2R-20 and 12–14/120 (H1) / 1–6/120 (D1) across three repeats in P2R-22. Judge family, context visibility, and rubric wording also shift scores (see Key findings §4).
</details>

<details>
<summary><b>How many questions are in the answer-layer 2×2?</b></summary>

42 questions (24 + 8 + 10) × 3 arms = 126 rows. The same 42 questions are not 42 independent facts; documents and facts are reused across banks.
</details>

<details>
<summary><b>What does a passing `verify.py` prove?</b></summary>

Only that the files match `MANIFEST.json`, contain no forbidden file types or paths, and trip no credential/PII patterns. It does not recompute retrieval metrics or judge scores.
</details>

## Citation

```bibtex
@software{lin_rag_evaluation_2026,
  author  = {Lin, Jiadong},
  title   = {RAG Evaluation Release: Retrieval Coverage Is Not Answer Correctness},
  year    = {2026},
  version = {0.2.5},
  url     = {https://github.com/ON9z/rag-evaluation-release},
  note    = {Exploratory research release; confirmatory_supported = 0}
}
```

The manuscript is titled *Retrieval Coverage Is Not Answer Correctness: Counterexamples from a Small RAG Evaluation* (Jiadong Lin, 林嘉栋). arXiv submission is pending (needs an endorser); no arXiv ID exists yet. Machine-readable citation metadata is in `CITATION.cff`.

## License

Code is released under the MIT License (`LICENSE`); documentation is released under CC BY 4.0 (`LICENSE-CC-BY-4.0`). Scope, exclusions and disclaimers are in `LICENSING.md`. GitHub detects the root `LICENSE` as MIT.

## Related releases

These four repositories are independent releases from one research programme. Counts are not pooled across them.

| Repository | What it is | Area |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | Paper-trading research prototype for Chinese markets + 28-claim ledger | LLM agents & evaluation governance |
| RAG Evaluation (this repo) | Coverage is not answer correctness: a small RAG evaluation | LLM evaluation & measurement |
| [Factor Falsification](https://github.com/ON9z/factor-falsification-release) | Ten-gate validation of 42 prespecified A-share factor cells: 0 survivors | Factor research |
| [PandaAI Mining](https://github.com/ON9z/pandaai-mining-release) | PandaAI factor-mining exploration: five-factor pool, no alpha claim | Factor research |

The `-release` suffix marks sanitized, versioned public releases of this research programme. An earlier 2026-09-05 snapshot of Factor Falsification is archived at [the legacy snapshot repository](https://github.com/ON9z/factor-falsification-legacy) and is superseded by the `-release` repository. Other work by the same author: [agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) — failure modes and engineering guidelines for long-horizon AI agent collaboration (active).
