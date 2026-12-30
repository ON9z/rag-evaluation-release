# Worker 7 — P2R-5 cross-lingual retrieval config diagnostic: design, model-cache, truncation, translation-confound, and metric audit

**Date:** 2026-12-25
**Auditor:** Worker 7 (RAG evaluation metric/design audit; read-only audit; no existing file edited; only this file written)
**Scope:** read-only audit of the proposed P2R-5 design in `advisor_prompt_p2r5.md` / `advisor_reply_p2r5.md` on the frozen `p2r3_final24.json` (24 queries / 48 required units), `rag_p2_arxiv_bge.db` (330 docs / 1,524 chunks), definitions `rag-def-v3-20261224`, and the proposed five-arm panel (A XL-Dense-MiniLM, B EN-Dense-BGEsmall, C EN-BM25-heading, D XL-Hybrid-RRF, E XL-Hybrid-Rerank).

**Files inspected:** `advisor_prompt_p2r5.md`, `advisor_reply_p2r5.md`, `p2r4_report.md`, `p2r4_prereg.md`, `p2r4_manifest.json`, `p2r3_retrieval_results.json`, `p2r3_retrieval_diagnostics.json`, `p2r3_retrieval_report.md`, `p2r3_prereg.md`, `p2r3_pilot_report.md`, `p2r3_final24.json`, `p2r3_manifest.json`, `definitions_spec.md`, `definitions_v3.py`, `build_arxiv_public_corpus.py`, `corpus_stats_p2_arxiv.json`, `eval_p2r3_retrieval.py`, `run_eval.py`, `worker_p2r4_metric_audit.md`, `worker_p2r4_gold_check.md`, `p2r3_author_prompts_meta.json`, `p2r3_semantic_prompts_meta.json`, the local model caches/hashes listed in §1, and the draft P2R-5 artifacts `p2r5_prereg.md`, `p2r5_translation_prompt.md`, `p2r5_translation_reply.md`, `p2r5_queries_en.json`, `eval_p2r5_crosslingual.py` (read-only; §13).

**What I measured myself (not transcribed):** gold-mapping recompute; corpus heading structure; MiniLM snapshot completeness + offline load + tokenizer lengths under no-truncation (1,524 chunks and 50 acceptable chunks) + quote-token retention at cap 128 + encode-time cosine between max_seq 128 and 256; bge-reranker-base tokenizer pair lengths; jieba tokenizer behavior on representative English translations; BM25 heading+text token inflation; all asset/model SHA-256 hashes; package versions. All numbers below are from these measurements unless labeled "per P2R-4".

---

## 0. Verdict summary

**P2R-5 may proceed only as an exploratory / descriptive / non-confirmatory, one-run, fixed-panel config diagnostic on the frozen final24, and only after the pre-registration fixes in §11.** It is **not confirmatory-capable** under any outcome (§7).

Blocking fixes before freeze/run:

