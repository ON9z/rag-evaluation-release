# Worker 2 — Pair Relation Feature Analysis & Same-Topic Prefilter (P2R arXiv Pilot)

Date: 2026-12-25. Scope: document-level relation features for the 24 P2R pilot candidate pairs (23 valid; semantic failures PP18, PP24), plus a deterministic same-topic prefilter and pool-size estimates. Only new files written: `worker_pair_relation_analysis.md`, `worker_pair_relation_analysis.json`.

## 1. Data and definitions

- **Corpus**: `arxiv_public_docs.json` (330 arXiv abstracts, CC0 metadata); all 330 docs are covered by `ds_arxiv_batch_1..18.json` (batch sizes 16-20; 4 docs belong to >1 batch).
- **Embeddings (local)**: `rag_p2_arxiv_bge.db` contains 1,524 chunks (`chunk=500 chars / overlap 100`), embedded with local `models/bge-small-zh-v1.5` (512-d, L2-normalized). Chunk features: cosine matrix between each pair's chunks (mean / max / min / top-5 mean / centroid-of-chunks). Whole-doc features: re-encode `title+abstract` with the same local model on CPU, `max_seq_length=512`. Caveat: 108/330 docs exceed 512 tokens (min 156 / median 449 / max 719), so whole-doc vectors truncate the tail; chunk centroid covers all chunks.
- **Pilot groups** (from `p2r_pilot_validation.json` + `p2r_pilot_report.md` / DeepSeek semantic screening):
  - **PASS (21)**: 23 valid pairs minus PP18, PP24 (`usable=true`, `natural=true`, `one_question=true`, `both_required=true`, `leakage=false`).
  - **FAIL (2)**: PP18 (`both_required=false`, `leakage=true`), PP24 (`both_required=false`); both `usable=true` at validator level.
  - **INVALID (1)**: PP22 (`quote_not_in_any_chunk`).
- **Same-topic pool**: unordered distinct-doc pairs sharing >=1 of the 18 query batches = **2,941** pairs. `arxiv_source_pairs_560.json` has 560 entries / 559 unique unordered pairs, of which **22** are same-batch; excluding them gives the **new pool = 2,919** pairs.
- **Tokenization for lexical features**: English alnum tokens `[A-Za-z][A-Za-z0-9]*(?:[-'][A-Za-z0-9]+)*`, lowercased, len>=2, minus English stopwords. `tfidf_cos`: df over 330 docs, `idf=ln((N+1)/(df+1))+1`, `tf=1+ln(count)`, L2-normalized cosine.
- **Pair-specific shared content terms (`ps20`)**: content tokens (also minus an academic-boilerplate list) in both docs with global `df<=20` AND within-batch `df<=2` (min over shared batches). This strips batch-level topic words shared by nearly the whole batch.
- **Shared specific entity**: shared tokens with >=2 uppercase letters (CamelCase / acronym) excluding generic acronyms (`LLM, RAG, QA, AI, NLP, ...`).

## 2. Key per-pair features (all 24 candidates)

