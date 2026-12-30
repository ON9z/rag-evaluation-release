# Worker 10 — P2R-6B held-out bank design & pre-freeze audit (2026-12-25 13:05)

**Auditor:** Worker 10 (RAG data/evaluation audit; read-only; only this file written)
**Scope:** audit of the proposed P2R-6B held-out bank design (`advisor_prompt_p2r6b.md`, `advisor_reply_p2r6b.md`) **and** of the artifacts that already exist at audit time: `p2r6b_prereg.md` (13:03), `p2r6b_relation_results.json`, `p2r6b_pairs40.json` / `_meta`, `p2r6b_author_prompts/` + meta (13:03), `validate_p2r6b_pilot.py`, `p2r6b_build_relation_prompts.py`, `p2r6b_select_pairs.py`, `build_p2r6b_author_prompts.py`, `build_p2r6b_semantic_audit.py`, `eval_p2r6b_semantic_gate.py`, `p2r6b_manifest.json` (13:04). Also re-read: `p2r6_report.md`, `p2r6_prereg.md`, `p2r3_prereg.md`, `p2r3_final24.json`, `p2r2_candidate_pool.json`, `p2r2_relation_results_all.json`, `p2r2_relation_reply_1..32.md`, `p2r2_prereg.md`, `build_p2r3_author_prompts.py`, `validate_p2r6_pilot.py`, `p2r6_pilot_validation.json`, `p2r6_semantic_audit_results.json`, `p2r6_clean22.json`, `worker_p2r6_decomp_audit.md`, `definitions_v3.py`.

**What I measured myself (all numbers below unless explicitly marked "transcribed"):** candidate counts and 394 list hash; judged/unjudged stratum relation-yes rates and a Fisher test vs the new direct-394 run; re-parse of all 27 new relation replies and all 32 old replies; independent reproduction of the seed-20261237 cap≤2 selection; doc/topic/embedding overlap of the 394 pool, of the 40 attempts, and of the 269/70 docs vs `p2r3_final24` and vs prior attempts; final24-quote occurrence in the candidate docs; duplicate-abstract / shared-sentence checks; regex calibration on 89 historical usable author queries + final24; SHA-256 of frozen artifacts vs prereg/manifest.

**Note on timing:** At audit time (13:04) the relation judge is **finished** (27/27 replies, 394/394 parsed), `p2r6b_pairs40.json` is selected, and author prompts are built; **no author reply exists yet**. Relation judging ran **12:55–13:02, before `p2r6b_prereg.md` was written (13:03)** — see §2 finding D6.

---

## 0. Verdict summary

**Core design: conditionally sound and already correctly instantiated — with one factual prereg error, one missing duplicate guard, one undisclosed relation-judge inconsistency, and one prompt/validator mismatch that must be recorded in a prereg addendum before author outputs are scored.**

What passes (independently reproduced):
- Candidate filter: 1028 pool − 480 judged = 548 unjudged; of those, **394** pairs have both docs outside `p2r3_final24` 48 docs (269 docs). My sorted-list hash `347c67e1…` equals `p2r6b_relation_prompts_meta.input_ids_sha256` and `p2r6b_relation_results.meta.input_ids_sha256`.
- Direct-394 relation judge is complete: 394/394 parsed, 0 missing, 0 duplicate/unknown pair_id, **relation-yes 93 / no 301**.
- Attempt selection reproduces exactly: seed 20261237 over sorted 93 yes, greedy cap≤2 → 40 pairs (HP01..HP40), 70 docs, 10 docs used twice, max doc use 2, **final24-doc overlap 0**. My independent run gave identical pair_ids in identical order (HP01 = P2R2C0141).
- Quote leakage vs final24 is eliminated empirically: **0 of the 48 final24 quotes** occur (normalized) in any of the 269 candidate docs' title+text; 0 duplicate abstracts; only shared ≥20-char sentence across docs is boilerplate (`code available at this https url`, 2 docs, already covered by `quote_boilerplate`). So `duplicate_final24_quote` ≈ 0 risk (the P2R-6 12/12 invalid failure mode is removed by construction; keep the check as defense in depth).
- Prompts/validator/gate hashes all match prereg and manifest (see §1.4).

