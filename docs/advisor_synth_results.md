# Advisor-authored synthetic query set (12 items; synthetic, blind-to-retrieval, NOT human-blind)

| method | n | gold_doc_quote_chunk_hit@5 | doc_first_occ_hit@5 | keyword_in_top5 | top5_unique_docs | gold_slots@5 |
|---|---:|---:|---:|---:|---:|---:|
| dense | 12 | 75.0% | 83.33% | 75.0% | 2.33 | 1.0 |
| bm25 | 12 | 100.0% | 100.0% | 100.0% | 2.58 | 1.25 |
| hybrid_rrf | 12 | 91.67% | 100.0% | 91.67% | 2.42 | 1.17 |
| hybrid_rerank | 12 | 100.0% | 100.0% | 100.0% | 2.5 | 1.25 |

| comparison | n | A% | B% | diff pp | 95% CI | a_only/b_only | McNemar p | BH q |
|---|---:|---:|---:|---:|---|---|---:|---:|
| hybrid_rerank vs hybrid_rrf | 12 | 100.0% | 91.67% | +8.33 | [+0.0,+25.0] | 1/0 | 1.0 | 1.0 |
| hybrid_rerank vs bm25 | 12 | 100.0% | 100.0% | +0.0 | [+0.0,+0.0] | 0/0 | 1.0 | 1.0 |
| bm25 vs dense | 12 | 100.0% | 75.0% | +25.0 | [+0.0,+50.0] | 3/0 | 0.25 | 1.0 |
| hybrid_rrf vs dense | 12 | 91.67% | 75.0% | +16.67 | [+0.0,+41.67] | 2/0 | 0.5 | 1.0 |
