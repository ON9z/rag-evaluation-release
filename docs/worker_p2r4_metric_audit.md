# Worker 5 — P2R-4 retrieval pilot: metric, gold-mapping, dependence, and pre-registration audit

**Date:** 2026-12-25  
**Auditor:** Worker 5 (RAG evaluation metric audit)  
**Scope:** read-only audit of the proposed P2R-4 exploratory retrieval pilot on `p2r3_final24.json`. No existing file was edited. Only this file (`worker_p2r4_metric_audit.md`) was written.  
**Files inspected:** `p2r3_final24.json`, `p2r3_pilot_validation.json`, `p2r3_pairs36.json`, `p2r3_pairs36_meta.json`, `p2r3_pilot_report.md`, `p2r3_prereg.md`, `p2r3_manifest.json`, `p2r3_semantic_audit_results.json`, `p2r3_semantic_prompts_meta.json`, `p2r3_author_prompts_meta.json`, `p2r3_author_prompts/`, `definitions_spec.md`, `definitions_v3.py`, `sealed_b_p1_prereg.md`, `sealed_b_p1_report.md`, `advisor_prompt_p2r4.md`, `advisor_reply_p2r4.md`, `p2r4_prereg.md` (existing draft), `eval_p2r3_retrieval.py` (existing draft), `run_eval.py`, `build_arxiv_public_corpus.py`, `corpus_stats_p2_arxiv.json`, `p2r2_pilot_pairs24.json`, `p2r2_pilot_validation.json`, and `rag_p2_arxiv_bge.db` schema/data.

---

## 0. Verdict summary

**Gold-unit mapping and metric feasibility: PASS (with required pre-registration clarifications).**

- 24 queries, all with **m = 2** required units (48 units total), all eligible; **0** `m=0`, **0** empty acceptable sets, **0** label defects. Primary denominator is 24 queries; unit denominator is 48.
- Recomputing acceptable sets with canonical `definitions_v3.N()` over `doc_id == D_u` and `chunk.text` reproduces stored `acc1`/`acc2` for **48/48 units (0 mismatches)**. Raw and normalized quote matches are identical for all 50 acceptable chunk rows. **0** outside-document occurrences across all 1,524 chunks. Stored acc IDs are confirmed **0-based** (`DB id - 1`).
- **46 units have 1 acceptable chunk; 2 units have 2 acceptable chunks** (overlapping chunks): `RP19 quote2` → `arxiv:2505.22113` `[640, 641]`; `RP27 quote1` → `arxiv:2502.16328` `[1143, 1144]`. Total acceptable chunk rows = **50**. Evaluation must use the full set per unit and must not double-count units.
- Within final24, **48 unique documents, max doc reuse = 1** (no document appears twice). However, **11/48 documents overlap the old P2R-2 pilot documents**, and 3 exact quotes + 3 additional substring quotes overlap old P2R-2 valid quotes. This is pair-level held-out, **not** fresh-document or fresh-quote independence (detail in §3).
- **BM25 caveat is stronger than a generic wording warning:** the corpus has **0 CJK characters**; **17/24 queries contain zero ASCII alphanumeric characters** (pure Chinese + Chinese punctuation). Under the frozen jieba tokenizer and English corpus, those 17 queries have no matching lexical token, so BM25 returns an empty candidate list and RRF collapses to dense ranking for those queries. BM25 is a frozen legacy diagnostic only; no dense-vs-BM25/RRF or hybrid-superiority inference is licensed.
- **Exact CI vs descriptive:** primary summary must be the exact 24-query arithmetic mean plus per-query table. Wilson/Clopper-Pearson intervals are optional **descriptive binomial summaries only**, not population inference; do not run significance tests, McNemar p-values, or unit-level 48-observation binomial CIs. This is a fixed, filtered feasibility bank.
- **Decomp A3 should be excluded from P2R-4** (as the advisor recommends). It changes the query-side estimand, adds non-independent Hy4.1 generations, and creates a temptation to select after seeing baseline results. Any future A3 must be a separate pre-registration and stage.

**Blocking items to fix in the draft pre-registration/runner before freeze/run are listed in §4; copy-ready clauses are in §5.**

---

## 1. Verified data and gold mapping (measured, not assumed)

### 1.1 Asset hashes and counts

| Asset | Measured facts | SHA-256 |
|---|---|---|
| `p2r3_final24.json` | 24 queries; all `usable=true`; each has `quote1/quote2`, `A_doc/B_doc`, `acc1/acc2`; `A_doc != B_doc` for all 24 | `950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46` (matches `p2r3_manifest.json`) |
| `p2r3_pilot_validation.json` | 36 candidates; 29 valid; 0 invalid; 7 unusable; stored `semantic_audit` field still says `"pending"` | `961be717d983619fb669f059893bd89c6ff24bbbd82a1cd465379c98c1973744` (matches manifest) |
| `definitions_spec.md` | canonical definitions v3 (`rag-def-v3-20261224`) + stats v3.1 | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` |
| `definitions_v3.py` | canonical `N()`, `metric_id()`, unit coverage helpers | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` |
| `rag_p2_arxiv_bge.db` | 330 docs; 1,524 chunks; IDs 1..1,524 contiguous; embedding BLOB 2,048 bytes = 512 float32 | `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e` |
| `p2r3_semantic_audit_results.json` | 29/29 audited; 24 clean; `clean_ids` = final24 | `1b41cb1da9ccd96cd987a10fb018f8b54f3c3d0628c4d628a261906f57ec3753` |
| `p2r3_pairs36.json` | 36 doc-disjoint pairs; 72 docs; 24 final pair IDs unique; 0 pair overlap with old pilot | `7da49577643a062a1e87731a72c1ac39df8ad283044173691c13d0febc41ab5c` |