| pid | group | batch | wd_cos | centroid | max_chunk | tfidf | ps20 | rare8 | title_cov | len_ratio | wd_pct | tf_pct | R_combined |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| PP01 | PASS | b2 | 0.8835 | 0.7913 | 0.8373 | 0.1509 | 2 | 3 | 0.000 | 0.860 | 59.5 | 95.4 | keep |
| PP02 | PASS | b1 | 0.9230 | 0.8306 | 0.8711 | 0.1923 | 1 | 1 | 0.200 | 0.865 | 94.8 | 99.1 | keep |
| PP03 | PASS | b16 | 0.8725 | 0.7638 | 0.8272 | 0.0301 | 0 | 0 | 0.000 | 0.483 | 47.9 | 8.2 | drop |
| PP04 | PASS | b7 | 0.8262 | 0.7628 | 0.8127 | 0.1204 | 0 | 2 | 0.143 | 0.910 | 12.4 | 86.7 | keep |
| PP05 | PASS | b7 | 0.8676 | 0.8036 | 0.8251 | 0.0310 | 0 | 0 | 0.000 | 0.869 | 42.7 | 8.9 | drop |
| PP06 | PASS | b7 | 0.8834 | 0.7907 | 0.8348 | 0.0477 | 1 | 0 | 0.000 | 0.944 | 59.4 | 23.0 | drop |
| PP07 | PASS | b12 | 0.7699 | 0.7042 | 0.7466 | 0.0531 | 0 | 0 | 0.000 | 0.577 | 1.1 | 28.0 | drop |
| PP08 | PASS | b4 | 0.9003 | 0.8210 | 0.8457 | 0.0623 | 0 | 0 | 0.000 | 0.793 | 78.2 | 38.5 | drop |
| PP09 | PASS | b4 | 0.8693 | 0.7637 | 0.8068 | 0.0958 | 2 | 0 | 0.000 | 0.655 | 44.6 | 72.2 | keep |
| PP10 | PASS | b7 | 0.8715 | 0.7585 | 0.8351 | 0.0787 | 0 | 1 | 0.000 | 0.828 | 46.9 | 56.9 | keep |
| PP11 | PASS | b1 | 0.8995 | 0.7927 | 0.8455 | 0.0715 | 0 | 0 | 0.000 | 0.913 | 77.4 | 49.4 | keep |
| PP12 | PASS | b5 | 0.8675 | 0.8086 | 0.8238 | 0.0567 | 2 | 1 | 0.000 | 0.974 | 42.6 | 31.7 | keep |
| PP13 | PASS | b7 | 0.8656 | 0.7877 | 0.8151 | 0.0965 | 2 | 0 | 0.125 | 0.979 | 40.2 | 72.6 | keep |
| PP14 | PASS | b12 | 0.9227 | 0.8912 | 0.9082 | 0.0886 | 2 | 2 | 0.000 | 0.810 | 94.7 | 65.9 | keep |
| PP15 | PASS | b9 | 0.7610 | 0.6978 | 0.7440 | 0.0139 | 1 | 0 | 0.000 | 0.612 | 0.7 | 1.3 | drop |
| PP16 | PASS | b10 | 0.8299 | 0.7464 | 0.7920 | 0.1010 | 0 | 0 | 0.000 | 0.746 | 14.0 | 76.1 | keep |
| PP17 | PASS | b11 | 0.7814 | 0.7105 | 0.7325 | 0.0847 | 0 | 0 | 0.286 | 0.876 | 2.2 | 62.3 | keep |
| PP18 | FAIL | b15 | 0.9165 | 0.8629 | 0.8536 | 0.0608 | 1 | 1 | 0.143 | 0.954 | 90.9 | 36.6 | drop |
| PP19 | PASS | b13 | 0.8439 | 0.7562 | 0.7797 | 0.0331 | 0 | 0 | 0.000 | 0.759 | 22.2 | 10.0 | drop |
| PP20 | PASS | b8 | 0.8480 | 0.8133 | 0.8338 | 0.1162 | 0 | 2 | 0.000 | 0.871 | 25.0 | 85.0 | keep |
| PP21 | PASS | b6 | 0.8544 | 0.7624 | 0.7962 | 0.1510 | 1 | 4 | 0.143 | 0.942 | 30.4 | 95.5 | keep |
| PP22 | INVALID | b11 | 0.8747 | 0.7622 | 0.8124 | 0.1086 | 0 | 0 | 0.000 | 0.904 | 50.3 | 80.4 | keep |
| PP23 | PASS | b14 | 0.8805 | 0.8255 | 0.8384 | 0.0777 | 2 | 0 | 0.429 | 0.842 | 56.5 | 55.7 | keep |
| PP24 | FAIL | b3 | 0.8710 | 0.7606 | 0.7914 | 0.0687 | 0 | 0 | 0.000 | 0.717 | 46.2 | 45.9 | drop |

`wd_pct` / `tf_pct` are global percentiles of the pair's value among the 2,919 new-pool same-batch pairs (higher = more similar / more lexical overlap). `R_combined` is defined in §4.

## 3. Which features separate PP18 / PP24 from the 21 passing pairs?

**Summary: no embedding, title, entity, or length feature separates both failures in the relation-positive (more-similar) direction; only lexical TF-IDF cosine does so, at the cost of dropping 7-8 of 21 passing pairs.**

