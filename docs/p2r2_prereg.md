# P2R-2 新 pre-registration（2026-12-25；新 seed / 新 prompt v4；不改旧 pilot）

> 隔离：旧 P2（560候选/470valid attrition No-Go）、旧 P2R 24-pair pilot（Pilot Stop）全部归档；本 P2R-2 不 pool 旧结果、不复用旧 pilot 样本、不补样。**当前无 confirmatory 支持；本文件只冻结 24-pair new pilot 的规则，不授权扩到 560。**

## 1. 语料与候选池（frozen before authoring）
- 语料：`arxiv_public_docs.json`（330 docs；arXiv title+abstract 描述性元数据 CC0；`rag_p2_arxiv_bge.db` 1524 chunks）。
- pair 预筛（同 query-batch topic；顾问：embedding 单独不够，需 shared entity/relation）：BGE doc embedding = chunk embeddings mean L2-normalized；每 doc 在同 batch 内取 top-k=3 无向邻居，并与“共享稀有 acronym（df≥2，通用词如 LLM/RAG/QA 剔除）”取并集；排除旧 P2 560 pairs 与旧 P2R pilot 24 pairs。
- 结果：候选池 **1028 pairs**（`p2r2_candidate_pool.json`；pool_sha256 `1b8ff9659d250017…`）。

## 2. Pair relation prefilter（辅助；Compare 是主）
- 初始 relation judge sample：seed 20261226 从 1028 池抽 240（`p2r2_relation_sample.json`；无放回）。
- Relation judge：DeepSeek API `deepseek-v4-flash`，prompt head sha256 `12ed5e4375bdc4d0…`；每题判 **具体可核验研究关联**（同具体任务/问题/机制/评价对象，能说清实质连接），拒绝仅同大领域/通用词/“两篇各自做了什么”；只输出 JSON `related:true/false`。
- 初始 240 结果：yes=70<96（容量门未过）。
- **预注册偏差（披露）**：在看到初始 240 全部结果后，追加确定性扩审规则：从剩余 788 池中按 seed 20261229 抽 240（无放回、不重复、不按结果挑对），同 prompt 重审；扩审前冻结扩展样本与 prompt（`p2r2_relation_sample_expand.json`；head sha 同）。该扩审规则不是初始预注册的一部分，报告须标 deviation；不得据此升格 confirmatory。
- 扩审结果：总 480 judged，missing=0；**relation-yes=137**（初始 70 + 扩审 67）≥96；no=343。
- 24 pair pilot 抽样：从 relation-yes 137 中按 seed 20261227 随机排列，greedy 取 **doc-disjoint** 24 pairs（48 docs）；`p2r2_pilot_pairs24.json` sha256 `f939a31ccf710054…`（meta `p2r2_pilot_pairs24_meta.json`）。配对后不再替换/补样。

## 3. Author（prompt v4，frozen）
- 模型：DeepSeek API `deepseek-v4-flash`；3 批 ×8 pairs；批序固定；`p2r2_author_prompts/p2r2_author_prompt_1..3.md`（prompt head sha256 `8184eb90debae8de…`）。
- Prompt v4 核心（worker1 审计）：单一自然问句（恰一问号且句末，无内部句号/分号/换行/编号/连接词拼问）；**both_required 单文本消融**（单篇能完整答或删去该篇答案仍完整 ⇒ usable=false；背景/前提/动机/借鉴不算承重）；**反泄漏零容忍**（禁止翻译/近义改写/压缩 quote 或结果数字进问句；LCS≤15；quote 20–120 逐字、非标题/套话）；7-key strict schema `{"pid","usable","query","answer","quote1","quote2","note"}`；允许 usable=false（合法弃题）。
- 重试：仅传输/截断可对同一 prompt 重试一次；验证失败不得重跑择优；missing 计 invalid。

