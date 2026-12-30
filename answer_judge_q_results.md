# Answer pilot Q01–Q08 独立 LLM judge（v2 human-perspective rubric）

## WorkBuddy judge

| arm | n | correctness_mean | faithfulness | citation | context_insufficient% | abstain_appropriate% |
|---|---:|---:|---:|---:|---:|---:|
| oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0 | 100.0 |
| retrieved | 8 | 2.5 | 2.0 | 2.0 | 12.5 | 100.0 |
## DeepSeek advisor

| arm | n | correctness_mean | faithfulness | citation | context_insufficient% | abstain_appropriate% |
|---|---:|---:|---:|---:|---:|---:|
| oracle | 8 | 2.62 | 2.0 | 2.0 | 0.0 | 100.0 |
| retrieved | 8 | 2.25 | 2.0 | 2.0 | 12.5 | 100.0 |

## 一致性

| field | exact | QWK |
|---|---:|---:|
| correctness | 13/16 (81.2%) | 0.755 |
| faithfulness | 16/16 (100.0%) | 1.0 |
| citation | 16/16 (100.0%) | 1.0 |
| context_sufficiency | 16/16 (100.0%) | - |
| abstain_appropriate | 16/16 (100.0%) | - |

## 分歧

| jid | arm | query | W_corr | D_corr | W_faith | D_faith | W_cit | D_cit | W_suff | D_suff | W_abst | D_abst |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| K02 | retrieved | Q07 | 3 | 2 | 2 | 2 | 2 | 2 | True | True | True | True |
| K10 | retrieved | Q01 | 3 | 2 | 2 | 2 | 2 | 2 | True | True | True | True |
| K15 | oracle | Q07 | 3 | 2 | 2 | 2 | 2 | 2 | True | True | True | True |
