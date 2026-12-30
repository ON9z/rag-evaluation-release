# RAG 小实验：检错与优化结果 v2（2026-12-23）

> 本轮是 **pilot**：28 条手写查询、55 篇精选文档。所有数字只描述这批数据，不作外推结论。
>
> 定义审计见 `definitions_audit.md`：本文的 `evidence@5` 实际是 **keyword_in_top5@5**（关键词包含代理，不是标准 evidence recall/accuracy）；`doc_hit@5` 是 top10 chunks 按文档去重后的文档命中；`chunk_hit@5` 是 gold_doc 内含关键词的 chunk 命中；都应在这些限定下读。

## 1. 先检错（这些点修正了上一轮的说法）

1. **MiniLM 的 `max_seq_length` 是 128，不是 512**
   - `sentence_bert_config.json`：`max_seq_length: 128`。
   - 旧 1000 字 chunk：3504 chunks 中 **3095 个 >128 tokens（88.3%）**。旧 dense 结果是在严重截断下产生的。
2. **Reranker 也有截断**
   - `mmarco` tokenizer `model_max_length=512`；旧 1000 字 chunk 中 **706/3504 >512 tokens**（加 query 后更多）。
   - 旧 rerank 的提升受截断污染，不能直接当干净结论。
3. **关键词标签不唯一**
   - `137` 出现在 65 chunks / 8 docs，`230` 38 chunks / 8 docs，`7/7` 34 chunks / 5 docs。
   - 只用单 gold_doc + keyword substring 会误判；平均随机 top-5 命中率 1.23%，2 条查询随机基线 >5%（q27=8.9%、q05=5.3%）。
   - 查询与 gold 文档的 token 重叠均值 0.757 ⇒ 查询偏词面，BM25 强有这部分原因。
4. **“hybrid 不如 BM25”/“dense 路线弱”都不成立**
   - 旧 RRF 等权、depth 固定 50；dense 受 128 截断影响。
   - 本轮只做了受控的部分修复，不能下路线级结论。
5. **旧的 extractive reader 35.71% 不是 answer accuracy**
   - 它是“从 top-5 里按 query 词重叠贪心选一句”的启发式；不能叫 reader 瓶颈。
6. **旧 latency 是单查询 CPU 口径**（不含模型加载/索引构建/批处理），不能当生产延迟。

## 2. 做了什么修复/对照

| 组 | 变更 | chunk 数 | 备注 |
|---|---|---:|---|
| baseline | MiniLM default(128), 1000 字 chunk | 3504 | 旧结果 |
| A | MiniLM max_seq_length=512，1000 字 chunk | 3504 | 只改 embedding 长度 |
| B | MiniLM max_seq_length=512，500 字 chunk | 5775 | 改 chunk（同模型） |
| C | BGE-small-zh-v1.5（query 指令），500 字 chunk | 5775 | 改 embedding 模型 |

- 500 字 chunk 的 reranker token 数：中位 227、p90 321、max 423；query max 29；query+chunk+special 不超过 512，**rerank 截断率 0**。
- 全部仍使用同一份 55 文档，同一 28 条查询，BM25 参数未变。

## 3. 结果（28 条 pilot；括号内为 bootstrap 95% CI）

| 配置 | 方法 | doc_hit@5 | evidence@5 | chunk_hit@5 | MRR@10 |
|---|---|---:|---:|---:|---:|
| baseline | dense | 71.43 (53.57–85.71) | 39.29 (21.43–57.14) | 35.71 (17.86–53.57) | 0.526 |
| baseline | BM25 | 96.43 (89.29–100) | 78.57 (60.71–92.86) | 78.57 | 0.765 |
| baseline | hybrid RRF | 89.29 | 71.43 | 67.86 | 0.744 |
| baseline | hybrid+rerank | 96.43 | 89.29 | 85.71 | 0.791 |
| A MiniLM512, 1000 字 | dense | 39.29 (21.43–57.14) | 17.86 (3.57–32.14) | 10.71 | 0.317 |
| A | BM25 | 96.43 | 78.57 | 78.57 | 0.765 |
| A | hybrid+rerank | 96.43 | 89.29 | 89.29 | 0.768 |
| B MiniLM512, 500 字 | dense | 53.57 (35.71–71.43) | 17.86 | 10.71 | 0.348 |
| B | BM25 | 96.43 | 75.0 | 75.0 | 0.793 |
| B | hybrid+rerank | 96.43 | 82.14 | 78.57 | 0.798 |
| C BGE-small, 500 字 | dense | 78.57 (64.29–92.86) | 67.86 (50–85.71) | 53.57 (35.71–71.43) | 0.623 |
| C | BM25 | 96.43 | 75.0 | 75.0 | 0.793 |
| C | hybrid+rerank | 96.43 | 89.29 | 85.71 | 0.820 |

