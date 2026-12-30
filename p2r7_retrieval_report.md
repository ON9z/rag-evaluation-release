# P2R-7 比较型分解检索诊断（P2R-6B bank；探索性，非 confirmatory）

| arm | all_required_units@5 | all@10 | candidate_all@50 | candidate_unit_recall@50 | any_unit@5 | doc_represented@5 |
|---|---:|---:|---:|---:|---:|---:|
| D_B50 | 11/24 | 18/24 | 23/24 | 97.92% | 22/24 | 18/24 |
| D_B100 | 11/24 | 18/24 | 23/24 | 97.92% | 22/24 | 17/24 |
| A2_decomp | 12/24 | 17/24 | 21/24 | 93.75% | 22/24 | 21/24 |
| A2_swap_sensitivity | 14/24 | 19/24 | 23/24 | 97.92% | 22/24 | 21/24 |

## Paired

```json
{
 "A2_minus_D100_all5": {
  "delta_sum": 1,
  "gained": 3,
  "lost": 2,
  "tie": 19,
  "per_item": [
   1,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   1,
   1,
   0,
   0,
   -1,
   -1,
   0,
   0,
   0,
   0
  ]
 },
 "A2_minus_D50_all5": {
  "delta_sum": 1,
  "gained": 3,
  "lost": 2,
  "tie": 19,
  "per_item": [
   1,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   1,
   1,
   0,
   0,
   -1,
   -1,
   0,
   0,
   0,
   0
  ]
 },
 "union_all100_n": 24
}
```

## Meta

```json
{
 "bank": "p2r6b_bank.json",
 "n_bank": 24,
 "units": 48,
 "D_dup_sanity": true,
 "reproduction_mismatch": [],
 "neg_1based_matches": 0,
 "fallback_n": 0,
 "primary_contrast": "A2 all_required_units@5 vs D_B100 all_required_units@5;B=100 (matched raw budget 200; query-side 2x disclosed)"
}
```
