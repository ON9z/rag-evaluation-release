# Worker 6 — P2R-4 gold-unit verification (`p2r3_final24.json`)

**Date**: 2026-12-25 · Independent check against `rag_p2_arxiv_bge.db` + `definitions_v3.py` (`rag-def-v3-20261224`, `NFKC_casefold_remove_unicode_ws_v1`).

## Verdict

- **all_gold_unit_checks_pass = True** (24/24 queries, 48/48 quote units).
- Hard-fail queries: [] · blocking anomalies: [].
- 5 non-blocking anomalies (A1–A5 below); none changes gold binding, acc, or clean status.

## Key counts

| Check | Scope | Pass | Fail | Total |
|---|---|---|---|---|
| quote1 raw-verbatim + N in A_doc full abstract | 24 | 24 | 0 | 24 |
| quote2 raw-verbatim + N in B_doc full abstract | 24 | 24 | 0 | 24 |
| quote1 appears in >=1 chunk of A_doc | 24 | 24 | 0 | 24 |
| quote2 appears in >=1 chunk of B_doc | 24 | 24 | 0 | 24 |
| acc1 stored == recomputed 0-based cid | 24 | 24 | 0 | 24 |
| acc2 stored == recomputed 0-based cid | 24 | 24 | 0 | 24 |
| A_doc != B_doc | 24 | 24 | 0 | 24 |
| quote1 no title-only | 24 | 24 | 0 | 24 |
| quote2 no title-only | 24 | 24 | 0 | 24 |
| quote1 no outside occurrence (1524 chunks + 329 full texts + titles) | 24 | 24 | 0 | 24 |
| quote2 no outside occurrence (1524 chunks + 329 full texts + titles) | 24 | 24 | 0 | 24 |
| subset of pairs36 (pid in pairs36) | 24 | 24 | 0 | 24 |
| matches author reply (7-key payload) | 24 | 24 | 0 | 24 |
| matches validation record | 24 | 24 | 0 | 24 |
| audit dict == semantic_audit_results item | 24 | 24 | 0 | 24 |
| frozen clean definition satisfied | 24 | 24 | 0 | 24 |
| validator v4.1 recomputed pass | 24 | 24 | 0 | 24 |
| 48 gold doc slots distinct | 48 | 48 distinct (reuse=0) | 0 | 48 |

Notes: `acc1/acc2` are 0-based chunk indices = `chunks.id - 1`; `stored_eq_raw_db_ids` is **0/48** (i.e. not raw DB ids), confirming the 0-based convention unambiguously.

## Per-query summary

