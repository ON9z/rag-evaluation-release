# Coverage-aware reranking heuristics（offline, top50 lists）

## results_multi39_bgererank.json

| method | n | all@5 | any@5 | unit_recall@5 | uniq_docs |
|---|---:|---:|---:|---:|---:|
| baseline_top5 | 39 | 71.79% | 97.44% | 84.62% | 3.38 |
| diverse2 | 39 | 71.79% | 97.44% | 84.62% | 3.38 |
| doc_diverse5 | 39 | 64.1% | 92.31% | 78.21% | 5.0 |
| mmr_lam0.7 | 39 | 71.79% | 97.44% | 84.62% | 3.67 |
| qcover_0.5 | 39 | 74.36% | 97.44% | 85.9% | 3.54 |
- diverse2 vs baseline all@5: diff +0.0pp CI [0.0, 0.0] ao/bo 0/0 p=1.0
- doc_diverse5 vs baseline all@5: diff -7.69pp CI [-20.51, 5.13] ao/bo 2/5 p=0.4531
- mmr_lam0.7 vs baseline all@5: diff +0.0pp CI [-7.69, 7.69] ao/bo 1/1 p=1.0
- qcover_0.5 vs baseline all@5: diff +2.56pp CI [0.0, 7.69] ao/bo 1/0 p=1.0

## results_multi39_mmarco.json

| method | n | all@5 | any@5 | unit_recall@5 | uniq_docs |
|---|---:|---:|---:|---:|---:|
| baseline_top5 | 39 | 5.13% | 89.74% | 47.44% | 3.13 |
| diverse2 | 39 | 7.69% | 89.74% | 48.72% | 3.26 |
| doc_diverse5 | 39 | 15.38% | 87.18% | 51.28% | 5.0 |
| mmr_lam0.7 | 39 | 7.69% | 89.74% | 48.72% | 3.36 |
| qcover_0.5 | 39 | 25.64% | 92.31% | 58.97% | 3.33 |
- diverse2 vs baseline all@5: diff +2.56pp CI [0.0, 7.69] ao/bo 1/0 p=1.0
- doc_diverse5 vs baseline all@5: diff +10.26pp CI [2.56, 20.51] ao/bo 4/0 p=0.125
- mmr_lam0.7 vs baseline all@5: diff +2.56pp CI [0.0, 7.69] ao/bo 1/0 p=1.0
- qcover_0.5 vs baseline all@5: diff +20.51pp CI [7.69, 33.33] ao/bo 8/0 p=0.0078

## results_multi21_bgererank.json

| method | n | all@5 | any@5 | unit_recall@5 | uniq_docs |
|---|---:|---:|---:|---:|---:|
| baseline_top5 | 21 | 71.43% | 95.24% | 83.33% | 3.57 |
| diverse2 | 21 | 71.43% | 95.24% | 83.33% | 3.57 |
| doc_diverse5 | 21 | 66.67% | 95.24% | 80.95% | 5.0 |
| mmr_lam0.7 | 21 | 76.19% | 95.24% | 85.71% | 3.86 |
| qcover_0.5 | 21 | 76.19% | 95.24% | 85.71% | 3.71 |
- diverse2 vs baseline all@5: diff +0.0pp CI [0.0, 0.0] ao/bo 0/0 p=1.0
- doc_diverse5 vs baseline all@5: diff -4.76pp CI [-19.05, 9.52] ao/bo 1/2 p=1.0
- mmr_lam0.7 vs baseline all@5: diff +4.76pp CI [0.0, 14.29] ao/bo 1/0 p=1.0
- qcover_0.5 vs baseline all@5: diff +4.76pp CI [0.0, 14.29] ao/bo 1/0 p=1.0

