# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 33.33% | 58.33% | 58.33% | 0.4375 | 25.0% | 41.67% | 1.1 |
| bm25 | 33.33% | 58.33% | 75.0% | 0.4406 | 25.0% | 50.0% | 23.9 |
| hybrid_rrf | 50.0% | 58.33% | 66.67% | 0.5271 | 50.0% | 50.0% | 24.9 |
| hybrid_rerank | 75.0% | 75.0% | 75.0% | 0.75 | 66.67% | 75.0% | 1464.8 |
