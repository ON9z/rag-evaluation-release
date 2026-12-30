# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 46.43% | 78.57% | 89.29% | 0.5969 | 42.86% | 64.29% | 0.6 |
| bm25 | 64.29% | 96.43% | 100.0% | 0.7661 | 46.43% | 67.86% | 4.6 |
| hybrid_rrf | 60.71% | 89.29% | 100.0% | 0.754 | 39.29% | 60.71% | 5.2 |
| hybrid_rerank | 67.86% | 96.43% | 100.0% | 0.7997 | 64.29% | 89.29% | 1340.1 |
