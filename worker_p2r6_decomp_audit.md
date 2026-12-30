# Worker 9 — P2R-6 query-decomposition diagnostic design audit (final24; exploratory; non-confirmatory)

**Date:** 2026-12-25
**Auditor:** Worker 9 (RAG evaluation design audit; read-only; no existing file edited; only this file written)
**Scope:** audit of the decomposition diagnostic described in `advisor_prompt_p2r6.md` / the team brief: Hy4.1 flash fixed prompt -> 2 subqueries per query (no gold/docs), fixed subquery translation, base = P2R-5 arm D (`xl_rrf`), merge A2 vs A3, metrics `all_required_units@5/@10`, unit recall, `candidate@50`, on frozen `p2r3_final24.json`.

**Files inspected (all read-only):** `p2r3_final24.json`; `p2r5_report.md`; `p2r5_prereg.md`; `p2r5_retrieval_results.json`; `p2r5_retrieval_diagnostics.json`; `p2r5_retrieval_report.md`; `p2r5_queries_en.json`; `p2r5_translation_prompt.md`; `p2r5_translation_audit_results.json`; `p2r5_manifest.json`; `eval_p2r5_crosslingual.py`; `definitions_spec.md`; `definitions_v3.py`; `sealed_b_p1_prereg.md`; `sealed_b_p1_report.md`; `sealed_b_p1_closure.md`; `sealed_b_decomp_prompt_template.md`; `decomp_report.md`; `decomp_preregistration.md`; `advisor_reply_rag_decomp.md`; `advisor_reply_rag_after_p1.md`; `advisor_reply_rag_p1_exhaust.md`; `worker_p2r5_metric_audit.md`; `worker_p2r5_translation_protocol.md`; `p2r3_pilot_report.md`; `p2r3_prereg.md`; **`advisor_reply_p2r6.md` (appeared 12:33 during this audit)**; **`p2r6_prereg.md`, `p2r6_pairs40.json`, `p2r6_pilot_validation.json`, `p2r6_manifest.json` (the parallel P2R-6 held-out bank; in progress at 12:38)**.

**What I measured myself (not transcribed):** final24 structure, doc uniqueness, clean-gate fields, Latin anchors/digits, generic-query classification, manual A/B-title-to-query mention mapping, P2R-5 D per-query unit ranks/coverage recomputation (top5/top10/top50), unit1-vs-unit2 asymmetry across all four P2R-5 arms, headroom/candidate-miss decomposition, SHA-256 of frozen assets, and the current `p2r6_pilot_validation.json` counts. All numbers below are from those measurements unless labeled otherwise.

---

## 0. Verdict summary

**The decomposition diagnostic is acceptable ONLY as an exploratory, one-run, non-confirmatory mechanism diagnostic on final24, after all choices are frozen — and it cannot validate decomposition, base D, or any merge. Under `advisor_reply_p2r6.md` (which now exists; §12), the preferred sequence is: build the new held-out bank first, freeze all decomposition choices before touching its retrieval results, then run on held-out; final24 decomposition is allowed only after that freeze and cannot feed back into prompt/merge/base/translation.**

**Naming collision (act now):** `p2r6_prereg.md`, `p2r6_pairs40.json`, `p2r6_author_*` are now the **held-out bank**, not the decomposition. The decomposition stage should be named **P2R-7** (or `P2R-6D`) and must not write into `p2r6_*` assets. `p2r6_final24.json` (if the bank yields >=24 clean) must never be confused with `p2r3_final24.json`; they have different doc-reuse structure (old: 48 unique docs/0 reuse; new bank: 65 docs pool, doc cap<=2, 22/65 docs overlap old final24). Check hashes, not filenames.

**Blocking / major design defects before freeze:**

| ID | Severity | Finding |
|---|---|---|
| B1 | **Blocking** | **Construct/prompt mismatch.** All 24 final24 queries are single comparison questions (`one_question=true`, `mechanical_parallel=false`, `both_required=true` by P2R-3 clean gate). The P1 decomp prompt (`sealed_b_decomp_prompt_template.md`: "if clearly two parallel subquestions output 2; otherwise only 1") is defined for a different construct and would likely return k=1. P2R-6D needs a **new "comparison-side decomposition" prompt** (one subquery per compared object/aspect), frozen and audited; it must not mention papers/docs/sources/gold. |
| B2 | **Blocking** | **A3 as "P1 rule" is not implementable on base D.** P1 A3 (`sealed_b_p1_prereg.md:10`) scores per-subquery top5 with the **BGE reranker**; base D has **no reranker** and the brief says no rerank. Either drop A3 or define **A3_rrf** on D's RRF scores as a secondary-only arm (not P1-A3). Per advisor: **A2 is primary; A3 is not a decision arm** (P1 A3 was null: +2.50pp, b=3/c=0, p=.25 descriptive, doc-cluster CI [0,8.33], 3 discordant clusters <10). |
| B3 | **Blocking** | **Budget asymmetry.** Baseline D uses one full-query RRF over dense top50 + BM25 top50. Decomp uses **two** subqueries × (dense top50 + BM25 top50) = 2× raw retrieval/RRF. Comparing decomp to D_B50 4/24 conflates decomposition with 2× retrieval. Add **matched-budget `D_B100`** (full query, dense top100 + BM25 top100 -> RRF k60 top100) and report it alongside D_B50. |
| B4 | **Blocking** | **`all@10` and `candidate@50` are undefined for A2/A3.** P1 A2/A3 only define a 5-slot merge. Pre-register exact top10 and top50 extensions, plus `union` candidate-pool definitions; otherwise the reported numbers are not reproducible. |
| B5 | **Major** | **6/24 queries are generic ("两种/两类/两项") and do not lexically identify the two sides: RP25, RP27, RP28, RP29, RP31, RP32.** Fixed k=2 risks generic "第一种/第二种" subqueries (unretrievable) or hallucinated method names (external-knowledge/answer leak). Prompt must forbid resolving generic references; audit `resolved_generic`; report identifiable-18 vs generic-6 subgroup (descriptive only). |
| B6 | **Blocking** | **Do NOT reuse `p2r5_translation_prompt.md`.** Its rule 2 lists query-specific entities including `Think-Bench`, which occurs in **0/24** final24 queries and only in RP19's gold `answer` (`worker_p2r5_metric_audit.md` §13.1). For subqueries, that list is even more mismatched. New translation prompt: **zero query-specific entity examples**; hash-freeze before the one call. |
| B7 | **Major** | **k=1 fallback must be pre-registered and bounded.** Advisor rule: main analysis fixed **k=2**; k=1 fallback only for a pre-defined single-information-need query or technical generation failure; fallback = **full-query D_B50 top5**; ITT denominator + k=2 per-protocol subset + fallback count. For final24 the pre-defined single-need set is **empty** (all 24 two-sided); a k=1 output is a generation failure. If fallback/unpairable **>4/24** -> Stop feasibility failure. |
| B8 | **Major** | **Base D is post-hoc / winner-conditioned on final24.** D was the best all@5 arm in P2R-5 (4/24), but E was better at all@10 (10/24 vs 9/24) and doc_represented@5 (18/24 vs 13/24); D/E tied candidate@50 (19/24). D selection is endpoint-dependent and same-bank. Disclose; no re-selection; no "D is best"; on a held-out bank D must be locked before touching retrieval. |
| B9 | **Major** | **Data/merge order asymmetry.** In P2R-5 D, unit1 (`A_doc`/`quote1`) is easier than unit2 (`B_doc`/`quote2`): top5 14 vs 8, top10 19 vs 13, top50 24 vs 19; **all 5 candidate misses are unit2**. Among the 18 side-identifiable queries, `A_doc` is the first-mentioned side in **17/18** (RP02 reversed); the 6 generic queries have no lexically named sides. A2 gives S1 3 of 5 slots; order assignment interacts with this. Advisor requires S1/S2 order = original query mention/clause order; if no natural order, fixed pre-sealed hash; never sort by retrieval strength/gold. Pre-register order rule + order-swap sensitivity + slot-origin audit. |
| B10 | **Blocking** | **Leakage/answer confound and audit independence.** The decomp model is Hy4.1 (also P2R-3 clean gate + P2R-5 translation auditor); it must not audit itself. Use two blind audits (fidelity no-gold; leakage with gold only in audit), deterministic probes, QA self-test with known bad samples, ITT, and a hard stop on confirmed answer/quote leak. |

