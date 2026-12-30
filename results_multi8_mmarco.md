# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 12.5% | 50.0% | 50.0% | 0.2604 | 12.5% | 25.0% | 0.8 |
| bm25 | 25.0% | 50.0% | 50.0% | 0.375 | 25.0% | 50.0% | 19.4 |
| hybrid_rrf | 25.0% | 37.5% | 75.0% | 0.3345 | 25.0% | 25.0% | 20.2 |
| hybrid_rerank | 75.0% | 87.5% | 87.5% | 0.7917 | 50.0% | 62.5% | 1727.2 |
