# Answer/citation pilot（8 multi-evidence queries；advisor generator；非人类 judge；synthetic diagnostic）

| arm | n | context_all_evidence | abstain | cites_any_unit | cites_all_units | unit_citation_recall | gold_evidence_citation_precision | invalid citations |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| oracle | 8 | 100.0% | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 0 |
| retrieved_bge_top5 | 8 | 50.0% | 25.0% | 87.5% | 50.0% | 68.75% | 72.92% | 0 |

## Per-query (retrieved)

| id | context_all | units cited | answer (truncated) | cited | abstain |
|---|---|---|---|---|---|
| M01 | True | [True, True] | 单位不一致时只能给候选集、不是计数，并须并列题面 n 与事实 n 两个分母。补跑四项后原判决“不足”维持，新增口径缺陷 D-6（主口径标准化/分位含截面前视）。 | [5030, 5782] | False |
| M02 | False | [False, True] | 计算面为唯一瓶颈；N3 的 b=0（无误杀题）。自检现 14 项全绿；曾因期望值误把 100 字子节当骨架，已改为 250 字。 | [275, 4294, 7006] | False |
| M03 | False | [False, True] | 12 行全对（12/12）可判定该轴无失败面；/mnt/workspace 保留数据，但不解决休眠与后台任务暂停，唤醒后须重新触发。 | [4941, 5988] | False |
| M04 | False | [False, True] | 上下文未说明可验证逻辑与软判断的权威分工；WorkBuddy 10 条均 CANDIDATE_FLAGGED、待人工复核，未签字不训练；i问财 58 条 cle | [39] | True |
| M05 | False | [False, False] | 上下文仅称 16 面中有 3 个“实测”面（另设计部分准入）；未见首层命中数，也未载新脚本两路模型标识与最大新增长度默认值。 | [7185, 7204] | True |
| M06 | True | [True, True] | 混合 OOD-dev 200 上 v4 为 0.99（dupont 0.95），无失误空间，故 v5 相对 v4 Δ≥0.05 的闸门结构上不可达。官方字段/分 | [288, 394] | False |
| M07 | True | [True, True] | 预注册检验老师推理轨迹在全剂量下能否把“执行”迁移给学生；此前仅 107 条，与模板 1803 条剂量不同属剂量混杂，不能外推。S1 两态均在有值⇒无切换价值； | [5289, 4623] | False |
| M08 | True | [True, True] | 未清口径是“注明前复权”、同节 raw close+as-of 因子与 PIT 口径表之间的文本链。行业分类无 PIT 会损害仍在生效的 sector 中性化闸 | [378, 6261] | False |
