# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 50.0% | 66.67% | 66.67% | 0.5639 | 0.0% | 0.0% | 0.7 |
| bm25 | 45.83% | 75.0% | 79.17% | 0.5851 | 0.0% | 0.0% | 7.7 |
| hybrid_rrf | 54.17% | 79.17% | 79.17% | 0.6437 | 0.0% | 0.0% | 8.4 |
| hybrid_rerank | 70.83% | 75.0% | 79.17% | 0.7361 | 0.0% | 0.0% | 4641.8 |
