# P2R-2 24-pair new pilot 报告（2026-12-25）→ Pilot Stop（确定性门 + 独立语义 veto）

> 预注册：`p2r2_prereg.md`（新 seed/新 prompt v4；旧 P2/P2R 归档，不 pool/不补样/不扩 560）。本报告只报本次 pilot；**不是 confirmatory，不称成功**。

## 1. 候选池与 relation prefilter（辅助；Compare 是主）
- 同 corpus：330 arXiv docs / 1524 chunks；`rag_p2_arxiv_bge.db`。
- 确定性候选池（同 query-batch；BGE mean-chunk embedding top-3/doc 无向邻 + 共享稀有 acronym df≥2 并集；排除旧 P2 560 + 旧 P2R 24）：**1028 pairs**（`p2r2_candidate_pool.json`）。
- Relation judge（DeepSeek v4 flash；prompt head sha `12ed5e43…`；判“具体可核验研究关联”，拒宽泛同主题/通用词/两篇各自）：
  - 初始 240（seed 20261226）：yes **70** <96（容量门未过）。
  - **预注册偏差披露**：在看到初始 240 结果后，按确定性扩展规则（seed 20261229，剩余 788 池抽 240 无放回，不按结果挑对；扩审前冻结扩展样本与 prompt）追加 240；总 480 judged、missing=0；**yes=137**（初始 70 + 扩审 67）≥96。该扩展规则非初始预注册，属 deviation；不得据此升格 confirmatory。
- Pilot 抽样：relation-yes 137 中 seed 20261227 随机排列，greedy doc-disjoint 取 24 pairs/48 docs（`p2r2_pilot_pairs24.json`；无人工替换/补样）。
  - 与旧 P2R pilot：pair 重叠 **0**；doc 重叠 **9/48**（`2405.07765, 2408.00057, 2408.13006, 2502.01341, 2504.03165, 2504.03234, 2504.09071, 2505.15291, 2505.17118`）；与旧 P2 560：pair 重叠 0、doc 全在旧 330 语料内（已披露）。
- Worker2 独立分析（`worker_pair_relation_analysis.md`）：BGE/标题/共享实体/length 单独都不能分离旧 PP18/PP24；embedding 高相似阈值会误杀大部分 PASS（pp18 在第 91 百分位）；因此未把 embedding 阈值当关系门，只把 LLM relation judge 作为候选预处理（与顾问“Compare 为主、prefilter 为辅”一致）。

## 2. Author prompt v4（frozen）与确定性验证
- Author：DeepSeek `deepseek-v4-flash`，3×8；prompt v4（worker1 审计）：单一自然问句、单文本消融 both_required、禁止伪连接/背景+主问、反泄漏（翻译/改写/压缩/结果数字）、quote 20–120、7-key strict schema、允许 usable=false；prompt head sha `8184eb90…`。
- 24/24 解析，schema 7 键全部合规；**usable=false 3/24**（作者合法弃题，计 usable 门，不计 schema invalid）：
  - PP02（PyTerrier-RAG 框架 vs LURE-RAG 重排组件：作者判无直接比较/共同推断承重关系）
  - PP06（表示对齐 vs 低资源平行语料：作者判缺共同评价维度）
  - PP17（FRAMES RAG 基准 vs ClueAnchor：作者判仅同属 RAG 宽泛主题）
- 确定性 invalid 3/24（**3 个全部是定义/阈值伪影，不是语义题坏**）：
  - **PP07**：quote2 长度 118（chunk 855 prefix100 / chunk 856 suffix107；500/100 chunk 重叠 100 < 118，跨块）→ `quote_not_in_any_chunk`。
  - **PP23**：quote2 长度 114（chunk 710 prefix100 / 711 suffix?）→ `quote_not_in_any_chunk`。
  - **PP20**：LCS=16 恰为方法名 `ThinkWhenYouNeed`（“Think When You Need” 去空白），命中 raw LCS≤15 阈值 → `lcs=16`（实体名误伤）。
  - 其余 valid 18 条：flags 全空（无 premise_bridge/numeric_leak/multi_interrogative），LCS max=15（PP04），全部单问号句末、无 label。
