# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 75.0% | 83.33% | 91.67% | 0.7897 | 58.33% | 75.0% | 0.8 |
| bm25 | 91.67% | 100.0% | 100.0% | 0.9583 | 91.67% | 100.0% | 8.7 |
| hybrid_rrf | 83.33% | 100.0% | 100.0% | 0.8917 | 75.0% | 91.67% | 9.5 |
| hybrid_rerank | 100.0% | 100.0% | 100.0% | 1.0 | 100.0% | 100.0% | 1483.0 |
