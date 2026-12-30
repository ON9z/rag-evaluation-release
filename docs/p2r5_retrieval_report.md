# P2R-5 跨语言检索配置诊断（final24；探索性，非 confirmatory）

| arm | all_required_units@5 (x/24) | all@10 | candidate_all@50 (x/24) | unit_recall_micro@5 | any_unit@5 | doc_represented@5 |
|---|---:|---:|---:|---:|---:|---:|
| xl_dense_minilm | 0/24 = 0.0% | 16.67% | 14/24 = 58.33% | 22.92% | 45.83% | 33.33% |
| en_bm25_heading | 2/24 = 8.33% | 33.33% | 18/24 = 75.0% | 37.5% | 66.67% | 37.5% |
| xl_rrf | 4/24 = 16.67% | 37.5% | 19/24 = 79.17% | 45.83% | 75.0% | 54.17% |
| xl_rerank | 3/24 = 12.5% | 41.67% | 19/24 = 79.17% | 43.75% | 75.0% | 75.0% |

## Diagnostics

```json
{
 "xl_dense_minilm": {
  "all5_count": 0,
  "candidate_all50_count": 14,
  "unit_missing_by_50": 10,
  "unit_rank_miss_gt5": 27,
  "unit_covered_top5": 11,
  "bm25_nonempty_n": null,
  "actual_top50_len_min": 50,
  "actual_top50_len_max": 50
 },
 "en_bm25_heading": {
  "all5_count": 2,
  "candidate_all50_count": 18,
  "unit_missing_by_50": 6,
  "unit_rank_miss_gt5": 24,
  "unit_covered_top5": 18,
  "bm25_nonempty_n": 24,
  "actual_top50_len_min": 50,
  "actual_top50_len_max": 50
 },
 "xl_rrf": {
  "all5_count": 4,
  "candidate_all50_count": 19,
  "unit_missing_by_50": 5,
  "unit_rank_miss_gt5": 21,
  "unit_covered_top5": 22,
  "bm25_nonempty_n": null,
  "actual_top50_len_min": 50,
  "actual_top50_len_max": 50
 },
 "xl_rerank": {
  "all5_count": 3,
  "candidate_all50_count": 19,
  "unit_missing_by_50": 5,
  "unit_rank_miss_gt5": 22,
  "unit_covered_top5": 21,
  "bm25_nonempty_n": null,
  "actual_top50_len_min": 50,
  "actual_top50_len_max": 50
 },
 "meta": {
  "mini_max_seq": 256,
  "chunk_tokens_max": 189,
  "chunk_tokens_gt256": 0,
  "bm25_nonempty_n": 24,
  "bm25_index": "heading+text",
  "translation_sha": "8a25d7a4965cc5d57d9c5e90c48725a4d4371a66b5ec71b7f6bba625c5347e64"
 }
}
```
