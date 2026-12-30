# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 37.5% | 79.17% | 91.67% | 0.5528 | 29.17% | 54.17% | 0.7 |
| bm25 | 87.5% | 95.83% | 100.0% | 0.9149 | 79.17% | 91.67% | 10.9 |
| hybrid_rrf | 66.67% | 100.0% | 100.0% | 0.7861 | 62.5% | 87.5% | 11.6 |
| hybrid_rerank | 91.67% | 100.0% | 100.0% | 0.9514 | 91.67% | 100.0% | 4927.9 |