**Database schema:** only one table:

```sql
CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)
```

There is no table storing embedding model, query prefix, chunk offsets, corpus version, or metric definition version. Those facts must be frozen from `build_arxiv_public_corpus.py` / `corpus_stats_p2_arxiv.json` / run manifest, not inferred from the DB alone. `build_arxiv_public_corpus.py` confirms the corpus was built with `bge-small-zh-v1.5` (cuda, `max_seq_length=512`) on `heading + "\n" + chunk` with no query prefix, `MAX=500`, `OV=100`, `MIN=10`; `corpus_stats_p2_arxiv.json` confirms 330 docs, 1,524 chunks, dim 512, `old_quote_leak_chunks=0` (note: that leak check only scans `queries_*annotated*.jsonl`, **not** old P2R-2 pilot quotes; see §3.1).

Chunk text lengths measured: min 15, max 503 chars; 3/330 docs have more than one heading. Do not rely on "exactly 500 chars" as a literal runtime invariant.

### 1.2 Gold mapping audit result

Method: for each of 48 units, recompute

`A_u = {c ∈ chunks : doc_id(c) = D_u ∧ N(quote) in N(text(c))}`

using `definitions_v3.N` (NFKC → casefold → remove Unicode whitespace), then compare to stored `acc1`/`acc2`; separately check raw substring, outside-doc occurrence over all 1,524 chunks, and empty-set conditions.

| Check | Result |
|---|---:|
| Queries / required units | 24 / 48 |
| Units per query | 2 / 2 for all 24 |
| Eligible queries (m>0 and all `A_u` nonempty) | 24/24 |
| `m=0` or `NA` | 0 |
| Empty acceptable sets | 0 |
| Stored `acc1`/`acc2` vs recomputed `A_u` mismatches | **0 / 48** |
| Raw quote vs normalized quote match differences | **0 / 50 acceptable rows** |
| Outside-document occurrences (all 1,524 chunks) | **0** |
| Units with 1 acceptable chunk / 2 acceptable chunks | 46 / 2 |
| Total acceptable chunk rows | 46 + 2×2 = **50** |
| Unique docs across final24 `A_doc`∪`B_doc` | **48 / 48**, max reuse 1 |
| Stored acc ID base | 0-based (`DB id = acc + 1`), confirmed by doc/text match |

**Multi-chunk units (must use full `A_u`, not just first stored ID):**

- `RP19`, unit 2, doc `arxiv:2505.22113`: `[640, 641]`; quote `"most LRMs exhibit overthinking in handling easy questions"` occurs completely in both overlapping chunks (positions 371 and 22, normalized char offsets).
- `RP27`, unit 1, doc `arxiv:2502.16328`: `[1143, 1144]`; quote `"uses optimal transport theory to quantify the uncertainty associated with actions"` occurs completely in both overlapping chunks (positions 350 and 1).

### 1.3 Provenance notes

- `p2r3_pilot_validation.json` still has `"semantic_audit": "pending"` despite 29/29 audit completion. Use `p2r3_semantic_audit_results.json` + `p2r3_final24.json` audit fields as the semantic provenance; do not read the stale `pending` field as incomplete audit.
- `p2r3_final24.json` all pass the clean definition by construction (`natural`, `one_question`, `both_required=true`, `mechanical_parallel=false`, `text1/2_only=false`, `leakage=false`, `other_text_role=required_fact`). This 24/24 clean count is a **constructive/tautological consequence of selecting only clean queries**, not independent evidence of construct validity.
- `RP26` retains the deterministic flag `multi_interrogative_suspect` while its semantic audit says `one_question=true`. Do **not** drop `RP26` post-hoc in P2R-4. Report all 24; keep the flag as a limitation. Any sensitivity analysis would be diagnostic only and must not replace primary.
- `final24` clean selection is Hy4.1 LLM-audited, not human-calibrated or human κ; no human gold.

---

## 2. Definitions and necessary/sufficient conditions

Let `C_k(q) = L_B(q)[:k]` and `C_B(q) = L_B(q)` (full candidate list, up to `B=50`). For unit `u` with acceptable set `A_u`:

`cov_u(k) = 1[C_k(q) ∩ A_u ≠ ∅]`, `cov_u(B) = 1[C_B(q) ∩ A_u ≠ ∅]`.

For all final24 queries, `m=2`; write `c1, c2 ∈ {0,1}`.

