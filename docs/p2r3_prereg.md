# P2R-3 新 pre-registration（2026-12-25；新 seed / prompt v4.1 / validator v4.1；两分母 Gate）

> 隔离：P2R-2 已 Pilot Stop，旧 24 不 pool/不补样；P2/P2 旧实验归档。P2R-3 是新 pilot；**不是 confirmatory；不授权扩 560**。顾问 `advisor_reply_p2r3.md`：同家族预筛不得单独 inclusion veto；Compare 过滤可作为预注册管线，报告尝试批与最终集两个分母；raw 24 失效不翻案。

## 1. 候选池与抽样（before authoring）
- 源：`arxiv_public_docs.json` 330 docs / `rag_p2_arxiv_bge.db` 1524 chunks（同 P2R-2）。
- 候选池 = P2R-2 relation-yes 137 中剔除旧 P2R-2 pilot 24 pairs → **113 pairs**（pair 与旧 pilot 重叠 0；文档可复用，属 pair-level held-out，不是新独立 relation seed；与旧 P2R-2 pilot 48 docs 重叠将按固定 seed 实测并披露）。
- 抽样：seed **20261231**，在 113 relation-yes 中随机排列，greedy doc-disjoint（新集合内部 72 docs 互异）取 **N=36 attempt batch**（`p2r3_pairs36.json` sha256 `7da49577643a062a…`；meta pairs_sha `a4e58bf0855e5296…`；旧 pilot doc overlap=19/72 已实测披露）。
- 不做 authorability inclusion veto：顾问明确同 family（DeepSeek）预筛不得单独否决；Worker4 的 authorability prompt 仅归档设计，不用于排除。保留 relation=yes 作候选池，author 弃题率如实计入尝试批。

## 2. 定义修正 v4.1（新 prereg；不回溯改 P2R-2）
1) **quote 边界**：quote1/quote2 必须逐字连续在对应 full abstract；去空白长度 **20–80** Unicode 字符，且原始字符串（含空格）长度 **≤100**；必须在至少一个 chunk 中完整出现。理由：chunk=500/overlap=100（步长400）下，raw≤100 的连续子串必可落入某个 chunk 窗口；同时保留 chunk 校验作 fail-closed。修正 P2R-2 PP07/PP23 的 118/114 跨块伪影。
2) **LCS/专名**：先遮蔽所有 Latin/alnum token 后计算 masked LCS≤15；另要求 query 中连续 Latin token 串在任何源文本出现长度 ≤5（方法名/实体名如 Think When You Need 计 4 token，不误伤；整段英文照抄 >5 token 失败）；raw LCS 仅报告不作硬阈值；full quote containment 仍禁止；翻译/改写泄漏交独立 Compare/语义 judge。修正 PP20 `ThinkWhenYouNeed` 16 字符误伤。
3) **schema/分母**：严格 7 键 `{"pid","usable","query","answer","quote1","quote2","note"}`；usable=false（显式空字段+note）记 `unusable_by_author`，与 deterministic invalid（schema/quote/LCS/rule 失败）分栏；解析 missing 计 invalid。
4) Validator v4.1 保留 flags：premise_bridge_suspect / multi_interrogative / numeric_leak；不静默改 valid。

## 3. Author prompt v4.1（frozen）
- 模型 DeepSeek `deepseek-v4-flash`；attempt batch 36 pairs → 5 批（8/8/8/8/4），固定顺序 RP01..RP36；prompt v4.1（`p2r3_author_prompts/`；head sha256 `0cad5a3f7242c158…`；meta `07b7a11686d2aab3…`）：单一自然问句硬规则；单文本消融+删去检验；**核心结论不能只由单篇支撑；若删去另一篇核心答案仍完整 ⇒ usable=false**；禁止背景+主问伪连接；反泄漏（翻译/改写/压缩/结果数字；仅点主题/对象名不算，但编码机制/结论/数字算）；可用 usable=false。
- 重试：仅 transport/truncation 对同一 prompt 重试一次；不重跑择优；固定顺序不补样。