完整逐项见 `results_*.json`、`results_v2` 计算脚本 `summarize_results.py`。

## 4. 现在能说和不能说的

**能说（限定在这 28 条 pilot 内）：**
- 旧 dense 基线受 MiniLM 128 token 截断影响很大；把 max_seq_length 改成 512 在 1000 字 chunk 上反而更差（71.43→39.29 doc_hit@5），说明“截断”在这里充当了前缀偏置，不能把“解除截断”当简单优化。
- 在 500 字 chunk、同一条件下，BGE-small 比 MiniLM512 的 dense 好很多（doc_hit@5 78.57 vs 53.57；evidence@5 67.86 vs 17.86）。
- 500 字 chunk 把 reranker 截断降到 0。
- BM25 仍然很强；BGE + hybrid+rerank 的 evidence@5 89.29%、chunk_hit@5 85.71%、MRR 0.820，但和 BM25 的 CI 有重叠，**不能声称显著优于 BM25**。
- 28 条查询的 CI 很宽；任何 1 条 = 3.57pp；现在只能当 pilot。

**不能说：**
- 不能说 “hybrid 一定优于 BM25 / BM25 一定优于 dense”；
- 不能说 “dense 路线不行 / rerank 无用”；
- 不能把 extractive reader 的数字叫 answer accuracy；
- 不能把 CPU 单查询延迟当生产延迟；
- 不能把这 28 条上的提升外推到 100+ 查询或全量 docs。

## 5. 小扩样：28 条改写问句（lexical stress set）

为了看“查询更口语/更少词面重合”时结论是否变，另写了 28 条改写问句（同一批 gold_doc/keyword），在同一 500 字 BGE 配置上跑：

| 方法 | doc_hit@5 | evidence@1 | evidence@5 | MRR@10 |
|---|---:|---:|---:|---:|
| dense | 71.43% | 25.0% | 53.57% | 0.563 |
| BM25 | 96.43% | 50.0% | 71.43% | 0.768 |
| hybrid RRF | 89.29% | 35.71% | 75.0% | 0.650 |
| hybrid+rerank | 96.43% | 60.71% | 89.29% | 0.841 |

观察：
- 改写后 dense 的 evidence@5 从 67.86% 降到 53.57%，说明原问题确实偏词面；BM25 doc_hit 仍高，但 evidence@5 从 75.0% 降到 71.43%。
- hybrid+rerank 在这 28 条改写上仍是最高 evidence@5（89.29%）和 MRR（0.841），但 28 条仍只是 pilot，CI 宽，不能下“显著更好”的结论。
- 结论一致：**BGE + hybrid+rerank 是目前这个 500 字配置里最稳的组合**，但还需要更大盲测集确认。

## 6. 下一步（扩样）

按 advisor 的建议，最小可行扩样是：
- 文档 300–500 篇（分层：类型/长度/表格/重复），重建索引与 BM25 统计；
- 查询 100–300 条：20–30% 低词面/改写、10–20% 不可答、多 gold doc/chunk/span；双人标注或至少人工复核；
- 对 200–300 条再报配对 bootstrap CI / McNemar；不要用 CI 重叠直接说“无差异”；
- 加 LLM generator（本地或授权 API）+ 引用 span + 拒答；answer/citation/faithfulness 单独评，和检索 recall 分开；
- 5 个问题：只在 dev 调参，blind 只跑一次；不要用 gold keyword 生成 query。

## 7. 文件

- `diagnostics.json`：truncation/prevalence/random baseline/lexical overlap
- `results_v2.md`（本文件）
- `results_500_bge.json`、`results_500_emb512.json`、`results_1000_emb512.json`、`results.json`
- `results_500_bge_paraphrase.json`、`queries_paraphrase.jsonl`
- `advisor_reply_rag_opt.md`：顾问对优化计划的意见
- `research_notes.md`、`ablation_plan.md`
