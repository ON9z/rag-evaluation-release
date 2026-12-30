# Judge v2 (人类视角 rubric)：MiniMax-M4 vs DeepSeek advisor（16 条盲评）

## MiniMax-M4 (WorkBuddy)

| arm | n | correctness_mean | faithfulness_mean | citation_mean | context_insufficient_rate | abstain_appropriate_rate |
|---|---:|---:|---:|---:|---:|---:|
| oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0% | 100.0% |
| retrieved | 8 | 1.88 | 1.75 | 1.75 | 50.0% | 75.0% |
## DeepSeek advisor

| arm | n | correctness_mean | faithfulness_mean | citation_mean | context_insufficient_rate | abstain_appropriate_rate |
|---|---:|---:|---:|---:|---:|---:|
| oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0% | 100.0% |
| retrieved | 8 | 1.75 | 1.88 | 1.88 | 50.0% | 75.0% |

## 双 judge 一致性（v2 同一 rubric）

| field | exact agreement | QWK |
|---|---:|---:|
| correctness | 15/16 (93.8%) | 0.967 |
| faithfulness | 15/16 (93.8%) | 0.636 |
| citation | 15/16 (93.8%) | 0.636 |
| context_sufficiency | 16/16 (100.0%) | - |
| abstain_appropriate | 16/16 (100.0%) | - |

## 分歧项

| jid | arm | query | mm_corr | ds_corr | mm_suff | ds_suff | mm_abst | ds_abst | notes_mm | notes_ds |
|---|---|---|---:|---:|---|---|---|---|---|---|
| J11 | retrieved | M02 | 1 | 1 | False | False | False | False | A答错（应为top-3上限、by_gate空），误用他处结论；B自检14项与100→250正确；A证 | 自检部分正确；误答计算面/N3，缺top-3限制与空计数 |
| J14 | retrieved | M06 | 3 | 2 | True | True | True | True | 0.99无失误空间致Δ≥0.05不可达、tool_call_log标discarded及四项禁用全覆 | 主要事实齐全；漏述下游标记排除其次要限定 |