| pid | A_doc | B_doc | acc1 stored = recomputed (cid0) | acc2 stored = recomputed (cid0) | q1 ok | q2 ok | clean | anomalies |
|---|---|---|---|---|---|---|---|---|
| RP02 | arxiv:2503.01141 | arxiv:2511.22176 | [616] = [616] | [599] = [599] | True | True | True |  |
| RP03 | arxiv:2410.12609 | arxiv:2510.01510 | [897] = [897] | [859] = [859] | True | True | True |  |
| RP04 | arxiv:2410.13116 | arxiv:2502.19339 | [503] = [503] | [559] = [559] | True | True | True |  |
| RP05 | arxiv:2306.02136 | arxiv:2511.08616 | [1346] = [1346] | [1353] = [1353] | True | True | True | A2 (A_doc title-embedded chunk) |
| RP06 | arxiv:2507.22729 | arxiv:2607.00171 | [1451] = [1451] | [1505] = [1505] | True | True | True |  |
| RP07 | arxiv:2505.12831 | arxiv:2510.09293 | [1465] = [1465] | [1440] = [1440] | True | True | True |  |
| RP08 | arxiv:2506.06971 | arxiv:2509.21284 | [587] = [587] | [667] = [667] | True | True | True |  |
| RP09 | arxiv:2502.15543 | arxiv:2506.08938 | [30] = [30] | [3] = [3] | True | True | True |  |
| RP13 | arxiv:2410.23841 | arxiv:2505.13950 | [117] = [117] | [107] = [107] | True | True | True |  |
| RP14 | arxiv:2506.21597 | arxiv:2510.18468 | [199] = [199] | [252] = [252] | True | True | True |  |
| RP16 | arxiv:2503.01468 | arxiv:2507.08793 | [1189] = [1189] | [1193] = [1193] | True | True | True | A1 (masked_spans order) |
| RP17 | arxiv:2507.16572 | arxiv:2509.14735 | [1210] = [1210] | [1243] = [1243] | True | True | True |  |
| RP18 | arxiv:2504.03165 | arxiv:2505.24388 | [86] = [86] | [25] = [25] | True | True | True |  |
| RP19 | arxiv:2505.16838 | arxiv:2505.22113 | [650] = [650] | [640, 641] = [640, 641] | True | True | True | A3 (q2 multi-chunk overlap) |
| RP20 | arxiv:2504.15253 | arxiv:2505.16003 | [332] = [332] | [264] = [264] | True | True | True |  |
| RP25 | arxiv:2503.05306 | arxiv:2505.18447 | [1136] = [1136] | [1198] = [1198] | True | True | True |  |
| RP26 | arxiv:2411.14517 | arxiv:2509.01606 | [1500] = [1500] | [1438] = [1438] | True | True | True |  |
| RP27 | arxiv:2502.16328 | arxiv:2508.17448 | [1143, 1144] = [1143, 1144] | [1153] = [1153] | True | True | True | A3 (q1 multi-chunk overlap) |
| RP28 | arxiv:2411.06254 | arxiv:2505.13757 | [121] = [121] | [151] = [151] | True | True | True |  |
| RP29 | arxiv:2412.00966 | arxiv:2505.22293 | [457] = [457] | [431] = [431] | True | True | True |  |
| RP31 | arxiv:2505.18683 | arxiv:2507.12672 | [437] = [437] | [445] = [445] | True | True | True |  |
| RP32 | arxiv:2509.20804 | arxiv:2510.19340 | [1417] = [1417] | [1382] = [1382] | True | True | True |  |
| RP34 | arxiv:2501.13726 | arxiv:2502.11811 | [48] = [48] | [72] = [72] | True | True | True |  |
| RP35 | arxiv:2506.12538 | arxiv:2510.07238 | [345] = [345] | [298] = [298] | True | True | True |  |

## Per-query exact flags (compact)

Each row is the 26 boolean flags stored in `per_query[i].flags` in the JSON (key order: `A_ne_B, usable_true_note_empty, pid_in_pairs36, docs_match_pairs36, texts_match_docs_json, matches_author_reply_7key, matches_validation_record, audit_matches_results_item, clean_definition_ok, in_gate_final_set_ids, validator_recomputed_pass, stored_derived_fields_match_recomputed, q1_len_ok, q1_in_A_full_abstract, q1_appears_ge1_A_chunk, q1_acc1_stored_eq_recomputed_cid0, q1_acc1_sorted_unique_nonempty, q1_no_title_only, q1_no_outside_occurrence, q2_len_ok, q2_in_B_full_abstract, q2_appears_ge1_B_chunk, q2_acc2_stored_eq_recomputed_cid0, q2_acc2_sorted_unique_nonempty, q2_no_title_only, q2_no_outside_occurrence`).

