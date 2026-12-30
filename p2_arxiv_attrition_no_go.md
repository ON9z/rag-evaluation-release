# P2 arXiv 外部预注册：attrition 停止与 No-Go 报告（2026-12-25）

> 依从 `p2_arxiv_prereg.md` 与 `advisor_reply_p2_arxiv_attrition.md`：**P2 confirmatory = No-Go（协议触发）**。这是“预注册停止规则被违反/未达 valid 目标”的 No-Go，不是效应阴性/无效应。

## 1. 锁定资产与作者执行
- Pair list 锁定：`arxiv_source_pairs_560.json`（560 candidate pairs、seed 20261224、doc cap4、pair sha `4a00c63...`）；corpus `rag_p2_arxiv_bge.db`（330 docs/1524 chunks/330 families；pre-reg hash 锁定）；pair list 不可补/改。
- Author：DeepSeek API `deepseek-v4-flash`，模板 `sealed_b_author_prompt_template.md` sha `0752b1...`；560 pairs 分 40 批（每批14）全部返回；因模板示例 pid B001 与源 AR pids 不一致，需按 source quote 内容对齐（不靠生成 pid），重新映射后严格按预注册验收入库。
- 验证结果：**valid 470 / 560（83.93%）；invalid 90 / 560 = 16.07%**（分母=全部锁定尝试 560；不是 90/470=19.15%）。
  - invalid 分解：**unusable 77**、label 5、no_source_pair_match 4、len2 1、len1 1、lcs 1；共90。
  - 预注册停止规则：valid≥480（560→480，invalid≤80=14.29% 绝对门槛）才可进入 P2 主分析；**invalid 90>80 / valid470<480 → 直接触发停止，不得补样/改 pair/改阈值/静默用470替代480**。
- 独立语义 judge（旧答案泄漏）：Hy4.1 flash（WorkBuddy，异于 author DeepSeek）对 65 sample（含3个旧13gram阳性 B015/B084/B113 与 B088）盲评：**65/65 Not（Full0/Partial0）**；仍然只是 LLM screening，不是 human κ。语义 screening 通过**不能抵消 attrition No-Go**。

## 2. 定义/分母订正（本轮审计）
- `n=480` 是 **valid 最低目标**，不是总样本；计划 pairs=560，valid470 差 10。
- invalid 分母应为全部锁定尝试 **560**：90/560=**16.07%**；不是 90/470=19.15%。
- `invalid≤80` 是**绝对数门槛**（80/560=14.29%），不是 15%（15%×560=84 与≤80冲突，须写绝对数）。
- `power`：n=360 ICC .20 近似 simulation .738；n=480 ICC .20 近似 .868；**n=470 的 .86 仅是事后敏感性近似，需正式模拟，不能称 protocol-powered**；n=470 不得替代 n=480。
- 预注册中的 pair/source/chunk 映射：pair chunk_id 为 DB 1-based id，作者按 quote 内容映射；模板示例 pid 不应被当作输出 pid；已在 validator 记录 `model_pid` vs source pair id，避免错配。

## 3. 结论与合规处理
- **P2 confirmatory status = No-Go（协议停止）**；P2 主结果不报告/不使用 valid470 作为主检验；不得称 powered/repowered/成功、不得用独立 judge screening 抵消 attrition。
- 若继续 C_top10 vs RR_top10 只能作为 **post-No-Go exploratory / method signal** 放 appendix（预先标注 underpowered/attrition-limited、非确认、不能作推断性主结论）；更干净做法为停止 P2，不把470写成 P2 结果。本报告选择**停止 confirmatory P2**；不启动 decomp/检索主实验。
- 可写：预注册、attrition 分母/原因、valid470<480/invalid90>80 触发停止、独立 judge screening 65/65 Not、power 敏感性近似、方法学教训、负结果/可行性报告。
- 不可写：P2 confirmatory pass/powered；470=480；90/470=19.15% 替代分母；独立 judge 通过即 confirmatory；停因为“RAG无效/无效应/等价”；用470替代主结果；改阈值/补样/换 pair；称 human-verified/leakage-free。

## 4. 文件
- 作者输出：`p2_arxiv_author_prompt_manifest.json`、`p2_arxiv_author_reply_1..40.md`、`parse_p2_arxiv_author.py`、`p2_arxiv_author_validation.json`、`p2_arxiv_queries.jsonl`（470 valid 仅供审计/不用于主分析）
- 语义审计：`arxiv_independent_judge_mapping.json`、`arxiv_independent_prompt_1..9.md`、`arxiv_independent_reply_1..9.md`+retry、`arxiv_independent_audit_results.json`（65/65 Not）
- 预注册/哈希：`p2_arxiv_prereg.md`、`p2_arxiv_prereg_hashes.json`、`arxiv_source_pairs_560.json`、`arxiv_source_pairs_560_meta.json`
- 顾问：`advisor_reply_p2_arxiv_attrition.md`