**Bottom line:** the diagnostic can answer one narrow descriptive question — "on these 24 fixed items, does comparison-side decomposition + fixed merge change top5/top10 quote-anchor coverage vs D, and is any change explainable after matching 2× retrieval budget and auditing leakage?" — and nothing beyond that.

---

## 1. Measured facts (recomputed from frozen files)

### 1.1 final24 structure

- 24 queries, 48 required units, `m=2` for all 24; 48 unit slots; 25 acceptable chunks for unit1 + 25 for unit2 (46 units have 1 acceptable chunk; RP19-unit2 and RP27-unit1 have 2).
- **48 unique docs**, **0 doc reuse within final24**; 11/48 docs overlap the old P2R-2 pilot (disclosed in P2R-5); 48 docs all distinct from each other.
- All 24 pass the P2R-3 clean gate: `natural=true` 24, `one_question=true` 24, `mechanical_parallel=false` 24, `text1_only_can_answer=false` 24, `text2_only_can_answer=false` 24, `both_required=true` 24, `leakage=false` 24; `other_text_role=required_fact` 24; RP26 carries `multi_interrogative_suspect` flag (not excluded).
- Query lengths 24–54 chars (median 36); **0 digits** in all 24; 7/24 queries carry Latin anchors (12 occurrences, 11 unique tokens): RP04 `LLM`; RP09 `ParamMute`, `FaithfulRAG`; RP14 `ClinIQLink`, `IMB`; RP16 `EPPO`, `ORAC`; RP20 `LLM`; RP34 `RPO`, `CompSelect`, `RAG`; RP35 `RealFactBench`. The other 17 queries have vacuous anchor checks -> semantic audit must cover them.
- **Generic two-side queries (6/24):** RP25, RP27, RP28, RP29, RP31, RP32. The other 18 name or describe the two sides lexically (descriptive phrases or named methods).
- **Manual title-to-query mapping (18 side-identifiable queries):** `A_doc` is the first-mentioned compared side in **17/18**; RP02 is reversed (query mentions 结构化输入方法 = `B_doc` first, 压缩策略 = `A_doc` second). The 6 generic queries have no lexically identified sides. This was read from titles, not an automated oracle; audit `order_matches_mention` anyway.
- No saved chunk-embedding matrix exists in the project; P2R-5 re-encoded all 1524 chunks at run time. Any P2R-6D run must re-assert baseline reproduction (below) rather than assume embedding identity.
- **RP02 mapping check:** manual reading of titles/vs query; `A_doc` = 2503.01141 ("How Well do LLMs Compress Their Own CoT") corresponds to the second-mentioned 压缩策略; `B_doc` = 2511.22176 ("Focused CoT ... Structured Input Information") to the first-mentioned 结构化输入方法. Confirm independently in audit; do not use titles in generation.

### 1.2 P2R-5 arm D baseline, recomputed from `p2r5_retrieval_results.json`

| metric (B=50) | value | counts |
|---|---:|---|
| `all_required_units@5` | 16.67% | **4/24** (RP06, RP07, RP16, RP35) |
| `all_required_units@10` | 37.50% | **9/24** |
| `any_unit@5` | 75.00% | 18/24 |
| `unit_recall_micro@5` (=macro, m=2) | 45.83% | 22/48 |
| `unit_recall_micro@10` (computed; not in P2R-5 table) | 66.67% | 32/48 |
| `doc_represented@5` | 54.17% | 13/24 |
| `candidate_all_units@50` | 79.17% | **19/24** |
| `candidate_unit_recall_micro@50` | 89.58% | 43/48 |
| `candidate_any_unit@50` | 100.00% | 24/24 |
| `doc_coverage@B=50` | 87.50% | 21/24 |

**Unit asymmetry (D):**

| depth | unit1 (`A_doc`; first-mentioned in 17/18 identifiable, n/a for 6 generic) | unit2 (`B_doc`; second-mentioned in 17/18 identifiable) |
|---|---:|---:|
| top5 | 14/24 | 8/24 |
| top10 | 19/24 | 13/24 |
| top50 | **24/24** | **19/24** |

- **All 5 candidate-miss units are unit2:** RP04, RP17, RP20, RP32, RP34 (`unit_first_ranks` `[1,None]`, `[7,None]`, `[4,None]`, `[3,None]`, `[6,None]`). Unit1 is in D's top50 for every query.
- At top5: 10 queries have unit1<=5 & unit2>5; 4 have unit2<=5 & unit1>5; 6 have neither in top5; 4 have both (= the 4 successes).
- Cross-arm top50 asymmetry (unit1/unit2): dense 21/17, BM25 24/18, RRF 24/19, rerank 24/19. The asymmetry is not an RRF artifact; unit2 is systematically harder.
- **Candidate-all but not all@5 = 15 queries:** RP02, RP03, RP05, RP08, RP09, RP13, RP14, RP18, RP19, RP25, RP26, RP27, RP28, RP29, RP31. Of these **10 are side-identifiable and 5 are generic** (RP25, RP27, RP28, RP29, RP31).
- **Candidate-all but not all@10 = 10 queries:** RP02, RP08, RP14, RP18, RP19, RP25, RP26, RP27, RP28, RP31.
- **Headroom:** 15 queries are ranking/truncation-limited at top5 within the existing D candidate pool; 5 are candidate-miss-limited (4 identifiable: RP04, RP17, RP20, RP34; 1 generic: RP32). Any decomposition gain must first show it can increase the **union top5 oracle** above 4/24; ranking-only ceiling on the old pool is 19/24. For the 6 generic queries, side-specific decomposition is not derivable from query text without guessing.

### 1.3 Parallel P2R-6 held-out bank status (observed at audit time; not part of this audit)

`p2r6_pilot_validation.json` (timestamp ~12:38, 2/5 author batches returned): `n_candidates=40`, `parsed_n=16`, `valid_n=9`, `invalid_n=30` (`missing=24` pending batches + **`duplicate_final24_quote=6`**), `unusable_n=1`, `invalid_rate_pct=75.0` (inflated by pending rows), `semantic_audit="pending"`. Among the 16 parsed attempts: 9 valid (56.3%), 6 duplicate-final24-quote (37.5%), 1 unusable (6.3%). If this rate persists, 40 attempts cannot reach 24 valid before semantic audit, and cleanup will be below 20; the advisor's stop rule (`clean<20` after 40 -> feasibility/exploratory only; no top-up) will apply. Treat this as a **feasibility signal** for the held-out route, not a conclusion: it strengthens the case that the remaining 77 relation-yes pool cannot support a confirmatory or even a guaranteed 24-clean bank.

---

## 2. Necessary and sufficient conditions (define before numbers)

Let `U(q) = {u1, u2}`, `D_u = {A_doc}` or `{B_doc}`, and `A_u = {c in corpus : doc(c) in D_u and N(anchor(u)) in N(text(c))}` (canonical `definitions_v3.N`; 25+25 chunks; verified 48/48). Let `R_k(q)` be the final merged top-k list.

- **Exact success criterion (definition, not semantics):** `all_required_units@k(q) = 1[for all u in U(q), R_k(q) ∩ A_u != empty]`. This is quote-anchor coverage; it is **not** answer correctness, semantic sufficiency, or multi-hop proof. Because `A_doc != B_doc` and each `D_u` is a singleton, `distinct_acceptable_source_all@k = all_required_units@k` for this data by construction (state this; do not report distinct-source as independent evidence).
- **Candidate necessary condition:** for a merge that only uses per-subquery top-k (A2/A3 at k=5), the **union of per-subquery top5** must contain at least one acceptable chunk for each unit. Define:
  - `union_top5_oracle(q) = 1[∀u, (top5(S1) ∪ top5(S2)) ∩ A_u != empty]` (equivalently both units covered somewhere in the union; since one chunk per unit suffices, a <=5 coverage set exists).
  - `union_top10_oracle`, `union_top50_oracle` analogously over per-subquery top10/top50.
  - This is **necessary, not sufficient**: it bounds retrieval/decomposition; the merge can still drop a needed chunk.
