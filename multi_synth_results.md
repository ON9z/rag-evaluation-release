# Multi-evidence synthetic set (8 pairs; advisor-authored, synthetic, NOT human-blind)

| method | n | evidence_recall@5 | all_completeness@5 | any_hit@5 | evidence_recall@50 | all_completeness@50 | both_gold_docs@5 | top5_unique_docs | gold_quote_slots@5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 8 | 12.5% | 0.0% | 25.0% | 25.0% | 0.0% | 12.5% | 3.88 | 0.25 |
| bm25 | 8 | 68.75% | 50.0% | 87.5% | 81.25% | 62.5% | 50.0% | 4.0 | 1.38 |
| hybrid_rrf | 8 | 37.5% | 0.0% | 75.0% | 81.25% | 62.5% | 12.5% | 3.12 | 0.75 |
| hybrid_rerank | 8 | 31.25% | 0.0% | 62.5% | 81.25% | 62.5% | 0.0% | 3.12 | 0.62 |

| comparison | n | all-comp A/B | diff pp (95% CI) | McNemar p | BH q | recall A/B | recall diff pp (95% CI) |
|---|---:|---|---|---:|---:|---|---|
| hybrid_rerank vs hybrid_rrf | 8 | 0.0%/0.0% | +0.0 [+0.0,+0.0] | 1.0 | 1.0 | 31.25%/37.5% | -6.25 [-25.0,+12.5] |
| hybrid_rerank vs bm25 | 8 | 0.0%/50.0% | -50.0 [-87.5,-12.5] | 0.125 | 0.25 | 31.25%/68.75% | -37.5 [-50.0,-18.75] |
| bm25 vs dense | 8 | 50.0%/0.0% | +50.0 [+12.5,+87.5] | 0.125 | 0.25 | 68.75%/12.5% | +56.25 [+37.5,+75.0] |
| hybrid_rrf vs dense | 8 | 0.0%/0.0% | +0.0 [+0.0,+0.0] | 1.0 | 1.0 | 37.5%/12.5% | +25.0 [+6.25,+43.75] |
