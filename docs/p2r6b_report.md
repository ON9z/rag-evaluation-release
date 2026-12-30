# P2R-6B 新 held-out bank 报告（2026-12-25）→ **24 clean 达标**（非 confirmatory；未触碰检索）

> 预注册 `p2r6b_prereg.md`；顾问 `advisor_reply_p2r6b.md`；Worker10 `worker_p2r6b_audit.md`；Worker9 `worker_p2r6_decomp_audit.md`（P2R-7 分解设计，留待后续）。**仅构建 query-level held-out bank；非 confirmatory；不称新独立 relation seed；未做检索/decomp。**

## 1. 候选池与 relation 预筛
- 源：`p2r2_candidate_pool.json`（1028）中未判 relation 且**双方 docs 都不在 `p2r3_final24.json` 48 docs 内** → **394 pairs**（269 docs；sorted pair_id hash `347c67e1…`）。
- Relation judge 全判 394（DeepSeek v4 flash；head `12ed5e43…`；27 batches 15×26+4）：parsed **394/394**, missing=0；**yes 93 / no 301（23.6%）**。
  - Worker10 披露：该 93/394=23.6% 与旧直接判的 both-outside 52/324=16.0% 差异 Fisher p≈0.015；新批次按 pair_id 连续切批、旧批次随机 → judge-run/上下文漂移，不能称 relation 率可复现/可交换；relation-yes 为同家族预筛非独立证据。
  - **流程偏差披露**：relation 预筛执行（12:55–13:02）早于 `p2r6b_prereg.md`（13:03）；P2R-6B 从 pair 抽样/author 起才是前瞻性预注册；不追认 relation 预筛为前瞻性。
  - `p2r6b_pairs40_meta.seed_relation=20261236` 为 stale 字段（未抽 240；直接判 394）；报告按实际记录。

## 2. Attempt 抽样（唯一规则）
- 从 93 relation-yes，seed **20261237** 随机排列，greedy doc cap≤2 → **40 pairs / 70 docs / max doc use=2 / final24 doc overlap=0**（`p2r6b_pairs40.json` sha `c46fbdf8…`；pid HP01..HP40；content sha `463053ff…`）；cap≤3 fallback 未触发。
- Worker10 复核：与旧 pilot24 / P2R-3 attempt36 / P2R-6 attempt40 pair 重叠 0/0/0；final24 docs overlap 0；但 doc overlap：旧 P2R-2 pilot **15/70**、P2R-3 attempt **14/70**、P2R-6 attempt **21/70**、任一 prior **33/70**；32/40 attempts 与 final24 共享 topic batch；35/70 docs 与 final24 最近 doc BGE cos≥0.85（median 0.850）。**仅 final24 doc/pair-disjoint，不是 topic-independent，也不是与旧 attempts 独立**。

## 3. Author v4.2 + Validator
- Author prompt v4.2（v4.1 + 自我包含规则：禁止“这/该/上述/前述+两种/两类/两项/两套/两篇”指代；必须点名摘要中具体对象；无法点名 usable=false）；DeepSeek v4 flash；5×8；pid HP01..HP40；40/40 parsed。
- Validator v4.2：v4.1 规则（quote N20–80/raw≤100、chunk binding、entity-aware masked LCS≤15、token-run≥4、7-key schema、抗泄漏、usable 分栏）＋ generic deictic regex HARD＋final24 duplicate query/quote 检查＋**intra-bank duplicate query/quote guard**（Worker10 建议，author 开始后、最终 validation 前加入；按固定 pid 顺序后者 invalid）。
- **验证前修复（披露）**：label regex 原本误把英文冠词 “ A ”（HP07 “A Survey”）判为 A/B 标签；在最终 validation 前移除 standalone A/B 匹配（保留中文上下文标签），HP07 恢复 valid；该修改不涉及结果筛选，记录为预验证口径修订。
- 结果：**valid 33 / invalid 2 / unusable 5**；invalid 2 均为 `duplicate_bank_quote`（HP05/HP24，共享 doc 导致 quote 重用；intra-bank guard 生效）；unusable：HP16/HP27/HP29/HP30/HP35（作者判弱关联/单篇背景/无共同维度）。
- Worker10 提醒：v4.2 正则只查“这/该…”表面形式；bare “两种/两类/两项”仍可过；历史 P2R-3 final24 有 6/24 bare 两X被 Hy4.1 判 natural；因此不能称 generic 指代已消除，只作 determinist cleanup。

## 4. 独立语义审计（Hy4.1 flash）
- 33/33 deterministic-valid 全审；9 batches（4×8+1），seed 20261238；标签核验 9/9 为 Hy4.1 flash；audit complete 33/33，missing=0。
- **clean 24/33 valid（clean 24/40 attempt = 60.0%）**；final bank（固定顺序前24 clean）：**HP02,03,04,06,07,08,09,10,12,13,15,17,18,19,20,21,23,25,26,28,31,32,37,39** → `p2r6b_bank.json`。
- unclean 9/33：**HP01 leakage_translation**（直接译述 key mechanism 谓词）；HP11/HP14/HP22/HP33/HP34/HP36/HP38/HP40 **mechanical_parallel**（多含“分别”并列两个独立子问）。
- 说明：独立 Hy4.1 的 mechanical 判定对部分含“分别”的 query 与 clean 集内 query 存在口径敏感性（clean 内 HP12/13/15/37/39 亦含“分别”但判 false）；本轮按预注册 judge 结果取 clean=24，不事后改判/不补样；应视为 LLM 审计局限。
- **target 24 clean 达成**：按预注册 clean≥24，取固定顺序前24冻结为 P2R-6B held-out bank；未补样/未替换。

## 5. 结论与下一步
- P2R-6B 得到 **24 clean held-out bank**（与 final24 pair/docs 0 重叠；但 doc/topic 与旧 attempts 有复用，已披露）；非 confirmatory、不是独立 relation seed；`p2r6b_bank.json` 冻结，**尚未触碰检索/decomposition**。
- 下一步（新预注册 P2R-7，需按 Worker9/顾问冻结）：在触碰 bank 检索前冻结 P2R-5 D baseline、comparison-side decomposition prompt、零实体示例翻译 prompt、k=2、A2 primary merge、匹配预算 D_B100、generic/leakage 双盲审计等；再在 bank 上一次性跑 D 与 decomposition；不得把 final24 decomposition 当验证；不能选 best/确认/外推 560。
- 局限：relation judge 非前瞻预注册；doc/topic 复用；generic regex 仅部分；Hy4.1 uncleanness/clean 口径敏感；翻译/decomp 尚未做；`confirmatory_supported=0`；P2R-2 Stop 不翻案。

## 6. 文件
`p2r6b_prereg.md`, `advisor_prompt_p2r6b.md`, `advisor_reply_p2r6b.md`, `worker_p2r6b_audit.md`, `p2r6b_relation_prompts/`, `p2r6b_relation_reply_1..27.md`, `p2r6b_relation_results.json`, `p2r6b_pairs40.json`, `p2r6b_author_prompts/`, `p2r6b_author_reply_1..5.md`, `validate_p2r6b_pilot.py`, `p2r6b_pilot_validation.json`, `p2r6b_semantic_prompts/`, `p2r6b_semantic_reply_1..9.md`, `p2r6b_semantic_audit_results.json`, `p2r6b_bank.json`, `p2r6b_manifest.json`。
