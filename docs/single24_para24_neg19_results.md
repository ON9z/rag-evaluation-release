# Expanded single24 / paraphrase24 / designed-negative19 (synthetic LLM, human_certified=false)

## Single24 (v2_77, mmarco)

| method | n | hit@5 | hit@50 | unique_docs | gold_slots |
|---|---:|---:|---:|---:|---:|
| dense | 24 | 54.17% | 79.17% | 2.83 | 0.67 |
| bm25 | 24 | 91.67% | 100.0% | 3.04 | 1.08 |
| hybrid_rrf | 24 | 87.5% | 100.0% | 2.71 | 1.0 |
| hybrid_rerank | 24 | 100.0% | 100.0% | 2.83 | 1.12 |

## Paraphrase24 vs Single24（paired，hit@5）

| method | para% | single% | diff pp | 95% CI | para_only/single_only | McNemar p |
|---|---:|---:|---:|---|---|---:|
| dense | 33.33% | 54.17% | -20.83 | [-37.5,-4.17] | 0/5 | 0.0625 |
| bm25 | 70.83% | 91.67% | -20.83 | [-41.67,+0.0] | 1/6 | 0.125 |
| hybrid_rrf | 70.83% | 87.5% | -16.67 | [-37.5,+4.17] | 1/5 | 0.2188 |
| hybrid_rerank | 79.17% | 100.0% | -20.83 | [-37.5,-8.33] | 0/5 | 0.0625 |

| method | n | para hit@5 | para hit@50 | unique_docs | gold_slots |
|---|---:|---:|---:|---:|---:|
| dense | 24 | 33.33% | 54.17% | 2.88 | 0.38 |
| bm25 | 24 | 70.83% | 87.5% | 3.0 | 0.79 |
| hybrid_rrf | 24 | 70.83% | 83.33% | 3.17 | 0.75 |
| hybrid_rerank | 24 | 79.17% | 83.33% | 2.71 | 0.88 |

## Designed negatives19（9 old +10 new valid；altered_detail corpus-absent）

| method | n | orig_doc_in_top5 | altered_detail_in_top5 | unique_docs |
|---|---:|---:|---:|---:|
| dense | 19 | 47.37% | 0.0% | 3.05 |
| bm25 | 19 | 84.21% | 0.0% | 3.05 |
| hybrid_rrf | 19 | 68.42% | 0.0% | 3.42 |
| hybrid_rerank | 19 | 84.21% | 0.0% | 2.89 |