| Metric (canonical label) | Exact meaning here | Logical relation / interpretation | Must not be called |
|---|---|---|---|
| `all_required_units@5;B=50` (primary descriptive) | `1[c1=1 ∧ c2=1]`; both quote-anchor units have ≥1 acceptable chunk in top5 | **Exact necessary-and-sufficient Boolean for the operational predicate** "top5 covers every required unit under frozen anchor model". Not necessary and not sufficient for answer correctness or semantic sufficiency; quote anchor is synthetic. | answer accuracy; semantic sufficiency; RAG solved; multi-hop coverage |
| `all_required_units@10;B=50` (secondary) | same with top10; monotone superset of top5 for same arm | Truncation sensitivity at k=10; do not compare across B. | primary or tuned-k result |
| `unit_recall_micro@5` / `unit_recall_macro@5` | `(c1+c2)/2` per query; micro = `Σcovered/48`; macro = mean over 24 queries | With all `m=2`, **micro = macro numerically**. `all=1 ⇔ recall=1`; `any=1 ⇔ recall>0`. Report both but do not treat as independent evidence. | standard recall@5; 48 independent units |
| `any_unit@5` | `1[c1=1 ∨ c2=1]` | OR; necessary not sufficient for `all`. Can be 1 with only one required unit covered. | success; recall; correctness |
| `doc_represented@5` | every `D_u` doc appears among docs of top5 chunks | Necessary (here docs distinct: `all=1 ⇒ doc_rep=1`) but **not sufficient**: top5 may contain non-acceptable chunks from both docs while matching zero acceptable chunks. | evidence coverage; sufficient; unit hit |
| `distinct_acceptable_source_all@5` | both units hit via acceptable chunks with distinct source docs | Here equals `all@5` because unit docs are distinct and no doc repeats; diagnostic only. | multi-hop proof; independent evidence |
| `candidate_all_units@50` (at B=50) | `1[cov_1(B)=1 ∧ cov_2(B)=1]` on full candidate list | Necessary but not sufficient for `all@5` (top5 ⊂ candidate pool). Candidate=0 ⇒ top5 all=0; candidate=1 with top5=0 ⇒ ranking/truncation gap. For non-rerank arms this is prefix/ranking loss; for hybrid+rerank it is pre-rerank candidate set vs reranked top5. Not causal attribution. | oracle recall; Recall@50; answer coverage |
| `candidate_any_unit@50` | `1[cov_1(B)=1 ∨ cov_2(B)=1]` | OR over candidate pool; easy to satisfy; descriptive only. | success; candidate recall |
| `candidate_unit_recall_micro/macro@50` | micro `Σcov_u(B)/48`; macro mean of `(cov1(B)+cov2(B))/2` | With `m=2` micro=macro; useful for partial candidate coverage; prereg draft only names `candidate_unit_recall@50` ambiguously and draft script computes micro only. | 48 independent units |
| `doc_coverage@B=50` (or drop `candidate_doc_represented@50`) | both gold docs appear among docs in candidate list | Definitions v3 §3.2 has `doc_coverage@B`; `candidate_doc_represented@50` is not a canonical name. Rename or label diagnostic. | candidate sufficiency |

**Additional logical cautions:**

1. **Unit atomicity and duplicate chunks.** A unit contributes at most 1 to coverage even if both `RP19/quote2` chunks or both `RP27/quote1` chunks appear in top5. If both chunks of one unit occupy top5 slots and none of the other unit, `all=0`, `any=1`, `recall=0.5`; `doc_represented` may still be 1 if a non-acceptable chunk from the other doc occupies another slot. This is the cleanest demonstration that `doc_represented` is not sufficient and that duplicate chunks can consume slots.
2. **Gold mapping is exact for the operational anchor**, not a semantic proof: it says the quote text appears in the chunk; it does not prove the chunk answers the query or that the other quote is independent evidence. `both_required=true` comes from LLM audit, not human validation.
3. **`all@5` is not necessary for answer correctness.** A generator could answer from parametric knowledge or other chunks without the exact quote; conversely, top5 containing the quote does not guarantee correct or faithful answer. P2R-4 does not run generation, so no answer-accuracy claim is available.
4. **Do not report `all@5` for `m=0` as vacuous true.** Here m=2 for all 24, so this is moot for P2R-4, but the evaluation code must still keep `NA` handling for safety.
5. **Candidate@50 semantics depend on arm and candidate length.** For BM25, empty/no-match queries yield a list shorter than 50 (in draft code, an empty list). "B=50 candidate depth" means requested depth; actual returned length must be recorded. Do not pad with arbitrary zero-score chunks, and do not call a BM25 empty-list candidate miss "candidate depth 50 failure" without reporting the no-match flag.

---

## 3. Dependence, selection, BM25, CI, and decomp

### 3.1 Doc reuse / cluster dependence (measured)

**Within final24:**

- 48 required units → 48 unique documents; max document reuse = **1**; no document appears in two queries and no `A_doc = B_doc`.
- Dependence remains at higher/nested levels: 48 units are nested in 24 queries (2 units/query); author model is one family (DeepSeek v4 flash) across **5 author batches**, with final24 batch sizes **7/4/4/7/2** (max 7); `p2r3_pairs36.json` has **13 topic batches** among final24, max 3 queries per topic; semantic gate used Hy4.1 flash in **8 batches**; all queries share the same corpus/index and upstream relation-yes prefilter. These are not 24 independent observations for inference; report descriptively only.
- Because doc reuse is zero, a doc-cluster CI would not capture unit nesting and would be misleading; no confirmatory cluster inference is warranted.

**Cross-experiment reuse (important disclosure missing from draft prereg):**

Compared `p2r3_final24.json` against old `p2r2_pilot_pairs24.json` (48 docs) and old valid quotes (`p2r2_pilot_validation.json`, 18 valid entries, 36 quotes):