- 汇总：**valid 18/24；invalid 3/24（12.5%）；unusable 3/24；usable=18 <22；invalid 3 >2 → 确定性门已失败**。即使把 3 个定义伪影全修正，usable 也仅 21/24 <22（3 个作者弃题仍拦门），仍不能 Go。

## 3. 独立语义审计（Gate 主判；WorkBuddy **Hy4.1 flash**，18/18 完整）
- 独立异家族（Hy4.1 flash；每批回复含 Hy4.1 flash 标签核验；5 batches，seed 20261228；prompt head sha 见 `p2r2_semantic_prompts_meta.json`；`wb_send_prompt.py` 修了模型菜单坐标 + stable 检测，曾用 T1 selftest 验证，selftest 非研究样本、不入语料/指标）。
- 对 18 条 valid 完整审计（**18/18；missing=0**；独立 gate 100% 完成）：
  - natural **18/18**；one_question **18/18**；mechanical_parallel **0/18**；
  - **leakage：Hy4.1 独立判 0/18；DeepSeek 同家族 triage 判 3/18（PP08/PP22 compression、PP21 translation）→ 两 judge 有 3 条分歧，按预注册不能称 leakage=0，需第三独立裁决/明确 rubric；**
  - both_required **17/18**；single-doc sufficient **1/18**：
    - **PP03**：independent judge 判 `text1_only_can_answer=true`、`text2_only_can_answer=false`、`other_text_role=background`、`both_required=false`；理由：text1 已说明长链成本高+自适应切换基本不损性能，text2 仅补强“统一 CoT 收益有限”背景。**硬 veto 触发**。
- 同家族 DeepSeek screening（仅 triage，不作 gate）：见 §5/结果文件 `p2r2_semantic_ds_*`。
- **Gate**（24 candidates 绝对门槛）：usable 18<22 FAIL；invalid 3>2 FAIL；natural 18<22（已审 valid 内 18/18）FAIL；one_question 18<22；both_required 17<22；leakage：Hy4.1 0/18 但 DeepSeek triage 3/18 分歧（未第三裁决→按预注册 FAIL）；独立审计完成 18/18 PASS；硬 veto PP03 FAIL。
- **Pilot Stop**。不扩 560、不跑检索主实验、不补样、不 pool 旧 pilot。

## 4. 失败根因（按主次；不写成“RAG 无效”或“prompt 全有效”）
1. **主因 A：pair 关联预筛与 author 的 both_required 判据不对齐**。Relation judge 认为“有具体连接/可互补”的 pair（如框架+组件、对齐+语料、RAG 基准+方法），author 按 v4 单文本消融仍判 3/24 不可出题。Relation=yes 不等于 authorable；需要 authorability prefilter（在出题前问“能否形成单一整合且两篇承重的问题”），而不是事后补样。
2. **主因 B：验证器定义两处伪影**（与旧 PP22 同根）：
   - quote 允许 20–120，但 chunk 500/overlap 100 → 任何 >100 原文的 quote 可能跨块无对应 chunk；本轮 2/24（8.3%）因此 invalid。这是**单元定义与切分参数的边界矛盾**，不是 author 语义错；未来需预注册 quote raw≤100（或 N 20–80）或 chunk-aware 规则。
   - LCS≤15 未遮蔽专名；`ThinkWhenYouNeed` 16 字符被误伤（PP20）。未来需 proper-name masking 或按 CJK/复制片段判 LCS。
3. **次因 C：prompt v4 主要目标在 valid 上基本奏效**：18/18 natural/one_question、Hy4.1 leakage 0/18（但 DeepSeek triage 3/18 口径分歧）、0/18 mechanical、17/18 both_required；但 PP03 仍出现“一篇前提/主问、另一篇背景”的单文 sufficient（需 Compare 独立 veto 保留）。不能据此称 v4 解决全部问题（样本小、且 3 条未审因 deterministic invalid/unusable）。
4. **Gate Stop 的直接原因**：usable=18<22、invalid=3>2、PP03 hard veto。即使修伪影 usable 21 仍不足；所以必须同时改 authorability 预筛与定义，不能只修一个。

