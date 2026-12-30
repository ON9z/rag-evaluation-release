# P2R-4 检索 pilot 结果（final24；探索性，非 confirmatory）

| method | all_required_units@5 | all@10 | unit_recall_micro@5 | unit_recall_macro@5 | any_unit@5 | doc_represented@5 | candidate_all@50 | candidate_recall_micro@50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 4.17% | 4.17% | 18.75% | 18.75% | 33.33% | 12.5% | 16.67% | 37.5% |
| bm25 | 4.17% | 8.33% | 10.42% | 10.42% | 16.67% | 16.67% | 8.33% | 14.58% |
| hybrid_rrf | 8.33% | 12.5% | 20.83% | 20.83% | 33.33% | 12.5% | 16.67% | 39.58% |
| hybrid_rerank | 4.17% | 12.5% | 27.08% | 27.08% | 50.0% | 33.33% | 16.67% | 39.58% |

## 逐条（hybrid_rerank）

| pid | top5 all | top5 unit ranks | top50 all |
|---|---:|---|---:|
| RP02 | 0 | [None, 1] | 0 |
| RP03 | 0 | [None, None] | 0 |
| RP04 | 0 | [1, None] | 0 |
| RP05 | 1 | [3, 2] | 1 |
| RP06 | 0 | [None, None] | 0 |
| RP07 | 0 | [1, None] | 0 |
| RP08 | 0 | [None, None] | 0 |
| RP09 | 0 | [8, 4] | 1 |
| RP13 | 0 | [None, None] | 0 |
| RP14 | 0 | [1, 42] | 1 |
| RP16 | 0 | [None, 1] | 0 |
| RP17 | 0 | [None, None] | 0 |
| RP18 | 0 | [2, None] | 0 |
| RP19 | 0 | [None, 3] | 0 |
| RP20 | 0 | [None, None] | 0 |
| RP25 | 0 | [None, 30] | 0 |
| RP26 | 0 | [None, None] | 0 |
| RP27 | 0 | [1, None] | 0 |
| RP28 | 0 | [None, None] | 0 |
| RP29 | 0 | [None, 8] | 0 |
| RP31 | 0 | [12, None] | 0 |
| RP32 | 0 | [None, None] | 0 |
| RP34 | 0 | [3, 6] | 1 |
| RP35 | 0 | [3, None] | 0 |