| Overlap axis | Measured |
|---|---:|
| Old pilot docs vs final24 docs | **11 / 48** final docs (22.9%); 8 / 24 final queries have ≥1 old doc; 3 queries have both docs old (`RP18`, `RP19`, `RP34`) |
| Pair IDs | **0 / 24** overlap; 24 unique final pair IDs |
| Exact query strings (normalized) | **0** overlap with old valid queries |
| Final quote units with exact old-valid quote match | **3 / 48** (`RP08/quote2` = `PP01/quote2`, `arxiv:2509.21284`; `RP20/quote1` = `PP13/quote2`, `arxiv:2504.15253`; `RP34/quote1` = `PP19/quote1`, `arxiv:2501.13726`) |
| Final quote units with substring overlap (including exact) | **6 / 48** (3 exact + 3 additional substring: `RP02/quote1` in `PP01/quote1`, `RP05/quote1`↔`PP21/quote1`, `RP18/quote1` in `PP22/quote1`) |

Thus final24 is **pair-level held-out** relative to old P2R-2 but is **not fresh-document or fresh-evidence-unit**. `build_arxiv_public_corpus.py`'s `old_quote_leak_chunks=0` check covers only `queries_*annotated*.jsonl`, not old pilot files; it does not contradict these overlaps, but also does not license calling the final24 docs/quotes fresh. Disclose these final24-specific counts (not only the attempt-level 19/72).

### 3.2 Selection bias from clean final24

- Flow: 36 attempt pairs → 7 author-unusable (`RP01, RP10, RP11, RP12, RP15, RP21, RP30`) → 29 deterministic-valid → 29/29 Hy4.1 audited → 5 unclean → **24 clean** → final24 = first 24 clean in fixed attempt order. Clean yield is exactly 24/36 (66.7%; Wilson 50.3–79.8% recomputed, matches report); 24 is the exact threshold, not a slack margin.
- 5 unclean: `RP22` leakage_compression; `RP23/RP24/RP36` mechanical_parallel; `RP33` text2_only_can_answer + background. Clean filter defines `natural`, `one_question`, `both_required=true`, no leakage; these properties are true by construction in final24.
- Selection was on query quality/authorability and semantic properties, **not** on retrieval outcomes (retrieval not run before freeze), so there is no direct outcome-based winner's curse on retrieval metrics. Nevertheless, composition differs from raw attempt distribution and from the relation-yes pool: pairs are already from a relation-yes prefilter (BGE-neighbor/shared-acronym candidate construction), docs are paired for topical relation, and clean filtering removes single-doc/background/leaky/mechanical items. Retrieval performance on final24 cannot be generalized to raw authored queries, all relation-yes pairs, 560 queries, or a user population; direction of bias is unknown.
- Do not use `usable` or semantic-clean flags to re-select or drop items after seeing retrieval; keep all 24. `RP26` deterministic flag stays but is not a veto; report it as a known item-level flag.

### 3.3 BM25 cross-lingual caveat (measured)

- Corpus `heading+text` across 1,524 chunks contains **0 CJK characters**.
- 24 queries: query length 24–54 chars; **17/24 contain zero ASCII alphanumeric characters** (pure Chinese + Chinese punctuation); 7/24 contain 1–3 Latin tokens (`LLM`, `ParamMute`, `FaithfulRAG`, `ClinIQLink`, `IMB`, `EPPO`, `ORAC`, `RPO`, `CompSelect`, `RAG`, `RealFactBench`). All these Latin tokens occur in the target docs, but several are generic (`LLM` in 474 chunks, `RAG` in 234, `RPO` in 91).
- Under the frozen `jieba` tokenizer and English corpus, the 17 pure-CJK queries have **no query token that can match a corpus token** (corpus has no CJK; queries have no ASCII alnum). Draft `eval_p2r3_retrieval.py` BM25 returns only chunks with score > 0, so these 17 produce an empty candidate list. Then RRF receives only the dense list and its ranking is identical to dense top50 for those 17 queries. The BM25 arm is therefore effectively an English/Latin-token diagnostic on at most 7/24 queries, not a general lexical baseline.
- Required interpretation: report BM25 as **frozen legacy diagnostic only**; do not infer "BM25 weak / dense superior / RRF effective / hybrid better". Do not add translation, tokenizer changes, or mmarco comparison in this run; if a cross-lingual lexical baseline is needed, open a separate pre-registered supplemental stage with fixed translation/tokenization and one run.
- Dense is also Chinese-query vs English-abstract without translation (`bge-small-zh-v1.5` + Chinese instruction); it tests this specific bilingual configuration, not general retrieval or cross-lingual robustness.
- **Implementation/spec conflict to resolve before run:** `definitions_spec.md` §2 says BM25 index "含 heading"; both existing `run_eval.py` (line 176) and draft `eval_p2r3_retrieval.py` (line 94) build BM25 on `text` only; `p2r4_prereg.md` line 7 says corpus `heading+text` but line 12 does not state BM25 heading inclusion. Choose explicitly: (recommended for P1 baseline continuity) freeze `text`-only BM25 and label it "P1-faithful frozen legacy diagnostic; documented deviation from definitions_spec §2 heading wording"; or use heading-inclusive BM25 and label it a new configuration, not "same as P1". Do not leave the ambiguity in the prereg.

### 3.4 Exact CI vs descriptive