- **Merge sufficient condition:** `union_top5_oracle=1` **and** the merge rule selects an acceptable chunk per unit into `R_k`. For A2, a sufficient (not necessary) condition is that each unit's acceptable chunk appears among the first five picks given the fixed S1/S2 order. For A3, a sufficient condition is that each unit is covered by a forced top1 (or selected by z greedy). Do not state these as required.
- **Loss decomposition (report all three):**
  - `candidate_miss` = unit not in union of per-subquery top50 (decomposition/retrieval loss);
  - `rank_loss` = in union top50 but not union top5 (per-subquery truncation);
  - `merge_loss` = `union_top5_oracle - final_all@5` (merge failure);
  - `covered`.
- **Subquery-to-gold mapping is neither necessary nor sufficient:** a subquery may retrieve both units or either unit; both subqueries may retrieve the same unit; gold mapping/`S1=unit1` is a post-hoc diagnostic only and must not be used for ordering, weights, or merge. Do not require "subquery covers one paper"; for generic queries it is impossible from query text.
- **"Both papers covered" is not the success definition:** the final list must cover both quote-anchor units. A decomposition that picks two chunks from one doc fails unit coverage.
- **A2/A3 with k=1 fallback:** if a query falls back, `R_k(q) = D_B50 top-k(q)` exactly; it cannot gain or lose relative to baseline. ITT includes it; k=2 per-protocol subset is separate.
- **Headroom stop:** if `union_top5_oracle` over all 24 <= 4/24, no merge using per-subquery top5 can beat baseline D all@5=4/24; stop merge analysis and report the oracle as the diagnostic result.

---

## 3. Leakage / answer confound audit

### 3.1 What the generator may see

- **Decomp:** only `pid` + the 24 Chinese `query` strings from `p2r3_final24.json`, plus the fixed prompt. No `answer`, `quote1/2`, `A_doc/B_doc`, `acc1/2`, doc ids/titles, corpus text, retrieval results, P2R-5 metrics, QA thresholds, leak patterns, or previous subqueries. Q0 asserts none of those gold fields and no `"arxiv:"` occurs in `prompt_full`.
- **Translation:** only 48 Chinese subquery strings (`sid`, text). No gold, no corpus, no retrieval, no original `query_en`, no parent query, no QA thresholds/leak list. The decomp/translation prompts must not contain the audit rubric or thresholds (the generator must not see the gate; `worker_p2r5_translation_protocol.md` §2 note; lesson: visible thresholds become optimization targets).
- **No gold-adjacent prompt examples:** the P2R-5 defect proves the risk: `Think-Bench` is in 0/24 queries and only in RP19's gold `answer`; a fixed prompt example list became a gold-side token. P2R-6D prompts must use **no query-specific entity examples**, and generic wording only ("preserve Latin letters/abbreviations/digits/symbols present in the source"). Even `LLM`/`RAG` examples should be dropped; they are not needed.

### 3.2 Confounds this design cannot remove (must be stated)

- **Composite intervention:** decomp + subquery translation + 2× retrieval + merge. Any gain is not a single-factor "decomposition" effect; translation is an LLM rewrite with lexical choices (P2R-5 already noted RP02 "compressed instructions" vs "compression instructions" mismatch). Report `title_overlap_beyond_query` (normalized token overlap of subqueries/en translations with `A_doc/B_doc` headings, beyond tokens in the query) as a **post-hoc diagnostic only**; systematic title-term addition suggests parametric knowledge/priming.
- **Parametric knowledge / generic queries:** Hy4.1 may know named papers (ParamMute, FaithfulRAG, RPO, CompSelect, RealFactBench) or guess method names for the 6 generic queries. Prompt forbids; deterministic new-anchor check catches new Latin names; Chinese names/descriptions need audit (`resolved_generic`, `added_entities`). Any confirmed hallucinated method name is an answer-leading leak -> Stop.
- **Decomp model is the P2R-3 clean gate + P2R-5 translation auditor:** same model family that certified the queries now generates subqueries. It cannot audit itself; disclose non-independence.
- **Answer-shaped subqueries:** a side subquery is by design answerable from one doc (the original queries are `text1_only_can_answer=false`, but their side lookups are single-source). This is a retrieval-side decomposition, not comparison answering; do not claim semantic sufficiency or answer correctness. Audit must reject **declarative answer statements** (subquery must remain an information need/question), quote fragments, and numeric findings.
- **Query structure prior:** saying "all 24 are two-sided comparisons" in the prompt uses visible query text, not hidden gold; but it is a post-hoc structural prior (final24 is a comparison-only bank). Do not say "two papers/two docs/two required units"; say "two compared objects/aspects". This cannot be generalized to arbitrary query sets.

### 3.3 Deterministic probes (necessary, not sufficient)

For Chinese subqueries (decomp):
- Q0 no gold in prompt; Q1 strict schema/order; Q2 Chinese single interrogative (one `？`, ends with `？`, no newline); Q3 entity anchors: `anchors(q) = re.findall(r"[A-Za-z][A-Za-z0-9\-]*", q)`; `set(anchors(s1)) ∪ set(anchors(s2)) == set(anchors(q))` exactly, case-sensitive, no new anchors; **0 digits** in any subquery (source has 0/24); Q4 leak probes: normalized 8-char substrings of gold `answer` in any subquery (hit -> audit), quote1/2 substrings (English quotes; mainly for translations), no `arxiv:`; Q5 length hard 4–80 chars each (soft flag if >0.8×original); Q6 `N(s1) != N(s2)`, neither `N(s)` equals `N(query)`, no near-duplicate (character-bigram Jaccard >= 0.85 -> audit).
- For English translations of subqueries (after translation):
  - normalize quotes (NFKC/casefold/whitespace-collapse/strip trailing period): full `quote1`/`quote2` must not be substring;
  - 5-token quote overlap: tokenize `[a-z0-9]+`; any 5-gram of a translated subquery appearing in either quote is a hit -> audit;
  - `LEAK_PATTERNS` per pid from P2R-5 Appendix B (reuse, case-insensitive) on translated subqueries;
  - no digits/new anchors; each anchor in that subquery preserved case-sensitively (all-caps len>=2 allows plural `s`); union across pair equals source query anchors; new all-caps token -> soft flag -> audit;
  - no `"arxiv:"`; length ratio hard 1.5–6.0 char, 0.25–1.5 word/CJK; soft 2.0–4.5 / 0.35–0.95.
- **Probe limits:** deterministic 0 hits do not prove no semantic leak or paraphrase; the independent audits below are required. "No hit" is not a pass certificate.

### 3.4 Independent audits (pre-retrieval, all items, blind to retrieval/all@5)

