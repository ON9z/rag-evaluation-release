# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 14.29% | 38.1% | 42.86% | 0.252 | 14.29% | 28.57% | 1.1 |
| bm25 | 38.1% | 57.14% | 66.67% | 0.4711 | 38.1% | 57.14% | 38.7 |
| hybrid_rrf | 33.33% | 42.86% | 61.9% | 0.3929 | 33.33% | 38.1% | 39.8 |
| hybrid_rerank | 66.67% | 85.71% | 85.71% | 0.746 | 61.9% | 71.43% | 1637.4 |