- Primary summary = exact arithmetic mean over the fixed 24 queries (and exact per-query table). Here "exact" means complete enumeration of 24 fixed queries, **not** inferential exactness.
- `all_required_units@5;B=50` is 24 binary query outcomes; Wilson and Clopper-Pearson are valid binomial interval formulas only under iid random sampling. final24 is a fixed, filtered, selected bank with nested units and author/topic batch structure; **both intervals are descriptive summaries only**, not population confidence intervals. If reported, pre-register reporting **both** Wilson 95% and Clopper-Pearson 95% for each arm's primary binary metric, labeled "descriptive binomial interval, non-inferential", computed from exact integer `x/24`, and never select whichever interval looks favorable. (Illustration only, not a result: 24/24 gives Wilson 95% lower ≈ 0.8620 and Clopper-Pearson 95% lower ≈ 0.8575; neither is a 95% population guarantee for this filtered bank.)
- Do **not** run exact McNemar p-values, binomial significance tests, or "trend/marginal/close to significant" claims. If paired arm differences are shown, report `b/c` counts and differences descriptively only, with no p-value and no inferential CI. Four arms are a descriptive panel, not four independent experiments; no multiplicity-adjusted confirmatory claims.
- Micro recall is over 48 units nested 2 per query; **do not compute a 48-unit binomial CI**. Because all `m=2`, micro ≡ macro numerically; report both point estimates and per-query outputs; if a variability display is wanted, query-level bootstrap is `unclustered_display` only and is not needed for primary.
- Do not use "CI excludes 0" or "interval lower bound" to claim significance, superiority, or 560 readiness.

### 3.5 Decomp A3

**Exclude from P2R-4.** Endorse `advisor_reply_p2r4.md` and `p2r4_prereg.md` §5.

Reasons: (i) A3 is a query-side intervention, not part of the frozen baseline retrieval estimand; (ii) it requires 24 additional Hy4.1 decomp generations, adding author-model dependence; (iii) deciding to run it after seeing baseline results creates selection/optional-stopping risk; (iv) current pilot is the minimal next step and n=24 is for feasibility, not arm selection. If pursued later: separate pre-registration, fixed decomp prompt, all 24 queries once, no hand editing/filtering, no selection based on retrieval results, reported separately as exploratory stage; still not confirmatory and not a P2R-3 construct validation. Do not include A3 in P2R-4 tables/report.

---

## 4. Audit of existing draft `p2r4_prereg.md` and `eval_p2r3_retrieval.py` (read-only)

**What is already correct / good:**

- Gold check recomputes `A_u` from canonical `N()` and stored `acc`, stops on mismatch; 0-based mapping verified.
- Dense: BGE-small-zh-v1.5, correct Chinese query prefix, max_seq_length=512, normalized embeddings; BM25 k1=1.5/b=0.75; RRF k=60; BGE-reranker-base; B=50; GPU cuda; one run; no mmarco/decomp; BM25 listed as legacy diagnostic; no significance tests; final24 framed as post-filter feasibility bank; no `usable` re-selection; `distinct_acceptable_source_all@5`; per-query details saved; `all@10` included.
- `build_arxiv_public_corpus.py` confirms embedding input `heading + "\n" + text` with no query prefix and max_seq 512, consistent with draft prereg line 7.

**Gaps / required fixes before freeze and run:**

1. **BM25 heading conflict (blocking ambiguity):** definitions §2 says heading-included; `run_eval.py` and draft `eval_p2r3_retrieval.py` use text-only; draft prereg is silent on BM25 heading. Resolve in prereg and code before run (see §3.3).
2. **Empty BM25 / candidate length not represented:** draft script's BM25 returns `[]` when no positive scores; 17/24 queries are expected to hit this. Prereg says "four arms same B=50 candidate depth" without saying requested-vs-actual. Add per-query `bm25_nonempty`, `bm25_n_candidates`, `rrf_equals_dense_top5/top50` diagnostics; define candidate@50 on actual `L_B(q)` with length ≤50, no padding; report RRF=dense collapse for empty-BM25 queries and do not interpret as evidence for RRF.
3. **Final24-specific old-pilot reuse missing:** draft prereg line 8 mentions only attempt-level 19/72 doc overlap. Add: 11/48 final docs, 8/24 final queries, 3 both-doc queries, 3 exact quote overlaps, 6 substring overlaps incl. exact, 0 pair/query overlap; replace "fresh" implications with "pair-level held-out only".
4. **Dependence layers missing:** add 48 units nested in 24 queries; 5 author batches (max 7); 13 topic batches (max 3); 8 semantic audit batches; same LLM family/corpus; no confirmatory cluster inference. Also add `RP26` retained, no post-hoc drop; `p2r3_pilot_validation.json` `semantic_audit="pending"` is stale and final24 audit comes from `p2r3_semantic_audit_results.json`.
5. **Metric naming/completeness:** prereg lists `candidate_unit_recall@50` without micro/macro; script computes micro only. Specify micro and macro (identical here). `candidate_doc_represented@50` is not a canonical definitions_v3 name; rename to `doc_coverage@B=50` (definition §3.2) or drop/label diagnostic. Use canonical metric IDs including `;B=50` for top-k metrics; set `metric_definition_version` to exact `rag-def-v3-20261224`, not generic `definitions_v3`. Script's JSON key `primary_all_required_units@5;B=50` is noncanonical label; canonical name is `all_required_units@5;B=50`. Report exact fractions `x/24` (and 1 decimal/2 decimals consistently), not percentages only.
6. **CI clause too vague:** draft says "可附 Wilson 95%"; pre-register exact rule (both Wilson and CP, or none), descriptive-only label, no p-values/no McNemar/no unit-level CI/no interval for differences (see §3.4). Script currently computes no intervals; can be computed from saved counts, but prereg should state exact method. No "exact CI" language.
7. **Reproducibility metadata missing:** add asset hash manifest to output/meta: DB hash, final24 hash, validation hash, definitions spec/script hashes; corpus build stats (`docs_sha256`, `max_seq_length=512`, embedding input); explicit BM25 heading flag; dense tie-break by `(-score, chunk_id)` (script uses `np.argsort` default, tie-break not explicit); reranker `max_length=512` explicit (script relies on CrossEncoder default); reranker input = raw query + chunk text (no instruction) and tie-break `(-score, chunk_id)`. If cuda unavailable, stop rather than silently falling back to CPU.
8. **Per-query miss classification:** prereg says report miss types (candidate missing vs ranking failure); script does not compute it. Add per-unit classification: `cov_u(B)=0` → candidate miss; `cov_u(B)=1 and cov_u(5)=0` → ranking/truncation miss (for BM25 empty, label language/no-match separately). Also report optional duplicate-slot/repeat diagnostics for the 2 multi-chunk units, and `top5_unique_docs` if doc_represented interpretation is shown. These are diagnostics, not primary endpoints.
9. **Scope/stop clarifications:** state no translation/mmarco/tokenizer change, no threshold/weight/reranker model change, no post-hoc corpus expansion or 560; one run; no selective retry; if gold mismatch/missing/m≠2 occurs, stop; stop after descriptive report. `p2r4_prereg.md` mostly covers this but line 15 should explicitly mention no translation and device fix.