## 4. 独立语义审计（gate 主判）
- 独立异家族：**WorkBuddy Hy4.1 flash**（标签核验；`wb_send_prompt.py` 已修复模型菜单坐标+稳定检测；T1 selftest 仅自测、不入语料/指标）。全量审 **所有 deterministic-valid attempt pairs**（不是只审最终24，防止选择偏倚），batch=4，shuffle seed 20261232，prompt v4.1 rubric（`build_p2r3_semantic_audit.py` sha `2036891896dede4c…`；head hash 记入生成后 meta）。
- 审计字段：natural, one_question, mechanical_parallel, text1_only_can_answer, text2_only_can_answer, other_text_role, both_required, leakage, leakage_type, leakage_evidence, reason。
- **leakage 操作化定义（冻结）**：判 true 仅当 query 泄漏 quote 的**答案性命题**（结论/发现、关键机制谓词、结果数字、逐字/翻译/改写/压缩后足以还原该命题的断言）或把答案结论先说在问题里；**仅点出方法名/数据集名/对象/主题/比较维度不算泄漏**（如“GODE与GOProteinGNN在融合结构与知识图谱信息的方式上有何不同？”false）；但若主题短语本身编码了机制/结论/结果数字则 true（如 PP18 AlignVLM 翻译句）。正反例写入 prompt。
- 本轮**不运行**同家族 DeepSeek triage 作为 gate；gate judge 仅独立异家族 Hy4.1；未解决 judge 分歧仅指 Hy4.1 输出缺失、自相矛盾或校准失败→Stop；不因未运行的 triage 触发分歧规则。独立 Hy4.1 审计必须完成率 100%；任一 missing/partial → Stop，不补。

## 5. Gate（两分母；frozen）
- **尝试批（attempt batch，N=36）**：固定顺序；报告 raw author unusable/invalid/semantic unclean 率、各失败类型；不补样、不替换。`invalid` 不在尝试批单独设宽松阈值；全部计入 yield 报告。
- **最终集（final set）**：先定义 clean = deterministic-valid 且 independent Hy4.1：natural=true, one_question=true, mechanical=false, text1_only=false, text2_only=false, other_text_role=required_fact, both_required=true, leakage=false。按固定尝试顺序 RP01..RP36 取**前 24 条 clean**（如 clean>24 取前24并报告多余；如 clean<24 直接 **Stop**，不补样/不换 seed/不降标准）。
- **注（worker3 审计）**：final 24 ⊂ clean 使下面 final-24 的 natural/one_question/hard-clean/valid 条件按定义恒真；**唯一非平凡门 = 独立审计完成 100% 且 clean≥24/36**。报告必须把恒真项标为构造性结果，不作额外证据。
- **通过（Go）全部满足**：
  1) clean_n ≥24 且 final_set_n=24；
  2) 独立审计完成率=100%（所有 deterministic-valid attempt pairs 都完成；final 24 自然 24/24 单问 24/24 hard clean）；
  3) 最终集 deterministic invalid=0（因只从 valid 选；尝试批 invalid 如实报告）；
  4) 最终集 natural≥22/24、one_question≥22/24（clean 定义下应为24/24），且无任何 hard item（both_required false / 单文可答 / mechanical / leakage / role!=required_fact）。
- **Stop**：clean<24、任一审计缺失、任一最终 hard 项、或出现未解决 judge 分歧 → Stop；不扩 560、不跑检索主实验、不补样、不 pool 旧结果。Go 也仅说明过滤后 pilot 集可用；**不能**声称 raw authoring 24/24 clean 或总体零错误率，也不能称 confirmatory/人工金标。

## 6. 不能说的话
- 不能说 P2R-3 是 confirmatory/外部复现；不能把最终过滤集 24/24 clean 当原始构造效度或零总体错误率；不能说复用 113 relation-yes 是全新独立 relation seed（pairs 与旧 pilot 不重叠但 pair-level held-out）；不能说同家族 screening 是独立证据；不能说修 quote/LCS 后 P2R-2 翻案；不能因 24 clean 说 560 ready；不能把 Hy4.1 审计当人工金标；不能事后调阈值/换 seed/补样。
