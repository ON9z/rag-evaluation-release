# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 25.68% | 45.95% | 53.15% | 0.3398 | 0.0% | 0.0% | 0.6 |
| bm25 | 45.5% | 59.01% | 63.06% | 0.5122 | 0.0% | 0.0% | 13.3 |
| hybrid_rrf | 37.39% | 56.76% | 64.41% | 0.45 | 0.0% | 0.0% | 14.0 |
| hybrid_rerank | 44.59% | 58.11% | 64.86% | 0.5092 | 0.0% | 0.0% | 604.1 |