---

## 5. Proposed exact pre-registration clauses (copy-ready, Chinese matching existing prereg style)

> 以下条款可直接并入 `p2r4_prereg.md`；替换其中含糊处。所有计数均来自本次审计实测与冻结资产；若运行前资产变更，须重新冻结并重新审计。

**§0 定性与范围**

1. 本 pilot 为 **探索性、描述性、非 confirmatory**；只描述 `p2r3_final24.json` 这一固定 **post-filter feasibility bank** 上的冻结检索管线表现。不外推到 560、总体 query 分布、生产或人类用户；不将 P2R-4 结果解释为 P2R-3 原始构念效度的独立验证，不翻案 P2R-2 Stop。
2. 本轮只做冻结检索基线四臂（Dense、BM25、RRF、Hybrid+Rerank）一次运行；不做 decomp A3/子查询、不做 answer generation/judge、不扩 corpus、不补样、不做 mmarco 或翻译 baseline 比较、不调阈值/权重/reranker/分词器。

**§1 冻结资产与金标映射**

3. 冻结资产及 SHA-256：`p2r3_final24.json = 950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46`（24 条，固定顺序 RP02,03,04,05,06,07,08,09,13,14,16,17,18,19,20,25,26,27,28,29,31,32,34,35）；`p2r3_pilot_validation.json = 961be717d983619fb669f059893bd89c6ff24bbbd82a1cd465379c98c1973744`；`definitions_spec.md = 14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86`；`definitions_v3.py = 65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d`；`rag_p2_arxiv_bge.db = 96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e`（330 docs / 1,524 chunks；512-dim；`build_arxiv_public_corpus.py` 的 `heading + "\n" + text`、无 query prefix、max_seq_length=512）。DB 仅有 `chunks` 表，模型/前缀/切块信息以 build script + corpus stats + 本 manifest 为准。
4. 金标映射用 canonical `definitions_v3.N()`（NFKC→casefold→去 Unicode 空白），对每个 unit 在 `doc_id == D_u` 的 chunk `text` 内重算全部 `A_u`，并与 `acc1/acc2` 比对：48/48 units 必须在 0-based 记录下完全一致（`DB id = acc + 1`）；24 条均 m=2、24/24 eligible、m=0=0、空 `A_u`=0、outside occurrence=0；46 units 有 1 个 acceptable chunk，2 units 有 2 个（`RP19/quote2 [640,641]`、`RP27/quote1 [1143,1144]`），共 50 行 acceptable chunks。任一不一致、空集、m≠2 或 missing → 不运行并停止报告。
5. 本 pilot 主分母固定为 **24 条 query / 48 units**；unit 覆盖按完整 `A_u` 判定，同一 unit 多个 acceptable chunks 命中任一即 1，不重复计数；不将 chunk 槽位命中数当作 unit 命中数。

**§2 数据依赖与选择披露**

6. final24 内 48 docs 互异（max doc reuse=1）；但 48 units 嵌套于 24 queries（每 query 2 units），且存在 5 个 author batches（final24 分布 7/4/4/7/2，max 7）、13 个 topic batches（max 3 queries）、8 个 semantic audit batches；同一 LLM family/同一 corpus；不得将 48 units 或 24 queries 当独立重复做确认性推断。
7. 与旧 P2R-2 pilot（48 docs；valid 18 条/36 quotes）的最终集重合：doc overlap **11/48**（8/24 queries 受影响，3 queries `RP18/RP19/RP34` 两篇均重叠）；pair overlap **0/24**；normalized query overlap **0**；final quote units 与 old valid quotes 精确重合 **3/48**（`RP08/quote2=PP01/quote2`、`RP20/quote1=PP13/quote2`、`RP34/quote1=PP19/quote1`），子串重合 **6/48**（含上述 3 个 exact + 3 个 additional substring）。因此只能称 **pair-level held-out**，不得称 fresh documents/quotes 或独立复制；replace 该披露，不得只写 attempt 层 19/72。
8. 选择流程披露：36 attempt → 7 author-unusable（RP01,10,11,12,15,21,30）→ 29 deterministic-valid → 29/29 语义审计 → 5 unclean → 24 clean → final24 按固定顺序取前 24 clean（恰为门槛，24/36=66.7%，Wilson 50.3–79.8%）；final24 的 natural/one_question/both_required/no-leakage 按 clean 定义恒真，不作独立效度证据。选择基于 query 质量而非检索结果，但构成不同、方向未知，不得外推 raw attempt/总体。`RP26` 虽保留 `multi_interrogative_suspect` flag，仍保留在 24 条内，不作 post-hoc 删除；`p2r3_pilot_validation.json` 的 `semantic_audit="pending"` 为过期字段，使用 `p2r3_semantic_audit_results.json`。
9. 不使用 `usable`/semantic-clean 重选或补样；不因任何检索结果删题、换题、调阈值或改变分母。

