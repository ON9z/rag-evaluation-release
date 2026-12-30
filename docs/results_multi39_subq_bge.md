# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 20.51% | 43.59% | 52.56% | 0.3078 | 0.0% | 0.0% | 0.7 |
| bm25 | 37.18% | 48.72% | 57.69% | 0.4267 | 0.0% | 0.0% | 13.2 |
| hybrid_rrf | 34.62% | 52.56% | 58.97% | 0.4234 | 0.0% | 0.0% | 13.8 |
| hybrid_rerank | 44.87% | 55.13% | 56.41% | 0.4849 | 0.0% | 0.0% | 7637.1 |