Must fix before freeze / before scoring outputs:
1. **[Major — factual error] `p2r6b_prereg.md` §2 line 13 says old-experiment doc overlap is zero for P2R-2 pilot; it is not.** `p2r6b_pairs40` 70 docs overlap: pilot docs **15**, P2R-3 attempt docs **14**, P2R-6 attempt docs **21** (any prior attempt: 33/70 docs; 32/40 attempts touch a prior-attempt doc; P2R-6 clean22 docs: 12/70). Only **final24 docs = 0**. Also **32/40 attempts share a topic batch with final24 pairs** (only 8/40 disjoint); 35/70 attempt docs have a final24 doc at BGE cos ≥0.85 (median nearest 0.850; final24 internal nearest median 0.852). Fix the sentence and disclose dependence; the bank is *doc/pair-disjoint from final24*, not topic-independent and not independent of prior attempts.
2. **[Major — missing guard] No intra-bank duplicate query/quote check exists** in `validate_p2r6b_pilot.py` or the gate (grep confirms only `duplicate_final24_*` and within-pair `quotes_overlap`). cap≤2 leaves **10 shared docs** among the 40 attempts (HP01/HP05, HP02/HP29, HP03/HP39, HP03/HP12, HP04/HP24, HP04/HP34, HP10/HP38, HP11/HP39, HP12/HP14, HP29/HP32). Two clean items sharing a doc can pick the same sentence as quote; add deterministic `duplicate_bank_query` / `duplicate_bank_quote` (later item in fixed order fails) + report-only flags vs prior attempts; report shared-doc list and doc-cluster sensitivity.
3. **[Major — undisclosed relation-judge inconsistency] New direct-394 relation-yes rate is 93/394 = 23.6% (95% CI 19.7–28.0%) vs P2R-2's judged both-outside stratum 52/324 = 16.0% (12.5–20.4%)** — complementary halves of the same 718-pair pool, two-sided Fisher **p = 0.015**. New batches were consecutive `pair_id` order (distinct docs/pair = 1.41 vs 1.86 in P2R-2's random batches), not shuffled; judge-run drift is the other candidate. ⇒ do not claim the prefilter reproduces P2R-2's rate or is exchangeable; report it; relation-yes is a same-family DeepSeek prefilter, not independent evidence. Also `p2r6b_pairs40_meta.seed_relation = 20261236` is stale (no 240 subsample was drawn; direct 394 was used). *(Do **not** mis-read the old "unused judged both-outside 8/280 = 2.9%" as an unbiased estimate: the 44 used both-outside yes are selected on the label, so conditioning on "unused" removes yes — that comparison is invalid; only 52/324 vs 93/394 is.)*
4. **[Major — prompt/validator mismatch] v4.2 prose is broader than the regex.** Prose: "必须点名具体的方法/模型/数据集/机制/对象名称，无法点名 usable=false". Regex `(?:这|该|上述|前述)(?:两|二)(?:种|类|项|套|篇)` catches only deictic+两X. **Bare "两种/两类/两项/两套/两篇" pass the regex** and were accepted as `natural=true` by the *same* Hy4.1 v4.1 rubric in `p2r3_final24` (**6/24**: RP25, RP27, RP28, RP29, RP31, RP32) and in P2R-6 clean22 (RP38 "两类知识图谱基础模型…"). So v4.2 does **not** force self-containment; it removes the deictic surface form only. Also regex misses `此两种 / 这两个 / 二者 / 两者`, and is applied to raw `q` (not `N(q)`). Calibration: exact regex hits **0/24** final24 and **6/89** historical usable author queries (all P2R-6: RP53, RP55, RP56, RP57, RP58, RP59); of those 4 were already `not_natural` (RP53/55/56/58) and 2 already `duplicate_final24_quote` invalid (RP57/59) ⇒ **0 clean items lost historically**; so the regex is a deterministic cleanup, **not a clean-yield lever**. Do not claim "generic 指代已消除". If authoring has not started, add the anti-leakage reconciliation sentence to v4.2; otherwise rely on §四 + Hy4.1 and report the residual.
5. **[Minor] Prereg §3 says validator "加 final24 duplicate query/quote 检查" — that check already existed in v4.1** (it was not new). Also `p2r6b_select_pairs.py` silently ignores unknown/duplicate pair_ids and does not assert `final24_doc_overlap == 0` / pair overlap 0 (I verified both are 0; parse issues are 0). Add assertions + parse_issues to the script/manifest.
6. **[Process] Relation prefilter executed before the prereg file existed** (`p2r6b_prereg.md` §1 itself says "已执行，记录"). State explicitly: relation 预筛非前瞻性预注册；P2R-6B 自 pairs 抽样起前瞻性冻结。Also the 8 already-judged unused relation-yes both-outside pairs (P2R2C0388, 0137, 0775, 0687, 0753, 0697, 0620, 0127) were not in the 394 (unjudged filter); disclose that they exist and were not included (do not add post hoc).

