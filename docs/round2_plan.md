# Round 2 计划：唯一受控实验 R1（reranker 对照）

## 固定配置
- 语料/DB：`rag_500_bge.db`（55 文档、5775 chunks、500 字 chunk、BGE-small-zh-v1.5，max_seq_length=512）
- 查询：`queries.jsonl`（28 原始） + `queries_paraphrase.jsonl`（28 改写，同事实）
- 候选：BM25 top-50 + dense top-50 → RRF(k=60) top-50
- rerank depth=50，top-k=5 评价
- 唯一变量：reranker 模型
  - 旧：`models/mmarco-reranker`
  - 新：`models/bge-reranker-base`

## 指标
doc_hit@5、chunk_hit@5、evidence@5、MRR@10、逐条差异、CPU 单查询 rerank 延迟（仅标注口径，不当生产）。

## 决策规则
- BGE 在两个查询集都不优于 mmarco → 停止 reranker 调参，记录负结果。
- 仅小幅提升且 CI 重叠 → 写“pilot 未分辨，不据此选型”。
- BGE 稳定改善 → 冻结 BGE reranker。

## 失败归因
对 q02 / q16 / q28：
- gold chunk 在 BM25 / dense / hybrid 候选中的名次；
- rerank 分数和 top5；
- chunk token 数、heading/body 是否含答案；
- 分类：候选未进 top50 / 进 top50 但排后 / chunk 切断答案。
