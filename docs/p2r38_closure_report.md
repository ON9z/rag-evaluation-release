# P2R-38 收束审计报告：claims/definitions closure audit（无新调用；post-hoc；2026-12-30）

> 标签：`claims_definitions_closure_audit`；`exploratory_only`；`post_hoc=true`；`confirmatory_supported=0`。
> 数据：冻结结果文件 + `p2r38_claims_audit.py/.json`；顾问 `advisor_reply_p2r38.md`；独立审计 `worker_p2r38_audit.md`（见下）。无新模型/检索调用；无 p/CI/bootstrap。

## 1. 自动 claims 审计
- 覆盖 P2R-17C/18B/19/20/21/22/23C/25/26/27/28/29/30/31/32/33/34/35/36/37 的 **96 条**关键数字（score2 counts、exact/QWK、迁移计数、方向计数、gate 结果等），从源 JSON 逐字段读取并与账本/报告采用的期望值比较：**mismatch 0**（`p2r38_claims_audit.json`）。
- 边界：0 mismatch 只证明**汇总字段与期望值/账本采用的数字逐项相同（内部自洽/转写正确）**，不是效果阴性证据，也不是确认/验证；本脚本比对的是结果文件 summary 字段，行级重算见各轮 selfcheck（非本脚本独立重算）；发现 mismatch 的处理规则是降级/撤回 claim（本轮无 mismatch；此前发现的 P2R-32 RERANK title-only-only 3/76→5/76 已订正）。

## 2. 定义/充要条件闭合
- 规范器：`N=NFKC→casefold→去 Unicode 空白`（definitions_v3）；unit 原子；all@5=两 unit 均被 top5 覆盖；micro=覆盖 units/(2n)；any=至少一个；doc_represented@5=两 gold docs 均在 top5 出现；candidate_all@100=两 units 均在 top100（池上界，随池大小变化）。
- 逻辑蕴含（P2R-32，六 bank 冻结 BASE/RERANK/FUSE 228 行；仅码检）：all@5⇒doc_represented@5（支持 80/反例 0）；all@5⇒candidate_all@100（80/0）；any@5=0⇒all@5=0（27/0）。
- 非蕴含（经验反例）：all@5 对 LLM-judge score2 **既非充分也非必要**（H1：cov1&score<2 3/94，如 HQ36 三臂；cov0&score2 31/79；ORACLE2 构造 cov=1 时 36/42 score2、6/42<2）；**docrep 可由 title-only chunk 单独满足**（六 bank：BASE 2/76、RERANK 5/76、FUSE 3/76；P2R-32 已订正）。
- 修订口径（建议，非改历史）：未来语料构建不应把每篇标题复制为独立 title-only chunk（body-only 索引或至少不计入可表示文档的 chunk）；检索指标应同时报 `doc_represented_non_title@k`；answer 层 `score2` 是 context-aware LLM rubric 分数，不是 answer accuracy/fact correctness。
- title-only 影响：P2R-34 五 bank body-only 索引 BASE all@5 4 升/1 平/0 降、RERANK 3/2/0、FUSE 2/2/1（P2R-24 C004 降）；P2R-37 加 P2R-31 后六 bank：BASE_nf 5 升/1 平/0 降，RERANK_nf 3/2/1（P2R-31 C005 降），FUSE_nf 3/2/1；all@10 BASE 3/3/0、RERANK 0/6/0、FUSE 1/5/0 ⇒ body-only 索引不能称普遍修复/提升，只能作为语料构建修复候选，需新快照预注册。

## 3. 六 bank 冻结臂证据（描述性；不 pool）
- RERANK − BASE all@5：4 升/1 平/1 降；FUSE − BASE all@5：3 升/3 平/0 降；FUSE − RERANK all@5：2 升/1 平/3 降（all@10：R−B 4/1/1、F−B 4/1/1、F−R 3/1/2）。
- reranker 输入 heading+body（P2R-29/30/31）：RERANK_H−RERANK all@10 六 bank 差 +3,0,+2,+2,+3,0（P2R-31 为 0）；all@5 差 0,+1,0,+4,+2（P2R-31 2 升/1 降）；均 post-hoc/无 p。
- 因此不能称“FUSE 最优”“RERANK 有效”“heading 输入修复”等；只能报描述性计数与 post-hoc 限制。

## 4. Answer-layer 证据与边界
- P2R-17C 旧 ref-only Hy4.1 score2 counts：NO 1 / BASE 9 / RERANK 13 / FUSE 15 / ORACLE2 19（n=24）。
- P2R-18B ORACLE_DOCS 19 vs ORACLE2 16（+3）；P2R-19 第二 judge DeepSeek vs Hy4.1 exact 34/48（QWK 0.4079）；P2R-20 context-aware 两 judge exact 43/48（QWK 0.2727）、C2 vs C3 score 48/48 相同；P2R-21 H1 vs D1 exact 109/120（QWK 0.875）；P2R-22 同 prompt 重测 D1 114–119/120、H1 106–108/120；P2R-23C/P2R-25 8/10-query 新 bank 检查点；P2R-33 Qwen2.5-3B 单数字探针 vs D1/H1 exact 50–60%、QWK 0.41–0.54（不能替代人类/强 judge）。
- 结论：answer-layer 读数被 judge 家族/严格性/重复变异主导；gold 与 generator 多为同家族；无 human anchor；`score2` 非 answer accuracy；ORACLE2 仅 2-chunk 构造参照、非等预算上界；all@5 与 score2 双向有反例。

## 5. 停止/下一步（硬条件）
- 停止：不再在 ≤24 题 / 同 corpus / 同 author-gate-judge 家族上追加小 bank、换快照、重挑配对或换指标；停止 post-hoc 追调。
- 若要继续，必须新预注册同时满足：①多快照大规模（预先 power/簇/样本量）；②作者/gold/gate/judge 至少一族独立，或 human 锚与盲评；③冻结数据/索引/指标/分母/停止规则与失败处理（含 token gate 如 MiniLM≤256、reranker≤512）；④报告全部失败/Stop 与损耗；⑤不把内部自洽/描述性计数写成确认/验证/泛化/因果/修复。
- 在此之前，本文件仅作为探索性限制总结，不称“可交付收束/负结果”；`confirmatory_supported=0`。

## 6. 不能说的话
- 不能写：确认/验证/证明/复现/独立/外部/泛化/显著/p/CI/bootstrap/因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/胜出/修复/准确率/accuracy/支持/等价；不得称负结果/效果阴性；`confirmatory_supported=0`。
