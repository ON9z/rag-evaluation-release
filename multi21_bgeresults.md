# Multi-evidence synthetic set (advisor-authored, synthetic, NOT human-blind)

| method | n | evidence_recall@5 | all_completeness@5 | any_hit@5 | evidence_recall@50 | all_completeness@50 | both_gold_docs@5 | top5_unique_docs | gold_quote_slots@5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 21 | 16.67% | 0.0% | 33.33% | 35.71% | 14.29% | 4.76% | 3.38 | 0.38 |
| bm25 | 21 | 80.95% | 66.67% | 95.24% | 90.48% | 80.95% | 66.67% | 3.95 | 1.71 |
| hybrid_rrf | 21 | 50.0% | 19.05% | 80.95% | 90.48% | 80.95% | 33.33% | 3.62 | 1.1 |
| hybrid_rerank | 21 | 83.33% | 71.43% | 95.24% | 90.48% | 80.95% | 71.43% | 3.57 | 1.76 |

| comparison | n | all-comp A/B | diff pp (95% CI) | McNemar p | BH q | recall A/B | recall diff pp (95% CI) |
|---|---:|---|---|---:|---:|---|---|
| hybrid_rerank vs hybrid_rrf | 21 | 71.43%/19.05% | +52.38 [+28.57,+71.43] | 0.001 | 0.002 | 83.33%/50.0% | +33.33 [+19.05,+50.0] |
| hybrid_rerank vs bm25 | 21 | 71.43%/66.67% | +4.76 [-9.52,+19.05] | 1.0 | 1.0 | 83.33%/80.95% | +2.38 [-4.76,+9.52] |
| bm25 vs dense | 21 | 66.67%/0.0% | +66.67 [+47.62,+85.71] | 0.0001 | 0.0004 | 80.95%/16.67% | +64.29 [+52.38,+76.19] |
| hybrid_rrf vs dense | 21 | 19.05%/0.0% | +19.05 [+4.76,+38.1] | 0.125 | 0.1667 | 50.0%/16.67% | +33.33 [+21.43,+45.24] |