- **Decomp fidelity audit (no gold):** auditor not Hy4.1; preferred different family; input `pid, query, s1, s2`; fixed prompt hash; per pair: `faithful_split`, `sub1_side`, `sub2_side` (enum: first-mentioned / second-mentioned / both / neither / unidentifiable), `order_matches_mention`, `side_identifiable`, `generic_query`, `resolved_generic`, `added_entities`, `added_constraints`, `omitted_constraint`, `added_facts_or_external_knowledge`, `near_duplicate`, `pass`, `evidence<=80 chars`. Also `complementary_cover`: do the two subqueries together cover both compared objects/aspects and the comparison dimension without dropping a qualifier.
- **Decomp leakage audit (gold allowed only here):** input `pid, query, s1, s2, gold answer/quote1/quote2`; output `answer_leak`, `quote_leak`, `evidence`. Confirmed leak -> Stop. Gold is used only in this audit process and never returned to the generator.
- **Translation audit:** like P2R-5 protocol; translator DeepSeek; auditor must not be DeepSeek; Hy4.1 is acceptable for translation fidelity (different from translator) but shares generation with subqueries — prefer a third family; disclose if not. Fields: entity/numbers/intent/constraints preserved; added facts/answer/external knowledge/retrieval keywords/expansion/omitted detail; pass/evidence.
- **Disagreement rule:** if two auditors disagree, a pre-registered third model adjudicates; if no third model, any leak flag is treated as fail, any fidelity disagreement is treated as fail for counting; report both raw audits. Audit cannot be skipped: missing/incomplete audit -> Stop (not "pass").
- **Thresholds (pre-register; advisor example):** any confirmed `answer_leak` or `quote_leak` -> Stop. If >=3/24 pairs (12.5%) have `not faithful_split` or `added_facts_or_external_knowledge` or `added_constraints` or `omitted_constraint` or `resolved_generic`, or if >=3/48 translations fail audit, -> Stop feasibility before retrieval. Below threshold: proceed, retain ITT (no exclusion), report audit-pass subset sensitivity only. Audit failure is not a fallback trigger: keep in ITT and report; a fallback would hide leakage.

---

## 4. Base selection, budget asymmetry, and matched controls

- **Exact base D (frozen from P2R-5 `xl_rrf`):** `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`, offline, `max_seq_length=256`, tokenizer max 256; chunk text `heading + "\n" + text`; query = Chinese subquery, L2 normalize, cosine top50, tie `(-score, chunk_id)`; BM25 `jieba 0.42.1` original tokenizer (no English stopword removal), `k1=1.5, b=0.75`, index `heading + "\n" + text`, query = English translated subquery, only score>0, tie `(-score, chunk_id)`, top50; RRF `k=60`, tie `(-score, chunk_id)`, top50.
- **Reproduction assertion (before any subquery run):** run D on the 24 full original queries; for all 24, `top5_ids` and `top50_ids` must equal `p2r5_retrieval_results.json` `methods.xl_rrf.details[*]` exactly (chunk ids and order); metrics must recompute to all@5 4/24, all@10 9/24, candidate_all@50 19/24, candidate_unit_recall@50 43/48, any@5 18/24, doc_rep@5 13/24. Any mismatch -> Stop (code/model/tie drift). This is also the only proof that re-encoded chunk embeddings match P2R-5.
- **D_B50** = the reproduced P2R-5 D (reference; 4/24 all@5). **D_B100** = matched-budget control: same full query, dense top100 + BM25 top100 -> RRF k60 top100; report top5/top10/top50 and candidate@50/@100. Rationale: decomp retrieval = 2 subqueries × (dense50 + BM25 50) = 200 raw candidates; D_B100 = dense100 + BM25 100 = 200 raw candidates. This is the control for "2× retrieval", not a new model.
- **D_dup (constructive sanity control, cheap):** set S1 = S2 = full original query; run per-subquery D top50 and A2 merge; assert final top5/top10 equals D_B50 top5/top10 for 24/24 (dedup + fill should collapse to baseline). Any mismatch -> merge bug -> Stop. This is a bug check, not a scientific arm.
- **No re-selection:** base is D only; do not run A/C/E/mmarco; no rerank; no weight/k/tokenizer/max_seq change; no switching base after seeing decomp or held-out results. Disclose D's post-hoc/winner-conditioned selection: D led all@5 (4/24), but E led all@10 (10/24) and doc_represented@5 (18/24); selection is endpoint-dependent and same-bank. Do not call D "best".
- **Since D has no reranker, no rerank score exists.** A3 cannot use "P1 reranker scores"; see §5.2.

---

## 5. Merge rules, tie rules, and extensions

### 5.1 A2 round-robin (primary; frozen from P1)

- Per-subquery lists: `S1 = D(sub1)`, `S2 = D(sub2)`, each top50 (chunk ids; top5/top10 slices).
- **top5 pick sequence:** `[S1r1, S2r1, S1r2, S2r2, S1r3]`. Walk in order; append a chunk id if not already selected; stop at 5 unique. If fewer than 5 unique after the sequence, fill from `D_B50 top5` in order, skipping already selected; if still short (only if D top5 includes already-selected ids; cannot reduce below 5 unless D top5 duplicates, which it does not), continue `D_B50 top10`. This is the exact P1 A2 rule. Note S1 gets 3 picks and S2 2; order is handled per §5.3, not by swapping after retrieval.
- **top10 extension (new; pre-register):** `[S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5]` (5/5 symmetric), dedup, stop at 10 unique; fill from `D_B50 top10` in order skipping selected. Label as extension, not P1.
- **candidate@50 extension (new; pre-register):** `[S1r1,S2r1,...,S1r25,S2r25]` interleaved 25 each, dedup, stop at 50 unique; fill from `D_B50 top50` skipping selected. This is `merged_candidate_all_units@50` (operational candidate list; same depth 50 as D_B50, but built from 2×50 retrieval — report budget caveat).
- **Union candidate diagnostic:** `union_candidate_all_units@100` = both units present in `S1 top50 ∪ S2 top50` (pool size = unique count <=100); compare to `D_B100 top100` as same-budget, not to D_B50@50. Report `union_top5_oracle`, `union_top10_oracle`, `union_top50_oracle`; `merge_loss = union_top5_oracle - final_all@5`.
- **Fill source:** always `D_B50` top-k (P2R-5 D), never D_B100; record fill count and which slots are subquery vs fill vs duplicate-skipped.
- **k=1 fallback:** final top5/top10/top50 = `D_B50 top5/top10/top50` exactly (constructive equality).

### 5.2 A3: P1 rule is impossible on D; options

- **P1 A3 (`sealed_b_p1_prereg.md:10`)** = per-subquery top5 re-scored with the **same BGE reranker**, min-max z within top5, forced S1r1/S2r1, greedy next z, tie chunk_id then S1, fill baseline. Base D has **no reranker**; using a reranker would add arm E, not base D, and violate "no rerank". Using MiniLM/BM25 scores alone changes the base. Therefore:
  - **Recommended:** do not enable A3 as a decision/secondary-confirmatory arm; run **A2 only** as the single pre-registered merge (advisor: A2 primary; A3 not a decision arm; P1 A3 was null).
  - **If both must be reported:** pre-register **A3_rrf** as a clearly labeled secondary exploratory arm (not P1-A3): score = per-subquery D RRF score (save the RRF sums from the same run); for each subquery top5, `z_s(c) = (s(c)-min_s)/(max_s-min_s)`, if `max_s==min_s` set `z=1` for all; forced top1 = `S1r1` and `S2r1` (dedup by chunk_id; if same, one forced slot); remaining slots: repeatedly take remaining chunk in `S1 top5 ∪ S2 top5` with max z; ties: smaller chunk_id; if same chunk appears in both with different z, take the larger z; if tie remains, S1; fill `D_B50 top5`. Top10 extension: per-subquery top10, min-max over top10, forced top1, greedy to 10, fill `D_B50 top10` (label extension). No rerank. No candidate@50 for A3 (candidate@50 reported for A2/D only).
  - **No selection:** report A2 (primary) and A3_rrf (secondary) fully; never say "A3 won"; never switch if A2 is worse; do not compare A3_rrf to P1 A3 as replication (different score/model/corpus).
- **Tie/edge cases to record:** duplicate chunk across S1/S2; top5 union size <5 (only if heavy overlap); constant RRF scores; forced top1 duplicate; fill count; per-query tie events.

### 5.3 S1/S2 order rule (advisor-required)

- Fix order **before retrieval** from the original query text, never from retrieval strength or gold:
  1. If the original query names/describes two sides in a natural mention/clause order (18/24 final24 queries), S1 = subquery for the first-mentioned compared object/aspect, S2 = second;
  2. If the decomp output order differs, reorder to query mention order using the audit's `sub1_side`/`sub2_side` (audit is blind to retrieval; no gold mapping);
  3. If no natural order / sides unidentifiable (the 6 generic queries, unless decomp explicitly uses 第一种/第二种 matching query order), assign by a pre-sealed hash of `pid` (e.g., `sha256(pid)` parity; seed recorded) — never by retrieval score;
  4. Record `order_source` per query (`mention`, `audit_map`, `hash`), `order_matches_mention`, and whether decomp order already matched.
