# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 41.67% | 58.33% | 58.33% | 0.4861 | 25.0% | 41.67% | 0.7 |
| bm25 | 41.67% | 66.67% | 83.33% | 0.5063 | 33.33% | 50.0% | 12.3 |
| hybrid_rrf | 50.0% | 58.33% | 83.33% | 0.5514 | 41.67% | 50.0% | 13.0 |
| hybrid_rerank | 75.0% | 75.0% | 83.33% | 0.7639 | 66.67% | 75.0% | 1470.0 |