| pid | flags (0/1 vector in the stated order) | overall_ok |
|---|---|---|
| RP02 | `11111111111111111111111111` | True |
| RP03 | `11111111111111111111111111` | True |
| RP04 | `11111111111111111111111111` | True |
| RP05 | `11111111111111111111111111` | True |
| RP06 | `11111111111111111111111111` | True |
| RP07 | `11111111111111111111111111` | True |
| RP08 | `11111111111111111111111111` | True |
| RP09 | `11111111111111111111111111` | True |
| RP13 | `11111111111111111111111111` | True |
| RP14 | `11111111111111111111111111` | True |
| RP16 | `11111111111111111111111111` | True |
| RP17 | `11111111111111111111111111` | True |
| RP18 | `11111111111111111111111111` | True |
| RP19 | `11111111111111111111111111` | True |
| RP20 | `11111111111111111111111111` | True |
| RP25 | `11111111111111111111111111` | True |
| RP26 | `11111111111111111111111111` | True |
| RP27 | `11111111111111111111111111` | True |
| RP28 | `11111111111111111111111111` | True |
| RP29 | `11111111111111111111111111` | True |
| RP31 | `11111111111111111111111111` | True |
| RP32 | `11111111111111111111111111` | True |
| RP34 | `11111111111111111111111111` | True |
| RP35 | `11111111111111111111111111` | True |

## Anomalies

- **A1** (minor_nondeterministic_order, blocking=False) — RP16 / masked_spans: p2r3_final24.json RP16 masked_spans stored ["ORAC","EPPO"]; both spans are 4 chars and validator sorts a Python set by length only, so tie order is hash-seed dependent. Demonstrated: PYTHONHASHSEED=0..5 recompute gives ["ORAC","EPPO"] for seeds 0,1,3,4,5 and ["EPPO","ORAC"] for seed 2. Set is identical {EPPO, ORAC}; does not affect gold binding, quote checks, acc, clean status, masked LCS, or token_run.
- **A2** (corpus_chunk_layout_special, blocking=False) — RP05 A_doc arxiv:2306.02136: DB has title-only chunk 1346 (text == title, 88 chars) and chunk 1347 whose text equals the entire full abstract including title (title + "\n\n" + body, 503 chars). quote1 is in the abstract body (not title), occurs only in chunk 1347, appears in >=1 chunk, and stored acc1=[1346] equals 0-based cid (db_id 1347 - 1). No title-only issue; this is the only doc in the 330-doc corpus with a title-embedded chunk.
- **A3** (overlap_zone_multi_chunk_hit, blocking=False) — RP19 quote2; RP27 quote1: Two quotes fall inside the 100-char overlap of two adjacent body windows, so each is completely contained in 2 chunks of its gold doc; both chunk IDs are stored (RP19 acc2=[640,641] -> db ids 641,642; RP27 acc1=[1143,1144] -> db ids 1144,1145). Chunks are adjacent with distinct texts (0 duplicate chunks in DB); matched by validator rule "all chunks containing the quote".
- **A4** (corpus_level_not_in_final24, blocking=False) — 3 non-final24 docs: arxiv:2612.35459, arxiv:2411.03888, arxiv:2612.34377: These 3 docs contain arXiv fulltext/boilerplate headers in their abstract text and DB chunks leave small body-coverage gaps (46, 2, 46 normalized chars; lead-in text before the first body window). arxiv:2612.34377 is B_doc of RP12 (author-unusable, not deterministic-valid, not in final24); the other two are not in pairs36. None is a final24 gold doc; none contains any final24 quote in chunks or in full abstract text (outside-occurrence scan = 0). They are a corpus chunking limitation only; for the 48 final24 gold docs body coverage is complete (with arxiv:2306.02136 via title-embedded chunk).
- **A5** (comment_vs_code_minor, blocking=False) — validator mask_query comment: validate_p2r3_pilot.py comment says total masked <=25% of N(q), but code implements only per-span len(N(s))<=40 with no total cap. 4/24 final24 items exceed 25% under the stated metric (RP09 37.0%, RP14 31.3%, RP16 28.6%, RP35 26.5% of N(query)); all still pass masked LCS<=15 and token_run<4, so no effect on validity (see masked_span_fractions_final24).

## Gold-doc reuse, title-only, duplicates, outside occurrences