1. **MiniLM `max_seq_length=128` -> `256`.** The snapshot's `sentence_bert_config.json` defaults to 128 and its `tokenizer.json` bakes truncation at 128. Measured under no-truncation: `heading+"\n"+text` token count min 12 / median 124 / p75 139 / p90 148 / p95 154 / max 191. At 128, **675/1524 = 44.3% of chunks are tail-truncated** (mean token retention 95.1%, min 66.0%); 32/50 gold acceptable chunks are truncated; `cos(emb128, emb256)` over the 675 truncated chunks has median 0.981, min 0.808 (438/675 < 0.99, 133 < 0.95). The model's `max_position_embeddings=512`, and I verified offline that `model.max_seq_length=256` encodes the 191-token chunk in full and changes the embedding. At 256, **0/1524 chunks truncate**. Freeze 256. If 128 is retained, the arm can only be labeled a "MiniLM-128-truncated config diagnostic", not evidence about multilingual dense models.
2. **BM25 heading conflict:** freeze **`heading + "\n" + text`** for C (and D's BM25 leg) per `definitions_spec.md` §2; record P1 `run_eval.py` + P2R-4 as the historical **text-only deviation** from spec §2 (not retroactively changed, not re-run); state explicitly that C vs P2R-4 BM25 changes heading **and** query translation (two factors), so no "heading repair effect" claim. Freeze tokenizer/stopword/punctuation/heading-duplication rules (§3).
3. **Translation is a query-side LLM confound, not a neutral preprocessing step.** Freeze one DeepSeek v4 flash translation of the 24 queries only (no corpus/quotes/gold/retrieval), freeze prompt/seed/temperature/model version/output hash **before** retrieval; run an **independent, non-DeepSeek** audit of all 24 **before** retrieval with a frozen rubric; primary analysis is ITT all 24, with audit-passed subset only as sensitivity; hard-stop on any leakage-type failure. Details and measured audit targets in §4.
4. **Arm panel:** accept the advisor's core four (A, C, D, E); **B is optional and only as a declared language-swap control** (a Chinese-specialized encoder fed an English translation), excluded from any "cross-lingual model comparison"; if any risk of B being read as a model arm, drop it. The panel is a **config menu, not a factorial grid** — each arm changes multiple factors; pre-register an arm-contrast/confound table and make no main-effect or "best model" claims. Do not add C0, MiniLM-EN, mmarco, decomp or answer arms.
5. **Metrics:** keep canonical `definitions_v3` IDs with `;B=50` and `metric_definition_version = rag-def-v3-20261224`; m=2 means micro = macro; `candidate_all_units@50` is necessary-not-sufficient for `all@5`; for **E, candidate@50 is identical to D by construction** (rerank permutes D's top50); report actual candidate lengths, `bm25_nonempty`, and unit-level + query-level candidate-vs-ranking miss classification.
6. **No "pass" threshold:** P2R-5 has stop lines, not success criteria. Even if the panel looks good, it cannot confirm, cannot select a model/config, cannot license 560, and must not be called "cross-lingual solved". Any follow-up requires new data (fresh queries/docs; likely corpus expansion) and a new prereg.
7. **Draft artifacts (appeared 02:36–02:37, see §13):** `p2r5_translation_prompt.md` contains `Think-Bench`, which is in **0/24** queries and only appears in RP19's gold `answer` field in `p2r3_final24.json` — a blocking prompt defect (it did not appear in the v1 translation output; 0/24 `query_en`). Fix the prompt and redo the one-shot translation as v2 before retrieval (or record v1's defect); `eval_p2r5_crosslingual.py` loads MiniLM by repo id (not pinned snapshot/offline/hashed), lacks the translation-audit gate, and misses per-query `bm25_nonempty/n_candidates`, `rrf_eq_a_top5/top50`, and query-level miss classification; `p2r5_prereg.md` leaves "严重改写" undefined and truncates hashes. Details and fixes in §13.

---

## 1. Model availability, environment, and asset hashes (measured)

### 1.1 Environment

- Project `python` (3.14) lacks `sentence_transformers`/`jieba`; **`py -3.11`** has them. Measured: Python 3.11.9; `sentence_transformers 6.0.0`; `torch 2.6.0+cu124` (`cuda.is_available()=True`); `transformers 5.15.1`; `tokenizers 0.22.2`; `jieba 0.42.1`. Record these versions in the P2R-5 manifest; run with `py -3.11`.
- GPU: 8,188 MiB total; at audit time 2,044 MiB used by another process. P2R-4 already ran on CUDA. Prereg should require CUDA and **stop if unavailable** (no silent CPU fallback); MiniLM itself is tiny (384-dim, ~118M params) and encoded 675 chunks twice on CPU in 15.8 s during this audit.

### 1.2 MiniLM snapshot (arm A)

- Location: **not** in project `models/` (which is a symlink to `D:/C-Moved/rag_experiment_20261223/models/` and contains only `bge-small-zh-v1.5/`, `bge-reranker-base/`, `mmarco-reranker/`). MiniLM exists only in the user HuggingFace cache:
  `C:/Users/<USER>\.cache\huggingface\hub\models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2\snapshots\e8f8c211226b894fcb81acc59f3b34ba3efd5f42\`
  (`refs/main` = `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`). Snapshot is complete: `model.safetensors` (470,641,600 B), `tokenizer.json` (9,081,518 B), `tokenizer_config.json`, `special_tokens_map.json`, `config.json`, `sentence_bert_config.json`, `modules.json`, `1_Pooling/config.json`.
- Offline load verified: `SentenceTransformer(snapshot_path, device='cpu', local_files_only=True)` loaded in 15.4 s; `max_seq_length` default = **128**; `auto_model.config.max_position_embeddings = 512`; embedding shape 384. Setting `max_seq_length=256` and encoding a 191-token chunk produced a valid normalized embedding and differed from the 128 run (cos < 1; §2).
- **Trap to guard in code:** `tokenizer.json` contains `truncation = {max_length: 128, stride: 0, strategy: longest_first, direction: right}` and `tokenizer_config.json` has `model_max_length: 512`; `sentence_bert_config.json` has `max_seq_length: 128`. SentenceTransformer applies `max_seq_length` during `encode`; direct `AutoTokenizer`/`tokenizers` use would still truncate at 128. The P2R-5 script must explicitly set `model.max_seq_length = 256`, log it, and assert pre-run that the longest chunk (191 tokens) is encoded without truncation.
- Cache fragility: this snapshot is outside the project and not in `p2r4_manifest.json`; pin the snapshot commit path (or copy to `models/` before freeze) and hash it in the manifest. No network access should be needed at run time.

### 1.3 BGE models (arms B, E)

- `models/bge-small-zh-v1.5/` complete (`model.safetensors` 95,827,648 B; `tokenizer.json`; `config.json`; `1_Pooling/`; `modules.json`; `sentence_bert_config.json`); `models/bge-reranker-base/` complete (`model.safetensors` 1,112,206,140 B; `tokenizer.json` 17,098,107 B; `config.json`). HF cache dirs `models--BAAI--bge-small-zh-v1.5` and `models--BAAI--bge-reranker-base` contain only `refs/` (no snapshots) — so P2R-5 must load these from the local `models/` paths, as P2R-4 did.

### 1.4 SHA-256 hashes (measured; freeze in P2R-5 manifest)

| Asset | SHA-256 |
|---|---|
| `p2r3_final24.json` (38,057 B) | `950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46` |
| `rag_p2_arxiv_bge.db` (6,262,784 B) | `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e` |
| `definitions_spec.md` (20,963 B) | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` |
| `definitions_v3.py` (2,174 B) | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` |
| `build_arxiv_public_corpus.py` (4,344 B) | `561ad8c1f9e5e315fd3ff9aacea8fd225e7d72377d2331a1e4885a7f6f941679` |
| `corpus_stats_p2_arxiv.json` (430 B) | `3b34b52818cc101194cf03c35a4a1bca5b7f10bfcc0896c6ab167de6b2ea127b` |
| `eval_p2r3_retrieval.py` (reference) | `b18ab2aee1617d788c053b0de523733925fb925eae8f44285f2e9bd61a9eb8fa` |
| MiniLM `model.safetensors` | `eaa086f0ffee582aeb45b36e34cdd1fe2d6de2bef61f8a559a1bbc9bd955917b` |
| MiniLM `tokenizer.json` | `2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8` |
| MiniLM `config.json` | `6300193cb75e01cf80c96decef7187dfb33094d97cc1490b7ead6ff134476e4e` |
| MiniLM `sentence_bert_config.json` | `70f4448f31320443fe3557cacea5abf2dcc4915dda8c80646bec9f3bb0aa5a1f` |
| MiniLM `modules.json` / `1_Pooling/config.json` | `8f4b264b80206c830bebbdcae377e137925650a433b689343a63bdc9b3145460` / `4be450dde3b0273bb9787637cfbd28fe04a7ba6ab9d36ac48e92b11e350ffc23` |
| `models/bge-small-zh-v1.5/model.safetensors` | `354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026` |
| `models/bge-small-zh-v1.5/tokenizer.json` | `48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26` |
| `models/bge-small-zh-v1.5/config.json` | `3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a` |
| `models/bge-reranker-base/model.safetensors` | `ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd` |
| `models/bge-reranker-base/tokenizer.json` | `9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e` |
| `models/bge-reranker-base/config.json` | `289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708` |

### 1.5 Gold/coverage gate recomputed (must pass again inside P2R-5 before any translation/retrieval)

Recomputed with canonical `definitions_v3.N()` over `doc_id == D_u` and chunk `text`: 24 queries, all `usable=true`; 48 units; 48 distinct docs; 50 acceptable chunk rows; **0/48 mismatches** vs stored `acc1/acc2`; 0 empty `A_u`; 0 outside-document occurrences over all 1,524 chunks; 46 units with 1 acceptable chunk, 2 units with 2 (`RP19/quote2 [640,641]`, `RP27/quote1 [1143,1144]`). Matches Worker 5/Worker 6 and P2R-4. `RP26` retains `multi_interrogative_suspect`; keep it.

---

## 2. MiniLM `max_seq_length=128` truncation risk (measured)

Arm A as proposed ("max_seq=128") is a truncated configuration. Measurements on the frozen DB with the MiniLM snapshot tokenizer (truncation disabled, no padding), input `heading + "\n" + text`:

| Statistic | All 1,524 chunks | 50 gold acceptable chunks |
|---|---:|---:|
| tokens min / median / p75 / p90 / p95 / p99 / max | 12 / 124 / 139 / 148 / 154 / 165.8 / **191** | 88 / 134 / — / — / — / — / 165 |
| chunks > 128 tokens | **675 (44.3%)** | **32 (64.0%)** |
| chunks > 192 tokens | 0 | 0 |
| token retention at cap 128 (2 special tokens -> 126 content) | mean 95.1%, min 66.0% | — |

- **Quote-anchor survival at cap 128:** among the 32 truncated acceptable chunks, 29 keep 100% of quote tokens; 3 are partially truncated: `RP07/B` chunk 1440 (16/18 quote tokens, 88.9%), `RP08/B` chunk 667 (16/21, 76.2%), `RP19/B` chunk 640 (8/13, 61.5%; its second acceptable chunk 641 keeps 100%). Per-unit best acceptable chunk: 46/48 units keep 100% of quote tokens; 2/48 partial (`RP07/B` 88.9%, `RP08/B` 76.2%); all 48 keep >=76.2%. So "128 truncation deletes the gold anchors" is **not** supported for the gold units — but it is a real representation distortion for the corpus.
- **Representation shift (measured by encoding both settings):** over the 675 truncated chunks, `cos(emb@128, emb@256)` min 0.808, p10 0.932, median 0.981, mean 0.971, p90 0.998; 438/675 < 0.99, 133 < 0.95, 26 < 0.90. Over the 32 truncated acceptable chunks: min 0.8815, median 0.9820, max 0.9998. Truncation changes both chunk and anchor representations materially, not negligibly.
- **Fix is free and supported:** `max_position_embeddings=512`; max chunk is 191 tokens, so `max_seq_length=256` (and 512) truncates **0/1524** chunks. I verified `model.max_seq_length=256` yields full-length encoding (embedding differs from the 128 run). Recommendation: freeze **256** for arm A (covers all chunks with margin; also keeps compute low).
- **If the team insists on 128:** (i) prereg must record the measured truncation (675/1524 chunks; 32/50 acceptable chunks; cos shift) before run; (ii) the arm label must be `XL-Dense-MiniLM-128trunc` and all claims limited to "truncated config"; (iii) no claim about multilingual dense model capability vs BGE; (iv) do not change to 256 after seeing results.
- Also note: `heading + "\n" + text` is the same input string used by `build_arxiv_public_corpus.py` for the BGE embeddings; keep it identical for A; **no query prefix** for MiniLM (do not apply the BGE Chinese instruction prefix). Mean pooling + L2 normalize (verified norm 1.0).

---

## 3. BM25 heading+text: spec conflict resolution and exact frozen spec (measured)

**Conflict:** `definitions_spec.md` §2 says BM25 "索引含 heading 的 top-B"; P1 `run_eval.py` (line ~176: `BM25([c["text"] for c in chunks.values()])`) and P2R-4 `eval_p2r3_retrieval.py` (line 94) both index **`text` only**. P2R-4 recorded this as a locked legacy diagnostic and documented the inconsistency (`p2r4_report.md` §2). The prereg was silent on the field.

**Resolution (follow the advisor):**
- P2R-5 freezes **heading+text** for arm C and D's lexical leg, exactly `heading + "\n" + text` (identical to the embedding input string, including the `"\n"` separator). State this explicitly, and state that P1/P2R-4 used text-only. Do **not** rewrite historical P2R-4 results; do **not** re-run P2R-4; call P2R-4's BM25 "historical text-only implementation, a documented deviation from definitions_spec §2 wording".
- **C vs P2R-4 BM25 differs in at least two factors** — (i) index field (text-only -> heading+text), (ii) query text/language (Chinese -> translated English). Therefore no "heading repair effect", no "translation improvement", no single-factor attribution. If the team wanted to isolate heading, it would need a preregistered text-only + translated-query arm (C0); the advisor allows this only if preregistered before run, and I recommend **not** adding it (it widens the panel; the heading question is not the primary question).
- **Tokenizer/stopword/punctuation rules must be frozen** (advisor requirement). Measured behavior of the frozen `run_eval.py` / P2R-4 `tokenize()` on English:
  - `jieba.lcut` on English splits on whitespace/punctuation: `"chain-of-thought"` -> `chain, of, thought`; `"RAG's"` -> `rag, s`; `"84.5%"` -> `84.5%` kept; lowercase applied; the STOP set is **Chinese-only** (36 tokens), so English stopwords (`the, of, in, and, do, how, what, ...`) are **retained**; regex `[0-9a-z_./%]+` also keeps punctuation-only tokens such as `"."` (measured 3,287 non-alnum tokens across the tokenized heading+text corpus); single-letter ASCII tokens (e.g., `a`, `s`) are kept because the ASCII branch has no length>=2 guard.
  - Heading+text token counts vs text-only: mean 51.7 -> 63.2 tokens (**avgdl +22.2%**); 337/1524 chunks begin with the heading line already (title duplicated in those chunks, e.g. chunk 1 of each doc); 3/330 docs have >1 distinct heading (`arxiv:2612.35459` 2, `arxiv:2411.03888` 4, `arxiv:2612.34377` 2); heading chars 21–120, **83 headings are exactly 120 chars** (the build script truncates headings at `[:120]`, so some titles are cut mid-string).
  - **Recommendation:** reuse the frozen `tokenize()` **verbatim** (identical to `run_eval.py:42-53` and `eval_p2r3_retrieval.py:49-57`) and pre-register the above facts: lowercase; jieba 0.42.1; no English stopword removal; `"."`-type punctuation tokens kept; hyphenated words split; heading truncated at 120 chars and duplicated in 337 chunks. Do not invent an English stopword list or a new regex tokenizer in P2R-5 (that would be another unrehearsed degree of freedom). If the team believes English stopword removal is necessary, it must be declared and frozen before run as a deliberate new tokenizer — but then C is even further from P1 comparability.
- BM25 formula unchanged: k1=1.5, b=0.75; IDF `ln(1 + (N - n + 0.5)/(n + 0.5))`; only chunks with score > 0 are returned (no zero-score padding); sort by `(-score, chunk_id)`; requested depth B=50, actual length recorded (`bm25_nonempty`, `n_candidates`).
- Empty/short candidate lists: with translated English queries, BM25 should usually be non-empty, but do not assume 24/24; if BM25 is empty/short, RRF collapses to the A ranking for that query — report `rrf_eq_a_top5`/`rrf_eq_a_top50` counts and do not interpret as fusion gain.
- Also record that BM25 is a lexical surface-form instrument: the English query is a single LLM translation whose term choices may not match the paper's original wording (the Chinese query itself paraphrased English concepts). Poor C results cannot be attributed to "BM25 weak"; good C results cannot be attributed to "BM25 strong".

---

## 4. Query translation: confound, leakage, and audit design

### 4.1 What it is, and why it is a confound

- A single DeepSeek v4 flash translation per query is a **query-side LLM rewrite** (a transformation with unknown item-level fidelity), not a neutral measurement instrument. It is applied to B, C, D's BM25 leg, and E's reranker input; A uses the original Chinese query; D fuses a Chinese-query dense leg with an English-query lexical leg. The arm-to-query-variant mapping must be in the prereg (§11 clause 9).
- Same model family as the P2R-3 query author (DeepSeek v4 flash). That is not leakage by itself, but it is a dependence to disclose; the audit judge should be an **independent, non-DeepSeek** family (e.g., Hy4.1 flash via the existing WorkBuddy path) to avoid same-family self-grading.
- Translation is one sample per query: no back-translation, no multiple translators, no human reference. Therefore "translation quality" cannot be separated from "model retrieval ability". The audit only certifies fidelity/absence of leakage; it cannot make the translation error-free.
- Structural terminology limitation: the Chinese queries were authored from English abstracts; translating them back to English may not recover the paper's original terms (e.g., RP02's "基于压缩指令的压缩策略" may render as "compression instructions" vs "compressive instructions"). Dense models are somewhat robust to this; **BM25 is exact-match and is directly exposed**. Disclose this in the report; do not "fix" it with synonym expansion (that would be query expansion and a new confound).

### 4.2 Leakage / rewrite risks specific to this query set (measured)

- 24 queries, 24–54 chars; **0 digits** in any query; **7/24 contain Latin entity names** (11 distinct: `LLM` (RP04, RP20), `FaithfulRAG`, `ParamMute` (RP09), `ClinIQLink`, `IMB` (RP14), `EPPO`, `ORAC` (RP16), `CompSelect`, `RAG`, `RPO` (RP34), `RealFactBench` (RP35)). Measured against the paired quotes: only `RAG` (RP34) occurs in its quotes; the other 10 do not — so entity preservation is independently checkable and cannot be excused as "already in the quote".
- **12/24 contain "分别" (respectively):** RP03, RP08, RP09, RP16, RP17, RP18, RP20, RP26, RP29, RP31, RP32, RP35. English word order makes it easy for a translator to swap or drop the respective pairing; the audit must verify the item-to-clause pairing/order.
- **6/24 refer to unnamed methods** ("两种/两类/两项": RP25, RP27, RP28, RP29, RP31, RP32). A translator with parametric knowledge could resolve these into method names — that would be **external-knowledge injection / query expansion / answer hint**, a leakage-type failure.
- Negation-like characters appear in 13/24 (RP02, 04, 05, 06, 07, 13, 16, 17, 25, 27, 28, 29, 34) but most are **not** logical negation: "不同" (differ), "是否" (whether), "不确定性" (uncertainty, a technical term, RP16/RP25/RP27), "不佳" (RP17, poor), "不足" (RP29, insufficient). A naive `不/无/非/未/否` keyword check would false-positive on 13/24; the audit should check term-level meaning (e.g., uncertainty must remain "uncertainty", not become "certainty"; "poor integration" must stay negative; "insufficient data" must stay).
- All 24 queries ask about a relation between two items (differ / respectively / limitations / complementarity / comparability / "whether consistent"): the two objects, the comparison/relation frame, and the dimension must survive translation.
- Prompt should forbid: answering, explanations, external knowledge, resolving unnamed references, adding keywords/synonyms/query expansion, adding numbers/dates, adding method names not present in the Chinese query. It should require: faithful translation; keep entities/method/model/dataset names verbatim; keep numbers; keep negation/comparison/"respectively" pairing; keep unnamed references generic; output strict JSON only.

### 4.3 Audit design (must happen before retrieval)

- Input to translator: only the 24 `(pid, query)` strings in `p2r3_final24.json` fixed order; **no** corpus, chunks, quotes, gold docs, answers, retrieval results, or prior P2R-4 numbers. Same restriction for the audit input: `(pid, query_zh, query_en)` only — do **not** show the auditor the quotes/gold (otherwise the auditor may use the answer to "repair" ambiguity and miss expansions).
- Output: strict JSON array of 24 objects `{pid, query_en}` in fixed order; validate 24/24 parsed, pid order exact, non-empty string, no Chinese left (or record any); if missing/parse fail -> stop (one retry only for transport/truncation with the same prompt, per P2R-3 policy). Freeze raw reply + parsed JSON + prompt hash + model version/date + temperature/seed.
- Audit fields (frozen rubric): `faithful`; `entities_expected` / `entities_preserved` / `entities_added`; `numbers_preserved` (vacuous here but check); `negation_preserved` (term-level); `comparison_frame_preserved`; `respectively_order_preserved`; `unnamed_reference_preserved`; `added_answer_content`; `added_external_knowledge`; `added_keyword_expansion`; `note`.
- Deterministic side-checks (reported, not the sole gate): `N(quote)` must not occur as a substring of `N(query_en)` (count = 0); long contiguous Latin token runs shared with quotes/source (P2R-3-style token-run check); Latin/proper-name tokens in `query_en` not present in `query_zh` (report for audit corroboration).
- Gate (recommended, freeze before run):
  - **Hard stop (leakage-type), any 1/24:** `added_answer_content` or `added_external_knowledge` or `added_keyword_expansion` or an unnamed reference resolved to a name or an added method/dataset proper name or a lost/altered entity/number/comparison-frame/respective pairing -> **stop; report translation audit first; do not run retrieval**.
  - **Fidelity failure** (non-leakage: e.g., awkward but meaning-preserving wording, minor style): if >=2/24 items fail any fidelity field -> stop; if 0 failures -> primary ITT = all 24 (same as audit-passed); if 1/24 -> run all 24 as ITT primary and report audit-passed subset as sensitivity. (Team may tighten to 0 tolerance; do not loosen after seeing translations.)
  - Audit missing/partial (not 24/24) -> stop.
  - No re-translation, no hand-editing after seeing audit or retrieval results.
- Primary analysis always ITT all 24; audit-passed subset is secondary sensitivity only; never drop items from primary.
- If the audit shows systematic rewriting/leakage -> stop and report translation audit; do not interpret retrieval.

---

## 5. Arm panel: confounds, arm count, grid-likeness

### 5.1 Arm-to-factor mapping (freeze this table in the prereg)

| Arm | Dense encoder / doc representation | Dense query | Lexical index / query | Rerank query / candidates | What differs vs P2R-4 reference |
|---|---|---|---|---|---|
| P2R-4 dense (`reference`) | BGE-small-zh-v1.5; `heading+"\n"+text`; max_seq 512; no query prefix on docs | `PREFIX + query_zh` | — | — | — |
| P2R-4 bm25 (`reference`) | — | — | `text` only; `query_zh` | — | — |
| **A `XL-Dense-MiniLM`** | MiniLM-L12-v2 snapshot; `heading+"\n"+text`; **max_seq 256**; **no query prefix** | `query_zh` | — | — | encoder + max_seq/prefix regime (model family, size, training all change) |
| **B `EN-Dense-BGEsmall` (control)** | existing BGE-small-zh-v1.5 DB embeddings | `PREFIX + query_en` | — | — | **query text only** vs P2R-4 dense (same DB embeddings/prefix); language-swap control only |
| **C `EN-BM25-heading`** | — | — | `heading+"\n"+text`; frozen jieba tokenizer; `query_en` | — | index field (+heading) **and** query translation vs P2R-4 bm25 (two factors) |
| **D `XL-Hybrid-RRF`** | A's top50 | `query_zh` | C's top50 | — | RRF(k=60) of a Chinese-query dense leg + an English-query lexical leg |
| **E `XL-Hybrid-Rerank`** | D's top50 candidates (unchanged set) | — | — | `bge-reranker-base`, `max_length=512`, pair `(query_en, chunk text)`; reorders D's top50 | adds cross-encoder rerank with `query_en` on D's candidates |

Notes:
- **D is not a standard single-query hybrid:** its two legs see two different query strings (zh original vs en translation). State this explicitly in the prereg/report; RRF uses ranks only (no weights tuned); tie-break `(-score, chunk_id)`.
- **E cannot change candidate coverage:** its candidate set is exactly D's top50, so `candidate_all_units@50`, `candidate_unit_recall_*@50`, `candidate_any_unit@50`, `doc_coverage@B=50` for E are **identical to D by construction**. Report this identity; do not count E and D candidate metrics as two independent results. E vs D differs only in top-k ordering, and the rerank query variant (`query_en`) differs from D's dense query (`query_zh`).
- **B is not a cross-lingual model comparison:** a Chinese-specialized encoder receiving an English query (with the Chinese instruction prefix) is a "language-swap control". It has value only as a "what happens to the frozen P2R-4 dense pipeline when the query is the English translation" reference; label it `control_language_swap` and exclude it from any "which encoder is better" statement. A vs B differs in encoder, prefix, and query language (three factors).
- **Not a factorial grid:** a clean 2x2 (encoder × query language) would need MiniLM+EN (absent) and BGE+zh same-run (only historical P2R-4, different run). Do not run ANOVA/main-effect/interaction claims. The panel is a **config menu**: each arm is one frozen configuration; all arms are co-descriptive.

### 5.2 Is the panel too many / too grid-like?

- The advisor's core four (A, C, D, E) are acceptable. Five arms x 24 binary queries is thin; adding B as a declared control is optional (it costs only 24 query encodes on existing DB embeddings). Recommendation: **keep 4 core; either drop B or keep it explicitly flagged as a control**; never present B in a "model ranking" column.
- Do **not** add C0 (text-only+en BM25), MiniLM-EN, mmarco, decomp, answer generation, or weight-tuned RRF/rerank. Each addition increases the "menu" and the temptation to select a winner. If a future stage needs factor attribution (heading vs translation; encoder × language), design it as a separate prereg.
- The main risk is not statistical multiplicity (no confirmatory claim is allowed) but **selection-by-rhetoric**: with 5 arms and 24 items, someone will pick the best-looking arm. The prereg must forbid "best config" language; every arm must be reported in the same table; no arm may be called winner/selected/recommended.

---

## 6. Metrics: definitions_v3, necessary/sufficient conditions, candidate vs ranking

Use `definitions_spec.md` v3 (`rag-def-v3-20261224`) and `definitions_v3.py`. Use canonical metric IDs including `;B=50` (e.g., `all_required_units@5;B=50`); set `metric_definition_version = "rag-def-v3-20261224"`. (P2R-4's script wrote `"definitions_v3"` and a non-canonical JSON key `primary_all_required_units@5;B=50`; P2R-5 should use canonical names.)

The gold `A_u` sets remain **text-based** (`N(anchor)` in `N(text(c))`, `doc(c) in D_u`) for all arms; heading-inclusive BM25 indexing and MiniLM re-embedding do not change `A_u`. The gold recompute gate is therefore unchanged (48/48, 50 rows).

| Metric | Exact meaning here (m=2 all 24) | Necessary / sufficient status | Must not be called |
|---|---|---|---|
| `all_required_units@5;B=50` (per arm; primary descriptive) | both units have >=1 acceptable chunk in top5 | exact necessary-and-sufficient Boolean for the operational predicate "top5 covers both required quote-anchor units under frozen `A_u`"; **not** necessary or sufficient for answer correctness / semantic sufficiency | answer accuracy; semantic sufficiency; RAG works; multi-hop |
| `all_required_units@10;B=50` | same at top10 | monotone superset of top5 for the same arm; truncation sensitivity | tuned-k result |
| `unit_recall_micro@5` / `unit_recall_macro@5` | micro `Σcov_u/48`; macro mean of `(c1+c2)/2` | with m=2 and no missing, **micro = macro numerically**; `all=1 ⇔ recall=1`; `any=1 ⇔ recall>0` | standard recall@5; 48 independent units |
| `any_unit@5` | `c1 ∨ c2` | necessary, not sufficient for `all` | success; recall |
| `doc_represented@5` | both gold docs appear among docs of top5 chunks | necessary (docs distinct) not sufficient — can be met by non-acceptable chunks | evidence coverage; sufficient |
| `distinct_acceptable_source_all@5` | both units hit by acceptable chunks with distinct source docs | here equals `all@5` (unit docs distinct); diagnostic only | multi-hop proof; independent evidence |
| `candidate_all_units@50;B=50` | both units have >=1 acceptable chunk in full B=50 candidate list | necessary, not sufficient for `all@5`; gap = ranking/truncation loss; for E identical to D | oracle recall; Recall@50; answer coverage |
| `candidate_unit_recall_micro@50` / `_macro@50` | micro `Σcov_u(B)/48`; macro mean `(cov1(B)+cov2(B))/2` | micro = macro (m=2); report both names | 48 independent units |
| `candidate_any_unit@50` | `cov1(B) ∨ cov2(B)` | OR; descriptive only | success |
| `doc_coverage@B=50` | both gold docs appear among docs in the candidate list | doc-level candidate coverage; canonical name from `definitions_v3` §3.2 (do not use non-canonical `candidate_doc_represented@50`) | candidate sufficiency |

**Candidate vs ranking miss classification (per arm, report counts):**
- Unit level (48 units per arm): (i) `candidate_miss`: `cov_u(B=50)=0`; (ii) `ranking_miss`: `cov_u(B=50)=1` and `cov_u(5)=0`; (iii) `covered@5`: `cov_u(5)=1`. For BM25 with empty/short list, label `lexical_no_match` separately and record `bm25_nonempty`; do not call it "ranking loss".
- Query level (24 queries per arm): (i) `candidate_all@50=0` -> candidate-stage failure (at least one unit absent from B=50); (ii) `candidate_all@50=1` and `all@5=0` -> ranking/truncation failure; (iii) `all@5=1` -> covered. Report the 24-row per-arm table (pid, cov1@5, cov2@5, all@5, any@5, recall@5, doc_rep@5, unit first ranks or None, candidate_all@50, candidate_any@50, actual list length, BM25 non-empty flag, `rrf_eq_a_top5/top50` for D).
- These splits are descriptive diagnostics, not causal mechanism attribution (a unit can be absent from top50 because the encoder missed it, because the translation used different terms, or because B=50 is shallow).
- Actual candidate length: record `len(L_B(q))`; do not pad to 50; `candidate@50` is evaluated on the actual returned list (<=50). For E, candidate list = D's top50 (identity).
- Do not report a 48-unit binomial CI; do not run significance tests, McNemar p, or paired tests vs P2R-4; if intervals are shown, report both Wilson 95% and Clopper-Pearson 95% per arm's `x/24`, labeled "descriptive binomial interval, non-inferential", never select between them; no arm-difference CI.
- Do not compare raw cosine scores across encoders; RRF uses ranks only.

---

## 7. Confirmatory capacity: NO

P2R-5 cannot be confirmatory in any outcome. Reasons (measured/normative):
- **Sample/selection:** n=24 fixed post-filter feasibility bank; clean yield 24/36 = 66.7% (Wilson 50.3–79.8) is exactly the threshold; upstream relation-yes prefilter; composition not random; direction of bias unknown. `final24` clean/one-question/both-required are true by construction.
- **Dependence:** 48 units nested 2 per query; 5 author batches (final24 sizes 7/4/4/7/2), 13 topic batches (max 3), 8 semantic audit batches [batch counts transcribed from `worker_p2r4_metric_audit.md`, not re-derived here]; shared corpus/index; same author model family (DeepSeek) and same translator family (DeepSeek); cross-pilot reuse re-verified here: 11/48 docs (8/24 queries affected; both docs old for RP18/RP19/RP34), 3/48 exact quotes (RP08/q2, RP20/q1, RP34/q1), 6/48 substring quotes (adds RP02/q1, RP05/q1, RP18/q1) with old P2R-2 pilot -> pair-level held-out only. Under `definitions_spec` §8 (stats v3.1): S1 exact McNemar can never reach p<.05 with b+c<=5 (min two-sided .0625); S2/S5 require `descriptive_unclustered` / `author_batch_dependence_unidentifiable`; S4/S8 forbid confirmatory cluster conclusions at this n.
- **No single preregistered contrast / multiplicity:** 5 arms x multiple metrics; no primary arm; any "best arm" pick is post-hoc. Confirmatory would need one preregistered primary contrast, adequate n/power, fresh data, cluster-aware inference.
- **Translation is an LLM instrument, one sample per query,** not a certified fixed transformation; audit certifies fidelity only.
- **No answer layer:** retrieval quote-anchor coverage only; no generator, no answer correctness, no human judge.

Consequence: P2R-5 is a **config diagnostic** producing descriptive patterns and next-round hypotheses. Even if all arms improve, this does not confirm RAG validity, "cross-lingual solved", or a winning configuration; a next stage needs new data/queries (likely corpus expansion) and a new prereg.

---

## 8. Corpus: freeze 330 docs / 1,524 chunks; no expansion in P2R-5

- Endorse the advisor: keep the frozen 330-doc / 1,524-chunk corpus for P2R-5; do not mix an expanded corpus. The mandatory coverage audit passes on the current corpus (48/48 units locatable; 50 acceptable rows; 0 outside occurrences), so for **these 24 queries** the config diagnostic is meaningful; "anchors not in corpus" is not the blocker here.
- But corpus size remains the blocker for the P2 confirmatory target: the 113 relation-yes pool is exhausted; 330-doc candidate pool (1,028 judged 480) is far from 480 valid at 66.7% yield [per `p2r3_pilot_report.md` §5-6, transcribed]. P2R-5 must not be presented as progress toward 560 or as a substitute for expansion; that is a separate track with its own prereg.
- If any gold-recompute mismatch, empty `A_u`, m≠2, missing doc, or definition-version mismatch appears at run time -> stop and report; do not patch.

---

## 9. Stop lines (freeze before run)

Pre-run gates (fail-closed, in this order):
1. Asset hash gate: `p2r3_final24.json`, `rag_p2_arxiv_bge.db`, `definitions_spec.md`/`definitions_v3.py`, MiniLM snapshot files, `models/bge-small-zh-v1.5/*`, `models/bge-reranker-base/*` match §1.4 hashes (or re-freeze hashes before run and re-audit); package versions match §1.1. Any mismatch -> stop.
2. Gold/coverage gate: recompute `A_u`; must be 48/48 match, 24/24 eligible, m=2 all, 50 acceptable rows, 0 empty, 0 outside -> else stop.
3. Environment gate: `py -3.11`, CUDA available; else stop (no silent CPU).
4. Truncation gate for A: tokenize all 1,524 `heading+"\n"+text` with the frozen MiniLM tokenizer at the frozen `max_seq_length`; if any chunk exceeds it -> stop/report (at 256: max 191, passes; at 128: 675/1524 exceed -> only allowed as the preregistered "truncated config").
5. Translation gate: 24/24 parsed, exact pids/order, non-empty English-only `query_en`; hash-frozen before audit; missing/parse failure -> stop (one transport/truncation retry with same prompt only).
6. Translation audit gate: 24/24 audit complete; any leakage-type failure -> stop; fidelity failures >=2/24 -> stop; 1/24 -> run ITT + sensitivity. No re-translation.
7. Freeze MiniLM embeddings (1524 x 384 float32), record array hash, `emb_max_seq_length`, device, batch size; freeze all run parameters; hash prereg + scripts.

Run-time: one run of the frozen panel; no retry-and-pick; no tuning; no arm addition/removal; if any implementation deviates from prereg (model path/version, batch order, device, max_seq, tokenizer, prompt, B, k, max_length, tie-break, metric definition), record; if it changes the estimand -> stop.
Post-run: descriptive report + per-item tables + audit table + truncation table + manifest; then **stop**. No follow-up arm in the same prereg.

---

## 10. Allowed claims and must-not-say

**Allowed (templates; fill exact counts after one run):**
- "On the frozen P2R-3 post-filter final24 (24 queries / 48 quote-anchor units / 48 distinct docs), arm X's `all_required_units@5;B=50` is x/24 (xx.x%); this is descriptive quote-anchor coverage for this fixed feasibility bank."
- "Arm X's `candidate_all_units@50` is y/24; the gap to `all@5` is described as candidate coverage vs top-5 ordering/truncation, not causal attribution."
- "MiniLM tokenizer measurement before run: heading+text tokens min 12 / median 124 / max 191; at frozen max_seq_length=256, 0/1524 chunks truncate (at 128, 675/1524 = 44.3% would truncate)."
- "Translation audit: n/24 passed; list the exact failure fields; ITT primary includes all 24; audit-passed subset is sensitivity."
- "P2R-4 numbers are quoted as a historical descriptive reference only (not a formal control; no test)."
- "final24 is a filtered feasibility bank; not population-representative; P2R-5 is exploratory/descriptive/non-confirmatory."

**Must not say:**
- No "confirmatory", "significant", "trend", "marginal/approaching significant", "p<...", "CI excludes 0"; no inference from Wilson/CP intervals; no unit-level CIs; no McNemar; no paired tests vs P2R-4.
- No "best config", "winner", "winning arm", "selected model", "recommended configuration"; no "P2R-5 passed / config diagnostic passed" as a success criterion (there is no pass threshold; only stop lines).
- No "cross-lingual retrieval solved / fixed / failed"; no "multilingual MiniLM works/doesn't work"; no "translation fixes retrieval"; no "P2R-4 was wrong".
- No "heading repair effect" (C vs P2R-4 bm25 changes heading + translation + query language); no "heading improves BM25"; no "translation improves retrieval" from a single translated run.
- No "RRF/hybrid fusion gain" from D (its two legs use different query variants and one may be weak); no "reranker improves" from E vs D (only reorder of D's top50; candidate identity); no comparison of A vs B as "encoder comparison" (3 factors differ; B is a language-swap control).
- No "BM25 is weak/strong" or "English BM25 works" (single translation surface form, frozen jieba tokenizer retains English stopwords/punctuation tokens, title duplication); no "dense is better"; no "mmarco would...".
- No "MiniLM-128 truncation caused the failure" without reporting the measured truncation; at 256 truncation is 0 so it cannot explain results; at 128 it is a confound by design.
- No "translation is faithful" / "no leakage" before/without the audit; no "translation effects are negligible".
- No "RAG effective/ineffective", "RAG solved", "all@5 = answer correct/semantic sufficiency", "doc_represented sufficient", "any_unit = success", "multi-hop", "oracle recall/Recall@50" for candidate@50, "standard recall@5", "human gold", "Hy4.1 = human judge".
- No "final24 represents the population", "560 ready", "P2R-2 Stop overturned", "P2R-3 construct validated", "fresh independent docs/quotes".
- No dropping `RP26`, no dropping audit-failed items from ITT, no post-hoc re-translation, no post-hoc arm addition (C0/MiniLM-EN/mmarco/decomp/answer), no corpus expansion, no re-embedding with another max_seq, no re-running P2R-4.
- No claims about answer accuracy, citation correctness, faithfulness, refusal, decomp, or full RAG validity (none measured).

---

## 11. Proposed exact pre-registration clauses (copy-ready, Chinese; numbered)

> 以下条款可直接并入 `p2r5_prereg.md`。所有计数/哈希/截断统计来自本次实测与冻结资产；若运行前资产变更，须重新冻结并重审。

**§0 定性与范围**

1. 本 pilot 为**探索性、描述性、非 confirmatory** 的跨语言检索配置诊断；只描述 `p2r3_final24.json` 这一固定 post-filter feasibility bank（24 query / 48 required units / 48 distinct docs）上的冻结配置面板；不外推到 560、总体 query 分布、生产或人类用户；不验证 P2R-3 原始构念效度；不翻案 P2R-2 Stop；不构成 RAG 有效/无效证据。无"通过"门槛：本预注册只有停止线（§5），没有成功判据。
2. 本轮只跑一次固定面板（A/C/D/E 四核心臂，B 可选且仅作语言交换对照）；不做 decomp A3、不做 answer generation/judge、不扩 corpus、不补样、不比较 mmarco、不调阈值/权重/分词器/reranker/max_seq/翻译 prompt；全部 arm 同表全报。

**§1 冻结资产、环境与准入闸门**

3. 冻结资产 SHA-256：`p2r3_final24.json = 950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46`；`rag_p2_arxiv_bge.db = 96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e`（330 docs / 1,524 chunks / 512-dim）；`definitions_spec.md = 14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86`；`definitions_v3.py = 65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d`；`build_arxiv_public_corpus.py = 561ad8c1f9e5e315fd3ff9aacea8fd225e7d72377d2331a1e4885a7f6f941679`；`corpus_stats_p2_arxiv.json = 3b34b52818cc101194cf03c35a4a1bca5b7f10bfcc0896c6ab167de6b2ea127b`。
4. 冻结模型文件：MiniLM 快照 `paraphrase-multilingual-MiniLM-L12-v2` 提交 `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（用户 HF cache 路径，pin 快照；`model.safetensors = eaa086f0ffee582aeb45b36e34cdd1fe2d6de2bef61f8a559a1bbc9bd955917b`；`tokenizer.json = 2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8`；`config.json = 6300193cb75e01cf80c96decef7187dfb33094d97cc1490b7ead6ff134476e4e`；`sentence_bert_config.json = 70f4448f31320443fe3557cacea5abf2dcc4915dda8c80646bec9f3bb0aa5a1f`）；`models/bge-small-zh-v1.5/model.safetensors = 354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026`、`tokenizer.json = 48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26`、`config.json = 3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a`；`models/bge-reranker-base/model.safetensors = ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd`、`tokenizer.json = 9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e`、`config.json = 289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708`。任一哈希不符 → 停止。
5. 运行环境：`py -3.11`（Python 3.11.9）；`sentence_transformers 6.0.0`、`torch 2.6.0+cu124`、`transformers 5.15.1`、`tokenizers 0.22.2`、`jieba 0.42.1`；设备固定 CUDA；若 CUDA 不可用或版本不符 → 停止（不静默切 CPU）；版本写入 manifest。
6. 金标/覆盖闸门（翻译与检索前）：以 canonical `definitions_v3.N()` 在 `doc_id == D_u` 的 chunk `text` 内重算全部 `A_u`，须 48/48 与 `acc1/acc2` 一致（0-based，`DB id = acc + 1`）、24/24 eligible、m=2、50 行 acceptable（46 units×1 + `RP19/quote2 [640,641]`、`RP27/quote1 [1143,1144]` 各 2）、空 `A_u`=0、outside occurrence=0、48 docs 互异；任一不符 → 不运行并停止报告。`RP26` 保留 `multi_interrogative_suspect`，不事后删。

**§2 固定翻译步骤与独立审计（先于检索）**

7. 翻译配置：DeepSeek v4 flash（记录完整 model 标识、provider、日期）；`temperature=0`（若 API 不支持则固定最低值并记录）、seed 固定（若支持）；按 final24 固定顺序**一批 24 条**；输入仅 `(pid, query_zh)`，**不得**传入语料、chunk、quote、gold、answer、检索结果或 P2R-4 数字；输出严格 JSON 数组 `[{"pid":"RPxx","query_en":"..."}]`，24 条、顺序与 pid 完全一致、无多余键/缺失/重复。
8. 翻译 prompt（冻结，记录 sha256）：只做忠实中→英翻译；保留方法名/模型名/数据集名/缩写等实体原样；保留数字；保留否定、比较框架、"分别"对应的次序配对；对未点名对象（"两种/两类/两项…"）保持泛指、不得补出方法名；不回答、不解释、不引入外部知识、不加关键词/同义词/查询扩展；仅输出 JSON。仅传输/截断失败可同 prompt 重试一次，否则停止；原始回复、解析 JSON、prompt 哈希全部冻结入 manifest；翻译在检索前完成并冻结，看到检索结果后不得重译/改译。
9. 翻译审计（检索前，独立异家族，非 DeepSeek；如 Hy4.1 flash；输入仅 `(pid, query_zh, query_en)`，不给 quote/gold/文档/检索结果）：全量 24 条，冻结 rubric；逐条字段：`faithful`、`entities_expected/preserved/added`、`numbers_preserved`、`negation_preserved`（按词义，注意"不确定性/不佳/不足/是否"不是逻辑否定）、`comparison_frame_preserved`、`respectively_order_preserved`（12/24 含"分别"）、`unnamed_reference_preserved`（6/24 泛指）、`added_answer_content`、`added_external_knowledge`、`added_keyword_expansion`、`note`。确定性旁证同时报告：`N(quote)` 作为 `N(query_en)` 子串的出现次数必须为 0；与 quote/source 的连续拉丁 token run；`query_en` 中 `query_zh` 没有的专名/缩写。已知 7/24 含 11 个拉丁实体（LLM, FaithfulRAG, ParamMute, ClinIQLink, IMB, EPPO, ORAC, CompSelect, RAG, RPO, RealFactBench），0/24 含数字。
10. 审计闸门（冻结，不得事后放宽）：① 泄漏型硬停——任一条出现 `added_answer_content`、`added_external_knowledge`、`added_keyword_expansion`、泛指被解析成具体方法名、新增方法/数据集专名、实体/数字/比较方向/分别配对丢失或改变 → 立即停止，先报告翻译审计，不运行检索；② 保真失败（非泄漏）≥2/24 → 停止；=1/24 → 仍按 ITT 全 24 条运行，另报 audit-passed 子集敏感性；=0 → ITT 全 24（即全通过）；③ 审计缺失/不完整（<24/24）→ 停止。主分析恒为 ITT 全 24 条，不得按审计结果从主分母删题，不得重译。

**§3 冻结检索配置与 arm（同 B=50；一次运行）**

11. 共同设置：语料固定 `rag_p2_arxiv_bge.db`；输出有序 chunk id 列表 `L_B(q)`，B=50；top5=`L_B[:5]`，top10=`L_B[:10]`；请求深度 B=50，实际长度可 <50，逐条记录实际长度，不得补零/随机补齐；排序并列按 `(-score, chunk_id)`（或 `np.argsort(-sims, kind='stable')`）；cuda 固定；四/五臂同 B、同候选深度、同一查询顺序、同一 chunk 文本；仅一次运行。query 变体映射固定：A 用 `query_zh`；B/C/E 用 `query_en`；D 的 dense 腿用 `query_zh`、BM25 腿用 `query_en`。
12. **Arm A `XL-Dense-MiniLM`**：MiniLM 快照；对全部 1,524 chunks 以 `heading + "\n" + text` 重编码（与 BGE build 字符串相同），`max_seq_length=256`（冻结；预跑校验：heading+text token max 191 ≤ 256，0 截断；`model.max_seq_length` 必须显式设为 256 并记录；tokenizer.json 内建 128 截断不得生效）；**无 query prefix**；`normalize_embeddings=True`；cosine=dot；query=`query_zh`；batch_size=64、fp32、cuda；冻结 embedding 矩阵并记录哈希。不得在运行后改为 128 或 512。若坚持 128：须在本预注册中记录 675/1,524 (44.3%) chunks 截断、32/50 acceptable chunks 截断、cos(128,256) 中位 0.981/最小 0.808，臂名改 `XL-Dense-MiniLM-128trunc`，仅作截断配置诊断，不作 multilingual 模型能力结论。
13. **Arm B `EN-Dense-BGEsmall`（可选，仅语言交换对照）**：使用现有 `rag_p2_arxiv_bge.db` 的 BGE-small-zh-v1.5 embeddings（`heading+"\n"+text`，无 query prefix，max_seq 512，与 P2R-4 相同）；query = `PREFIX + query_en`（`PREFIX = 为这个句子生成表示以用于检索相关文章：`，与 P2R-4 相同）；top50。标注 `control_language_swap`；仅作"冻结 P2R-4 dense 管线遇到英文翻译 query"的对照，不作 encoder 对比，不进"跨语言模型优劣"解释。若团队选择删除 B，则面板为四臂 A/C/D/E。
14. **Arm C `EN-BM25-heading`**：索引文本 = `heading + "\n" + text`（与 embedding 输入字符串一致；记录 P1 `run_eval.py` 与 P2R-4 用 text-only 是历史实现与 `definitions_spec.md` §2 措辞不一致的 deviation，不追溯改写、不重跑）；分词 = 冻结 `run_eval.py:42-53` `tokenize()`（jieba 0.42.1；lowercase；STOP 仅 36 个中文词，**不移除英文停用词**；`[0-9a-z_./%]+` 保留，故 `"."` 等标点 token 保留、单字母 ASCII 保留；连字符词拆开）；k1=1.5, b=0.75；IDF `ln(1+(N-n+0.5)/(n+0.5))`；仅取 score>0；query = `query_en`（同 tokenizer）；top50；记录 `bm25_nonempty`、`bm25_n_candidates`。已实测：heading 使 avgdl +22.2%；337/1,524 chunks 标题行在 text 中重复；3/330 docs 有 >1 个 heading；83 个 heading 恰为 120 字符（build 截断）。不得在运行中改分词器或加英文停用词表。
15. **Arm D `XL-Hybrid-RRF`**：将 A 的 top50（`query_zh` dense）与 C 的实际 top50（`query_en` BM25，可能为空/短）按 `score(c)=Σ 1/(60+rank)` 融合，k=60，取 top50；并列 `(-score, chunk_id)`。记录 `rrf_eq_a_top5/top50` 条数与两腿实际长度。D 是"中文 query dense + 英文 query 词法"的跨 query 变体融合，不是同一 query 的标准 hybrid；不得解释为 RRF/融合本身的独立增益。
16. **Arm E `XL-Hybrid-Rerank`**：候选 = D 的 top50（<=50）；`models/bge-reranker-base` CrossEncoder，cuda，**显式 `max_length=512`**；pair = `(query_en, chunk text)`（仅 `text`，不含 heading，与 P2R-4 一致）；按 `(-score, chunk_id)` 重排得 top50。实测 reranker tokenizer：chunk text max 165 tokens，pair（+ <=50 query + 3 special）<=218 < 512，0 截断。E 的候选集恒等于 D，故 E 的 `candidate_*@50` 与 `doc_coverage@B=50` 按构造与 D 完全相同（报告该恒等，不作独立证据）。
17. 面板性质：A/C/D/E 为固定配置菜单（非析因设计；B 若保留仅作控制）；各臂同时改变多个因素（见预注册中的 arm-conflict 表；如 A vs B 差 encoder/prefix/query language 三因素；C vs P2R-4 bm25 差 heading 与翻译两因素）；不做事后单因素/multi-factor 归因；不新增 arm（不跑 C0、MiniLM-EN、mmarco、decomp、answer）；不选 best。

**§4 指标与报告（definitions_v3 canonical；描述性）**

18. `metric_definition_version = rag-def-v3-20261224`；所有 top-k 指标名带 `;B=50`（canonical `all_required_units@5;B=50` 等，不用 `primary_` 前缀或非 canonical 名）。金标 `A_u` 仍按 `definitions_v3` §1 在 chunk `text` 上定义（与 heading 索引/重编码无关）。
19. 每臂主描述：`all_required_units@5;B=50`（x/24 与百分比）。Secondary：`all_required_units@10;B=50`、`unit_recall_micro@5`、`unit_recall_macro@5`、`any_unit@5`、`doc_represented@5`、`distinct_acceptable_source_all@5`、`candidate_all_units@50;B=50`、`candidate_unit_recall_micro@50`、`candidate_unit_recall_macro@50`、`candidate_any_unit@50`、`doc_coverage@B=50`（不使用非 canonical 的 `candidate_doc_represented@50` 名）。m=2 且无 missing 时 micro=macro（数值相同，不作独立证据）。
20. 定义边界：`all@5` 仅是 quote-anchor unit 覆盖，不是答案正确/语义充分/RAG 有效；`doc_represented@5`、`doc_coverage@B=50` 必要非充分；`any_unit@5` 必要非充分；`distinct_acceptable_source_all@5` 本数据等于 `all@5`，不作 multi-hop 证据；`candidate_all@50` 是必要非充分（candidate=0 ⇒ all@5=0；candidate=1 且 all@5=0 ⇒ 排序/截断差），不作 oracle/Recall@50；E 的 candidate 指标恒等于 D。BM25 空/短列表单独标 `lexical_no_match`，不归入排序损失。
21. 逐条/诊断输出：每臂 24 行（pid、cov1@5、cov2@5、all@5、any@5、recall@5、doc_rep@5、unit first ranks 或 None、candidate_all@50、candidate_any@50、实际候选长度、`bm25_nonempty/n`、D 的 `rrf_eq_a_top5/top50`、`top5_ids/top50_ids`）；unit 级 48 units 分类（candidate miss / ranking miss / covered@5）与 query 级 24 条分类（candidate-stage fail / ranking fail / covered）计数；E 的 candidate 恒等单独注明；翻译审计 24 行表；截断预跑表。全部 24 条保留，不按结果过滤。
22. 统计口径：主报告为 exact 24-query 算术均值 + 逐条；不跑显著性、不报 McNemar p、不报"显著/趋势/接近显著"；若报区间，固定同时报 Wilson 95% 与 Clopper-Pearson 95%（每臂 x/24），标"descriptive binomial interval, non-inferential"，不得择优；不做 arm 间差值 CI；不做 48 units 二项 CI/确认性聚类推断；与 P2R-4 只作历史描述性 reference，不做正式对照或统计比较。

**§5 停止线、输出与不能说的话**

23. 停止线：§1 任一哈希/版本/CUDA/gold 闸门失败 → 停止；§2 翻译缺失/解析失败/审计缺失/泄漏型硬停/保真失败 ≥2 → 停止；§3 截断预跑不通过（256 下应 0 截断）→ 停止；运行中实现偏离预注册且改变估计量 → 停止；一次运行后仅出描述性报告并停止。不重跑、不补样、不改 query/阈值/权重/tokenizer/prompt/max_seq/k/reranker/指标口径、不删 arm、不加 arm、不扩 corpus、不事后删 `RP26` 或审计不合格条目（ITT）、不选 best。
24. 输出：`p2r5_prereg.md`、`p2r5_manifest.json`（全部资产/模型/翻译 prompt/回复/审计/embedding/结果哈希与版本）、`p2r5_translation.json`（24 条 `query_en` + 审计）、`p2r5_retrieval_results.json`、`p2r5_retrieval_report.md`。报告含：翻译审计表、截断预跑表、arm-conflict 表、各臂指标全表、逐条 24 行、miss 分类、BM25/RRF 诊断、依赖与复用披露（11/48 docs, 3/48 exact quotes, 6/48 substring; 5 author batches 7/4/4/7/2; 13 topic batches; 8 semantic batches; 同一作者/翻译家族）、限制与不能说的话。

**§6 不能说的话（简版，详版见审计 §10）**

25. 不得说 P2R-5 是 confirmatory/显著/可外推/RAG 有效或无效/"跨语言已解决"；不得选 best config 称成功或"通过"；不得把 P2R-4 当正式对照；不得说"heading 修复效应"（C 同时改 heading 与翻译）；不得说 RRF/融合增益或 reranker 提升（D 两腿 query 不同；E 只重排 D 候选）；不得说 multilingual MiniLM 行/不行（A 与 B 三因素不同；B 仅语言交换对照）；不得说 BM25 弱/强（单一翻译表面词 + jieba 保留英文停用词）；不得在无截断数据时说截断导致失败（256 下 0 截断）；不得在无审计时说翻译忠实/无泄漏；不得把 all@5 当答案正确/语义充分，candidate@50 当 oracle/Recall@50，doc_represented/doc_coverage 当充分；不得说 final24 代表总体/560 ready/P2R-2 Stop 翻案/P2R-3 构念验证/Hy4.1 是人工金标；不得声称 answer accuracy/citation/faithfulness/RAG 完整有效已测。

---

## 12. Bottom-line recommendation

**Proceed with P2R-5 only after the prereg fixes above**, most importantly: (1) MiniLM `max_seq_length=256` (not 128) with pre-run 0-truncation check; (2) heading+text BM25 frozen with the old jieba tokenizer rules documented, P2R-4 recorded as historical deviation, no "heading fix" claim; (3) translation as a frozen pre-retrieval step with only the 24 queries, hash-frozen output, independent non-DeepSeek audit of all 24, ITT primary, hard-stop on leakage-type failure; (4) panel reduced to the advisor's core four with B only as a declared language-swap control (or dropped); arm-contrast/confound table; no best-arm selection; (5) canonical `definitions_v3` metric IDs with `;B=50`, E candidate ≡ D noted, per-item candidate-vs-ranking miss classification with actual candidate lengths; (6) explicit stop lines, no "pass" threshold, and the must-not-say list. It remains exploratory/descriptive/non-confirmatory; even a favorable panel licenses only descriptive patterns and a new prereg on new data (likely with corpus expansion).

**Absolute file written:** `C:/Users/<USER>\rag_experiment_20261223\worker_p2r5_metric_audit.md`

---

## 13. Addendum: read-only audit of draft P2R-5 artifacts that appeared at 02:36–02:37

After the body of this audit was written, the following draft files appeared in the working directory (I did not create or edit any of them; read-only inspection):

| File | Bytes | SHA-256 (as inspected) |
|---|---:|---|
| `p2r5_translation_prompt.md` | 4,492 | `54d7d11e367700474f21cb7e516c89b45c4b28250d1be44fe132a8b17d102604` (matches the prefix in draft prereg) |
| `p2r5_translation_reply.md` | 9,711 | `8cb9af3a91c2ed7cb487eb14d0c636b8665cb3e1943dffcf3fa952e20d6f95f8` |
| `p2r5_queries_en.json` | 7,479 | `8a25d7a4965cc5d57d9c5e90c48725a4d4371a66b5ec71b7f6bba625c5347e64` |
| `eval_p2r5_crosslingual.py` | 9,930 | `29b30cce73f81187862b564daa4af618f1e316253c8d7c1f926e9cb73b60dbce` (matches draft prereg) |
| `p2r5_prereg.md` | 5,768 | `4980d89a9bda1a8af2d90a601f0666c36771622236caf74d383ff4819ac1cf85` |

No `p2r5_retrieval_results.json` existed at inspection time (translation done; retrieval not yet observed).

### 13.1 Blocking prompt defect: `Think-Bench`

`p2r5_translation_prompt.md` rule 2 lists "例如 LLM、RAG、ParamMute、FaithfulRAG、ClinIQLink、IMB、EPPO、ORAC、RPO、CompSelect、RealFactBench、**Think-Bench** 等". Measured: **`Think-Bench` occurs in 0/24 final24 queries**; the only occurrence in `p2r3_final24.json` is inside **RP19's `answer` field (gold answer text)**. So the prompt carries an entity drawn from answer-side material that is not present in any input query. It violates the prompt's own "no external entities" rule and could prime a translation or be read as leakage.
- Measured in the actual reply: `Think-Bench` occurs in **0/24** `query_en`; all 11 query Latin entities are preserved (0 missing); 0/24 CJK remaining; 0/24 `N(quote)` substrings in `query_en`; 24/24 parsed, keys `{pid, query_en}`, pid order = final24. `p2r5_queries_en.json` matches the reply values and final24 order (it also carries `query_zh`, 3 keys vs prompt's 2-key output schema; harmless derived field, but specify it).
- **Required action before retrieval:** either (i) **preferred:** correct the prompt (remove `Think-Bench`; add the explicit rules from §4.2/§4.3: preserve "分别" order pairing; keep "两种/两类/两项" generic and never resolve to names; keep "不确定性/不佳/不足/是否" term semantics; no merge/split), run the one-shot translation **once more** as `v2` before any retrieval, freeze prompt/reply/parsed hashes, and disclose both v1 and v2 (v1 was not retrieval-selected, so this is still pre-run, not outcome-dependent tuning); or (ii) keep v1 and record the prompt defect in the manifest/report with the 0/24 empirical result. Do not silently keep the defective prompt. If prompt is edited, update the hash in the prereg/manifest.

### 13.2 Translation content spot-check (v1, measured)

- 24/24 faithful-looking; 12/12 "分别" pairings preserve the ordered item-to-clause mapping (RP03, 08, 09, 16, 17, 18, 20, 26, 29, 31, 32, 35); 6/6 unnamed references remain generic ("two reinforcement learning methods", "two types of LLM-based document reranking methods", "two low-resource machine translation methods", "two types of machine translation schemes for low-resource languages", "the two information retrieval evaluation studies"); negations/terms preserved ("uncertainty", "poor integration", "insufficient data", "consistent").
- Concrete terminology-mismatch example: RP02 translation says "compression strategies based on **compressed instructions**", while gold acceptable chunk 616 of RP02's doc contains "**compression instructions**". Under the frozen jieba/ASCII tokenizer these are different tokens, so BM25 cannot match on that term. This is not a translation error, but it is exactly the lexical-surface confound warned in §3/§4: C's lexical result is bound to one translation's word choice; do not interpret it as "BM25 weak/strong".
- Note: a formal independent (non-DeepSeek) audit is still required per §4.3/§11 clause 10; the above is a deterministic spot-check only, not the audit.

### 13.3 Draft `eval_p2r5_crosslingual.py` vs prereg/audit (must fix before run)

1. **Line 41** loads `SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2', device=DEV)` by repo id, without pinning the `e8f8c211…` snapshot path, without `local_files_only=True`, and without hashing the model files — contradicts prereg §3 ("本地 cache snapshot e8f8c211…；离线加载"). Fix: load the snapshot path (or `revision=e8f8c211…`), `local_files_only=True`, assert the SHA-256 of `model.safetensors` / `tokenizer.json` / `config.json` (§1.4), and write these to the manifest. (Good: lines 42/45 already set `max_seq_length=256`, re-embed `heading+"\n"+text`, no query prefix, L2 normalize, explicit tie-break `(-score, chunk_id)`.)
2. **Line 44** truncation check uses `truncation=False, add_special_tokens=False` and `>256`; at `max_seq_length=256` the content budget is 254 tokens (2 special). Measured content max is 191 so it passes either way, but assert `len(tokenizer(x, truncation=False)['input_ids']) <= 256` including special tokens (or content <=254), and log `min/median/max`.
3. **No translation audit gate / hash check:** line 14 reads `p2r5_queries_en.json` and proceeds; it neither asserts 24 unique pids/order nor checks a frozen audit artifact. Add: assert list length 24 and pid order equals final24; assert prompt/reply/parsed hashes match the prereg; refuse to run without the completed audit artifact.
4. **Gold gate weaker than §1.5:** lines 29–34 check per-unit `acc` equality and non-empty only; add m=2 all, 48 distinct docs, 50 acceptable rows, outside-occurrence=0 (all measured, should pass).
5. **Per-query diagnostics required by prereg are missing:** line 155 stores only aggregate `bm25_nonempty_n` (and None for other arms); there is no `bm25_n_candidates`, no `rrf_eq_a_top5`/`rrf_eq_a_top50`, no explicit per-query candidate length, and no **query-level** candidate-vs-ranking classification (lines 150–152 only do unit-level from `unit_first_ranks`). Add these to the results JSON/diagnostics and report.
6. **E candidate identity** is not flagged in output (rerank is a permutation of D's top50, so its candidate@50 is D's by construction); add an explicit `candidate_set_equals_d` flag/note so it is not read as independent candidate coverage.
7. **Optional secondary missing:** `distinct_acceptable_source_all@5` (P2R-4 secondary) is not computed; prereg §4 does not list it either — decide and align (can drop, but list it as dropped in prereg).
8. **Manifest / versions absent:** no record of DB/final24/definitions hashes, package versions, `py -3.11`, CUDA check, prompt/reply hashes (only `translation_sha` at line 159), or `p2r5_manifest.json`. Add.
9. **Arm B omitted** (methods list line 142 = 4 arms) — consistent with the advisor's core-four recommendation and prereg §3 "不做 Arm B"; keep it that way and state B was not run (not "dropped after results").

### 13.4 Draft `p2r5_prereg.md` gaps vs §11 (before freeze)

1. §2: audit stop condition "任一泄漏/严重改写" — "严重改写" is undefined; replace with operational fields + rule (§11 clause 10): any `added_answer_content` / `added_external_knowledge` / `added_keyword_expansion` / resolved unnamed reference / lost entity/comparison/respective pairing -> hard stop; fidelity failures >=2/24 -> stop; 1/24 -> ITT + sensitivity; missing audit -> stop. Add: audit rubric/prompt hash frozen before seeing translations; translator temperature/seed/full model version/date.
2. §2 deterministic check "Latin token appears in query_en" should be token-boundary based (substring would match e.g. "RAG" in "storage"); measured 11/11 present under token check.
3. §3 C/D/E statements vs script: C "记录 bm25_nonempty/n_candidates", D "记录 rrf_eq_a_top5/top50" are not implemented (see 13.3-5); E should state "chunk text only (no heading)" (script line 104 uses `text`; matches P2R-4).
4. §3 should record the measured heading facts (avgdl +22.2%; 337/1,524 chunks with title line already in text; 3/330 docs >1 heading; 83 headings cut at 120 chars; "."-type tokens kept; English stopwords retained; hyphen split) and explicitly state the panel is non-factorial / no single-factor attribution / no "best" / no pass threshold.
5. §4: add query-level miss classification; state all arms are co-descriptive with no primary arm; decide CI rule explicitly ("none" or both Wilson+CP with descriptive label); canonical IDs already used (good); E candidate identity is stated (good).
6. §5: add stop conditions for translation missing/parse failure, model-hash mismatch, definitions-version mismatch; state "no success/pass criterion; stop after descriptive report".
7. §6: hashes are truncated with "…"; replace with full SHA-256 values from §1.4 + MiniLM/BGE model file hashes + package versions + `p2r5_queries_en.json` / reply / prompt hashes. Note the prompt hash will change if the `Think-Bench` fix is applied.
8. §1: add outside-occurrence=0 and 50 acceptable rows to the gold gate (already measured).

### 13.5 Addendum bottom line

The draft `p2r5_prereg.md` is directionally consistent with the advisor and with this audit (4 arms, B dropped, heading+text BM25, max_seq 256, E candidate identity, non-confirmatory, ITT). Before freezing/running: fix the `Think-Bench` prompt defect and either redo the one-shot translation as v2 or document v1's defect; pin/hash the MiniLM snapshot load; add the missing per-query diagnostics (`bm25_nonempty/n_candidates`, `rrf_eq_a_top5/50`, query-level miss classification) and the translation-audit gate; replace the undefined "严重改写" stop condition with the operational audit criteria; fill in full hashes. The v1 translation itself passes the deterministic spot-checks (24/24 parse, 0 missing entities, 0 CJK, 0 quote substrings, 0 Think-Bench) but still requires the independent audit.
