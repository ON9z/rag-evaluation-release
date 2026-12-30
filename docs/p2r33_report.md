# P2R-33 报告：本地 Qwen2.5-3B-Instruct 第三家族粗判探针（post-hoc；2026-12-30）

> 标签：`local_qwen3b_third_family_coarse_judge_probe`；`exploratory_only`；`post_hoc=true`；`blind_to_trigger_evidence=false`；`confirmatory_supported=0`。
> 预注册 `p2r33_prereg.md`；preflight/`p2r33_manifest_pre.json` 先行；顾问 `advisor_reply_p2r33.md`；运行前审计 `worker_p2r33_design_audit.md`、`worker_p2r33_stats_audit.md`。无 p/CI/bootstrap。

## 1. 设计
- 第三家族：本地缓存 Qwen2.5-3B-Instruct（snapshot `aa8e7253…`，config `eed00b17…`、index `bc8aaa0c…`、tokenizer `c0382117…`、weights `67347b23…`/`a40d941d…`）；**fp16**（探针加载 6.17 GB；非量化）、cuda、batch=1、do_sample=False 贪心、max_new_tokens=4；离线。
- 210 项，三数据集分开：P2R-21（120 项=24 pid×5 臂）、P2R-23C（40 项=8 pid×5）、P2R-25（50 项=10 pid×5）；item 取各 judge prompt 的 `jid/question/gold_answer/context/candidate_answer` 原样、顺序不变；jid 映射用各自 jid map。`context=[]` 保持空；不再截断；token 数 min 297 / median 770 / max 1016（<32768）。
- Prompt 冻结：system 仅要求单数字；user 为 context-aware 0/1/2 定义（2=覆盖两侧核心结论与关键差异/关系，允许 context 支持且不矛盾细节；1=一侧/漏关键限定/少量无依据附加但方向未错；0=方向错误、与 gold/context 矛盾、编造 both 不支持事实、拒答/空白）+ question/gold/context/candidate +“只输出一个数字：”；无 JSON 示例/无锚向 2。
- 解析：`strip()` 后整匹配 `^[012]$` 才计入可解析；保存 raw；NA 不插补；可解析率分集及总均须 ≥90%。
- 角色：Qwen 3B 为独立于 DeepSeek/Hy4.1 的第三模型家族（非 gold/generator 家族），但 3B 规模弱；单次运行（无重测）；只输出粗分 0/1/2，无 8 字段；非 human；post-hoc。

