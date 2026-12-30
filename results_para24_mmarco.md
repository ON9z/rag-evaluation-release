# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 29.17% | 62.5% | 70.83% | 0.4244 | 16.67% | 33.33% | 0.7 |
| bm25 | 70.83% | 79.17% | 87.5% | 0.7455 | 54.17% | 70.83% | 12.1 |
| hybrid_rrf | 50.0% | 87.5% | 87.5% | 0.6069 | 41.67% | 70.83% | 12.7 |
| hybrid_rerank | 75.0% | 91.67% | 91.67% | 0.8208 | 66.67% | 79.17% | 1497.3 |
