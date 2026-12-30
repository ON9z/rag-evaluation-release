# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文分点，≤800 字）。
> 
> 背景：P2R-13 在 P2R-10 bank（24 queries/48 units/43 docs）上固定 `EN_RRF_B100` top100 池、`bge-reranker-base`（英文 query_en+body text，max_length512，batch32，tie (-score,chunk_id)）重排：all@5 6/24→11/24（Δ+5，b=6/c=1/tie=17），all@10 16→18，candidate 恒等 24/24；但 same-bank 第3次探索、effective clusters=6<10、LODO 全正仅描述，不能称 reranker 有效。拟 P2R-14 作为**外部 bank 探索性检验**：用旧 `p2r6b_bank.json`（24 clean HP queries/48 units/46 docs/2 shared docs/2 shared acceptable chunks/2 个 multi-acceptable units HP13-A、HP31-B）+ 旧 DB `rag_p2_arxiv_bge.db`（330 docs/1524 chunks；与 P2R-10 doc-ID 0 overlap），完全同 P2R-13 固定流程，唯一 primary `EN_RRF_rerank_B100 − EN_RRF_B100` all@5;B=100；secondary ZH_RRF_B100（重算复现 P2R-7 corrected D_B100 top5/10/50 24/24，仅描述）、EN_RRF_B100−ZH_RRF_B100（dense 语言，仅描述）、BM25-only 描述；翻译复用 `p2r7_queries_en.json`（Hy4.1 审计 23/24 pass；HP03 fidelity_ok=false 修饰范围错位，ITT+exclude_HP03 敏感性）；无 topic 映射（不报 topic bootstrap）；无 ZH rerank；所有 same-bank/P2R-13 触发结果可见（blind=false）；两 bank 不 pool/不合并显著性；无 p/confirmatory；不重译/不换模型/参数。
> 
> 请短答：
> Q1) 该外部 bank 设计能否作为 external-bank exploratory validation 冻结？旧 bank 曾用于 P2R-7/P2R-8 decomposition，是否仍可作本轮 rerank/EN 语言问题的外部检验？需如何披露（同作者/模型家族、topic、翻译 HP03）？
> Q2) 唯一 primary + 描述 secondary 是否干净？是否应删去 ZH_RRF/EN_RRF 对比以最小多重性？multi-acceptable units（HP13-A/HP31-B）与 shared chunks/docs 的口径/敏感性有无陷阱？
> Q3) 预检/复现/负控与统计必须项（旧 DB 1524 chunks、0-based、P2R-7 D_B100 top50 复现、reranker 截断、permutation、重复、LODO 46 docs、无 topic）请补全。
> Q4) Stop 线/放行边界：能否说“与 P2R-10 方向一致”？哪些话仍禁止？请只给可执行修改。

---

## 顾问答复

Q1）可有条件冻结为“外部 bank 探索性检验”，但不能称 external validation/独立验证/确认性复制。旧 bank 虽曾用于 P2R-7/8 decomposition，本轮问题改为 rerank/EN 语言，仍可作“相对 P2R-10 的外部探索”，但须披露：同作者/同模型家族、历史探索暴露、blind=false、结果可见；无 topic 映射，故不报 topic bootstrap，也不能作 topic 层泛化；翻译复用且 HP03 fidelity_ok=false，主分析 ITT，另报 exclude_HP03 敏感性，说明为修饰范围错位，不改译；2 个 shared docs/chunks 非独立，须去重/成组披露。

Q2）唯一 primary 干净的前提是预注册层级：secondary 仅描述、不作检验、不用于支持 rerank/EN 结论。为最小多重性，建议删除 EN_RRF−ZH_RRF 对比或移至附录；ZH_RRF 仅作 P2R-7 复现质控，BM25-only 仅负控描述。multi-acceptable 单位 HP13-A/HP31-B 须事先定 query-level “任一 acceptable chunk 命中”为主口径，另报 unit-level 及含/不含这两单位敏感性；shared chunks/docs 按文档去重，禁止把共享 chunk 当独立观测。

Q3）冻结前必须：锁定文件/脚本/环境哈希；核对旧 DB 为 330 docs/1524 chunks、chunk_id 0-based、与 P2R-10 doc-ID 0 overlap；先复现 P2R-7 corrected D_B100 top5/10/50（24/24）且候选恒等 24/24；固定 B=100、top100 池、tie(-score,chunk_id)、batch32、max_length512，记录截断比例/超长与空文本；rerank 至少两次复算哈希一致，不把重复当新样本。按“无 p/confirmatory”冻结则不做置换推断；若保留 permutation，仅预注册诊断（paired query 标签置换、固定 seed、报 b/c/tie），不作确认。LODO 对 46 docs 成组留出（共享 doc 不拆），仅描述；无 topic 则不报 topic bootstrap，仅披露 query 依赖。

Q4）放行边界：仅在 primary 预注册口径下结果同向且复现/核对全通过时，可说“该外部旧 bank 的探索性结果与 P2R-10 方向一致”；必须同时注明历史探索、小样本、无 topic、HP03 敏感性。禁止称“外部验证成功、独立复制、确认性、显著、reranker 有效、跨 topic 泛化、与 P2R-10 合并显著、LODO 全正即稳健、ZH/BM25 证明语言或负控机制”。Stop 线：DB/0 overlap/候选/复现任一失败即停；primary 反向或持平、或 exclude_HP03 翻转，只能报“未显示同向/敏感不稳定”，不得改参数重跑或调口径。