### 3.1 BGE embedding similarity — opposite ends, not usable as a prefilter
- **PP18 is one of the most similar pairs**, not a low-similarity outlier: whole-doc cos **0.9165** (rank **3/23**, 90.9th pool percentile); chunk-centroid **0.8629** (rank **2/23**, 92.2 pct); mean chunk 0.8161, max chunk 0.8536. Both papers are VLM/multimodal papers (batch 15), so batch-level vocabulary (`multimodal` 17/19 batch docs, `vision-language` 17/19) drives similarity.
- **PP24 is mid/low**: whole-doc 0.8710 (rank 11/23, 46.2 pct), centroid 0.7606 (rank 17/23, 24.1 pct).
- To exclude **both** by high similarity you must set whole-doc cos > 0.9165 (to drop PP18); the best such threshold is 0.9227, which keeps only **2/21** passing pairs (PP02, PP14; also 292-pair top-10% / 730-pair top-25% pool filters keep PP18 and only 2 / 4 passing pairs). Centroid threshold 0.8912 keeps 1/21 passing.
- A low-similarity floor that drops PP24 (whole-doc > 0.8710) still keeps PP18, keeps 9/21 passing, drops 12/21 passing, and retains 1,570/2,919 pool pairs. Centroid floor (>0.7606) keeps PP18, 15/21 passing, drops 6/21, retains 2,213/2,919.
- Whole-doc truncation caveat: chunk-centroid and whole-doc agree on the ranking of the two failures (PP18 high, PP24 low), so this is not a truncation artifact.

### 3.2 Topic batch equality
All 24 candidate pairs share their declared batch (`topic_batch_equal=1` for 24/24), including PP18 (batch 15) and PP24 (batch 3). Batch equality is the base pool criterion and has zero discriminative power inside the pool.

### 3.3 Title overlap, shared terms, entities, length
- **Title content overlap**: PP18 = 0.1429 (rank 4/23; shared `multimodal`, `vision-language`); PP24 = 0.0000 (15/21 passing pairs are also 0.0). Best high-overlap threshold (>=0.20) keeps only **3/21** passing pairs (PP02, PP17, PP23).
- **Shared content terms**: PP18 = 7 terms, PP24 = 8 terms — both ordinary (PASS median 7). PP18's shared terms are batch-common VLM words (`multimodal` 17/19, `vision-language` 17/19, `alignment` 6/19) plus `interpret` (2/19) and `demonstrating` (2/19). PP24's 8 shared terms are batch-common QA words (`benchmark` 18/20, `question` 18/20, `answering` 18/20, `answers` 10/20); **PP24 has zero terms with within-batch df<=2** (minimum is `augmented`, 3/20).
- **Pair-specific shared terms (`ps20`)**: PP18 = 1 (`interpret`), PP24 = 0. Among PASS: 6/21 have >=2, 4/21 have 1, 11/21 have 0 -> threshold >=2 drops 15/21 passing.
- **Shared specific entities**: PP18 = 0, PP24 = 0; 18/21 passing are also 0 (only PP01 `BRIGHT`, PP20 `CoT/Chain-of-Thought`, PP21 `SFT` have >=1). Pool coverage is 509/2,919 (17.4%); threshold >=1 keeps only 3/21 passing.
- **Shared rare terms (df<=8)**: PP18 = 1, PP24 = 0; 13/21 passing = 0. Threshold >=2 keeps 5/21 passing.
- **Length ratio** `min(len)/max(len)`: PP18 = 0.954 (rank 3/23), PP24 = 0.717 (rank 19/23); PASS range 0.483-0.979 (median 0.860). Threshold <=0.6549 keeps 4/21 passing and 417 pool pairs.

