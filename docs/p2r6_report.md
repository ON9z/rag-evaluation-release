# P2R-6 新 held-out bank 尝试报告（2026-12-25）→ actual clean N=22 < 24 target（shortfall；未补样；未做检索）

> 预注册 `p2r6_prereg.md`；顾问 `advisor_reply_p2r6.md`（先建 fresh held-out bank，再做 decomposition）；Worker9 `worker_p2r6_decomp_audit.md`（decomposition 设计审计，留待 P2R-7；本报告未做分解/检索）。**非 confirmatory；不称 24 bank；不补样。**

## 1. 抽样与 author
- 候选：P2R-2 relation-yes 137 剔除旧 P2R-2 pilot 24 + P2R-3 attempt 36 → **剩余 77**；pair-level held-out，不是新独立 relation seed。
- 抽样 seed 20261234，doc cap≤2，N=40 attempt：`p2r6_pairs40.json`（pid RP37..RP76；65 docs；与 final24 docs 重叠 **22/65**；40 pairs 中 **22/40** 触及 final24 docs；pair overlap 0；max doc use=2 已披露）。允许 doc reuse 按顾问建议，以达 N=40。
- Author prompt v4.1（DeepSeek v4 flash；5 batches×8；pid RP37..RP76；head sha `a0327acd…`）；40/40 parsed；**valid 27 / invalid 12 / unusable 1**（RP50 作者弃题）。
- **invalid 12/12 全部 `duplicate_final24_quote`**（同 doc 复用使作者选到与 final24 相同的 quote；按预注册 final24 quote 排除规则计 invalid）；无 quote 长度/LCS/chunk 等其它 invalid。
- 无 final24 duplicate query；逐条 flags 记录。

## 2. 独立语义审计（WorkBuddy Hy4.1 flash；27/27 完整）
- 7 batches（4+4+4+4+4+4+3；seed 20261235；标签核验 7/7）；audit complete 27/27，missing=0。
- **clean 22/27 valid；clean 22/40 attempt**：RP37,38,39,40,44,46,47,49,52,61,62,63,65,66,67,70,71,72,73,74,75,76。
- **unclean 5**：
  - RP53 / RP55 / RP56 / RP58 → `not_natural`：query 用“这两种/这两套”上下文指代，未点名实体，不自包含；
  - RP60 → `mechanical`：“两类金融推理方法分别...”属机械并列。
- 无 leakage/mechanical 其它；最终 bank 按预注册 **clean22 <24 target**；不补样/不替换，保存实际 bank `p2r6_clean22.json`（原 gate 产物 `p2r6_final24.json` 已改名，避免误称 24）；**未触碰检索**。

## 3. 结论 / 根因
- **未达 24 clean 目标**；按预注册实际 N=22（≥20，可如实报为 actual bank，但不是 24，无强结论/非 confirmatory）。
- 根因 1：剩余 relation-yes 77 中大量 pairs 触及 final24 docs（22/40），doc reuse 导致作者重复选同一 quote；pre-registered duplicate_final24_quote 严格排除后 30% invalid。
- 根因 2：作者生成了 generic 指代 query（“这两种/这两套”），独立审计判 not_natural 4 条；说明 P2R-6 若继续需要避免无实体指代（或 author prompt 约束）——本轮未改 prompt/未补样。
- 剩余 77 中双方 docs 均在 final24 外仅 **26 pairs**，无法 N=40 fresh-quote held-out；需要从剩余 **548 未判 relation 候选**（或扩 corpus）找避开 final24 docs 的新 pairs，重新预注册 attempt。

## 4. 不能说的话 / 下一步
- 不能说 P2R-6 达 24 bank 或 confirmatory；不能把 22 当 24；不能补样/替换/重跑择优；不能把 invalid/不自然 query 静默删掉；P2R-5 配置/decomposition 未在 held-out 验证；`confirmatory_supported=0`。
- 下一步：新预注册从剩余 relation 候选（548 未判）或扩 corpus 采样 **避开 final24 docs** 的新 pairs（target 24 clean, attempt cap 40）；bank 冻结前不碰检索/decomp；Worker9 的 P2R-7 decomposition 协议待 held-out bank 就绪后再冻结执行（不把 final24 decomposition 当验证）。
- 文件：`p2r6_prereg.md`, `p2r6_pairs40.json`, `p2r6_author_prompts/`, `p2r6_author_reply_1..5.md`, `validate_p2r6_pilot.py`, `p2r6_pilot_validation.json`, `p2r6_semantic_prompts/`, `p2r6_semantic_reply_1..7.md`, `p2r6_semantic_audit_results.json`, `p2r6_clean22.json`, `worker_p2r6_decomp_audit.md`, `advisor_reply_p2r6.md`, `p2r6_manifest.json`。
