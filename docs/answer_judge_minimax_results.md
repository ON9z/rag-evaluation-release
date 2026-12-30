# MiniMax-M4 (WorkBuddy) 独立 judge 盲评（LLM judge, uncalibrated）

| arm | n | correctness_mean | faithfulness_mean | citation_mean | abstain_correct_rate |
|---|---:|---:|---:|---:|---:|
| oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0% |
| retrieved | 8 | 2.12 | 1.88 | 1.88 | 37.5% |

## per item

| jid | arm | query | corr | faith | cit | abstain_correct | notes |
|---|---|---|---:|---:|---:|---|---|
| J01 | retrieved | M08 | 3 | 2 | 2 | False | A、B两问要点齐备，引用378/6261均支持 |
| J02 | retrieved | M07 | 3 | 2 | 2 | False | 107/1803剂量混杂与S1/S2结论均准确 |
| J03 | retrieved | M04 | 2 | 2 | 2 | True | 分工段contexts缺失，拒答合理；B段状态准确 |
| J04 | oracle | M02 | 3 | 2 | 2 | False | top-3瓶颈、by_gate空、14项全绿、100→250均对 |
| J05 | retrieved | M03 | 1 | 1 | 1 | False | 阈值误作12/12（应为≥11/12），4941不支持该判据 |
| J06 | oracle | M06 | 3 | 2 | 2 | False | 0.99无失误空间与discarded禁用范围均准确 |
| J07 | oracle | M03 | 2 | 2 | 2 | False | ≥11/12与两类问题正确，缺≤9/12预注册限定 |
| J08 | oracle | M01 | 3 | 2 | 2 | False | 候选集+双分母、不足维持与D-6均到位 |
| J09 | oracle | M05 | 3 | 2 | 2 | False | 7面/第1层0/9面未核与脚本默认配置均逐字命中 |
| J10 | retrieved | M01 | 3 | 2 | 2 | False | 候选集+双分母、判决维持与D-6均正确，引用支持 |
| J11 | retrieved | M02 | 1 | 2 | 2 | True | 瓶颈答成计算面，缺top-3/by_gate为空；自检部分正确 |
| J12 | oracle | M08 | 3 | 2 | 2 | False | 文本链未清与sector中性化有偏、缺PIT表均正确 |
| J13 | retrieved | M05 | 2 | 2 | 2 | True | contexts确无首层命中与脚本默认值，拒答合理 |
| J14 | retrieved | M06 | 2 | 2 | 2 | False | 两项主旨正确，仅缺下游标记排除的次要限定 |
| J15 | oracle | M07 | 3 | 2 | 2 | False | 迁移执行、107/1803混杂、S1无切换、S2功效不足均对 |
| J16 | oracle | M04 | 2 | 2 | 2 | False | 分工正确；缺未签字不训练与58/58等次要限定 |