- 48 slots → **48 distinct docs**; reuse count **0**; within-query A_doc==B_doc **0**; distinct A docs 24, distinct B docs 24.
- Outside occurrences of the 48 quotes in any other doc: **0** (checked all 1524 chunks of other docs, all 329 other full abstracts, and all other titles; includes partner doc). Partner-doc hits: 0.
- Title-only: own-title hits **0**; quotes whose only matching chunk is a title-only chunk **0**.
- Duplicate chunks: within-doc **0**, across-docs **0**, N-normalized duplicates **0**.
- Multi-chunk quote hits: RP19 quote2 stored=[640, 641] cid0=[640, 641] adjacent=True distinct_texts=True span_inside_all=True, RP27 quote1 stored=[1143, 1144] cid0=[1143, 1144] adjacent=True distinct_texts=True span_inside_all=True.

## Subset of `p2r3_pairs36.json` and clean audit

- `final24_n`: 24
- `pids_unique`: True
- `subset_of_pairs36`: True
- `order_follows_pairs36`: True
- `equals_gate_final_set_ids`: True
- `equals_recomputed_first24_clean`: True
- `equals_clean_set_exact`: True
- `extra_clean_not_in_final24`: []
- `unclean_valid_not_in_final24`: {'RP22': ['leakage_compression'], 'RP23': ['mechanical'], 'RP24': ['mechanical'], 'RP33': ['text2_only', 'role_background', 'both_false'], 'RP36': ['mechanical']}
- `final24_all_in_val_valid`: True
- `final24_covers_all_valid_minus_unclean`: True
- `final24_records_match_validation`: True
- `final24_records_match_author_reply`: True
- `final24_audit_matches_results_items`: True

- Validation recheck (all 36 author replies, v4.1 rules): valid=29/36, unusable=7/36, invalid=0/36; stored valid pids match=True; unusable pids match=True; author-vs-validation mismatches=0; derived-field mismatches=0; masked_spans set equal for all valid=True; RP16 tie-order note: RP16 stored ["ORAC","EPPO"]; equal-length tie order in validator sorted(set(...), key=len, reverse=True) is hash-seed dependent (PYTHONHASHSEED 2 -> ["EPPO","ORAC"], seeds 0/1/3/4/5 -> ["ORAC","EPPO"]); same set; no semantic effect.
- Semantic audit recheck: 29/29 valid pids audited (8 reply files parsed counts {'1': 4, '2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4, '8': 1}); raw-reply vs audit-results mismatches=0; missing=[]; completion_100pct=True.
- Clean recomputation: clean_n=24/29 valid (=/36 attempt); unclean_valid={'RP22': ['leakage_compression'], 'RP23': ['mechanical'], 'RP24': ['mechanical'], 'RP33': ['text2_only', 'role_background', 'both_false'], 'RP36': ['mechanical']}; gate recompute={'clean_ids_match': True, 'final_set_ids_match': True, 'unclean_valid_match': True, 'missing_match': True, 'clean_n_match': True, 'audit_completed_match': True, 'audit_expected_match': True, 'pilot_gate_pass_stored': True}.
- final24 = all 24 clean in fixed RP order (RP02..RP35); extra clean not in final24: [].

## Integrity / manifest

- sha256 p2r3_final24.json `950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46` (manifest match=True); p2r3_pairs36.json `7da49577643a062a1e87731a72c1ac39df8ad283044173691c13d0febc41ab5c` (manifest match=True; meta pairs_sha256 match=True).
- Manifest: 44 entries; missing=[]; mismatch=[].
- pairs36: n=36, doc_disjoint_72=True, texts_match_docs_json=True, all_A_ne_B=True.

## DB / corpus

- DB: 1524 chunks / 330 docs; ids contiguous 1..1524=True; row order = id order=True; doc set == arxiv_public_docs.json=True.
- Final24 gold docs coverage: 48 docs, all body-covered=True; title-embedded chunks only in ['arxiv:2306.02136'].
- Corpus-level chunk anomalies/chunk-layout specials (doc, uncovered_normchars, in_pairs36, in_final24): [('arxiv:2612.35459', 46, False, False), ('arxiv:2411.03888', 2, False, False), ('arxiv:2306.02136', 0, True, True), ('arxiv:2612.34377', 46, True, False)].