## 5. DeepSeek 同家族 triage（仅 triage，不作 gate）
- 同 rubric 对 18 valid 全审（18/18 parsed）：natural 18/18、one_question 18/18、mechanical 0/18、both_required 17/18（**PP03 false，与 Hy4.1 一致**）、**leakage true 3/18**：PP08（compression：问句“融合结构与知识图谱信息”压缩复述 quote1）、PP22（compression：“削减RAG冗余知识”压缩复述 quote）、PP21（translation：“预测市场走势与公告日收益”直译 quote1/2 核心短语）；均与 Hy4.1 的 leakage=false 分歧。
- 解释：分歧在“高层主题短语复述是否算 leakage”的口径（DS 更严：compression/translation）；两 judge 对 `both_required` 的 PP03 一致。按预注册，同家族 screening 与独立 Hy4.1 的 leakage 分歧未获预注册第三裁决 → 不能称 leakage=0；即使 usable 达标，也需第三独立裁决或收紧/明确 rubric 后才能判 leakage gate。当前 Pilot Stop 已由 usable/invalid/PP03 共同决定，无需靠此项翻案。

## 6. 可以 / 不能说的话
- 能说：新关系预筛得到 1028 候选池、137 relation-yes；prompt v4 在 18 条 valid 上 Hy4.1 leakage 0/18（DeepSeek triage 3/18 分歧，不能称总体 leakage=0）、0 mechanical、17/18 both_required；P2R-2 **Pilot Stop**；3 个 deterministic invalid 全部为定义伪影（2 quote 跨块 + 1 实体名 LCS）；3 个 unusable 是 author 合法弃题。
- 不能说：P2R-2 成功/通过；prompt v4 已解决 both_required/leakage；relation prefilter 保证 authorable；修掉伪影就能 Go（usable 仍 21<22）；Hy4.1 是人工/专家核验；24 条证明 560 ready；P2R-2 是 confirmatory/外部复现；旧 P2/P2R 结果可合并。

## 7. 若继续（P2R-3 建议，需新预注册；本轮未执行）
1) 定义修正（新 prereg）：quote raw≤100（或 N≤80）保证落单 chunk；LCS proper-name masking/实体白名单；把 cross-chunk quote 记录为 `label_defect_excluded` 而非语义 invalid（或直接禁止）。
2) **Authorability prefilter**：对 relation-yes 池先做“能否形成单一自然、双文承重问题”的预审（不只判断 topic relation）；预审 yes 池≥96 才抽 24 doc-disjoint；不补样。
3) 保持 v4 prompt/Compare 硬 veto；新 seed/新 hash；同 Gate；通过才谈 560。
4) 评测前先修引用/单元定义并跑已知坏样本回归（PP07/PP23/PP20/PP03），证明修正后各自应红/应绿（避免恒真）。

## 8. 文件
- 预注册/manifest：`p2r2_prereg.md`, `p2r2_manifest.json`
- 候选/关系：`p2r2_candidate_pool.json`, `p2r2_relation_sample*.json`, `p2r2_relation_results_all.json`, `p2r2_relation_prompts/`, `p2r2_relation_reply_*.md`
- Pilot/author：`p2r2_pilot_pairs24.json`, `p2r2_author_prompts/`, `p2r2_author_reply_1..3.md`, `validate_p2r2_pilot.py`, `p2r2_pilot_validation.json`
- 语义审计：`p2r2_semantic_prompts/`, `p2r2_semantic_reply_1..5.md`, `p2r2_semantic_audit_results.json`, `eval_p2r2_semantic_gate.py`, `p2r2_semantic_ds_reply_*.md`（triage）
- Worker：`worker_prompt_v4_proposal.md`, `worker_pair_relation_analysis.md/.json`
- 顾问：`advisor_prompt_p2r2.md`, `advisor_reply_p2r2.md`
