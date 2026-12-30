# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 14.29% | 42.86% | 47.62% | 0.2524 | 14.29% | 28.57% | 0.8 |
| bm25 | 38.1% | 61.9% | 76.19% | 0.4938 | 38.1% | 61.9% | 21.4 |
| hybrid_rrf | 28.57% | 57.14% | 80.95% | 0.4114 | 28.57% | 38.1% | 22.1 |
| hybrid_rerank | 71.43% | 90.48% | 90.48% | 0.7897 | 61.9% | 76.19% | 1665.5 |
