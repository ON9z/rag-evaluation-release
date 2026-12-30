# P2R-20 报告：context-aware judge rubric 校准诊断（2026-12-28）

> 标签：`context_aware_judge_rubric_calibration_diagnostic`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r19_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r20_prereg.md`；运行前 `p2r20_preflight.json`/`p2r20_manifest_pre.json`；顾问 `advisor_reply_p2r20.md`；运行前审计 `worker_p2r20_design_audit.md`、`worker_p2r20_stats_audit.md`。n=48（24 queries×2 臂，非独立观测），无 p/CI/bootstrap。

## 1. 问题与设计
- 动机（事后）：P2R-19 的 reference-only judge 只给 `question+gold_answer+candidate_answer`；14 条分歧中 9 条为 Hy4.1=2→DeepSeek=0，理由多为“gold 不支持的额外细节/hallucination”。抽查发现多条被罚细节在生成时 context 中可见（如 QLoRA=Quantized Low-Rank Adaptation、冻结检索键/正交惩罚、multimodal/cross-modal）。
- 冻结 items：同一 P2R-18B 48 items（ORACLE2 24 + ORACLE_DOCS 24）、同 8×6 批次/JID K001–K048/同 8 字段输出 schema。
- 条件（不完全 2×2×family）：
  - **D0**：P2R-19 DeepSeek reference-only + 旧 rubric（冻结）。
  - **C1**：DeepSeek reference-only + 旧 rubric **重测**（8 calls；抖动参照）。
  - **C2**：DeepSeek **给定生成时真实 context** + 旧 rubric 字面（8 calls）。
  - **C3**：DeepSeek **context + 明确化 rubric**（8 calls）。
  - **H0**：P2R-18B Hy4.1 reference-only + 旧 rubric（冻结）；**H3**：Hy4.1 context + 明确化 rubric（8 calls，prompt 与 C3 完全相同）。
- context：ORACLE2 = 2 chunks（1104–1190 chars）；ORACLE_DOCS = 8–11 chunks（3390–5178 chars）；逐项核对与生成 prompt 的 ref 完全一致，48/48；不截断、不改序、无臂/旧分/旧理由标签。

## 2. 执行
- DeepSeek v4 flash API：C1/C2/C3 各 8 calls，共 24 calls；Hy4.1 flash（WorkBuddy 页脚校验）：H3 8 calls；**全部首次有效（attempt1 valid，retries=0）**；48 unique jids/条件；8 字段 schema 通过；protected hashes 一致；selfcheck 独立复算通过。

## 3. 结果（exact counts，n=48）
### 3.1 Primary P1：context-aware 下两 judge 一致性（H3_vs_C3）
- exact **43/48 = 89.58%**（C0 原值 34/48 = 70.83%，仅数值并列）；adjacent **47/48 = 97.92%**；direction（2 vs <2）**43/48 = 89.58%**；direction ≥1 **47/48 = 97.92%**。
- 3×3（H3 行→C3 列）：`1→1:2, 1→2:4, 2→0:1, 2→2:41`；marginals H3 0/6/42 vs C3 1/2/45。
- QWK（二次权，描述性）**0.2727**（C0 原值 0.4079）；线性 0.3514；无权 kappa 0.4030。**exact 上升而 QWK 下降**：两者 marginal 向 2 压缩（H3 42/48、C3 45/48 为 2），QWK 受边际集中影响（kappa 悖论），不得只引 QWK 或只引 exact 作为“一致性变化”的单一读数。
- 5 条剩余分歧：HQ14 ORACLE2（H3=1,C3=2）、HQ14 ORACLE_DOCS（1 vs 2）、HQ13 ORACLE2（1 vs 2）、HQ20 ORACLE2（2 vs 0）、HQ06 ORACLE2（1 vs 2）。其中 HQ20 ORACLE2 为 gold–context 冲突项：H3 注入 context 支持的低困惑度细节并给 2，C3 以 gold 所述下游负面效应判 0。

### 3.2 Primary P2：分数迁移（exact counts）
- **C2_vs_C3：48/48 score 完全相同**（0 上调/0 下调/48 不变；reasons 文本 48/48 不同）。即在 context 已给定后，明确化 rubric 相对旧 rubric 字面为零迁移。
- **D0→C2**：improved 18 / same 30 / worse 0，mean Δ +0.6875；矩阵 `0→2:15, 0→0:1, 1→1:2, 1→2:3, 2→2:27`。
- **D0→C3**：与 D0→C2 相同（improved 18 / same 30 / worse 0，mean +0.6875）。
- **D0→C1（同 prompt 重测）**：improved 8 / same 31 / worse 9，mean +0.0208；17/48 items 改变（exact 31/48=64.58%，QWK 0.4088）⇒ 单次 DeepSeek 判分自身抖动很大。
- **C1→C2**：improved 19 / same 29 / worse 0，mean +0.6667。
- **H0→H3**：improved 8 / same 40 / worse 0，mean +0.25；矩阵 `0→1:1, 0→2:4, 1→1:5, 1→2:3, 2→2:35`；exact 40/48=83.33%，QWK 0.322（C0 0.4079）。
- **原 9 条 Hy4.1=2→DeepSeek=0 分歧**：C2 与 C3 下 **9/9 全部回到 score 2**；H0→H3 这 9 条全部保持 2（9/9 未变）；C1 重测下其中 4/9 回到 2、5/9 仍为 0。逐条：HQ04 DOCS、HQ06 DOCS、HQ12 DOCS、HQ16 DOCS、HQ26 ORACLE2、HQ24 DOCS、HQ26 DOCS、HQ25 ORACLE2、HQ22 ORACLE2。
- 14 条原分歧逐条（H0→H3 | D0,C1,C2,C3）见 `p2r20_results.json` 的 `disagreement_items`；9 条见 `originally_9_items`。

### 3.3 臂汇总（score 2/1/0；mean）
- D0：ORACLE2 14/4/6（1.333）；ORACLE_DOCS 13/1/10（1.125）；配对 score2 −1（improved 3/same 14/worse 7）。
- C1：ORACLE2 12/6/6（1.250）；ORACLE_DOCS 15/0/9（1.250）；配对 +3（7/9/8）。
- C2：ORACLE2 21/2/1（1.833）；ORACLE_DOCS 24/0/0（2.000）；配对 +3（3/21/0）。
- C3：ORACLE2 21/2/1（1.833）；ORACLE_DOCS 24/0/0（2.000）；配对 +3（3/21/0）。
- H0：ORACLE2 16/5/3（1.542）；ORACLE_DOCS 19/3/2（1.708）；配对 +3（6/16/2）。
- H3：ORACLE2 19/5/0（1.792）；ORACLE_DOCS 23/1/0（1.958）；配对 +4（4/20/0）。
- 子字段（C3）：ORACLE2 both24,diff24,halluc1,refusal0；ORACLE_DOCS both24,diff24,halluc0,refusal0。H3：ORACLE2 both24,diff24,halluc0,refusal1；ORACLE_DOCS both24,diff24,halluc0,refusal0。

### 3.4 事后补充检查
- 对 12 条 DeepSeek 原判=0 的分歧项，用固定关键词表在其各自 context 检 literal 命中：**12/12 至少一项命中**（如 QLoRA/Quantized Low-Rank Adaptation、frozen/orthogonality/retrieval keys、multimodal/cross-modal、long video/temporal grounding、model averaging/transfer learning/related tasks、threshold/selection pressure 等）；该检查为事后关键词层面，不是语义正确性证明。
- 敏感性（仅描述）：H3_vs_C3 ORACLE2-only exact 20/24=83.33%；ORACLE_DOCS-only 23/24=95.83%；剔除 batch5/6 共享 doc 项后见 `p2r20_results.json`。

## 4. 解释（仅描述，不作因果）
- 与“分歧主要来自 judge 看不到生成上下文”的机制一致：仅给上下文、保持旧 rubric 字面（C2），DeepSeek 的 18 条分数上调、0 条下调，且 9/9 原 2→0 项回到 2；再明确化 rubric（C3）后分数 48/48 不变。
- 同 prompt 重测（C1）本身有 17/48 变动（8 升/9 降，均值≈0），说明 P2R-19 单次 DeepSeek 分数噪声不可忽略；C1→C2 为 19 升/0 降，方向不对称与 context 可见性一致，但无法排除其他非对称因素，不能作因果归因。
- Hy4.1 在 context-aware 下也出现 8 条上调、0 条下调（H0→H3），并新增 4 条 score2（42 vs 35），边际进一步向 2 集中；两 judge 在 C3 下剩余 5 条分歧。
- 结论边界：以上均为描述性；两个 judge 均为 LLM、gold 为 LLM 作者答案、DeepSeek 与 generator/bank author 同模型、ORACLE2/DOCS 上下文不等量且可暴露臂、无 human anchor、n=48 非独立、无 p/CI/bootstrap；不称 answer accuracy、原因、修复、更准或确认；`confirmatory_supported=0`。

## 5. 不能不说的限制与禁语
- 不能写/暗示：answer accuracy、准确率、因果关系、确认性、独立验证、泛化、部署、显著、更公平、更准、judge 偏见已消除、假幻觉已消除、原判错、context-aware 更正确、DOCS 更优、score 2=事实正确。
- 不合并两 judge 为真值；不把 exact/QWK 数值并列写成改善；不推广到其他题目/corpus/模型。


## 6. 否定/来源核查（stop-gate 记录）
- 本报告中「不支持」只出现在第 1 节引述 P2R-19 DeepSeek judge 的分歧理由（`p2r19_results.json` → `disagreements[].deepseek_reason`）与 rubric 字面定义（`p2r20_judge_prompts/p2r20_judge_ctx_old_*.md`、`p2r20_judge_ctx_new_*.md`；`grep -l "不支持" p2r20_judge_prompts/*.md` 命中 16/16 个 prompt，均为 rubric 文本），不是关于本项目能力或外部世界存在性的断言。
- 已查 4 处：`p2r19_results.json`（14 条 disagreements 的 reason）、`p2r20_judge_prompts/` 全部 16 个 prompt（grep 命中 16）、`p2r20_results.json`（7 处 "不支持" 均为 reason/rubric 引文）、`p2r20_judge_reply_*.md`（32 个 reply 的 reason 文本）；未发现其他用法。
