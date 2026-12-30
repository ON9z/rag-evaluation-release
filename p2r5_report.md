# P2R-5 跨语言检索配置诊断报告（2026-12-25）→ 候选覆盖显著改善；top5 排序仍是瓶颈（探索性，非 confirmatory）

> 预注册 `p2r5_prereg.md`；顾问 `advisor_reply_p2r5.md`；Worker7 `worker_p2r5_metric_audit.md`；Worker8 `worker_p2r5_translation_protocol.md`。
> **定性：final24 固定 post-filter feasibility bank 上的一次性四臂配置诊断（A/C/D/E）；不是 confirmatory，不能据此选 best，不外推 560，不翻案 P2R-2 Stop；`confirmatory_supported=0`。**

## 1. 数据与预注册锁定
- 查询 `p2r3_final24.json`（24 clean query / 48 required units；48 unique docs；与旧 P2R-2 pilot doc 重叠 11/48、exact quote 3/48、pair/query overlap 0）；语料 `rag_p2_arxiv_bge.db` 330 docs/1524 chunks。
- Gold 复核：canonical definitions_v3.N 重算 A_u 与 acc1/acc2 48/48 一致，无空集，m=2；48 docs 互异。
- 采样/查询固定；不按检索结果重选/补样；P2R-4 原配置仅作历史 reference（不重跑、不调参）。

## 2. 固定 query 翻译（检索前）
- DeepSeek v4 flash（同 P2R-3 author family，已披露）；prompt `p2r5_translation_prompt.md`（sha `54d7d11e…`）；只传 24 条 pid+中文 query，不传 corpus/quotes/gold/检索结果；一次调用；输出 24/24、pid 顺序一致。
- 确定性 QA：原 query 中所有 Latin/数字实体 token 保留检查 **0 issues**；无缺失/额外 pid。
- 独立异家族翻译审计：**Hy4.1 flash**（WorkBuddy，2 batches，标签核验通过）：24/24 `fidelity_ok/entities_ok/no_added_answer/no_expansion` 全 true，bad=0。
- 翻译 sha256 `8a25d7a4965cc5d5…`；主分析按 ITT 全 24（无剔条）。
- **Worker7 赛后指出的协议偏差（必须披露）**：固定翻译 prompt 第 2 条的示例实体表误收了 `Think-Bench`；该名称不在任何 24 条输入 query 中，只出现在 RP19 的 gold answer。虽然实际输出审计 0/24 query_en 含该名称、11/11 输入实体保留、Hy4.1 24/24 no_added_answer/no_expansion true，且确定性实体检查 0 issues，但提示词构造违反了“不向翻译器暴露 gold 邻近代词”的严格原则。该 prompt 偏差在本轮结果之后才被 Worker7 发现；不据此重跑/择优；本轮结果按 exploratory 且带此 caveat 报告；后续翻译 prompt 不得列任何不在输入 query 中出现的实体。另 Worker8 的完整协议/QA 在运行后才返回，本轮使用简化实体/数字检查 + Hy4.1 独立审计，未运行 Worker8 的 Appendix A/B 全套正则自检。
- 局限：单次 LLM 翻译、无人工参考、无回译；翻译模型与 query author 同 family；审计只证忠实/无泄漏，不证零翻译误差。

## 3. 冻结配置（一次运行；B=50；CUDA）
- **A `xl_dense_minilm`**：`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`（本地 cache snapshot `e8f8c211…`；离线加载）；`max_seq_length=256` 且 tokenizer max=256；重编码全部 1524 chunks（`heading+"\n"+text`，无 query prefix；实测最大 chunk 189 tokens，>256=0；128 会截断 44.3% chunks 故不用）；原中文 query 编码；L2 normalize；cosine；tie-break `(-score, chunk_id)`。
- **C `en_bm25_heading`**：jieba 0.42.1 原样 tokenizer（run_eval 规则；无英文 stopword 移除）；BM25 k1=1.5,b=0.75；**索引 `heading+"\n"+text`（follow definitions_spec §2）**；翻译后英文 query；只返回 score>0；bm25_nonempty **24/24**；tie-break `(-score, chunk_id)`。P1/P2R-4 的 text-only 为历史 deviation；C vs P2R-4 同时改 heading+翻译，不能称单因素效应。
- **D `xl_rrf`**：A top50（中文 query dense）+ C top50（英文 query BM25）→ RRF k=60 top50；实际 top50 length 全 50。
- **E `xl_rerank`**：D top50 → `bge-reranker-base`（CrossEncoder，CUDA，max_length=512，英文翻译 query + chunk text，tie-break `(-score, chunk_id)`）→ top50；candidate@50 与 D 相同（按构造）。
- 未做：Arm B、mmarco、decomp、answer generation、翻译回写/关键词扩展、扩 corpus/560。

