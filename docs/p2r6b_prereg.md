# P2R-6B 新 held-out bank 预注册（2026-12-25；唯一分支；新 seed；非 confirmatory）

> 依据 `advisor_reply_p2r6b.md`：P2R-6 clean22<24 shortfall；新 bank 不复用 P2R-6 40/22；候选先判全 394；固定 seed 抽样；唯一 cap 分支；author prompt v4.2 自我包含硬规则；固定 40 全跑；不补样；bank 冻结前不检索/decomp（decomp 另名 P2R-7）。

## 1. 候选与 relation 预筛（已执行，记录）
- 候选：`p2r2_candidate_pool.json`（1028）中 **未判 relation** 且**双方 docs 都不在 `p2r3_final24.json` 48 docs 内** → **394 pairs**（sorted pair_id；input ids sha256 记录 `p2r6b_relation_prompts_meta.json`）。
- 按 advisor 直接判全 394（非抽样）：DeepSeek v4 flash，同 relation prompt head sha `12ed5e43…`；27 batches（15×26+4）；parsed 394/394，missing=0；**relation-yes 93**、no301（`p2r6b_relation_results.json`）。
- 排除旧 pair 自动由“unjudged”保证，但显式复核：与旧 P2R-2 pilot 24 / P2R-3 attempt 36 / P2R-6 attempt 40 pair 重叠 **0**；与 final24 docs 重叠 **0**。

## 2. Attempt 抽样（唯一规则）
- 从全部 relation-yes 93 中，seed **20261237** 随机排列，greedy **doc cap≤2**；若不能形成 40，则同一 seed 对整个 relation-yes **重抽** cap≤3（唯一降级分支，记录 max doc use）；仍不足 → Stop，不手工挑。
- 实测：cap≤2 成功，**40 pairs / 70 docs / max doc use=2 / final24 doc overlap=0**（`p2r6b_pairs40.json` sha `c46fbdf8…`；pid HP01..HP40；pairs content sha `463053ff…`；`p2r6b_pairs40_meta.json`）。
- 与旧实验 doc overlap 记录（P2R-2 pilot/ P2R-3 final24=0）；quote 与 final24 quote 交叠由 validator duplicate 检查 + 文档不交保证；不保证与旧 P2R-2 quotes 全不交，披露。

## 3. Author prompt v4.2 + Validator（frozen）
- Author prompt v4.2：v4.1 + 自我包含硬规则（禁止“这/该/上述/前述 + 两种/两类/两项/两套/两篇”上下文指代；必须从摘要点名具体方法/数据集/机制/对象；无法点名 usable=false）；其余 v4.1 规则不变（单一自然问句、both-required 单文本消融、anti-leakage LEAK-DEF-v1、quote N20–80/raw≤100、7-key schema）。
  - `p2r6b_author_prompts/` head sha `3da0fcdf…`；meta `b1a7936f…`；DeepSeek v4 flash；5×8；固定顺序 HP01..HP40；仅 transport/truncation 重试一次。
- Validator v4.2（`validate_p2r6b_pilot.py` sha `6e9bf9e8…`）：同 v4.1（quote L/R、chunk binding、title/identifier masking LCS≤15、token-run≥4、schema、label）；加 generic regex `(?:这|该|上述|前述)(?:两|二)(?:种|类|项|套|篇)` HARD fail；加 final24 duplicate query/quote 检查；usable=false 与 invalid 分栏。

## 4. 语义审计与 bank 规则
- 独立 Hy4.1 flash（WorkBuddy，标签核验；异于 author）审计全部 deterministic-valid attempt pairs；batch=4，seed 20261238，prompt v4.1 LEAK-DEF-v1；完成率必须 100%，missing/partial → Stop，不补；同家族 triage 不作 gate。
- clean 定义同前：natural/one_question true、mechanical false、text1/2_only false、role=required_fact、both_required true、leakage false。
- **固定 40 全跑**；统计 actual clean：若 clean≥24，按固定顺序取前 **24** 冻结为 P2R-6B held-out bank；若 20–23，如实报告 actual N（低于目标，不作强结论）；若 <20 仅 feasibility；**不补样/不替换/不换 seed**。
- bank 冻结前不做检索/decomp/answer；后续 P2R-7 另预注册。
- 停止：gold/duplicate/validator 异常、审计 incomplete、clean<24（仍保存 actual clean 供透明报告）→ 不进入检索；`confirmatory_supported=0`。

## 5. 不能说的话
- 不能说 P2R-6B 是 confirmatory/新独立 relation seed；不能把 20–23 actual 当 24/target met；不能称 doc reuse 已完全消除（cap≤2 仍有 70 docs for 80 slots）；不能称 generic 指代已全消除（regex 只覆盖四类）；不能把 P2R-6 的 22 当 bank；不能因 bank 完成就说 560 ready；P2R-2 Stop 不翻案。
