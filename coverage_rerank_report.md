# Coverage-aware reranking 诊断（qcover 0.5 等）与对照（2026-12-24）

针对 multi39 上 `all_required_units@5` 偏低（BGE 71.79 vs 候选 all@50 82.05；mmarco 5.13）的实验现象，对现有 top-50 候选做离线 top-5 选择启发式并补控制；**结论按顾问 `advisor_reply_rag_coverage.md`：qcover 只是 post-hoc 诊断性启发式，不是已验证创新**。

## 1. 定义（必须写清）

- 候选：各方法返回的 `top50_ids`（有序 chunk id；baseline = 前 5 个）；不改变 top50 候选、不做生成。
- `qcover_alpha`：贪心选 5 个 chunk；每步分数 = `alpha * rel(rank) + (1−alpha) * new_query_token_coverage`，其中 `rel=(49−rank)/49`（rank 0-based），`new_query_token_coverage` = 当前 chunk 新覆盖的 jieba 去停用词 query token / |query token set|。
- `mmr_lam0.7`：`0.7*rel − 0.3*max cosine(embedding, selected)`；`doc_diverse5` 优先不同 doc；`diverse2` 强制 top5 至少 2 个 doc。
- **限制**：query token coverage 是表面 token 覆盖，既非 required unit 覆盖的必要条件也非充分条件；`alpha=0.5` 是人为选择，并非调参无关；relevance 归一化 scale 影响 alpha 语义。

## 2. multi39 控制与结果（77 篇 v2，同一 top50 候选池）

### BGE reranker 文件

- baseline all@5 **71.79%**；oracle@5_from_top50 = **82.05%**（= all@50 上限，unit_recall@5 oracle 91.03%）；random-5 from top50 = **0.69%** all@5（unit_recall 9.32%）。
- alpha 曲线：α=0（纯 coverage）61.54%；0.25→71.79；**0.5→74.36**；0.75→71.79；1.0（纯 relevance=baseline）71.79%。
- qcover0.5 vs baseline：**+2.56pp**（1 gain/0 loss，CI [0,+7.69]，McNemar p=1.0；不显著）。
- 跨 ranker：BM25 64.10→71.79（+7.69，3/0，p=.25）；RRF 28.21→53.85（+25.64，10/0，p=.002）；BGE rerank 71.79→74.36（+2.56，1/0，p=1.0）；dense 2.56→2.56。

### mmarco reranker 文件（同候选池，不同排序）

- baseline all@5 **5.13%**；oracle@5_from_top50 同为 82.05%；random-5 0.64%。
- alpha 曲线：α=0→61.54%；0.25→48.72；0.5→25.64；0.75→12.82；1.0→5.13%——α 单调地体现“弱 reranker 越主导越差”。
- qcover0.5 vs mmarco baseline：**+20.51pp**（8/0，CI [+7.69,+33.33]，p=.0078），但 **mmarco+qcover 25.64% 仍远低于 BGE baseline 71.79%**；不能说明 qcover 可替代 BGE。
- 跨 ranker 结果同 BGE 文件（因 top50 候选池相同，BM25/RRF/dense 相同）。

### multi21 BGE 稳定性

- baseline 71.43→qcover0.5 76.19（+4.76，1/0，p=1.0）；oracle@5_from_top50 80.95%；random-5 0.71%。与 multi39 同向但都来自同一 multi21 子集（multi39 包含 multi21），不是独立确认。

## 3. 单证据/改写层 generality（BGE reranker）

| set | method | baseline hit@5 | qcover0.5 hit@5 | diff | ao/bo |
|---|---|---:|---:|---|---|
| single24 | dense | 54.17% | 66.67% | +12.5 | 3/0 |
| single24 | BM25 | 91.67% | 91.67% | 0 | 0/0 |
| single24 | RRF | 87.50% | 91.67% | +4.17 | 1/0 |
| single24 | BGE rerank | **100.0%** | 100.0% | 0 | 0/0 |
| paraphrase24 | dense | 33.33% | 37.50% | +4.17 | 1/0 |
| paraphrase24 | BM25 | 70.83% | 70.83% | 0 | 0/0 |
| paraphrase24 | RRF | 70.83% | 75.00% | +4.17 | 1/0 |
| paraphrase24 | BGE rerank | **79.17%** | 79.17% | 0 | 0/0 |

- qcover 在单证据/改写上不伤害 BGE rerank（hit@5 持平），对弱的 dense/RRF 有小幅正向；但无显著伤害/收益。
- BGE 在 single24 100%、paraphrase24 79.17%，仍是当前最强实体基线。

## 4. 定义审查与结论（按顾问）

- **qcover 是 post-hoc heuristic，不是已验证创新**：在同一 multi39 上发现 top5 塌陷后再提出并评估、alpha/tokenizer/stopword/归一化/启发式族都是选择、多重比较未校正、n=39，且 mmarco 是在已诊断失败后作为对象；BGE 上仅 1/39 变化，不显著。
- **必要/充分条件**：对 `all_required_units@5`，5 个选中 chunk 覆盖全部 required units 是定义上的充要条件；但 query-token coverage 与 relevance rank 都不是它的充要条件；oracle@50 给出 82.05% 上限，现有 BGE 71.79%、BGE+qcover 74.36%、mmarco+qcover 25.64%，仍需留出集才能真正验证选择层收益。
- **停止条件**：BGE baseline 已是现有最强；qcover 仅能作为弱 reranker 的 top-5 排序保留问题诊断；不在当前 multi39 上继续调 alpha/启发式（避免过拟合），不把 qcover 做进 retriever/generator。若继续，必须取独立作者/独立 multi-evidence held-out 集，冻结 α、公式和所有对照，并同时做单证据非劣检验。

## 5. 产物

`coverage_rerank_experiments.py` / `.md/json`、`coverage_controls.py` / `.md/json`、`coverage_generality.py` / `.md`、`results_bge_single24.json`、`results_bge_para24.json`、`advisor_prompt_rag_coverage.md` / `advisor_reply_rag_coverage.md`。


## 6. 设计文档已查 / 记忆库已查

- **设计文档已查**：`definitions_spec.md:25` 明确 `hybrid+rerank(q)` 设计 = RRF top-50 候选经 cross-encoder 重排后取 top-5；`run_eval.py:1-2` docstring 定义该脚本为检索评测管线。因此 multi39 上 top-5 完整性下降是**模型排序表现/实验观察**，不是实现违反设计（不是代码 bug）。
- **记忆库已查**：对 `C:/Users/<USER>\.claude\projects\C--Users-<USER>\memory` 执行 `grep -RilE "RAG|rerank|multi-evidence|coverage"`（排除备份文件）无既有相关条目；不把本结论写成对既有知识/设计文档的覆盖。