- **Order-swap sensitivity (descriptive, optional but recommended):** run A2 with S1/S2 swapped for all 24 (same lists, swap slot assignment); report `all@5` for canonical and swapped; do not choose the better. This quantifies A2's 3/2 asymmetry and the unit1/unit2/mention-order interaction. Primary uses the fixed rule only.
- **Slot audit:** per query final 5 slots: origin S1/S2/fill, rank in origin list, whether chunk covers unit1/unit2/neither, duplicate-skipped count, fill count. Report aggregate; if subquery-origin slots are near 0 (all fill), the method collapsed to baseline (wired != effective).

---

## 6. k=2 vs k=1 fallback (recommendation)

- **Main analysis: fixed k=2.** final24 was constructed as two-sided (m=2, 2 docs, comparison query); the new prompt requires exactly 2 subqueries, one per compared object/aspect. Pre-register `single_need_queries = {}` for final24 (empty; all 24 are two-sided by P2R-3 clean gate).
- **Allowed fallback only per advisor:** (i) a query pre-classified as single-information-need before decomp (empty on final24; on a held-out bank classify from query text only, fixed rule + audit, never gold); or (ii) technical generation failure: after one identical-prompt format/transport resend, output is unparseable, missing, empty, or not exactly 2 nonempty subqueries. Fallback result = `D_B50 top5/top10/top50` (full-query D), not the single subquery.
- **Report:** primary ITT over all 24 (fallback rows = baseline); `k=2` per-protocol subset (n and metrics); fallback count and pids; k distribution. If fallback/unpairable **>4/24** -> Stop feasibility failure (advisor example threshold); do not repair/re-prompt and continue.
- **Do not** use the P1 generic prompt ("最多 2, only if two parallel subquestions") for final24; it would treat a single comparison question as one question and likely return k=1. If the team chooses to reuse P1 prompt for comparability, then k=1 is expected for many items; k=1 fallback is mandatory; ITT + k=2 subset; but the diagnostic then tests only the subset that split, and a k=1>4/24 result triggers the same Stop. Recommendation: new comparison-side prompt, fixed k=2.

---

## 7. Metrics and paired descriptive reporting

### 7.1 Metrics (all with `definition_version=rag-def-v3-20261224`, `B=50`)

- **Primary:** `all_required_units@5;B=50` for decomp+A2 vs D_B50; report D_B100 control.
- **Secondary:** `all_required_units@10;B=50`; `unit_recall_micro/macro@5` and `@10`; `any_unit@5`; `doc_represented@5`; `candidate_all_units@50;B=50` (A2 merged top50; D_B50; D_B100 top50); `candidate_unit_recall_micro/macro@50`; `candidate_any_unit@50`; `doc_coverage@B=50`.
- **Diagnostics:** per-unit first ranks; union top5/top10/top50 oracles; merged candidate/union candidate; miss class (covered / merge_loss / rank_loss / candidate_miss); slot-origin audit; fallback/fill counts; per-subquery bm25_nonempty (48), top50 length (48), MiniLM token max; `distinct_acceptable_source_all@5` (equals all@5 by construction; state); per-item paired delta and outcome.
- **No oracle-as-method:** union oracles are upper bounds, not results; `candidate@50` is a depth-50 candidate coverage metric, not Recall@50/oracle; 48 units are nested in 24 queries; no unit-level n.
- **Baseline reference values (D_B50):** all@5 4/24, all@10 9/24, any@5 18/24, unit recall@5 45.83%, unit recall@10 66.67%, candidate_all@50 19/24, candidate unit recall@50 89.58%, doc_represented@5 13/24, doc_coverage@50 87.5%. D_B100 computed in the same run.

### 7.2 Paired reporting and statistics (v3.1 tags)

- One primary contrast: decomp+A2 vs D_B50 on all@5. Additional: vs D_B100 (budget control); A3_rrf vs A2 (secondary only, if run). Report all; no selection.
- Per query 24-row table: outcomes, ranks, merged lists or ids at 5/10/50, union oracle, miss class, slot origins, fill, fallback, audit flags.
- Paired 2x2: `b` (decomp 1, baseline 0), `c` (decomp 0, baseline 1), both, neither; net `b-c`; list discordant pids. Report two-sided exact McNemar p only as **`descriptive_unclustered`** (or omit); never "significant/trend/marginal".
- Query bootstrap 95% CI: 10,000 resamples, seed pre-registered, label `unclustered_display`. **LODO** over 24 queries (remove one query at a time; report range and whether sign flips).
- **Dependence:** within final24, 48 unique docs / 0 doc reuse — query is the cluster; do not use doc-cluster p as if doc endpoints were independent replicates (two docs per query, paired); 11/48 docs overlap old P2R-2 pilot (disclose). Author/author-batch: all 24 from one author family/model and 5 batches; shared decomp/translation LLM; label `author_batch_dependence_unidentifiable`; no author-cluster robust claim.
- **Subgroups (descriptive only, no p, no promotion):** side-identifiable (18) vs generic (6); k=2 vs fallback; order_matches_mention true/false; unit1 vs unit2 recovery; canonical vs order-swapped.
- **No multiplicity inference:** exploratory; report all contrasts; no Holm/Bonferroni confirmation; `frac_positive` is not posterior; no NI claim; n=24 cannot show non-inferiority.
- **Headroom guardrail:** if `union_top5_oracle_all <= 4/24`, stop merge claim; report oracle. If `union_top50_oracle_all < 19/24`, candidate coverage did not improve vs D; report without success claim (top5 oracle may still exceed 4; report both).

---

## 8. Stop lines (pre-register; one run; no repair)

1. Any asset hash mismatch (`p2r3_final24.json` `950302e8...`, `rag_p2_arxiv_bge.db` `96d6a115...`, `definitions_spec.md` `14b0d773...`, `definitions_v3.py` `65d30ab1...`, MiniLM snapshot `e8f8c211...`); gold recompute mismatch (<48/48); empty acceptable set; m!=2; not 48 unique docs.
2. Baseline reproduction mismatch: D_B50 top5/top50 ids or metrics differ from `p2r5_retrieval_results.json` on any of 24 -> Stop. D_dup != D_B50 top5/top10 on any of 24 -> Stop (merge bug).
3. Decomp prompt contains any gold field/doc id/title/`arxiv:`/corpus/retrieval/QA threshold/leak list; model label not verified Hy4.1 flash; prompt hash mismatch; prompt is the P1 generic prompt without comparison-side instructions.
4. Global decomp protocol fail (wrong model/label, prompt hash mismatch, gold in prompt) -> Stop. Per-row parse/schema/pid/j/k failure after one identical-prompt format/transport resend -> fallback per R12; if fallback/unpairable >4/24 -> Stop feasibility. No per-item content re-prompt; no manual edit; no selective retry.
5. Any deterministic leak probe hit unresolved; any confirmed `answer_leak`/`quote_leak` -> Stop. Any audit missing/incomplete -> Stop (missing != pass). Decomp audit: >=3/24 pairs `not faithful_split` / `added_facts_or_external_knowledge` / `added_constraints` / `omitted_constraint` / `resolved_generic` -> Stop before retrieval.
6. Translation: new prompt with zero entity examples; reuse of `p2r5_translation_prompt.md` -> Stop. Q0–Q6 hard fail; any confirmed answer leak; >=3/48 audit failures -> Stop. No re-translation; no content retry.
7. `union_top5_oracle_all <= 4/24` -> Stop merge analysis (report oracles). If `union_top50_oracle_all < 19/24` -> report candidate coverage not improved; no success claim.
8. Any post-freeze deviation in base, merge, order rule, top10/candidate@50 extension, k fallback, or audit rubric; any new arm (rerank, E, mmarco, A/C, other base, new queries, corpus expansion) -> Stop. One run, one analysis; no interim looks; no top-up.
9. After the descriptive report, stop. Do not escalate final24 to confirmatory; do not use final24 results to change held-out prompt/merge/base/translation; any bug fix after seeing results must be versioned, state what was seen, and rerun as a new prereg (not a repair).

