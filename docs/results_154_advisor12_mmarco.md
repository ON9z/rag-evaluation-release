# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 75.0% | 83.33% | 91.67% | 0.787 | 58.33% | 75.0% | 0.7 |
| bm25 | 91.67% | 100.0% | 100.0% | 0.9444 | 91.67% | 100.0% | 10.8 |
| hybrid_rrf | 83.33% | 91.67% | 100.0% | 0.8869 | 75.0% | 91.67% | 11.5 |
| hybrid_rerank | 100.0% | 100.0% | 100.0% | 1.0 | 100.0% | 100.0% | 1453.8 |
