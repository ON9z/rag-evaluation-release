# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 41.67% | 58.33% | 58.33% | 0.4861 | 25.0% | 41.67% | 1.6 |
| bm25 | 58.33% | 75.0% | 83.33% | 0.6438 | 33.33% | 58.33% | 10.2 |
| hybrid_rrf | 58.33% | 83.33% | 83.33% | 0.6458 | 50.0% | 66.67% | 11.9 |
| hybrid_rerank | 66.67% | 83.33% | 83.33% | 0.725 | 58.33% | 75.0% | 1511.2 |
