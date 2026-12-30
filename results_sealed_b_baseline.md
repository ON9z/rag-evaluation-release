# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 28.33% | 53.33% | 68.33% | 0.3896 | 18.33% | 29.17% | 0.7 |
| bm25 | 45.0% | 90.83% | 98.33% | 0.6585 | 39.17% | 70.83% | 24.5 |
| hybrid_rrf | 35.0% | 83.33% | 98.33% | 0.5528 | 25.83% | 56.67% | 25.2 |
| hybrid_rerank | 50.83% | 95.83% | 98.33% | 0.7145 | 44.17% | 76.67% | 704.0 |
