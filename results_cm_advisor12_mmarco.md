# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 75.0% | 83.33% | 83.33% | 0.7778 | 58.33% | 75.0% | 1.2 |
| bm25 | 83.33% | 91.67% | 100.0% | 0.8889 | 83.33% | 91.67% | 24.3 |
| hybrid_rrf | 83.33% | 91.67% | 91.67% | 0.875 | 75.0% | 91.67% | 25.4 |
| hybrid_rerank | 91.67% | 100.0% | 100.0% | 0.9583 | 91.67% | 100.0% | 1461.3 |
