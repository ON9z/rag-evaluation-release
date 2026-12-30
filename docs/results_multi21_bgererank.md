# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 14.29% | 42.86% | 52.38% | 0.2778 | 14.29% | 28.57% | 0.7 |
| bm25 | 38.1% | 71.43% | 76.19% | 0.5111 | 38.1% | 66.67% | 17.2 |
| hybrid_rrf | 28.57% | 57.14% | 85.71% | 0.4389 | 28.57% | 38.1% | 17.9 |
| hybrid_rerank | 28.57% | 85.71% | 90.48% | 0.5378 | 23.81% | 71.43% | 5469.0 |
