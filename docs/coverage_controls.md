# Coverage-aware selection controls（multi39，同一 top50 候选池）

## results_multi39_bgererank.json

- n=39; baseline all@5=71.79%, qcover α=.5 all@5=74.36%; oracle@5_from_top50 all@5=82.05%, unit_recall=91.03%; random5 all@5=0.69%, unit_recall=9.32%

| alpha | all@5 | unit_recall@5 |
|---:|---:|---:|
| 0 | 61.54% | 79.49% |
| 0.25 | 71.79% | 84.62% |
| 0.5 | 74.36% | 85.9% |
| 0.75 | 71.79% | 84.62% |
| 1.0 | 71.79% | 84.62% |

| method | base all@5 | qcover all@5 | diff pp | CI | ao/bo | p |
|---|---:|---:|---|---|---|---:|
| dense | 2.56 | 2.56 | +0.0 | [+0.0,+0.0] | 0/0 | 1.0 |
| bm25 | 64.1 | 71.79 | +7.69 | [+0.0,+17.95] | 3/0 | 0.25 |
| hybrid_rrf | 28.21 | 53.85 | +25.64 | [+12.82,+41.03] | 10/0 | 0.002 |
| hybrid_rerank | 71.79 | 74.36 | +2.56 | [+0.0,+7.69] | 1/0 | 1.0 |

## results_multi39_mmarco.json

- n=39; baseline all@5=5.13%, qcover α=.5 all@5=25.64%; oracle@5_from_top50 all@5=82.05%, unit_recall=91.03%; random5 all@5=0.64%, unit_recall=9.68%

| alpha | all@5 | unit_recall@5 |
|---:|---:|---:|
| 0 | 61.54% | 80.77% |
| 0.25 | 48.72% | 71.79% |
| 0.5 | 25.64% | 58.97% |
| 0.75 | 12.82% | 51.28% |
| 1.0 | 5.13% | 47.44% |

| method | base all@5 | qcover all@5 | diff pp | CI | ao/bo | p |
|---|---:|---:|---|---|---|---:|
| dense | 2.56 | 2.56 | +0.0 | [+0.0,+0.0] | 0/0 | 1.0 |
| bm25 | 64.1 | 71.79 | +7.69 | [+0.0,+17.95] | 3/0 | 0.25 |
| hybrid_rrf | 28.21 | 53.85 | +25.64 | [+12.82,+41.03] | 10/0 | 0.002 |
| hybrid_rerank | 5.13 | 25.64 | +20.51 | [+7.69,+33.33] | 8/0 | 0.0078 |

## results_multi21_bgererank.json

- n=21; baseline all@5=71.43%, qcover α=.5 all@5=76.19%; oracle@5_from_top50 all@5=80.95%, unit_recall=90.48%; random5 all@5=0.71%, unit_recall=9.1%

| alpha | all@5 | unit_recall@5 |
|---:|---:|---:|
| 0 | 57.14% | 78.57% |
| 0.25 | 71.43% | 83.33% |
| 0.5 | 76.19% | 85.71% |
| 0.75 | 71.43% | 83.33% |
| 1.0 | 71.43% | 83.33% |

| method | base all@5 | qcover all@5 | diff pp | CI | ao/bo | p |
|---|---:|---:|---|---|---|---:|
| dense | 0.0 | 0.0 | +0.0 | [+0.0,+0.0] | 0/0 | 1.0 |
| bm25 | 66.67 | 71.43 | +4.76 | [+0.0,+14.29] | 1/0 | 1.0 |
| hybrid_rrf | 19.05 | 47.62 | +28.57 | [+9.52,+47.62] | 6/0 | 0.0312 |
| hybrid_rerank | 71.43 | 76.19 | +4.76 | [+0.0,+14.29] | 1/0 | 1.0 |

