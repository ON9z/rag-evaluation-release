# P2R-24 报告：新 doc 配对 + Hy4.1 出题的检索检查点（2026-12-29）

> 标签：`new_doc_pair_mini_bank_retrieval_checkpoint`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r16_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r24_prereg.md`；各阶段 preflight/manifest_pre 先行（author/audit/translation/retrieval）；顾问 `advisor_reply_p2r24.md`；运行前审计 `worker_p2r24_design_audit.md`、`worker_p2r24_stats_audit.md`。n=10 eligible queries；无 p/CI/bootstrap。

## 1. 设计
- 文档池：ext DB 255 docs 中排除 P2R-10 bank docs（43）与 `p2r10_pairs40.json` 全部 docs → 185 docs（复核）；与 P2R-6B 无交。配对算法：存储的 `bge-small-zh-v1.5` chunk embedding 按 doc 均值、L2 归一化、512 维；185 docs 两两 cos 降序、不重叠贪心取 16 对（cos 0.875–0.921；32 docs 零重叠）；`p2r24_pairs16.json`（sha `440d336f…`）锁定；A_text/B_text 用 `p2r9b_ext_docs.json` 原始全文（修正了旧版 body-chunks 拼接错误与缺标题）。
- 出题：Hy4.1 flash（WorkBuddy）4 批×4 对（seed 20261255 交错；P2R-10 出题规则；pid P2R24Cxxx）；batch1 首次解析失败、同 prompt 重试 1 次通过；batch2–4 首次通过；16/16 解析。
- 确定性 gate（16 对全跑）：usable=true 10/16，usable=false 6/16（C001/C002/C005/C006/C007/C008：作者判无共同评价维度/直接对照）；usable=true 的 10/10 通过 quote 逐字/长度/单问句/无泄漏/无来源标签检查；excluded_deterministic=0。
- clean audit：DeepSeek v4 flash API 2 批×5；10/10 verdict PASS（无 ISSUE）；技术失败 0。
- 资格：10 条 clean queries 的 quote1/quote2 在其 doc chunk body 中 N 匹配均**恰 1 个** acceptable chunk（无 multi、无 0 命中）；eligible n=10（≥8 预注册阈值）。
- 翻译：DeepSeek v4 flash API 10/10 query_en；QA：无 CJK、无缺失 ASCII 实体 token、无新增数字；无回译（限制披露）。
- 检索：冻结栈（MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512 batch32 sigmoid；top100；query_en）；token 1000 对 max181（>512=0）；重复 max|Δ|=1.97e-6、top5 无差异；ties 11 组按 chunk_id；BASE 100 unique；preflight 先行。n=10，units=20。

## 2. 结果（exact counts；n=10，units=20；无 p/CI/bootstrap）
### 2.1 损耗表
- 16 pairs → author usable 10（unusable 6：C001,C002,C005,C006,C007,C008）→ deterministic pass 10 → audit PASS 10 → eligible 10（0/多 chunk 排除 0）。
### 2.2 各臂汇总（分母：all/any/docrep n=10；micro 20 units；candidate_all n=10）
| 臂 | all@5 | all@10 | micro unit recall@5 | any@5 | doc_represented@5 | candidate_all@100 |
|---|---|---|---|---|---|---|
| BASE | 1/10 | 5/10 | 45.0% | 8/10 | 5/10 | 9/10 |
| RERANK | 3/10 | 5/10 | 60.0% | 9/10 | 8/10 | 9/10 |
| FUSE | 4/10 | 6/10 | 60.0% | 8/10 | 9/10 | 9/10 |
### 2.3 逐 query（all@5 / 覆盖 units @5）
- C003：BASE 0/1、RERANK 0/0、FUSE 0/0；C004：1/2、1/2、1/2；C009：0/1、0/1、0/1；C010：0/1、1/2、1/2；C011：0/0、0/1、0/0；C012：0/1、0/1、0/1；C013：0/1、0/1、0/1；C014：0/1、0/1、1/2；C015：0/0、0/1、0/1；C016：0/1、1/2、1/2。
### 2.4 配对臂间转移（all@5；n=10）
- BASE→RERANK：improved 2（C010,C016）/ same 8 / worse 0。
- BASE→FUSE：improved 3（C010,C014,C016）/ same 7 / worse 0。
- RERANK→FUSE：improved 1（C014）/ same 9 / worse 0。
### 2.5 敏感性（仅描述）
- cos≥0.90 子集 n=2（C003,C004）：BASE all@5 1、RERANK 1、FUSE 1；micro BASE 75%、RERANK 50%、FUSE 50%。
- 逐 query 留一 all@5 范围：BASE 0–1、RERANK 2–3、FUSE 3–4。
- multi-acceptable units：无；audit ISSUE：无；candidate_all@100=9/10（1 条有 unit 未入 top100，逐 query 见 results）。

## 3. 解释与边界
- 本新 doc 配对（32 docs 未入任何旧 bank；Hy4.1 出题、DeepSeek audit/翻译）的 10 条 eligible queries 上，BASE all@5 1/10、RERANK 3/10、FUSE 4/10；BASE→RERANK +2、BASE→FUSE +3、RERANK→FUSE +1，均无 worse；all@10 BASE 5、RERANK 5、FUSE 6；micro 45%→60%→60%；doc_rep 5→8→9。
- 与旧 bank 结果同向（FUSE ≥ RERANK > BASE all@5）仅作数值并列，**不 pool、不称复现/验证/趋势/泛化**；n=10 单条翻转即 10pp；配对非随机（高 cos 0.875–0.921）、同 corpus、作者 Hy4.1 见文本、审计/翻译 DeepSeek 不同家族、无 human、query 翻译无回译、每 query 仅 2 quote 单 chunk（无 multi）；candidate_all@100 9/10（候选池上界非 recall）。
- 所有结果均为探索性描述性 exact counts；no p/CI/bootstrap；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：独立/外部/held-out/验证/确认/证明/复现/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/非劣/等效/稳定/可靠/可复现；代表 185/255/随机；P2R-16 复现；reranker 有效；新语料；clean 真值；`confirmatory_supported=0`。