**§3 冻结检索配置**

10. **共同设置：** 语料 `rag_p2_arxiv_bge.db`（330 docs/1,524 chunks）；检索输出为有序 chunk id 列表 `L_B(q)`，**B=50**；top5=`L_B[:5]`，top10=`L_B[:10]`；四臂使用同一 DB/同一 chunk 文本/同一查询顺序；请求深度均为 B=50，但若某臂无匹配/候选不足，实际返回长度可 <50，必须记录实际长度，不得补零/随机补齐。仅一次运行；cuda 固定；若 cuda 不可用则停止，不切 CPU。
11. **Dense：** `models/bge-small-zh-v1.5`，query prefix `为这个句子生成表示以用于检索相关文章：`，max_seq_length=512，query 与 DB embedding 均 L2 normalize，cosine；DB embedding 按 build script 对 `heading + "\n" + text`（无 query prefix）生成；排序并列按 `(-score, chunk_id)`。
12. **BM25：** jieba 分词（冻结 `run_eval.py` tokenizer，k1=1.5, b=0.75）；**逐条明确索引字段**：本 pilot 采用与 P1 `run_eval.py` 一致的 **仅 `text`**（不使用 heading），作为 frozen legacy diagnostic，并明确记为“与 `definitions_spec.md` §2 的 heading-included 措辞不一致的 P1 实现口径”；不得同时声称符合 definitions_v3 的 BM25 heading 定义。若团队改为 heading-included，则必须标为新配置、不得称“同 P1”。无正分匹配时返回空列表（不返回任意零分补齐），记录 `bm25_nonempty`、`bm25_n_candidates`、`rrf_equals_dense_top5/top50`。BM25 仅作 legacy diagnostic，不据此推断 BM25 弱/稠密优/RRF 有效。
13. **RRF：** k=60；将 Dense top50 与 BM25 实际 top50（可为空/短列表）按 `score(c)=Σ 1/(60+rank)` 融合，取排序 top50；并列按 `(-score, chunk_id)`。当 BM25 为空时，RRF 排序与 Dense top50 相同，报告该条数，不将 RRF 解释为独立混合增益。
14. **Hybrid+Rerank：** 对 RRF top50 候选，使用 `models/bge-reranker-base`（CrossEncoder，cuda，`max_length=512`），输入为 **原始 query 文本（不加 dense prefix）+ chunk text**；按 `(-score, chunk_id)` 排序；四臂同候选文本；不调权重/阈值/模型。
15. BM25/跨语言限制：本语料 0 个 CJK 字符；17/24 query 无任何 ASCII alnum（纯中文），在该 tokenizer 下无英文词法匹配，预期 BM25 空列表，RRF 退化为 Dense；7/24 query 含 1–3 个 Latin 实体 token。必须报告 BM25 非空条数；不将 BM25 结果解释为通用词法/跨语言基线；不添加翻译或 mmarco 对照。

**§4 指标与报告**

16. **主描述性指标（四臂均报告，无 primary arm 选择）：** `all_required_units@5;B=50` = 24 条中两 unit 均至少一个 acceptable chunk 进入 top5 的比例（x/24 及百分比）。**Secondary：** `all_required_units@10;B=50`；`unit_recall_micro@5` 与 `unit_recall_macro@5`；`any_unit@5`；`doc_represented@5`；`distinct_acceptable_source_all@5`（诊断）；`candidate_all_units@50;B=50`；`candidate_any_unit@50;B=50`；`candidate_unit_recall_micro@50` 与 `candidate_unit_recall_macro@50`；`doc_coverage@B=50`（如保留；不使用非 canonical 的 `candidate_doc_represented@50` 名称）。所有 top-k 指标带 `;B=50`；candidate@50 指 B=50 候选池，不是 oracle/Recall@50。`metric_definition_version` 使用 `rag-def-v3-20261224`。
17. **定义边界：** `all_required_units@5` 只是 quote-anchor 单元覆盖；不是 answer correctness、不是 semantic sufficiency、不是 RAG 完整验证；`doc_represented@5` 必要非充分（且可能由非 acceptable chunks 满足）；`any_unit@5` 必要非充分；`distinct_acceptable_source_all@5` 在本数据等于 all，不作 multi-hop 证据；`m=2` 下 micro=macro；48 units 不独立。candidate@50 与 all@5 的差仅描述候选覆盖 vs top5 排序/截断差，不作因果/机制归因；BM25 空候选单独标“lexical/no-match”，不归入排序损失。
18. **逐条输出：** 报告每个 arm 每条 query 的 `pid`、`cov1@5/cov2@5`、`all@5`、`any@5`、`recall@5`、`doc_represented@5`、unit 首次排名（top50 或 None）、`candidate_all@50`、`candidate_any@50`、`top5_ids/top50_ids`（实际长度）、candidate miss vs ranking miss 分类、`bm25_nonempty`；保留所有 24 条，不按结果过滤。
19. **统计口径：** 主报告为 exact 24-query 算术均值 + 逐条细节；不跑显著性、不报 McNemar p、不报“显著/趋势/接近显著”、不将 CI 当总体推断。若报告区间，固定同时报告 Wilson 95% 与 Clopper-Pearson 95%（按每臂 `x/24` 计算），统一标注 “descriptive binomial interval, non-inferential”；不得择优选择区间；不做 arm 间差值 CI；不对 48 units 做二项 CI；不做 confirmatory cluster 推断。若展示 paired b/c，仅描述性、不报 p。

