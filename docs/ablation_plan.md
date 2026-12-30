# RAG 小实验优化：消融计划（v2）

> 原则：先修评估与截断，再做单变量；调参只看 dev，test 最后跑一次。

## 当前问题（已检）

- reranker `mmarco` tokenizer max 512；3504 chunks 中 706 个 >512 tokens（中位 295、p90 596、max 820）→ rerank 输入被截断。
- 28 条查询手写、未分 dev/test；`gold_doc` 只有一个；`gold_keyword` 有的出现在多个文档（如 `137` 65 chunks / 8 docs，`230` 38 chunks / 8 docs）。
- `run_reader.py` 只是贪心选句的 toy reader，不能叫 answer accuracy。
- 延迟是单查询 CPU，不含模型加载/索引构建。

## 实验组（每次只改一个变量）

| 组 | 变量 | 取值 | 看什么 |
|---|---|---|---|
| E0 | 基线 | 现有 1000 字 chunk + MiniLM + BM25 + RRF + mmarco rerank | 作为对照 |
| E1 | Reranker 截断修复 | chunk ≤ 384 tokens（或 max_length 调整） | rerank 是否变化；截断率必须 0 或记录 |
| E2 | Chunking | 256 / 384 / 512 tokens（或 600/1000/1400 字） | chunk 数、doc_hit@5 / chunk_hit@5（hit@k，非标准 recall）、MRR、延迟 |
| E3 | Embedding | MiniLM vs bge-small-zh-v1.5 / bge-base-zh-v1.5（加 query 指令） | dense 与 hybrid 差异 |
| E4 | Hybrid | RRF 等权 vs 加权 RRF / 分数归一化；候选深度 20/30/50 | 是否超过 BM25 |
| E5 | Rerank depth/model | top-20/30/50；mmarco vs bge-reranker-base（可选） | evidence@5 vs 延迟 |
| E6 | Reader | 现有 greedy extractive（仅作下限） | 明确不称为 answer accuracy |

## 数据切分

- 28 条查询按奇偶/主题分层拆 dev 14 / test 14；调参只用 dev。
- 每条查询保留 `gold_doc`、`gold_keyword`，增加：
  - `gold_docs`（可扩展为多个，但不自动把所有含关键词的文档算 gold）
  - `gold_chunk_ids`（gold doc 中含关键词的 chunk）
  - `keyword_prevalence` / `random_hit@5`（诊断用）
- 评估指标：
  - doc_hit@k、chunk_hit@k（gold doc + keyword 所在 chunk）、MRR@10、正文 evidence（去掉标题后关键词是否在 chunk 正文）
  - 随机基线（随机 top-5 命中期望）
  - bootstrap 95% CI
  - 延迟：构建/加载与单查询分开；标注 CPU/模型

## 停止条件

- 每个改动在 dev 上有可解释提升且不退步；否则回滚。
- 如果改 chunking 后 rerank 仍截断，则先修 reranker 输入端再比较。
- 如果 dev 上差异不超过 1 条查询（3.57pp）且 CI 重叠，写“未分辨”，不写“谁更好”。
- 不在 test 上调参；test 只跑最终冻结配置。