## 4. Validator v4（deterministic，frozen）
- 解析回复最后 JSON 数组；严格 7 键；`usable` 必须 JSON bool；usable=false 显式空字段+note 记 `unusable_by_author`（不计 schema invalid，但计入 usable 门）。
- 逐条：quote1/2 在对应 full abstract N_v3 中且非互换、20–120 非空白字符；quote 可在至少一个 chunk 找到（保留 P2 单元定义；若 quote 跨 chunk 边界则计 invalid，属已披露边界 attrition）；quote 不相等/不包含；问句恰一个问号且在末位、无 `。！；;\n`、无编号/两问连接、无 label 元话语；LCS(query, text)≤15；query 不含 quote/answer；记录 flags：`premise_bridge_suspect`（既然/在…背景下/当…时）、`multi_interrogative_suspect`、`numeric_leak_suspect`（quote 数字进 query）。
- 实现与 hash：`validate_p2r2_pilot.py` sha256 `4b9c908093a42daf…`；`build_p2r2_author_prompts.py` sha `53ac03d0061be3c9…`。

## 5. Independent semantic audit（Gate 主判）
- 独立异家族 judge：**WorkBuddy **Hy4.1 flash**（用户指定；UI 回复须含 `Hy4.1 flash` 标签核验；`wb_send_prompt.py` sha `43604fcca6f1dcc0…`，model select/stability 已修复并经自测）**；盲于 author 模型（Hy4.1 ≠ DeepSeek）；全量审所有 usable pairs；batch=4，seed 20261228 shuffle（`build_p2r2_semantic_audit.py` sha `081ed9cde6ebfba2…`；prompt head sha 记录于生成后 meta）。若批次 incomplete/transport，允许同 rubric 拆小批重试；**审计完成率必须 100%**，不许 partial 通过/不许同家族顶替。
- 审计结构字段（worker1 v4）：`natural, one_question, mechanical_parallel, text1_only_can_answer, text2_only_can_answer, other_text_role(required_fact|background|premise|definition|motivation|redundant|none), both_required, leakage, leakage_type(none|verbatim|translation|paraphrase|compression|numeric|answer_leak), leakage_evidence, reason`。
- Compare 为主：both_required=true 仅当 text1_only_can_answer=false 且 text2_only_can_answer=false 且 answer 同时用两篇承重事实；leakage 包含中文翻译/近义改写/压缩/结果数字。
- 同家族 DeepSeek screening 可选，仅作 triage，**不作 gate**；若其与 Hy4.1 在 both_required/leakage 有分歧：记录并交预注册第三独立裁决（若非 generator 家族且可用），否则分歧项按 fail 计。

## 6. Pilot Gate 与停止线（frozen）
- Go（全部满足）：
  - usable≥22/24；
  - invalid≤2/24（schema/quote/硬规则失败；unusable_by_author 单列但计入 usable 门）；
  - natural≥22/24；
  - one_question≥22/24；
  - both_required≥22/24；
  - leakage=0；
  - 独立异家族审计完成率=100%；
  - **硬 veto**：任一 valid pair 被独立 judge 判 `both_required=false` / `text1_only_can_answer=true` / `text2_only_can_answer=true` / `mechanical_parallel=true` / `other_text_role!=required_fact` / `leakage=true`（任一类型）即 Pilot Stop，不能用总量≥22救。
- Stop：任一上述不满足 → **Pilot Stop**；不扩 560、不跑主检索实验、不补样、不 pool 旧 pilot。
- 通过后也仅代表 24-pair gate 通过；24 条不能证明 invalid≤10%，须报 exact CI；扩 560 需另立预注册。

## 7. 不能说的话
- 不能说 P2R-2 已解决 both_required/leakage；不能说 P2R-2 是外部复现/确认性；不能把 relation prefilter=yes 当 both_required；不能把 Hy4.1 审计=人审；不能把 4/23 或部分审计当通过；不能事后换 judge/调阈值/合并旧 pilot；不能因 24 条 Gate 过了就说 560 ready。
