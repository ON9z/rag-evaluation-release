# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 39.29% | 67.86% | 85.71% | 0.5467 | 32.14% | 53.57% | 0.6 |
| bm25 | 67.86% | 92.86% | 100.0% | 0.7849 | 42.86% | 71.43% | 5.1 |
| hybrid_rrf | 42.86% | 85.71% | 100.0% | 0.6253 | 39.29% | 67.86% | 5.7 |
| hybrid_rerank | 71.43% | 89.29% | 96.43% | 0.8012 | 60.71% | 85.71% | 1349.4 |