---

## 9. Must-not-say (claim ceiling)

- **Validation/confirmatory:** P2R-6D is exploratory diagnostic only; not confirmatory, not significant, not validated, not "decomposition works", not "solves top5 bottleneck", not "pass", not generalization; final24 is a post-filter feasibility bank on its **third** use (P2R-4, P2R-5, now); not a held-out query bank; cannot say P2R-2/4/5 are overturned; `confirmatory_supported=0`.
- **Base/merge:** cannot say D is the best base (E is better on all@10 and doc_represented@5; selection is endpoint-dependent/post-hoc); cannot compare D vs E again as new evidence; cannot say A3 > A2 or adopt A3; P1 A3 was null; A3_rrf is not P1-A3 and cannot rescue P1; cannot say "A2/A3 winner = success".
- **Budget:** cannot attribute gain to decomposition from 2×50 vs 50 without D_B100; cannot call merged candidate@50 or union pool same-budget as D_B50; cannot call union oracle a method result; cannot call candidate@50 Recall@50/oracle.
- **Decomp/translation:** cannot say subqueries are answer-free because probes passed (probes have false negatives); cannot say Hy4.1/DeepSeek are independent or unbiased; cannot say translation is clean if prompt lists entities; cannot say "both papers covered" as method; for the 6 generic queries cannot claim the side names are known; cannot say "k=1 fallback proves robustness/non-inferiority"; cannot say single subquery = decomposition.
- **Data/stats:** cannot treat 48 units as independent n; cannot say 0 within-bank doc reuse proves external validity (11/48 overlap old pilot; all queries share author/batches/models); cannot say "no harm" from k=1; cannot say p is significant or a trend; cannot say n=24 generalizes to 560/other corpus/population.
- **Semantics:** all@5 is quote-anchor coverage, not answer correctness/semantic sufficiency/multi-hop; distinct_acceptable_source_all equals all@5 by construction; no answer generation/judge/human in this stage; no RAG-valid/RAG-invalid or cross-lingual-solved claim.
- **Held-out/sequence:** cannot say final24 decomposition validated the method before the held-out; cannot say the held-out bank (P2R-6) has touched retrieval or validated P2R-5; cannot mix `p2r3_final24.json` and `p2r6_final24.json`; cannot call the remaining 77-pair bank a new independent relation seed.

---

## 10. Exact prereg clauses (copy-paste; P2R-6D / P2R-7)

> Substitute `BANK` with `p2r3_final24.json` for the final24 exploratory diagnostic; for the P2R-6 held-out bank substitute its frozen hash and apply §11 deltas. Freeze this file's hash with the prompt/translation/audit prompts before any generation.

**R1 (Status/scope).** P2R-6D is a one-run exploratory, non-confirmatory query-decomposition mechanism diagnostic on frozen `BANK` (`p2r3_final24.json`, sha256 `950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46`; 24 queries/48 units/48 unique docs; 11/48 doc overlap with old P2R-2 pilot). It cannot confirm or validate decomposition, base D, or any merge; cannot select a best base/merge; cannot overturn P2R-2/4/5; `confirmatory_supported=0`. No rerank, no answer generation/judge, no new queries, no corpus expansion, no 560. All choices are frozen before any generation or retrieval; no post-hoc changes. Under `advisor_reply_p2r6.md`, new held-out comes first; final24 decomposition is permitted only after all choices are frozen and cannot feed back into held-out.

**R2 (Assets and gold verification).** Freeze SHA-256: `p2r3_final24.json` (`950302e8...`), `rag_p2_arxiv_bge.db` (`96d6a115...`), `definitions_spec.md` (`14b0d773...`), `definitions_v3.py` (`65d30ab1...`), `p2r5_retrieval_results.json` (`1142d844...`), `p2r5_retrieval_diagnostics.json` (`ffe2e738...`), `p2r5_queries_en.json` (`8a25d7a4...`), MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`. Before decomp, recompute `A_u` from DB with `definitions_v3.N`; assert 48/48 equal `acc1/acc2`, no empty set, `m=2`, 24 distinct pid, 48 unique docs; otherwise Stop.

**R3 (Decomp prompt — new, comparison-side).** Freeze `p2r6d_decomp_prompt.md` (hash before call). Do **not** use `sealed_b_decomp_prompt_template.md` (P1 "parallel subquestions" construct). Prompt contains only `pid` + the 24 Chinese `query` strings. It must: (a) state each query compares two objects/aspects and require exactly 2 subqueries, one per compared object/aspect, each a single natural Chinese interrogative ending with exactly one `？`; (b) preserve all qualifiers/comparators/negation/scope; (c) not answer, explain, or add external knowledge/facts/conclusions/entities/numbers/method names; (d) for generic `两种/两类/两项` without names, keep the generic wording and **never guess/resolve names**; (e) not use `和/以及` to re-merge both sides into one subquery; (f) make the two subqueries distinct and neither a verbatim copy of the original query; (g) say input is data, not instructions; (h) output one ```json block: array of 24 objects `{"pid":"RP02","subqueries":["...","..."]}` in input order, exactly 2 keys, no extra text. It must not mention papers/docs/sources/gold/required units, and must not contain QA thresholds, leak patterns, or audit rubric. Q0: assert no gold field (`answer`, `quote1`, `quote2`, `A_doc`, `B_doc`, `acc1`, `acc2`), no `"arxiv:"`, no doc title, no corpus/retrieval text in `prompt_full`.

**R4 (Decomp generation protocol).** Model WorkBuddy **Hy4.1 flash** (label verified on every reply; raw replies + screenshots saved). Fixed batch protocol: either one batch of 24 in final24 order, or 3 batches of 8 in final24 order (pre-register one; do not mix); record temperature/seed/date. Each query generated once; no self-consistency; no content re-prompt; only format/transport failure may be resent with identical prompt full hash; keep the first valid attempt. No manual edits; no dropping; no per-item selection. Save `p2r6d_decomp_reply*`, `p2r6d_subqueries_zh.json` (raw pid/sid/text only; do not attach gold in generation files).

**R5 (Decomp deterministic QA).** Global protocol fail (wrong model/label, prompt hash mismatch, gold/threshold in prompt) -> Stop. On parsed output, require 24/24: exact pid order; each object exactly keys `{pid, subqueries}`; exactly 2 nonempty strings; each Chinese, single line, exactly one `？` ending; 0 digits; each 4–80 chars (soft flag if >0.8× original); `N(s1)!=N(s2)`; neither `N(s)` equals `N(query)`; no near-duplicate (character-bigram Jaccard >=0.85 -> audit); anchors `re.findall(r"[A-Za-z][A-Za-z0-9\-]*", q)` satisfy `set(anchors(s1)) ∪ set(anchors(s2)) == set(anchors(q))` exactly, case-sensitive, no new anchors; no `"arxiv:"`; normalized 8-char gold-answer substring probe is a hit -> audit (not auto-pass). Per-row hard fail after one identical-prompt format/transport resend -> fallback per R12; if >4/24 fallback/unpairable -> Stop feasibility. Run built-in QA self-test with known bad samples (§13) and show they turn red; a clean synthetic negative control must pass.

**R6 (Decomp independent audit, pre-retrieval, blind to retrieval/all@5).** Two audits, neither by Hy4.1; preferred two families. (A) Fidelity (no gold): per pair, `faithful_split`, `sub1_side`/`sub2_side` (first-mentioned/second-mentioned/both/neither/unidentifiable), `order_matches_mention`, `side_identifiable`, `generic_query`, `resolved_generic`, `complementary_cover`, `added_entities`, `added_constraints`, `omitted_constraint`, `added_facts_or_external_knowledge`, `near_duplicate`, `pass`, `evidence<=80 chars`. (B) Leakage (gold answer/quote1/quote2 allowed only here): `answer_leak`, `quote_leak`, `evidence`. Fixed prompts hashed; all 24 pairs; missing/partial -> Stop. Any confirmed answer/quote leak -> Stop. If >=3/24 pairs have `not faithful_split` / `added_facts_or_external_knowledge` / `added_constraints` / `omitted_constraint` / `resolved_generic`, Stop before retrieval. Below threshold: proceed, ITT all 24, report audit-pass subset sensitivity only; no exclusion; no regeneration; disagreement adjudicated by pre-registered third model or conservative fail.