## 2. 结果（exact counts；三数据集分开；无 p/CI/bootstrap）
### 2.1 可解析率 / 原始计数
- P2R-21：120/120 可解析（100%），raw 0/1/2 = 16/84/20；P2R-23C：40/40（raw 7/26/7）；P2R-25：50/50（raw 10/32/8）；总计 210/210（100%）。
### 2.2 Qwen 与 D1/H1 run1 一致性（仅有效完整对；n=数据集项数）
| 数据集 | 对比 | exact | adjacent | direction(2 vs <2) | direction(≥1) | QWK 二次 | 线性 | 无权 | marg（行 vs 列） |
|---|---|---|---|---|---|---|---|---|---|
| P2R-21 (120) | Qwen vs D1 | 61/120 50.83% | 97.50% | 56.67% | 91.67% | 0.4138 | 0.3319 | 0.2734 | 16/84/20 vs 12/36/72 |
| | Qwen vs H1 | 62/120 51.67% | 98.33% | 60.00% | 90.00% | 0.4406 | 0.3450 | 0.2768 | 16/84/20 vs 14/38/68 |
| | D1 vs H1 | 109/120 90.83% | 99.17% | 93.33% | 96.67% | 0.8750 | 0.8529 | 0.8343 | — |
| P2R-23C (40) | Qwen vs D1 | 22/40 55.00% | 97.50% | 57.50% | 95.00% | 0.5116 | 0.4216 | 0.3519 | 7/26/7 vs 5/11/24 |
| | Qwen vs H1 | 24/40 60.00% | 97.50% | 65.00% | 92.50% | 0.5366 | 0.4612 | 0.4035 | 7/26/7 vs 6/13/21 |
| | D1 vs H1 | 36/40 90.00% | 100% | 92.50% | 97.50% | 0.9042 | 0.8635 | 0.8267 | — |
| P2R-25 (50) | Qwen vs D1 | 25/50 50.00% | 100% | 64.00% | 86.00% | 0.5240 | 0.3731 | 0.2551 | 10/32/8 vs 7/17/26 |
| | Qwen vs H1 | 30/50 60.00% | 98.00% | 70.00% | 88.00% | 0.5418 | 0.4537 | 0.3857 | 10/32/8 vs 8/19/23 |
| | D1 vs H1 | 44/50 88.00% | 100% | 90.00% | 98.00% | 0.8859 | 0.8414 | 0.8030 | — |
- Qwen 的边际严重压缩到 score 1（如 P2R-21 16/84/20；D1 12/36/72、H1 14/38/68）；Qwen 与两强 judge 的 exact 仅 50–60%，QWK 0.41–0.54；强 judge 互比 exact 88–91%、QWK 0.875–0.904（描述性并列）。
### 2.3 Qwen 下各臂 score2 / mean（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）
- P2R-21：score2 0/6/5/6/3；mean 0.50/1.167/1.125/1.250/1.125。
- P2R-23C：score2 0/2/2/1/2；mean 0.375/1.00/1.25/1.125/1.25。
- P2R-25：score2 0/1/3/2/2；mean 0.50/0.90/1.10/1.10/1.20。
- Qwen 下 ORACLE2 在 P2R-21 仅 3/24 score2（低于 BASE/FUSE）；与 D1/H1 下 ORACLE2 21/24、20/24 方向相反（仅描述）。
### 2.4 Qwen 配对臂间转移（同 pid；score2 diff / improved-same-worse）
- P2R-21（n=24）：NO→BASE +6（14/9/1）；BASE→RERANK −1（5/13/6）；BASE→FUSE 0（5/16/3）；RERANK→FUSE +1（7/13/4）；BASE→ORACLE2 −3（4/15/5）；FUSE→ORACLE2 −3（1/19/4）。
- P2R-23C（n=8）：NO→BASE +2（5/2/1）；BASE→RERANK 0（3/4/1）；BASE→FUSE −1（2/5/1）；RERANK→FUSE −1（0/7/1）；BASE→ORACLE2 0（3/4/1）；FUSE→ORACLE2 +1（1/7/0）。
- P2R-25（n=10）：NO→BASE +1（4/5/1）；BASE→RERANK +2（3/5/2）；BASE→FUSE +1（2/7/1）；RERANK→FUSE −1（1/8/1）；BASE→ORACLE2 +1（3/6/1）；FUSE→ORACLE2 0（1/8/1）。

## 3. 解释与边界
- Qwen2.5-3B 单数字粗判探针在 210/210 项可解析、无格式失败；但其评分分布高度集中于 1，与 DeepSeek/Hy4.1 的 exact 一致仅 50–60%、QWK 0.41–0.54，臂 score2 次序也不同（P2R-21 ORACLE2 仅 3/24）。因此该 3B 第三家族探针不能作为两强 LLM judge 的替代或人类锚；描述上只说明“换更小模型家族后评分口径/分布剧烈变化”。
- 单数字粗分 vs 强 judge 8 字段（带子字段/理由）存在输出格式与推理粒度混淆；Qwen 3B 为单次贪心、无重测；非 human；与 P2R-32 同 42 pid/210 项，不 pool；不称验证/确认/复现/泛化/accuracy/因果/一致；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写：验证/证明/确认/替代 human/共识/一致性高/泛化/稳健/显著/无偏/填补缺口/accuracy/准确率/家族效应/因果/复现/可靠/一致；`confirmatory_supported=0`。