## 4. 结果（exact 24-query mean；definitions_v3 `rag-def-v3-20261224`）
| arm | all_required_units@5;B=50 | all@10 | candidate_all_units@50 | candidate_unit_recall@50 | unit_recall_micro@5 | any_unit@5 | doc_represented@5 | doc_coverage@B=50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A xl_dense_minilm | **0/24 = 0.0%** | 4/24 = 16.67% | 14/24 = 58.33% | 79.17% | 22.92% | 45.83% | 33.33% | 66.67% |
| C en_bm25_heading | **2/24 = 8.33%** | 8/24 = 33.33% | 18/24 = 75.00% | 87.50% | 37.50% | 66.67% | 37.50% | 91.67% |
| D xl_rrf | **4/24 = 16.67%** | 9/24 = 37.50% | 19/24 = 79.17% | 89.58% | 45.83% | 75.00% | 54.17% | 87.50% |
| E xl_rerank | **3/24 = 12.50%** | 10/24 = 41.67% | 19/24 = 79.17% | 89.58% | 43.75% | 75.00% | 75.00% | 87.50% |

- 与 P2R-4 历史 reference 对比（描述性、跨配置非单因素）：P2R-4 candidate_all@50 2–4/24、unit_recall@50 14.58–39.58%；本轮 candidate_all@50 **14–19/24（58.3–79.2%）**、unit_recall@50 **79.2–89.6%** → **候选覆盖大幅改善**（翻译使 BM25 24/24 非空 + heading 索引 + 多语言 dense）。
- **但 top5 双 unit 覆盖仍低**：best D 4/24=16.67%，E 3/24，C 2/24，A 0/24；all@10 E 10/24=41.67% 最高。诊断：unit miss by 50 仅 5–10/48；但 **candidate-covered 但首次排名 >5** 的 unit：A 27/48、C 24/48、D 21/48、E 22/48；top5 覆盖 unit 11/18/22/21 个 → 现在**主瓶颈从候选覆盖转为 top5 排序/截断**（描述性，不作因果/机制归因）。
- E rerank vs D：all@5 4→3（描述）、all@10 9→10、doc_represented@5 54.17→75、unit_recall@5 45.83→43.75；mixed，不能称 rerank 提升或伤害。
- 本次无“通过阈值”：P2R-5 是配置诊断；四个臂各改变了多个因素（模型/query语言/索引/rerank），不能选 best 当模型优胜或单因素因果结论。

## 5. 定义/局限/审计
- `all_required_units@5` 仍是 quote-anchor 覆盖代理，**不是 answer correctness / semantic sufficiency**；`doc_represented@5` 必要非充分；candidate@50 非 oracle/Recall@50；m=2 时 micro=macro；n=24 只报 exact 24-query 均值+逐条，可附描述性 Wilson/CP（非推断），不跑显著性/p 值/外推。
- MiniLM：默认 128 会截断 44.3% chunks（Worker7 实测 675/1524；余弦变化中位 .981、min .808）；本轮用 256 实测 0/1524 截断（max 189 tokens）；若用 128 结果只能标 trunc 配置，不能否定 multilingual dense。
- 翻译是同 family LLM query rewrite，单一版本，无人工校准/回译；审计为 Hy4.1 LLM 审计，非 human gold；不能把翻译质量与编码器能力完全分离。
- BM25：heading+text 按 definitions_spec §2；P1/P2R-4 text-only 是已披露历史 deviation，未追溯改写；C 与 P2R-4 同时改 index 与 query 语言，不作单因素归因；jieba 原样（无英文 stopword 移除，标点/连字符规则冻结）。
- Worker7 审计建议（max_seq 256、4 arms、translation audit、BM25 heading、无 pass threshold）已采纳；Worker8 翻译协议（冻结 prompt/QA/独立审计/不按检索结果重译）已对齐（本轮用简化确定性实体/数字检查 + Hy4.1 独立审计，无 human）。
- 不能说的话：P2R-5 confirmatory/显著/可外推/RAG 有效/跨语言已解决；不能据此选 best config 当验证；不能称 P2R-4/P2R-2 被翻案；不能把 top5 低归因为 reranker 差或模型差；不能外推 560。

## 6. 下一步（需新预注册；不在 final24 调参）
1) top5 排序/截断是当前主瓶颈（candidate@50 已高）：若要继续，可新预注册 rerank/候选合并方法（固定模型、固定策略、一次运行），但需**新 held-out query/新数据**验证，不能在 final24 上选方法。
2) 跨语言配置诊断只在该 24 条 post-filter bank 上描述；不能作为 P2R-3 构念或 P2 confirmatory；若要 confirmatory，需扩 corpus / 新 query / power 重算 + 新预注册。
3) 可复核：`p2r5_retrieval_results.json`、`p2r5_retrieval_diagnostics.json`、`p2r5_retrieval_report.md`、`p2r5_translation_audit_results.json`。

## 7. 文件
- 预注册/顾问/审计：`p2r5_prereg.md`, `advisor_prompt_p2r5.md`, `advisor_reply_p2r5.md`, `worker_p2r5_metric_audit.md`, `worker_p2r5_translation_protocol.md`
- 翻译：`p2r5_translation_prompt.md`, `p2r5_translation_reply.md`, `p2r5_queries_en.json`, `p2r5_translation_audit_prompts/`, `p2r5_translation_audit_reply_1..2.md`, `p2r5_translation_audit_results.json`
- 检索：`eval_p2r5_crosslingual.py`, `p2r5_retrieval_results.json`, `p2r5_retrieval_diagnostics.json`, `p2r5_retrieval_report.md`
- Manifest：`p2r5_manifest.json`
