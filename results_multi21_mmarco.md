# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 14.29% | 42.86% | 52.38% | 0.2778 | 14.29% | 28.57% | 1.2 |
| bm25 | 38.1% | 71.43% | 76.19% | 0.5111 | 38.1% | 66.67% | 18.4 |
| hybrid_rrf | 28.57% | 57.14% | 85.71% | 0.4389 | 28.57% | 38.1% | 19.5 |
| hybrid_rerank | 80.95% | 90.48% | 90.48% | 0.8492 | 71.43% | 80.95% | 1678.2 |
