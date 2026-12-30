# WorkBuddy (Hy4 flash) 独立 judge 盲评（LLM judge, uncalibrated）

| arm | n | correctness_mean | faithfulness_mean | citation_mean | abstain_correct_rate |
|---|---:|---:|---:|---:|---:|
| oracle | 8 | 2.75 | 2.0 | 2.0 | 0.0% |
| retrieved | 8 | 2.38 | 1.88 | 1.75 | 50.0% |

## per item

| jid | arm | query | corr | faith | cit | abstain_correct | notes |
|---|---|---|---:|---:|---:|---|---|
| J01 | retrieved | M08 | 3 | 2 | 2 | False | A、B两问均准确覆盖，378与6261直接支持。 |
| J02 | retrieved | M07 | 3 | 2 | 2 | False | 迁移目标、剂量混杂、S1/S2结论完整且引用对应。 |
| J03 | retrieved | M04 | 3 | 2 | 2 | True | 上下文确缺硬软分工，仅对可答部分作答，39支持B。 |
| J04 | oracle | M02 | 3 | 2 | 2 | False | 瓶颈、空计数、14项全绿及100→250均正确，略省细节。 |
| J05 | retrieved | M03 | 1 | 1 | 1 | True | 误把实测12/12当阈值，上下文无≥11/12判据；B正确。 |
| J06 | oracle | M06 | 3 | 2 | 2 | False | 0.99致Δ≥0.05不可达及工具值留痕禁用均准确。 |
| J07 | oracle | M03 | 3 | 2 | 2 | False | ≥11/12阈值与休眠、后台暂停及唤醒重触发均正确。 |
| J08 | oracle | M01 | 3 | 2 | 2 | False | 候选集、双分母、维持不足及D-6全部准确有据。 |
| J09 | oracle | M05 | 3 | 2 | 2 | False | 7155、116完整覆盖已量7面/首层0命中及A/B标识与max_new=3000。 |
| J10 | retrieved | M01 | 3 | 2 | 2 | False | 5030、5782覆盖候选集与双分母，及判决不足维持、新增D-6。 |
| J11 | retrieved | M02 | 1 | 2 | 1 | True | 自检部分正确；前半误用计算面/N3代答，上下文缺by_gate空与top-3=67。 |
| J12 | oracle | M08 | 3 | 2 | 2 | False | 378、6261逐项覆盖文本链未清与sector中性化有偏、缺申万PIT表。 |
| J13 | retrieved | M05 | 3 | 2 | 2 | True | 所给上下文确无7面/0命中及脚本默认配置，拒答成立。 |
| J14 | retrieved | M06 | 2 | 2 | 2 | False | 核心正确，遗漏允许追溯调用及下游标排除等次要限定。 |
| J15 | oracle | M07 | 2 | 2 | 2 | False | 结论正确，缺S2事件12~17低于15/20及不等于基差无影响的限定。 |
| J16 | oracle | M04 | 2 | 2 | 2 | False | 分工与状态正确，漏未签字不训练及clean/audit 58/58限定。 |

## per-query paired (oracle vs retrieved)

| query | corr_oracle | corr_retrieved | faith_oracle | faith_retrieved | cit_oracle | cit_retrieved |
|---|---:|---:|---:|---:|---:|---:|
| M01 | 3 | 3 | 2 | 2 | 2 | 2 |
| M02 | 3 | 1 | 2 | 2 | 2 | 1 |
| M03 | 3 | 1 | 2 | 1 | 2 | 1 |
| M04 | 2 | 3 | 2 | 2 | 2 | 2 |
| M05 | 3 | 3 | 2 | 2 | 2 | 2 |
| M06 | 3 | 2 | 2 | 2 | 2 | 2 |
| M07 | 2 | 3 | 2 | 2 | 2 | 2 |
| M08 | 3 | 3 | 2 | 2 | 2 | 2 |