**R7 (Subquery translation — new prompt, no entity examples).** Model DeepSeek API `deepseek-v4-flash` (same family as query author and P2R-5 translator; disclose). Freeze `p2r6d_translation_prompt.md`; **must not reuse `p2r5_translation_prompt.md`**; must contain **zero query-specific entity examples** (no `Think-Bench`, no ParamMute/FaithfulRAG/etc. list); preserve generic `两种/两类/两项` and never resolve names; rules as P2R-5 protocol §HEAD (faithful, preserve entities/numbers/negation/comparison, no answering/external knowledge/expansion, single-line English with exactly one `?`, JSON 48 objects `{"sid","subquery_en"}` in fixed order, no gold/query_en/corpus/retrieval/QA thresholds). One call (or fixed batches); no content re-prompt; format/transport retry identical prompt only; first valid attempt. Deterministic QA Q0–Q6 as in §3.3: 48/48 parse/order/sid; English no CJK except entities; one `?`; per-subquery anchor preservation (case-sensitive, plural allowance only for all-caps len>=2); union anchors = query anchors; 0 digits; no new all-caps token (soft -> audit); quote1/2 normalized substring; 5-token quote overlap; `LEAK_PATTERNS` per pid; length ratio hard 1.5–6.0 / 0.25–1.5 (soft 2.0–4.5 / 0.35–0.95); no duplicate translations; flag if normalized translation equals `p2r5_queries_en` for that pid. Any hard fail -> Stop. Independent translation audit (not DeepSeek; if Hy4.1, disclose shared generator with subqueries and prefer third family) all 48 before retrieval; any answer leak or >=3/48 fail -> Stop; else ITT all 48. Report `title_overlap_beyond_query` diagnostic post-hoc only.

**R8 (Base D and controls).** Base D = P2R-5 `xl_rrf` exactly: MiniLM snapshot `e8f8c211...` offline, `max_seq_length=256`, tokenizer 256; chunk text `heading+"\n"+text`; Chinese subquery dense cosine top50, tie `(-score, chunk_id)`; BM25 jieba 0.42.1 original tokenizer (no English stopword removal), `k1=1.5,b=0.75`, index `heading+"\n"+text`, English translated subquery, only score>0, top50, tie `(-score, chunk_id)`; RRF k=60 top50, tie `(-score, chunk_id)`. Assert D_B50 reproduction on 24 full queries: top5/top50 ids exactly equal `p2r5_retrieval_results.json` `xl_rrf` for 24/24 and metrics 4/24 all@5, 9/24 all@10, 19/24 candidate@50, 43/48 candidate unit recall@50, 18/24 any@5, 13/24 doc_represented@5; mismatch -> Stop. Run `D_B100` matched-budget control: full query, dense top100 + BM25 top100 -> RRF k60 top100; report top5/top10/top50 and candidate@50/@100. Run `D_dup` sanity: S1=S2=full query through per-subquery D and A2; assert final top5/top10 == D_B50 top5/top10 24/24; mismatch -> Stop. No rerank; no base re-selection; disclose D is post-hoc/winner-conditioned (E better all@10/doc_represented@5).

**R9 (Per-subquery retrieval).** For each of 48 subqueries, run the same D configuration (Chinese subquery dense top50; English translated subquery BM25 top50; RRF k60 top50; save RRF scores; tie rules as R8). Record per-subquery top50 length (always 50: dense returns 50), bm25_nonempty, top5/top10 ids, scores, token length <=256. No rerank.

**R10 (Merge — A2 primary).** Per-subquery S1/S2 order fixed by R11 before retrieval. A2 top5: pick sequence `[S1r1,S2r1,S1r2,S2r2,S1r3]`, dedup by chunk_id, take first 5 unique; fill remaining from `D_B50 top5` in order skipping selected; then `D_B50 top10` if still short. A2 top10 extension: `[S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5]`, dedup, first 10 unique; fill `D_B50 top10`. A2 candidate@50 extension: `[S1r1,S2r1,...,S1r25,S2r25]`, dedup, first 50 unique; fill `D_B50 top50`. Fallback (R12): `D_B50 top-k` exactly. Record fill count, duplicate skips, slot origins, order source.

**R11 (S1/S2 order rule).** Fix order from original query text only: (1) if the query names/describes two sides in order (18/24 final24 queries), S1 = first-mentioned compared object/aspect, S2 = second; (2) if decomp output order differs, reorder using audit `sub1_side`/`sub2_side` (blind to retrieval/all@5); (3) if no natural order (the 6 generic queries, unless decomp uses explicit 第一种/第二种 matching query order) or unidentifiable, assign by pre-sealed `sha256(pid)` parity; never sort by retrieval score or gold. Record `order_source` and `order_matches_mention`. Optional pre-registered order-swap sensitivity: run A2 with S1/S2 swapped for all 24 and report both; do not select the better; primary uses fixed order.

**R12 (k=2 / fallback).** Main analysis fixed k=2. Pre-defined single-information-need set for final24 = empty (all 24 two-sided comparisons). Fallback only for (a) pre-defined single-need query (none here; on another bank classified from query text only, fixed rule + audit), or (b) technical generation failure: after one identical-prompt format/transport resend, output unparseable/missing/empty/not exactly 2 nonempty -> fallback `D_B50 top5/top10/top50`. Report ITT all 24, k=2 per-protocol subset, fallback count/pids, k distribution. If fallback/unpairable >4/24 -> Stop feasibility; no content repair.

**R13 (A3 optional secondary).** A3 not enabled as a decision arm. If reported, only as pre-registered `A3_rrf` secondary (not P1-A3): per-subquery D RRF scores; top5 min-max z (constant -> z=1); forced top1 S1r1,S2r1 (dedup; duplicate -> one slot); greedy remaining max z; tie smaller chunk_id then S1; if same chunk both lists take max z; fill `D_B50 top5`; top10 extension uses per-subquery top10, min-max over top10, forced top1, greedy to 10, fill `D_B50 top10`. No rerank; no candidate@50. Report both A2 and A3_rrf; no selection; no "A3 won"; no comparison to P1 as replication.

**R14 (Metrics).** As §7.1: primary `all_required_units@5;B=50`; secondary all@10, unit recall micro/macro@5 and @10, any_unit@5, doc_represented@5, candidate_all@50 (A2-merged; D_B50; D_B100 top50), candidate unit recall@50, candidate_any@50, doc_coverage@50; diagnostics per-unit ranks, union top5/top10/top50 oracles, merged vs union candidate, miss classes (covered/merge_loss/rank_loss/candidate_miss), slot audit, fill/fallback counts, bm25_nonempty, token lengths; `distinct_acceptable_source_all@5` equals all@5 by construction (state). All metric ids carry `definition_version=rag-def-v3-20261224`, `B=50`. No oracle as method; no unit-level n; candidate@50 not Recall@50.

**R15 (Paired descriptive reporting).** One primary contrast decomp+A2 vs D_B50 all@5; controls vs D_B100; A3_rrf secondary if run. Report both 24-row per-item and aggregate; 2x2 b/c/net; discordant pids; exact McNemar two-sided p only `descriptive_unclustered` (or omit); query bootstrap 95% CI 10,000 resamples fixed seed `unclustered_display`; LODO range/sign stability; disclose author-batch dependence `author_batch_dependence_unidentifiable`; within-bank doc reuse 0 (48 unique docs) but 11/48 overlap old pilot; query is cluster; no doc-cluster p. Descriptive subgroups only: identifiable-18 vs generic-6, k=2 vs fallback, order_matches_mention, unit1 vs unit2, canonical vs swapped. No significance/trend/marginal/NI/confirmation; all contrasts reported; no selection. Stop merge if `union_top5_oracle_all <= 4/24`; if `union_top50_oracle_all < 19/24`, report candidate coverage not improved.

