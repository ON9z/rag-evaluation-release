# P2R-6 新 held-out query bank 预注册（2026-12-25；新 seed；非 confirmatory；先建 bank 再谈检索）

> 顾问 `advisor_reply_p2r6.md`：下一步先建 query-level held-out bank（P2R-3 v4.1 author + Hy4.1 审计），在触碰其检索结果前锁定后续 D/decomposition；不要把 final24 上的 decomposition 当验证。本文件只冻结 **bank 构建**；不跑检索/不选模型、不扩 560。

## 1. 候选池与抽样（before authoring）
- 源：`arxiv_public_docs.json` 330 docs；候选 = P2R-2 relation-yes 137 剔除 P2R-2 pilot 24 与 P2R-3 attempt 36 → **剩余 77 pairs**；pair-level held-out，不是新独立 relation seed。
- 抽样：seed **20261234**，随机排列，doc cap ≤2（max doc use=2），取 **N=40 attempt**（`p2r6_pairs40.json` sha `639712a4…`；pid RP37..RP76；65 docs；final24 doc overlap **22/65** 已披露；与旧 pairs overlap 0）。允许 doc reuse 以达 N=40（advisor 建议），报告 doc 复用/聚类依赖；不做 doc 无限集中。
- 排除：新 query 去空白 N 等于 final24 query N 或新 quote N 等于 final24 quote N → deterministic invalid `duplicate_final24_query/quote`（不计 clean）；不补样。

## 2. Author / Validator（与 P2R-3 v4.1 同协议；冻结）
- Author prompt v4.1（同 P2R-3，仅 pid 示例改 RP37；`p2r6_author_prompts/` head sha `a0327acd…`；meta `0e742592…`）；DeepSeek `deepseek-v4-flash`；5 批 ×8；固定顺序；仅传输/截断重试一次，不重跑择优。
- Validator v4.1（`validate_p2r6_pilot.py` sha `5db6e20f…`）：严格 7 键 schema；quote N20–80 & raw≤100 + chunk binding；title-head/identifier 遮蔽 masked LCS≤15 + token-run≥4 HARD；单问号/标签/答案等规则；usable=false 与 invalid 分栏；加 final24 duplicate query/quote 检查；flags 记录。
- 目标：attempt 40；clean 定义 = deterministic valid 且独立 Hy4.1 语义审计全 clean（natural/one_question true、mechanical false、text1/2_only false、role=required_fact、both_required true、leakage false）。
- 停止/规模：固定 40 attempt 全跑；若 clean≥24 取固定顺序前 **24 条 clean** 作为 P2R-6 held-out bank（不补样/不替换）；若 clean<24：如实报告实际 N，不得补样；若 clean<20 仅 feasibility/exploratory，不做强结论。bank 冻结后保持未触碰检索。

## 3. 独立语义审计（bank gate）
- WorkBuddy **Hy4.1 flash**（标签核验；异于 author 家族）；审计全部 deterministic-valid attempt pairs（不是只审最终24）；batch=4，shuffle seed 20261235，prompt v4.1（LEAK-DEF-v1 答案性命题定义；正反例；对称 mechanical/双向 other role）；必须 100% 完成，missing/partial → Stop，不补；同家族 triage 不作 gate。
- 输出 `p2r6_semantic_audit_results.json`；final bank `p2r6_final24.json`（若有 ≥24 clean）或 actual clean bank；冻结 hash 后才可后续 P2R-7 检索/decomp 新预注册。

## 4. 不能说的话
- 不能说 P2R-6 是 confirmatory/新独立 relation seed；不能说 clean 24 是原始构效度/总体零错误率；不能说 P2R-5 配置/未来 decomposition 已在 held-out 验证（尚未触碰检索）；不能因 bank≥24 说 560 ready；P2R-2 Stop 不翻案；`confirmatory_supported=0`。