### 3.4 Only lexical TF-IDF cosine excludes both — but it is not a clean relation detector
- `tfidf_cos`: PP18 = 0.0608 (rank 16/23, 36.6 pct), PP24 = 0.0687 (rank 14/23, 45.9 pct); PASS range 0.0139-0.1923 (median 0.0787). Threshold **>=0.07** (same pilot split as >=0.0715: PP18 0.0608 and PP24 0.0687 are below; PP11 0.0715 is above) excludes both FAILs while keeping **13/21** PASS (excluded: PP03, PP05, PP06, PP07, PP08, PP12, PP15, PP19); pool 1,537/2,919 (52.7%).
- Adding `OR ps20>=2` recovers PP12 and gives **R_combined**: PASS kept **14/21** (excluded: PP03, PP05, PP06, PP07, PP08, PP15, PP19), FAIL kept **0/2**, INVALID kept 1/1 (PP22); pool **1,661/2,919 (56.9%)**.
- Why it is weak evidence: PP18's standardized-feature nearest neighbours are all PASS (PP06 d=1.335, PP13 1.792, PP04 1.888, PP11 1.925); PP24's are PASS (PP08 d=0.607, PP10 0.897, PP16 1.56, PP19 1.618). High-group vs low-group pass rates (14/14 vs 7/9) are not statistically separated: Fisher two-sided **p=0.142**; Wilson 95% for 14/14 is **0.785-1.000**.

Relation-direction threshold summary (features with best threshold excluding both FAILs, keeping max PASS):

| feature | direction | best threshold | PASS kept /21 | PP18 | PP24 |
|---|---|---:|---:|---:|---:|
| whole_doc_cos | high_is_related | 0.9227 | 2 | 0.9165 | 0.8710 |
| centroid_cos | high_is_related | 0.8912 | 1 | 0.8629 | 0.7606 |
| max_chunk_cos | high_is_related | 0.8711 | 2 | 0.8536 | 0.7914 |
| tfidf_cos | high_is_related | 0.0715 | 13 | 0.0608 | 0.0687 |
| shared_content_n | high_is_related | 9.0000 | 6 | 7.0000 | 8.0000 |
| term_content_jaccard | high_is_related | 0.0621 | 6 | 0.0467 | 0.0559 |
| term_all_jaccard | high_is_related | 0.0719 | 12 | 0.0514 | 0.0692 |
| shared_idf_norm | high_is_related | 0.5685 | 12 | 0.4997 | 0.5537 |
| pair_specific_shared_n | high_is_related | 2.0000 | 6 | 1.0000 | 0.0000 |
| shared_rare8_n | high_is_related | 2.0000 | 5 | 1.0000 | 0.0000 |
| title_content_overlap | high_is_related | 0.2000 | 3 | 0.1429 | 0.0000 |
| entity_shared_specific_n | high_is_related | 1.0000 | 3 | 0.0000 | 0.0000 |
| len_ratio | high_is_related | 0.9736 | 2 | 0.9544 | 0.7171 |

## 4. Proposed deterministic same-topic pair relation prefilter (`R_combined`)

**Definition (reproducible from local files):** For distinct docs A, B from `arxiv_public_docs.json` that share >=1 batch in `ds_arxiv_batch_1..18.json` and are not an old `arxiv_source_pairs_560` pair, keep iff:

```
tfidf_cos(A,B) >= 0.07  OR  pair_specific_shared_n(A,B) >= 2
```

- `tfidf_cos`: English alnum tokens (hyphen/apostrophe allowed), lowercased, len>=2, minus English stopwords; corpus df over 330 docs; `idf=ln((N+1)/(df+1))+1`; `tf=1+ln(count)`; L2-normalized cosine.
- `pair_specific_shared_n`: shared content tokens (also minus academic boilerplate) with global `df<=20` and within-batch `df<=2` (min over shared batches).
- Thresholds were chosen from the pilot's 2 FAILs (0.07 is the round threshold giving the same pilot split as 0.0715: PP18 0.0608, PP24 0.0687 below; PP11 0.0715 above). Freeze them before any new pilot.

### Pool / feasibility (new pool = 2,919 same-batch pairs excluding 22 old-P2 overlaps)

