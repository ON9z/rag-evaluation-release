# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 21.05% | 57.89% | 68.42% | 0.3781 | 10.53% | 31.58% | 0.6 |
| bm25 | 68.42% | 89.47% | 89.47% | 0.7675 | 63.16% | 73.68% | 10.8 |
| hybrid_rrf | 52.63% | 78.95% | 89.47% | 0.6146 | 42.11% | 63.16% | 11.4 |
| hybrid_rerank | 73.68% | 84.21% | 84.21% | 0.7763 | 68.42% | 84.21% | 1500.7 |
