# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 46.43% | 57.14% | 67.86% | 0.5226 | 39.29% | 60.71% | 1.2 |
| bm25 | 39.29% | 75.0% | 85.71% | 0.5616 | 39.29% | 71.43% | 20.5 |
| hybrid_rrf | 50.0% | 75.0% | 89.29% | 0.6033 | 46.43% | 64.29% | 21.7 |
| hybrid_rerank | 57.14% | 82.14% | 89.29% | 0.6792 | 53.57% | 82.14% | 1434.7 |