| prefilter | pilot PASS kept /21 | pilot FAIL kept /2 | pool retained | % of 2,919 | docs covered | disjoint-doc pairs | cap4 pairs | cap5 pairs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R_combined | 14 | 0 | 1661 | 56.9 | 329 | 156 | 567 | 689 |
| R_tfidf | 13 | 0 | 1537 | 52.7 | 318 | 142 | 521 | 641 |
| R_pair_specific | 6 | 0 | 431 | 14.8 | 303 | 130 | 368 | 400 |
| R_entity_specific | 3 | 0 | 509 | 17.4 | 175 | 78 | 236 | 268 |
| R_title_overlap | 3 | 0 | 884 | 30.3 | 251 | 105 | 349 | 412 |
| R_len_ratio | 4 | 0 | 417 | 14.3 | 270 | 62 | 218 | 256 |
| R_emb_top10pct | 2 | 1 | 292 | 10.0 | 174 | 66 | 188 | 218 |
| R_emb_top25pct | 4 | 1 | 730 | 25.0 | 247 | 99 | 341 | 405 |
| R_emb_floor_to_drop_PP24 | 9 | 1 | 1570 | 53.8 | 308 | 132 | 499 | 610 |
| R_centroid_floor_to_drop_PP24 | 15 | 1 | 2213 | 75.8 | 326 | 148 | 575 | 713 |

- `R_combined` retains **1,661 / 2,919 (56.9%)** pairs covering 329 docs; greedy disjoint-doc matching = 156 pairs; greedy family-cap-4 = **567**; cap-5 = **689**. (Cap counts are greedy in doc-id order; they are lower bounds on the max b-matching.)
- **24-pair pilot**: yes, ample. 1,661 pairs and 156 disjoint-doc pairs >> 24; even 24 pairs with 48 distinct docs is possible (the pilot itself reused docs across pairs).
- **Future 480-valid / 560-candidate set**: 1,661 >= 560 candidates. At the pilot's 1/24=4.2% validator-invalid rate, 560 candidates give ~537 valid >=480. With the old `family_cap=4` per doc, greedy capacity is 567 — just above 560 and order-dependent; **cap=5 gives 689** (or use max b-matching / relax cap). If all 560 pairs had to be document-disjoint, no method can do it with 330 docs (max 165 pairs); doc reuse is assumed.
- `R_tfidf` alone (1,537 pairs, cap4=521) is slightly short of 560 at cap4; `R_pair_specific` alone (431 pairs, cap4=368) is enough for the 24 pilot but **not** for 560; shared-entity (509) and length (417) filters are too strict and low-recall.

## 5. Caveats and recommendation

- **The two pilot failures are largely authoring-level, not pair-similarity-level.** PP18: `text1` (AlignVLM) is only background/justification while the answer comes from `text2` (sarcasm), plus the first query sentence nearly translates quote1. PP24: TANQ is background while the NLI+lexical-metric paper answers the question. Both pairs are on-topic/high-or-moderate similarity; a document-level relation prefilter does not directly measure "answer must require both texts".
- **Do not adopt embedding top-percentile or shared-entity thresholds**: PP18 is at the 91st pool percentile of whole-doc similarity (2nd-3rd of 23); high-similarity thresholds keep only 2/21 passing pairs, and shared-entity thresholds keep only 3/21. Low-similarity floors that drop PP24 still keep PP18 and drop 6-12 passing pairs.
- **Use `R_combined` only as an enrichment prefilter**, not as a validated relation gate. It excludes both observed FAILs and 7/21 PASS; with only 2 failures the threshold is post-hoc (Fisher p=0.142), and its 14/14 high-group point estimate has Wilson 95% CI 0.785-1.000. If the true both_required pass rate stayed at the pilot's 21/23=0.913, the probability of clearing the >=22/24 both_required gate would be only **0.652** (at p=0.95: 0.884; at p=0.98: 0.988).
- **Recommended combination for a next pilot (new seed, new prompt hash)**: (1) freeze `R_combined` (or `tfidf_cos>=0.07` if a single simple rule is required) and sample from the 1,661-pair pool; (2) tighten the author prompt to forbid using one abstract only as background and require an answer sentence citing facts from both, plus anti-leakage; (3) run the full independent relation audit (Hy4.1 flash all 24, not partial); (4) keep the same pilot gate. Re-evaluate the prefilter on the new pilot before any 560 expansion. Do not claim this analysis proves both_required or that the prefilter fixes it.

## Files
- `worker_pair_relation_analysis.json`: full per-pair features (all 24), separation summary, prefilter definitions/counts, pool/capacity statistics, nearest neighbours, exact ranks.
- `worker_pair_relation_analysis.md`: this report.