**Yield expectation (not guaranteed):** historical clean/valid = 82.8% (P2R-3 24/29) and 81.5% (P2R-6 22/27); clean/attempt ≈ 0.67–0.80 (P2R-6's low 22/40 was driven by the now-removed duplicate-quote invalid). At p=0.70, Binomial(40): E=28, P(clean≥24)=0.937, P(clean<20)=0.002; at p=0.60: P(≥24)=0.568. So target 24 is likely but not guaranteed; prereg's "report actual N, no supplementation" is the right rule.

---

## 1. Measured facts (recomputed)

### 1.1 Candidate pool & strata
| quantity | value |
|---|---|
| `p2r2_candidate_pool.json` pairs | 1028 |
| old judged (`p2r2_relation_results_all.json`) | 480 (yes 137, no 343) |
| unjudged | 548 |
| unjudged both docs outside `p2r3_final24` 48 docs | **394** (269 docs; 0 same-doc; 0 docs missing from chunk DB) |
| unjudged touching final24 docs | 154 (137 one-doc + 17 both-doc) |
| old judged both-outside (subset of 718 both-outside pool) | 324, yes **52** = 16.0% (95% CI 12.5–20.4) |
| old judged touching final24 docs | 156, yes 85 = 54.5% (includes 56 used yes) |
| used both-outside (pilot 14 / p3 12 / p6 18) | 44 (all relation-yes) |
| both-outside pool total | 718 = 324 judged + 394 unjudged |
| 394 sorted-pair_id hash (newline) | `347c67e1d0b344ade6867da2ac7d4058735a637f4167f7a63e8f98e2338bc57a` (matches both p2r6b metas) |

### 1.2 New relation judge (27 batches, 15×26+4, head sha `12ed5e43…`)
- parsable arrays 27/27; parsed **394/394**, missing 0; unknown/duplicate pair_id 0; yes **93** / no 301 (23.6%); per-batch yes 0–9; `related` all JSON bool.
- vs old judged both-outside 52/324: Fisher two-sided **p = 0.015**. Batch order: consecutive sorted `pair_id` (distinct docs/pair 1.41 vs old random batches 1.86); within-new correlation of yes-rate with doc diversity is weak (r≈0.08), so the rate shift is not explained by clustering alone — treat as judge-run drift/context difference, not as a reproducible rate.
- Relation prompt head sha identical `12ed5e4375bdc4d0…`; same model string `deepseek-v4-flash`.

### 1.3 Attempt selection (reproduced)
- 93 yes sorted by `pair_id`, `random.Random(20261237).shuffle`, greedy cap≤2 → **40 pairs HP01..HP40**; 70 docs; **10 docs ×2**; max use 2; final24-doc overlap **0**.
- Max drawable from 93 yes: cap2 **81**, cap3 91, cap1 (doc-disjoint) 52 → cap≤3 fallback never triggered.
- Pair overlap with pilot24 / p3 36 / p6 40: **0 / 0 / 0**; docs overlap final24: **0**; docs overlap pilot 15, p3 14, p6 21, any prior 33/70; attempts touching prior docs 32/40; docs overlap p2r6 clean22: 12/70.
- Topic batches: 32/40 attempts share a batch with final24 pairs; 31/40 with P2R-6; only 8/40 disjoint from final24; in candidates, 265/394 share a batch with final24 and only 47/394 are disjoint from all used pairs.
- Embedding proximity (BGE mean-chunk doc embeddings): 269 candidate docs nearest final24 doc cos mean 0.839 / median 0.843 / 106 ≥0.85; 70 attempt docs mean 0.849 / median 0.850 / 35 ≥0.85; final24 internal nearest median 0.852. Doc-disjoint ≠ topic-independent.
- Stale meta: `seed_relation: 20261236` in `p2r6b_pairs40_meta.json`; no 240-sample exists.

### 1.4 Quote / duplicate risk
- Final24: 24 items, **48 unique docs** (doc-disjoint). 48 normalized quotes unique; max pairwise query LCS 12 (RP25/RP27); max pairwise quote LCS 17.
- 394 docs: **0** final24 quotes in title+text; 0 duplicate normalized abstracts; 1 shared ≥20-char sentence across docs = `codeavailableatthishttpsurl` (boilerplate, 2 docs). ⇒ `duplicate_final24_quote` risk removed empirically.
- P2R-6 clean22: 40 docs, 4 docs shared by 2 items, **0** duplicate quotes, 0 duplicate queries (max query LCS 14). So intra-bank duplicate risk exists structurally but did not materialise in the one prior run — still must be checked deterministically in P2R-6B (cap≤2 shares 10 docs).

### 1.5 Generic rule calibration (exact validator regex)
| set | hits | detail |
|---|---|---|
| `p2r3_final24` 24 queries | **0** | 0 false positives |
| 89 historical usable author queries (p2r2 24 + p2r3 36 + p2r6 40 minus unusable) | **6** | all P2R-6: RP53, RP55, RP56, RP57, RP58, RP59; 4 already `not_natural`, 2 already `duplicate_final24_quote` invalid ⇒ 0 clean lost |
| final24 bare 两X (no 这/该) | 6/24 | RP25, RP27, RP28, RP29, RP31, RP32 — Hy4.1 v4.1 graded `natural=true` |
| P2R-6 clean22 bare 两X | 1/22 | RP38 "两类知识图谱基础模型…" graded `natural=true` |
| extended regex `(?:这\|该\|此\|上述\|前述)(?:两\|二)(?:种\|类\|项\|套\|篇\|个)\|(?:二者\|两者)` | same 6 hits, 0 final24 | safe to add if desired (but validator is frozen — see §3) |

### 1.6 Artifact hashes (all match prereg/manifest)
`p2r6b_prereg.md` 331642ae…; `p2r6b_pairs40.json` c46fbdf8… (content sha 463053ff…); `p2r6b_author_prompts_meta.json` b1a7936f…; author prompt head sha computed from prompt_1 = **3da0fcdf…**; `validate_p2r6b_pilot.py` 6e9bf9e8…; `p2r6b_relation_results.json` 9e08d284…; `p2r6b_relation_prompts_meta.json` 836cc407….
Prompt v4.2 diff vs v4.1: only §一.7 self-contained sentence, §六.5b usable=false, §七 pid HPxx, §八 self-check line. LABEL regex adds `HP\d{2}` (good); gate `sorted(clean)` is correct for HP01..HP40; gate writes `p2r6b_bank.json` (no `final24` misnomer). Semantic audit builder: seed 20261238, batch 4, rubric unchanged (LEAK-DEF-v1), pid HP01.

---

## 2. Assessment by requested dimension

### 2.1 Necessary / sufficient conditions
| # | condition | status |
|---|---|---|
| N1 | ≥40 relation-yes pairs drawable under cap≤2 from docs outside final24 | **PASS** (93 yes; 81 drawable; 40 selected) |
| N2 | pair-disjoint from prior pilot/36/40 | **PASS** (0/0/0) |
| N3 | doc-disjoint from final24 (prevents duplicate final24 quotes) | **PASS** (0 docs; 0/48 final24 quotes in 269 docs) |
| N4 | deterministic seeds/order, reproducible | **PASS** (I reproduced selection exactly; hashes match) |
| N5 | self-contained hard rule + validator | **PARTIAL** (regex 0 FP but does not enforce naming; no intra-bank dup check) |
| N6 | Hy4.1 v4.1 audit on all valid, 100% complete, new seed | prereg OK (20261238); pending execution |
| N7 | fixed 40, clean gate, no supplementation/replacement | **PASS** in prereg |
| N8 | no retrieval/decomp before bank freeze | **PASS** in prereg; enforce via manifest |
| N9 | correct disclosure of doc/topic/judge dependence | **FAIL now** (pilot overlap stated 0; topic & judge-rate undisclosed) |
| N10 | sufficient for 24 clean | **NOT guaranteed** (expected 27–32 at p≈0.67–0.80; P(≥24) 0.57–0.94) — prereg handles actual N |

If N9 is fixed and N5's intra-bank guard added, the plan is fit for purpose as an exploratory, non-confirmatory held-out bank.

### 2.2 Leakage / duplicate quote risk
- Final24 duplicate quote: eliminated by doc-disjoint (verified 0/48 in 269 docs; keep validator check).
- Intra-bank duplicate: **unprotected** — add (`duplicate_bank_query` / `duplicate_bank_quote`, fixed order HP01..HP40, later item invalid; report near-dup max LCS vs final24 and vs prior attempts as flags). 10 shared docs among 40 attempts.
- Prior-attempt overlap: 32/40 attempts touch prior-attempt docs (12/70 docs in P2R-6 clean22). Not a final24 leak, but P2R-6B quotes/queries could coincide with orphaned attempt outputs; report-only duplicate flags against P2R-2 pilot / P2R-3 / P2R-6 (incl. clean22) and disclose.
- Retrieval leakage: none — no retrieval has been run; `p2r3_final24` was never re-used as candidate docs.

### 2.3 Generic rule false positives
- Observed FP = **0/89** historical queries and **0/24** final24. The only FP shape is a query that names A and B and then says "这两种…" — never observed; prompt forbids the pattern outright, so it is a rule violation rather than a misjudgment.
- Do **not** extend to bare 两X: that would hit 6/24 final24 clean items (25%) and be inconsistent with the frozen Hy4.1 rubric.
- Effect is surface-form cleanup (removes deictic "这/该+两X"); it does not yield self-contained queries and did not change clean count in P2R-6 history (4 were already `not_natural`). Say so in the report; don't say "generic eliminated".
- Optional hardening if (and only if) authoring is not yet started and you version v4.2.1 before any reply: add `此/个` and `二者|两者` to regex, apply to `N(q)`, and add to §四 "点名对象/方法名不算泄漏；若名称本身编码 quote 的机制谓词/结论/结果数字，仍按反泄漏规则处理" (the word "机制" in §一.7 invites mechanism-naming, which is the leakage surface). Otherwise keep frozen as-is.

### 2.4 Doc overlap / dependence
See §0 item 1 and §1.1/1.3. Summary: pair/doc-disjoint from final24 only; docs overlap all prior attempts; 32/40 attempts share a final24 topic batch; attempt docs are as close to final24 docs (cos median 0.850) as final24 docs are to each other (0.852). Bank is **not** topic-independent and **not** independent of prior attempts. Requires: corrected overlap paragraph, shared-doc list, doc-cluster sensitivity (cluster bootstrap / leave-one-doc-out), and a ban on claiming "完全独立/新语料".

### 2.5 Relation judge sampling adequacy
- Direct-394 was executed (matches advisor's preference; avoids the two-stage branch). 93 yes ⇒ cap≤2 selection succeeds with margin (81 drawable). No adequacy problem.
- What-if 240-first (for the record): under P2R-2's both-outside rate 16.0%, 240 gives mean 38.4 yes and P(cap2 drawable ≥40) ≈ 32% → expansion needed ~68% of runs; under the new observed 23.6% it would be higher. Direct 394 costs 27 batches vs ~23 expected for two-stage — the simpler choice.
- Caveat: batch order was consecutive `pair_id` (doc-clustered), unlike P2R-2's random batches; and the rate differs from P2R-2 (p=0.015). Prefilter only (not gate); record as deviation, don't claim reproducibility. Add parse_issues assertion + `final24_doc_overlap==0` assert to `p2r6b_select_pairs.py`; fix stale `seed_relation`.

### 2.6 Stop lines / must-not-say
Current prereg §4/§5 is close; additions needed: relation-judge inconsistency disclosure; prior-attempt doc overlap; intra-bank duplicate rule; no claim "generic eliminated"; no claim "independent of old experiments"; no pooling with P2R-6 clean22; no mid-run changes to prompt/validator/regex/seed/cap/clean threshold; any post-freeze discovery of duplicate/contamination → Stop.

---

## 3. Exact prereg clauses (addendum to `p2r6b_prereg.md`; paste-ready)

> **Addendum (P2R-6B-a1; 2026-12-25).** This addendum corrects §1–§3 and adds guards; it does not relax any gate. Hashes in `p2r6b_manifest.json`.

**A1（候选与旧实验交叠订正）** 复核：与旧 P2R-2 pilot 24 / P2R-3 attempt 36 / P2R-6 attempt 40 的 **pair 重叠 0/0/0**；与 `p2r3_final24` **docs 重叠 0**。**与旧实验的 doc 重叠非 0**：pilot 15/70、P2R-3 attempt 14/70、P2R-6 attempt 21/70；任一旧 attempt doc 33/70 docs、32/40 attempts；与 P2R-6 clean22 docs 重叠 12/70。故本 bank 仅为**相对 `p2r3_final24` 的 pair/doc-disjoint held-out**，不是新语料/新文档 held-out，也不与旧 attempt 独立；不得称“与旧实验完全独立/新语料”。（订正 §2 第 13 行“P2R-2 pilot … =0”。）

**A2（topic 依赖披露）** 40 attempts 中 **32/40 与 final24 pairs 共享 topic batch**（与 P2R-6 31/40；仅 8/40 全 batch 不相交）；候选 394 中 265/394 共享 final24 batch，仅 47/394 与所有已用 batch 不相交；269 候选 docs 中 106 个与某 final24 doc 的 BGE 余弦 ≥0.85（最近中位 0.843；final24 内部最近中位 0.852）；70 attempt docs 中 35 个 ≥0.85（中位 0.850）。**doc-disjoint ≠ topic-independent**；报告必须附上以上数字。

**A3（relation 预筛时间线与不一致披露）** (i) relation judge 于 12:55–13:02 执行、早于本 prereg（13:03）；故 relation 预筛为“先执行、后记录”，**非前瞻性预注册**；本 prereg 自 pairs 抽样起前瞻性冻结。(ii) 本次 direct-394（非抽样；无 240 子样本；`p2r6b_pairs40_meta.seed_relation=20261236` 为未使用字段，应置 null 或注明 direct-394）得 relation-yes **93/394=23.6%**（95% CI 19.7–28.0），而 P2R-2 已判“双方 docs 在 final24 外”层为 **52/324=16.0%**（12.5–20.4）；两者是同一 718-pair 池的互补两半，双侧 Fisher **p=0.015**。可能原因：本次按 `pair_id` 连续分批（非随机 batch 顺序；batch 内 distinct docs/pair 1.41 vs P2R-2 1.86）与 judge 运行漂移。**不得**称 relation judge 复现 P2R-2 命中率或与 P2R-2 可交换；relation-yes 为同家族（DeepSeek，与 author 同族）预筛，不是独立关系 gold、不等同 both_required/clean。另披露：旧已判未用、both-outside 的 8 条 relation-yes（P2R2C0388/0137/0775/0687/0753/0697/0620/0127）未纳入本轮池（不事后加入）。

**A4（doc 复用与依赖）** cap≤2 仍非 doc-disjoint：40 attempts = **70 docs / 80 doc-slots / 10 docs 用 2 次**（HP01&HP05, HP02&HP29, HP03&HP39, HP03&HP12, HP04&HP24, HP04&HP34, HP10&HP38, HP11&HP39, HP12&HP14, HP29&HP32）/ max_doc_use=2；cap≤3 分支未触发（cap2 全量可抽 81、cap3 91、doc-disjoint 52）。报告必须列 shared-doc 清单并做按 doc 聚类的敏感性（doc-cluster bootstrap 或 leave-one-doc-out），不得把 40 attempts 或 24 bank 当独立同分布。

**A5（intra-bank duplicate 守卫，冻结前追加）** 在 `validate_p2r6b_pilot.py` 现有规则之外、按固定顺序 HP01..HP40 仅对 deterministic valid 项增加：① `duplicate_bank_query`：N(query) 等于此前任一 valid 项 query → invalid（later item fails）；② `duplicate_bank_quote`：N(quote1) 或 N(quote2) 等于此前任一 valid 项 quote → invalid；③ 报告 flag（不 gate）：`duplicate_prior_attempt_query/quote`（对 P2R-2 pilot / P2R-3 attempt / P2R-6 attempt 与 clean22 的 query/quote，N 相等或报告最大 LCS）；`bare_generic_two`（query 含 `两/二+(种|类|项|套|篇)` 且无点名/无 Latin 标识）。若在 author 回复产出后才追加：版本化 v4.2.1，明示“看到 X 条回复后追加”，只收紧不放松，不得回头改 clean 门槛；若 author 尚未开始则与 v4.2 一并冻结。

**A6（v4.2 规则边界与不得外推）** 冻结 regex 为 `(?:这|该|上述|前述)(?:两|二)(?:种|类|项|套|篇)`（仅作用于 query，不得作用于 answer/quote；仅对 raw `q` 或 `N(q)` 二选一并记录）。已知边界并须写入报告：裸“两种/两类/两项/两套/两篇”（无 这/该/上述/前述）不触发；`此两种/这两个/二者/两者` 不触发。实测：regex 在 `p2r3_final24` 0 命中、在 89 条历史 usable author query 命中 6 条（全为 P2R-6：RP53/55/56/57/58/59，其中 4 条已被 Hy4.1 判 not_natural、2 条已 duplicate_final24_quote invalid ⇒ 历史 clean 0 损失）；而 final24 本身有 **6/24 裸两X**（RP25/27/28/29/31/32）被 Hy4.1 v4.1 判 natural=true，P2R-6 clean22 有 RP38（“两类…”）。故**不得称 generic 指代已消除/self-contained 已强制**；若要把“必须点名”变硬门须改语义 rubric（会排除 final24 的 6/24，构成 construct 差异），本轮不做。若 author 尚未开始，可不改；若改 §一.7 的“机制”为“方法/模型/数据集/任务对象”并在 §四补“点名对象/方法名不算泄漏；名称本身编码 quote 机制谓词/结论/数字仍按反泄漏处理”，须重建 prompt 并重记 head sha 后再开始。

**A7（冻结、manifest 与停止）** ① author 启动前冻结 `p2r6b_pairs40.json`、author prompts v4.2、validator v4.2（或 v4.2.1）、semantic audit builder（seed 20261238）；gate 后把 `p2r6b_pilot_validation.json`、`p2r6b_semantic_prompts_meta.json`、`p2r6b_semantic_reply_*.md`、`p2r6b_semantic_audit_results.json`、`p2r6b_bank.json` 追加进 `p2r6b_manifest.json` 并记 sha256；manifest 落盘前无任何检索/decomp/answer；P2R-7 另预注册。② 停止线：relation missing/parse 异常 → Stop（本轮 394/394, missing 0 已过）；40 attempts 不能按唯一规则形成 → Stop（本轮 cap2 成功）；author 解析 missing 计 invalid（仅 transport/truncation 重试一次，不重跑择优、不补样）；Hy4.1 审计 missing/partial 或标签核验失败 → Stop；clean<24 → 停止，**不进入检索**，保存 actual clean 供透明报告（20–23 报 actual N、不称 bank/target met；<20 仅 feasibility）；clean≥24 → 取固定顺序前 24 写 `p2r6b_bank.json`（报告多余 clean 数；仍非 confirmatory）；发现最终 bank 内 duplicate query/quote 或与 final24 重复 → 该条按固定规则 invalid、不补样，冻结后发现 → Stop 并报告；任何事后改 prompt/validator/regex/seed/cap/clean 门槛 → 本轮作废、新 prereg 重来。③ `eval_p2r6b_semantic_gate.py` 须同时输出 `actual_clean_n` 与 `bank_n = min(24, clean_n)`；文件名不得含 `final24`；报告须含两分母（attempt 40 与 actual clean N）、unusable/invalid/semantic unclean 逐项原因、去重 flag、shared-doc、A1–A3 披露数字。

**A8（不能说的话，补 §5）** 不能称：本 bank 与旧实验“完全独立/新语料”（33/70 docs 与旧 attempt 重叠、32/40 与 final24 同 topic batch）；relation 预筛是独立关系 gold 或与 P2R-2 可复现（93/394 vs 52/324，p=0.015；同族、非随机 batch 顺序）；relation-yes 93 等同 both_required/clean；generic 指代已消除（裸两种/两类、此/二者/两者仍可进入；Hy4.1 v4.1 接受 final24 6/24 裸两X）；doc reuse 已消除（10 docs 复用）；20–23 当 24 或 target met；把 P2R-6 clean22 并入/当 bank；P2R-6B 是 confirmatory 或新独立 relation seed；因 bank≥24 称 560 ready；P2R-2/P2R-6 Stop 翻案；冻结前做/报 P2R-7 检索/decomp 结论。

---

## 4. Short answers to the five advisor questions

1) **方案成立？** 方向与已落地实现成立（394 池、direct-394、cap≤2 选 40、prompt v4.2、gate）；但必须先做 A1（订正旧实验 doc overlap=0 的事实错误）、A5（intra-bank duplicate 守卫）、A3/A2（relation 不一致与 topic/旧 attempt 依赖披露）、A6（不得外推 generic）——否则不能称 prereg 完整。
2) **240 vs 直接 394？** 已执行 direct-394，正确且更简单（93 yes，cap2 全量可抽 81）。若曾走 240：按 P2R-2 both-outside 率 16% 预期 240 仅 ~38 yes、cap2 可抽 ≥40 的概率仅 ~32%，~68% 需扩审；直接 394 只多 ~3–4 个 batch。
3) **v4.2 generic 硬规则合理/误伤？** 以观察到的那 6 条而言合理且零误伤（final24 0/24，历史 89 条 0 FP；6 命中中 4 已 unclean、2 已 invalid，clean 0 损失），但**偏粗**：只删“这/该/上述/前述+两X”这个表层，不强制点名；裸两X 不被抓（final24 6/24、P2R-6 clean22 RP38 曾被 Hy4.1 判 natural）；漏 `此/个/二者/两者`；且“必须点名机制”与反泄漏有张力。不得据此称已消除 generic。
4) **cap≤2→cap≤3 fallback？** 可接受且本轮未触发（cap2 成功）。注意两点：cap≤2 本身已造成 doc 复用（10 docs、70/80 slots），cap≤3 只是在极少数不足时的确定性降级（同 seed 对全 relation-yes 重抽，不是补位）；两者都必须报 shared-doc 并做 cluster 敏感性；均不能替代 A5 的 intra-bank duplicate 检查。
5) **停止线/禁语？** 见 A7/A8。

---

## 5. Residual cannot-be-known-here items (未核)
- Whether `p2r6b` relation replies were produced by the same backend/state as P2R-2 (only the header string and prompt sha can be verified; the 93/394 vs 52/324 gap, Fisher p=0.015, is unexplained by any file-visible difference other than batch order). Mark as 未核 cause; report both rates.
- Author-outcome uncertainty under the new v4.2 prompt (no replies yet): clean/attempt p unknown; historical p=0.67–0.80 used only for projection; no guarantee of ≥24 clean.
- Downstream P2R-7 retrieval behavior on this bank: out of scope; no retrieval has been touched.