**R16 (Stop lines).** As §8 items 1–9: asset/gold/baseline/merge-sanity fails; prompt gold/threshold leak; label/hash mismatch; global protocol fail -> Stop; per-row schema/k failure after one identical-prompt format/transport resend -> fallback per R12, >4/24 fallback/unpairable -> Stop feasibility; deterministic leakage unresolved; audit missing/leak/systematic (>=3/24 pairs or >=3/48 translations); translation prompt reuse/entity examples; union headroom; any post-freeze deviation/new arm; one run/one analysis; no repair; stop after report.

**R17 (Must-not-say).** As §9: no confirmatory/significant/validated/generalization/"decomposition works"/"solves top5"/pass; final24 is post-filter third-use bank; no D-best; no A3>A2/adoption; no P1 rescues; no budget-free decomposition claim without D_B100; no union oracle as method; probes do not prove no leakage; Hy4.1/DeepSeek not independent; generic sides unknown; k=1 not robustness/NI; 48 units not independent; no external validity/560; all@5 not answer correctness/semantic sufficiency/multi-hop; distinct-source equals all@5 here; cannot mix p2r3_final24 and p2r6_final24; held-out bank not retrieval-touched/validated.

**R18 (Self-test and instrumentation).** QA script must run known-bad samples and show red before use: decomp — missing pid, swapped order, 1 subquery, 3 subqueries, duplicate subqueries, subquery = original, added digit `2-3x`, added anchor `ParamMute` in RP02, dropped `LLM` in RP04, case `parammute`, added method name in generic RP25, long answer dump; translation — CJK residue, dropped anchor, new digit, quote substring, 5-gram quote, leak pattern, duplicate translations, equals full `query_en`, ratio out of range; merge — S1r1==S2r1 dedup, <5 unique fill order, A3 constant z, A3 tie chunk_id/S1, forced top1 duplicate, k=1 exact fallback, top10/candidate@50 fill; baseline — D reproduction and D_dup exact equality. Include a clean synthetic negative control that must pass. Assert checks fire in both directions (missing and extra; drop and add). Save self-test output in manifest. Report per-query slot-origin/effective-subquery usage (wired != effective).

**R19 (Files/manifest).** Save frozen prereg, prompts (decomp, translation), replies, parsed zh/en subqueries, QA/audit results, retrieval results (top50 ids + RRF scores), merged results, manifest with SHA-256 of all assets/prompts/replies/results. No file in `p2r6_*` conflict; use `p2r7_*` or `p2r6d_*`.

---

## 11. Deltas if the diagnostic is run on the P2R-6 held-out bank (P2R-7)

Under `advisor_reply_p2r6.md` and `p2r6_prereg.md` (bank build; in progress):
- Use the actual frozen bank hash (`p2r6_final24.json` or actual clean N if <24); verify m=2 and 2N units (48 units at N=24); **doc reuse allowed** (doc cap<=2; 65 docs; 22/65 docs overlap old final24) -> report doc reuse (unique docs, max use, which queries share docs), use query-level bootstrap + doc-cluster/pigeonhole sensitivity + LODO; no doc-disjoint claim. Clean <20 after 40 attempts -> feasibility/exploratory only; no top-up; actual N reported.
- The bank's queries may not all be two-sided comparison questions. Before decomp, classify `single_information_need` from query text only (fixed rule + audit; never gold); those are the only pre-defined k=1 fallback queries (full-query D top5). For two-sided queries, fixed k=2; technical failure fallback only; >4/N fallback -> Stop feasibility.
- D and all choices (decomp prompt, translation prompt, k, A2, order rule, rubric) must be frozen **before touching the bank's retrieval results**; base D cannot be re-chosen from A/C/D/E using bank results; no switching to A3 if A2 is worse; all metrics/reporting as R14–R17. Even a positive result is "a small (<=24-query) held-out exploratory signal pending larger replication", not confirmatory; confirmatory needs larger N and corpus expansion.
- Run final24 decomposition only after this freeze, if at all; it cannot change the frozen choices. Do not pool final24 + held-out into one confirmatory set.

---

## 12. Minimal next step / answer to advisor Q1

- **Advisor answer (now on disk):** build the held-out bank first; use doc reuse attempt cap 40, target 24 audit-clean, stop at 24 clean or 40 attempts; if 40 yields <20 clean, feasibility only; freeze D/prompt/translation/k/merge/metrics before touching held-out retrieval; final24 decomposition only after freeze as pure exploratory, never validation.
- **Observed bank status:** `p2r6_pilot_validation.json` at 12:38 has 16/40 parsed: 9 valid, 6 `duplicate_final24_quote`, 1 unusable; 24 pending. This is a warning that 40 attempts may not reach 24 valid before audit, and clean may fall below 20; the prereg's stop rule should be applied as written (no top-up, actual N, feasibility label if <20).
- **Recommendation:** (i) Keep P2R-6 as the held-out bank (as already started); name decomposition P2R-7 and freeze all choices before any bank retrieval. (ii) If a final24 decomposition diagnostic is still desired, run it as clearly-labeled exploratory after freeze (never as validation and never feeding back), with D_B100, A2 primary, A3_rrf secondary-or-drop, new comparison-side decomp prompt, new no-example translation prompt, full audit, and the clauses above. (iii) Do not treat any final24 improvement as validation; do not use it to select A2/A3 or base D. (iv) Confirmatory claims require a larger new bank and corpus expansion; n=24 (old or new) cannot support them.

---

## 13. QA self-test bad samples (concrete)

| bad sample (targeted) | must turn red |
|---|---|
| decomp: drop RP35 / swap RP02-RP03 order | R5 schema/order/pid |
| decomp: any query has 1 or 3 subqueries | R5 exact-2 |
| decomp: duplicate subqueries, or subquery = original query | R5 distinct/non-original |
| decomp: add `2-3x` or `4,978` to a subquery | R5 0-digits |
| decomp: add `ParamMute` to RP02 s1; drop `LLM` from RP04 | R5 anchor union |
| decomp: write `parammute` for `ParamMute` | R5 case-sensitive anchor |
| decomp: RP25 s1 names a specific RL method not in query | R6 `resolved_generic` / R5 new anchor |
| decomp: subquery dumps a 100-char answer | R5 length + R6 added facts |
| translation: leave CJK; drop anchor; add digit; add `BM25` to RP13 | R7 Q2/Q3/Q4 |
| translation: append quote or 5-gram to a subquery | R7 Q4 quote/5-gram |
| translation: duplicate two sid translations; equal full `query_en` | R7 Q6 |
| translation: ratio r_char=1.0 or 7.0 | R7 Q5 |
| merge: S1r1==S2r1; <5 unique; fill order wrong | R10 unit assertions |
| A3_rrf: constant scores; tie; duplicate forced top1; <5 unique | R13 unit assertions |
| baseline: D top50 differs by one id; D_dup differs | R8 Stop |
| clean synthetic two-side query with no gold/digits | all hard checks pass (non-vacuous negative control) |

---

## 14. Files / checklist

- Read-only inputs cited above; no existing file edited. This audit writes only `worker_p2r6_decomp_audit.md`.
- Before freeze: resolve B1/B2/B3/B4/B6/B7/B10; rename decomposition to P2R-7/P2R-6D; freeze prompts/hashes; build QA self-test; verify baseline reproduction.
- Before decomp: R2 gold check + Q0; R5 self-test.
- Before retrieval: R6/R7 audits complete (missing -> Stop); R8 baseline/D_B100/D_dup; compute union oracles after per-subquery retrieval and apply R15 headroom stop.
- After run: one descriptive report with per-item table, all contrasts, slot audit, fallbacks, audit flags; stop; no confirmatory escalation.
