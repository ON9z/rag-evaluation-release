# Multi-evidence synthetic set (advisor-authored, synthetic, NOT human-blind)

| method | n | evidence_recall@5 | all_completeness@5 | any_hit@5 | evidence_recall@50 | all_completeness@50 | both_gold_docs@5 | top5_unique_docs | gold_quote_slots@5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 39 | 21.79% | 2.56% | 41.03% | 46.15% | 17.95% | 10.26% | 3.26 | 0.46 |
| bm25 | 39 | 80.77% | 64.1% | 97.44% | 92.31% | 84.62% | 64.1% | 3.62 | 1.72 |
| hybrid_rrf | 39 | 58.97% | 28.21% | 89.74% | 91.03% | 82.05% | 41.03% | 3.46 | 1.23 |
| hybrid_rerank | 39 | 47.44% | 5.13% | 89.74% | 91.03% | 82.05% | 5.13% | 3.13 | 0.97 |

| comparison | n | all-comp A/B | diff pp (95% CI) | McNemar p | BH q | recall A/B | recall diff pp (95% CI) |
|---|---:|---|---|---:|---:|---|---|
| hybrid_rerank vs hybrid_rrf | 39 | 5.13%/28.21% | -23.08 [-38.46,-7.69] | 0.0117 | 0.0117 | 47.44%/58.97% | -11.54 [-21.79,-1.28] |
| hybrid_rerank vs bm25 | 39 | 5.13%/64.1% | -58.97 [-74.36,-41.03] | 0.0 | 0.0 | 47.44%/80.77% | -33.33 [-41.03,-24.36] |
| bm25 vs dense | 39 | 64.1%/2.56% | +61.54 [+46.15,+76.92] | 0.0 | 0.0 | 80.77%/21.79% | +58.97 [+50.0,+67.95] |
| hybrid_rrf vs dense | 39 | 28.21%/2.56% | +25.64 [+12.82,+41.03] | 0.002 | 0.0027 | 58.97%/21.79% | +37.18 [+26.92,+47.44] |