**§5 停止、单次运行与输出**

20. 冻结本预注册与资产哈希后再运行；一次运行，不重跑择优、不补样、不改 query/阈值/权重/reranker/分词器/指标分母，不因结果追加 arm（含 A3、mmarco、翻译）。输出 `p2r3_retrieval_results.json`、`p2r3_retrieval_report.md`；报告含四臂全表、逐条 24 条、gold mismatch 核对、依赖披露、BM25 非空诊断、限制与不能说的话。完成描述性报告即停止。

---

## 6. Claims / must-not-say

### 6.1 Allowed claims (templates; fill measured counts after one run)

- "在 final24（24 条 P2R-3 post-filter clean query；48 个 quote-anchor units；48 个唯一文档）上，冻结配置 X 的 `all_required_units@5;B=50` 为 x/24（xx.x%）；这是该固定 feasibility bank 上的描述性 quote-anchor 覆盖。"
- "同一 arm 的 `candidate_all_units@50` 为 y/24；与 `all@5` 之差仅描述候选池覆盖与 top5 排序/截断的差异，不作因果或机制归因。"
- "本数据 m=2 且无 missing，因此 `unit_recall_micro@5` 与 `unit_recall_macro@5` 数值相同；48 units 嵌套于 24 queries，不按 48 个独立样本推断。"
- "BM25 臂在本中文 query / 英文摘要设置下仅作为 frozen legacy diagnostic 报告；17/24 query 无 ASCII 词 token，BM25 空/近空导致 RRF 在对应 query 退化，不用于 BM25 与 Dense/RRF 的优劣推断。"
- "final24 是过滤后 feasibility bank，不代表 raw attempt 或总体 query 分布；P2R-3 的 clean 24/24 是过滤定义下的构造性结果；P2R-4 不验证 P2R-3 原始构念效度。"
- "未运行 decomp A3、answer generation、人工或 LLM judge answer accuracy；不能把检索覆盖当答案正确率。"
- "若报告 Wilson/CP 区间，它们是 descriptive binomial intervals（非推断），仅描述这 24 条固定样本；不外推到 560/总体。"
- "与旧 P2R-2 pilot 存在 11/48 文档、3/48 精确 quote、6/48 子串 quote 重合；final24 仅 pair-level held-out，不是 fresh-document/fresh-quote 独立复制。"

### 6.2 Must not say

- 不得说 "`all_required_units@5=1` 等于答对 / 语义充分 / RAG 已解决"；不得说 `doc_represented@5` 充分；不得说 `any_unit@5` 是成功或 recall。
- 不得说 "BM25 弱 / dense 更好 / RRF 有效 / hybrid+rerank 最优 / reranker 提升"（尤其不能作为跨语言或本 pilot 的推断）；不得说 "显著 / confirmatory / 趋势 / 接近显著 / p<..."；不得用 CI 排除 0 作优越性/显著性声明。
- 不得说 "P2R-4 验证了 P2R-3 构念效度"；不得说 "final24 代表总体 query"；不得说 "24/24 clean 证明 raw authoring/总体零错误"；不得说 "560 ready"；不得把 n=24 描述性结果外推到 560/生产/人类。
- 不得说 "fresh independent documents/quotes" 或 "独立复制"；不得忽略 11/48 文档、3/48 精确 quote、6/48 子串 quote 重合；不得说 P2R-2 Stop 被翻案。
- 不得称 `candidate_all_units@50` 为 oracle recall / Recall@50；不得称 `all@5` 为 standard Recall@5 / qrels recall；不得称 multi-hop（本数据为并列双源，不是多跳）；不得称 HUMAN gold 或 human-calibrated；不得把 Hy4.1 语义审计等同人工金标。
- 不得说 "四臂同 B=50 深度" 而不报告 BM25 实际空/短候选长度；不得把空 BM25 结果包装成排序损失；不得事后选最佳 arm、删 RP26、重选样本、加 A3/mmarco/翻译/扩池/改阈值。
- 不得声称 decomp A3、answer accuracy、citation correctness、faithfulness、refusal 或标准 recall 已测；不得把本 pilot 说成 confirmatory、外部复现或可部署证据。

---

## 7. Bottom-line recommendation

**Proceed with P2R-4 only after the draft prereg/runner fixes in §4 (especially BM25 heading resolution, empty-BM25/candidate-length diagnostics, final24-specific cross-pilot reuse disclosure, canonical metric names/micro-macro candidate recall, descriptive-only CI clause, and no-post-hoc-RP26-drop).** Metric definitions and gold mapping are otherwise sound: all 48 units are eligible and match canonical `A_u` exactly; 50 acceptable rows and 48 unique docs; no defects. Keep the pilot as a one-run, descriptive, post-filter feasibility bank; exclude A3; do not run significance tests; do not generalize.

**Absolute file written:** `C:/Users/<USER>\rag_experiment_20261223\worker_p2r4_metric_audit.md`
