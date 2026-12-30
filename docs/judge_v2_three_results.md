# Judge v2 三 judge 对照：Hy4 flash / MiniMax-M4 / DeepSeek（16 条盲评）

| judge | arm | n | correctness_mean | faithfulness_mean | citation_mean | context_insufficient% | abstain_appropriate% |
|---|---|---:|---:|---:|---:|---:|---:|
| Hy4 flash | oracle | 8 | 2.38 | 2.0 | 2.0 | 0.0 | 100.0 |
| Hy4 flash | retrieved | 8 | 1.75 | 1.88 | 1.88 | 50.0 | 75.0 |
| MiniMax-M4 | oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0 | 100.0 |
| MiniMax-M4 | retrieved | 8 | 1.88 | 1.75 | 1.75 | 50.0 | 75.0 |
| DeepSeek | oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0 | 100.0 |
| DeepSeek | retrieved | 8 | 1.75 | 1.88 | 1.88 | 50.0 | 75.0 |

## 一致性（v2 同一 rubric）

| 对照 | correctness exact | correctness QWK | faithfulness exact | citation exact | context_suff exact | abstain_appropriate exact |
|---|---:|---:|---:|---:|---:|---:|
| Hy4 vs DeepSeek | 13/16 (81.2%) | 0.895 | 16/16 | 16/16 | 16/16 | 16/16 |
| MiniMax vs DeepSeek | 15/16 (93.8%) | 0.967 | 15/16 | 15/16 | 16/16 | 16/16 |
| Hy4 vs MiniMax | 12/16 (75.0%) | 0.864 | 15/16 | 15/16 | 16/16 | 16/16 |

## 分歧（Hy4 vs DeepSeek / MiniMax vs DeepSeek）

| jid | arm | query | H_corr | M_corr | D_corr | H_faith | M_faith | D_faith | H_cit | M_cit | D_cit | H_suff | M_suff | D_suff | H_abst | M_abst | D_abst |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
