# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 46.43% | 64.29% | 78.57% | 0.5587 | 39.29% | 64.29% | 0.7 |
| bm25 | 50.0% | 78.57% | 96.43% | 0.654 | 46.43% | 75.0% | 8.3 |
| hybrid_rrf | 53.57% | 82.14% | 92.86% | 0.6646 | 42.86% | 64.29% | 9.0 |
| hybrid_rerank | 71.43% | 92.86% | 100.0% | 0.7938 | 67.86% | 89.29% | 1402.4 |
