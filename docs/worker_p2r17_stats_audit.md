# P2R-17 独立统计/声明审计（Worker29，运行前静态审计）

> 审计类型：运行前静态审计（pre-execution static audit）。**未调用 LLM/生成/判分，未联网，未运行任何模型，未修改旧文件。**
> 审计对象：`p2r17_proposal.md`（2026-12-28，40 行）、`advisor_reply_p2r17.md`（27 行）、`advisor_prompt_p2r17.md`；冻结输入 `p2r10_bank.json`、`p2r13_rerank_raw.json`、`p2r15_fusion_results.json`、`definitions_spec.md` §4/§8/§9/§10、`metric_registry.md`；旁证 `p2r10_prereg.md`、`p2r10_report.md`、`p2r13_report.md`、`p2r15_report.md`、`p2r10_bank_checks.json`、`p2r10_semantic_audit_results.json`。
> 时点说明：截至 2026-12-28 02:38，工作目录只有 `p2r17_proposal.md`、`advisor_prompt_p2r17.md`、`advisor_reply_p2r17.md`；尚无 P2R-17 生成 prompt、生成回复、judge prompt、jid 映射、结果、selfcheck、report、manifest。因此运行对象（120 unique/10 batches/页脚/parse/QA/报告扫描/运行后 hash）均标“未核”；本报告只对 proposal 与可冻结输入做静态复核。

## 摘要（≤500字）

结论：当前 p2r17_proposal.md 不能冻结。阻断：(1) 仅 4 臂/96 答案/8 judge batches，缺 RERANK5；要求 5 臂（含 RERANK5）、120 unique jid、10 batches×12、24/臂，并补 RERANK−BASE、FUSE−RERANK 等对比。(2) ORACLE2 为 2 chunks（均值 1155 字符），仅 top5（2293–2536）的 0.45–0.52 倍，只能作可用性上界参照，不入 2×2。(3) 须披露 gold_answer 是 DeepSeek v4 flash 作者答案（与 generator 同模型）；Hy4.1 单一 judge、同 clean-gate 家族、非第三家族/非 human、不见 passages；无 p/CI/bootstrap、confirmatory_supported=0。复核通过：bank 24/24、48 units；DB 255/1241；all@5=BASE/RERANK/FUSE 6/11/10，ORACLE2 24/24；FUSE 公式与哈希一致。

## 1. 审计判定

**判定：阻断（blocked，不得按当前 proposal 冻结）。** 当前提案是一个可修的探索性诊断草案，但与本轮审计清单存在一处结构性不一致（缺 RERANK5，导致 4 臂/96/8 与 5 臂/120/10 不一致），并缺少若干硬性披露与预检项。按第 8 节修改后可**条件性冻结**为 answer-layer exploratory diagnostic；仍只能称 exploratory / non-confirmatory，不能称 answer accuracy 验证或 RAG 端到端确认。

判定依据：
- 当前 `p2r17_proposal.md:11-15` 只列 `NO_CONTEXT / BASE5 / FUSE5 / ORACLE2` 四臂；`:21` 写 `4 arms ×24 = 96`、`8 batches`；`:35` 写 `4 arms ×24 answers; judge 96 answers`；`:38` 写 `judge 96 unique jid/8 batches`。本轮清单要求 5 臂（含 `RERANK5`）、`120` unique、`10 batches`、`24 per arm`；`RERANK5` 已在 `p2r13_rerank_raw.json` 的 `per_query[*].rerank_top5` 中可用（24/24 长度 5，`rerank_top5 == rerank_top100[:5]`，all@5=11/24），不需要新检索/新模型。
- 提案未显式写出 ORACLE2 与 top5 的 **chunk 数/上下文长度不匹配**（advisor Q2 已指出）；静态测得 ORACLE2 均值 1155.4 字符、top5 均值 2293–2536 字符，中位比值 0.447–0.519。
- 提案未显式披露“gold_answer 为 LLM 作者答案（DeepSeek v4 flash）而非 human gold”“generator 与 bank author 为同一模型（不只同家族）”“judge Hy4.1 与 bank clean-gate 同家族，因此不是独立于 gold 的第三家族”“judge 不见 passages，不能测 faithfulness/citation correctness”。
- 提案未给出 jid 随机 seed、映射文件分离、120 unique/10 batches 的具体双向校验、每 batch 不重复 pid、候选答案的 arm 泄漏扫描、报告扫描的坏样本测试细节、运行后前后哈希清单。

## 2. 输入与静态复核（本次实际重算）

### 2.1 输入哈希与冻结一致性（均通过）

| 文件 | 大小 | sha256 | 对照 |
|---|---:|---|---|
| `p2r10_bank.json` | 38401 | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | 等于 `p2r13_rerank_raw.json.meta.protected_sha_before/after`、`p2r10_manifest.json` |
| `p2r13_rerank_raw.json` | 188015 | `b8a44469f919f7bb4654042729ebad2c5b858cd7fe38ca475a67e3c4574f7e65` | 等于 `p2r15_fusion_results.json.banks.P2R10.raw_sha256` |
| `p2r15_fusion_results.json` | 189894 | `b70ad06e47b2f3f4c66544890c1151f74b616551feab38e81200e5d734e8b0c5` | 新保护对象（运行前记录） |
| `rag_p2_arxiv_ext_bge_b.db` | 5103616 | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | 等于 P2R-13 protected_sha |
| `definitions_v3.py` | 2174 | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | 等于 P2R-13 protected_sha |
| `definitions_spec.md` | — | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` | v3 定义 |
| `metric_registry.md` | — | `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4` | v3 registry |
| `p2r10_bank_checks.json` | — | `956256ac5ebcc55a22c20e2e5fbbf2c4fc459890b84cc187a00ccf67fba8ca3d` | 等于 `p2r10_manifest.json` |

（运行前应把以上全部路径列入 `p2r17_manifest.json` 的 before/after 哈希，并以程序断言比对，不靠手抄。）

### 2.2 Bank / 语料计数（通过）

- `p2r10_bank.json`：`n=24`；`usable=true` 24/24；`answer` 非空 24/24；`pid` 唯一 24；`query` 唯一 24；`48 units`（每条 `len(acc1)=1`、`len(acc2)=1`，48/48）；`acc1 != acc2` 24/24；`A_doc != B_doc` 24/24；`43 docs`。
- `rag_p2_arxiv_ext_bge_b.db`：`chunks=1241`、`docs=255`（与 proposal `:10` 一致）；`heading` 空 0、`text` 空 0；DB `id` 为 1-based、实验 chunk id 为 0-based（`definitions_spec.md` §1）；bank `acc1/acc2` 的 48 个 id 均落在 0..1240。
- 可接受集静态复核（canonical N、**body text only**）：48/48 unit 的 `A_u` 与 bank `acc1/acc2` 完全一致。重要反例：若把 `heading+"\n"+text` 拼接后匹配，HQ09 的 quote2 会在 chunk 903 产生假命中（heading 末尾 `Merging` 与正文开头 `uided…` 拼成 `…merginguided…`→`guided`）；因此 **coverage/acceptable set 必须只对 body text 计算**，生成上下文可含 heading 但不得污染 A_u。
- 静态泄漏检查：24 条 `N(answer)` 完整出现在任一 chunk（body+heading）中 0/24；`N(quote)` 出现在 `N(answer)` 中 0/48；每条 quote 在 body 中仅命中其指定 doc 的 1 个 chunk（48/48）。`answer` 长度 86–180 字符（中位 146）；`query` 中位 41.5 字符。
- 依赖登记（24 条不是 24 个独立文档/事实）：5 个共享 doc / 10 条 query：`arxiv:2506.23611`(HQ07,HQ15)、`arxiv:2507.05248`(HQ10,HQ21)、`arxiv:2509.13211`(HQ14,HQ22)、`arxiv:2502.19982`(HQ16,HQ20)、`arxiv:2510.00705`(HQ17,HQ26)；4 个共享 acceptable chunk / 8 条 query：`23`(HQ07,HQ15)、`664`(HQ10,HQ21)、`859`(HQ14,HQ22)、`562`(HQ17,HQ26)。另有 `p2r13_report.md:8` 记录的 HQ10/HQ21 near-dup（同 doc 同 chunk、quote N-LCS=30）。P2R-17 为 P2R-10 bank 的再次探索，且 P2R-15 结果可见（`p2r15_report.md:4,8`）；必须标 `post_hoc` / `researcher_df=unaccounted_post_hoc_design_selection` / `blind_to_trigger_evidence=false`。

### 2.3 覆盖重算（通过，与 P2R-15 一致）

公式（`definitions_spec.md` §3、`metric_registry.md` §1）：`cov_u(k;B,q)=1[∃c∈L_B(q)[:k]∩A_u(C)]`；`all_required_units@5;B(q)=1[∀u cov_u=1]`；`B=100, k=5`。

| 臂 | 重算 all@5 | all@5=1 的 query | P2R-15 对照 |
|---|---:|---|---:|
| BASE (EN_RRF_B100) | 6/24 | HQ03,HQ13,HQ17,HQ21,HQ25,HQ27 | 6/24 |
| RERANK (B=100) | 11/24 | HQ06,HQ09,HQ10,HQ13,HQ14,HQ17,HQ18,HQ19,HQ21,HQ25,HQ27 | 11/24（`p2r13_report.md:31-32`） |
| FUSE_RRF_B100 | 10/24 | HQ06,HQ09,HQ11,HQ13,HQ14,HQ17,HQ19,HQ21,HQ25,HQ27 | 10/24 |
| ORACLE2 | 24/24（by construction） | 全部 24 | — |

- 覆盖配对（仅覆盖，非 answer score）：RERANK−BASE `b=6`（HQ06,HQ09,HQ10,HQ14,HQ18,HQ19）/`c=1`（HQ03）/`tie=17`；FUSE−BASE `b=5`（HQ06,HQ09,HQ11,HQ14,HQ19）/`c=1`（HQ03）/`tie=18`；FUSE−RERANK `b=1`（HQ11）/`c=2`（HQ10,HQ18）/`tie=21`。均与 `p2r13_report.md:42`、`p2r15_report.md:45-47` 一致。
- `FUSE` 公式复核：`score(c)=1/(60+rank_base(c))+1/(60+rank_rerank(c))`（仅在 `BASE_top100 ∪ RERANK_top100` 上，`depth=100`），`tie=(-score, chunk_id)` 升序，取前 5。按此重算 24/24 的 FUSE top5 覆盖为 10/24，并与 `p2r15_fusion_results.json` 的 `rank_diagnostics` 逐条一致（mismatch=0）。提案 `:14` 只写了 `RRF(k=60)(...)`，**必须补 `depth=100` 与 `tie=(-score, chunk_id)`**。
- 候选池不变量：24×`base_top100`/`rerank_top100` 均 100 unique、集合相同；并集 935 unique、id∈[0,1240]；`rerank_top5==rerank_top100[:5]` 24/24；`p2r15_fusion_results.json.checks.candidate_permutation_n=24`、`base_regression_ok=true`。

### 2.4 上下文长度与重叠（静态描述；ORACLE2 不匹配的量化证据）

按 `heading+"\n"+text` 求和（字符）：

| 臂 | 每 query 上下文字符均值 | min–max | 相对 BASE5 中位比值 |
|---|---:|---:|---:|
| BASE5（5 chunks） | 2293.1 | 1556–2885 | 1.00 |
| RERANK5（5 chunks） | 2535.8 | 1765–2932 | — |
| FUSE5（5 chunks） | 2506.8 | 2021–2926 | — |
| ORACLE2（2 chunks） | 1155.4 | 1103–1189 | 0.519（对 RERANK5 0.447；对 FUSE5 0.464） |

- 同 k=5 的 BASE/RERANK/FUSE 也非等字长（均值 2293/2536/2507，差约 10%）；top5 集合高度重叠：`|BASE∩RERANK|` 均值 2.96、`|BASE∩FUSE|` 3.54、`|RERANK∩FUSE|` 4.21（RERANK=FUSE 的 5 chunks 有 10/24 query）。因此同 k 对比也是“同候选池 top100 内的不同选择/排序”，不是独立臂。
- **ORACLE2 是 2 chunks 对 5 chunks、且字符数约为其 0.45–0.52 倍**；只能作为“提供两条 acceptable chunks 的 oracle 可用性上界参照”，不能作部署方法或等量/等预算比较，也不是严格数学上界（5 chunks 可能含额外有用上下文，而 2 chunks 更短）。提案 `:15, :33` 必须把这一点写实。

## 3. 审计点 1：定位/披露

| 项 | 判定 | 证据/问题 |
|---|---|---|
| answer-layer exploratory diagnostic | 部分 | `:1, :4, :6, :34` 定位为 exploratory diagnostic；但 `:33` 用“验证 all@5=1 是否足够”、`:33` 写“说明 quote coverage 非 answer 的必要条件”，措辞过强，须改成“描述性列出/本样本内观察”。 |
| 非 answer accuracy 验证 / 非 confirmatory | 通过（措辞需改） | `:6, :34, :40`；`confirmatory_supported=0`；但 `:33` “验证”与之冲突，须统一为 descriptive。 |
| generator=DeepSeek 与 bank author 同家族 | 部分（须加强） | `:17` 已说同家族；核实：`p2r10_prereg.md:8,12` 的 relation judge 与 author 均为 **DeepSeek v4 flash**；即 P2R-17 generator 与 bank author 是**同一模型**（不只同家族）。须写“same model as author（DeepSeek v4 flash）”，并披露 gold 与 generator 可能风格/先验同源。 |
| judge=Hy4.1 单一、非第三家族/非 human | 部分 | `:6, :27, :28, :35` 已说 limited；核实 `p2r10_prereg.md:17` 的 bank clean gate 正是 **WorkBuddy Hy4.1 flash**（clean 32/34；bank 24 来自 clean）。因此：judge 只有 1 个家族、不是 3-family panel；且该家族已参与 gold 的 clean gate，**不是独立于 gold 的第三家族**；无 human、无 κ/QWK/ICC；Gate D D1/D4 不满足（`definitions_spec.md` §10 D1/D4）。必须写明“single LLM judge, same family as bank clean gate, limited/not Gate D pass”。 |
| gold_answer 为 LLM 作者答案 | 缺失/须补 | `:9` 仅说 `answer` 为 gold answer；`:2` 标题、`:3` 触发语境均未明示作者模型。须写“gold_answer = DeepSeek v4 flash 作者答案，非 human gold；bank clean gate 只查 leakage/mechanical/natural/one_question/hard_clean（`p2r10_semantic_audit_results.json.gate`），不是答案真值 gate”。 |
| n=24 | 通过（须加依赖） | `:4, :6, :9, :34`；但必须补：24 条配对 query（不是 120 独立样本）、5 shared docs/4 shared chunks、near-dup、one bank/one corpus、LLM-written synthetic（`definitions_spec.md` §4）。 |
| ORACLE2 2 chunks vs top5 5 chunks 不匹配仅上界 | 部分/阻断 | `:15` 只说 2 chunks；`:0` 说 upper bound；`:33` 说 coverage=1 by construction。未写 2-vs-5 与长度不匹配；未说“非严格上界”。须补：2 chunks、均值 1155 字符、0.45–0.52×；仅 oracle 可用性上界参照；不入 2×2；失败原因需并列 context 长度/gold/judge/reader（`:4` 现已列 reader/gold/context，尚需加 judge）。 |
| 无 p/CI/bootstrap | 通过 | `:34`；但须确认不把 P2R-15 的 coverage CI 搬到 answer score；报告内不得出现任何 answer-layer p/CI。 |
| confirmatory_supported=0 | 通过 | `:6, :40`；须写入 JSON meta 与报告机器标签。 |
| 缺失的定位披露 | 缺失 | 未写：post-hoc after P2R-15（`:4` 只是触发证据，未标机器标签）、`bank_reuse`、`p2r15_result_visible=true`、`researcher_df=unaccounted_post_hoc_design_selection`、`inference_status=exploratory_only`、`human_blind=false`、`human_certified=false`、advisor 也是 DeepSeek v4 flash（`advisor_reply_p2r17.md:1`，仅咨询非 judge）、single generation/API 默认参数/无 seed 的方差未测。 |

## 4. 审计点 2：臂与对比

| 项 | 判定 | 证据/要求 |
|---|---|---|
| 5 臂 NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2 | 不符合（阻断） | 当前 `:11-15` 只有 4 臂，缺 RERANK5；须新增并全量更新计数（见 B1）。RERANK5 可直接取 `p2r13_rerank_raw.json.per_query[*].rerank_top5`（已验证 24/24），无需新检索/GPU/模型。 |
| 同 k 对比 BASE/RERANK/FUSE 同 5 chunks | 部分 | `:13-14` 只写 BASE5/FUSE5；补 RERANK5 后三者均 5 chunks、同 B=100、同候选池；须断言 chunk 数 5/5/5/2/0、顺序、id 精确一致；同时披露均值为 2293/2536/2507 字符、非等字长、top5 高度重叠（见 2.4）。 |
| ORACLE2 仅上界 | 部分 | 见审计点 1；改为“oracle 可用性上界参照（2 chunks，非等量/非部署/非严格上界）”；在所有涉及 ORACLE2 的对比表中标 `upper_bound_reference`。 |
| NO_CONTEXT 先验控制 | 部分 | `:12` 已写无 passages；须补：prompt 模板走“已知知识”分支，与 retrieval 臂**指令不同**，且 generator 与作者同模型（参数化先验/风格可能相近）；它是先验控制，不能据此证明“检索必要”，也不能把 NO_CONTEXT 的 score=0 全称“不知道/拒答”（score=0 混装 wrong/refusal/empty）。 |
| 配对 transitions | 不符合（缺项） | 当前 `:32` 有 BASE−NO、FUSE−NO、FUSE−BASE、ORACLE−BASE、ORACLE−FUSE；**缺 RERANK−BASE、FUSE−RERANK**。至少补齐清单 6 对：BASE−NO、RERANK−BASE、FUSE−BASE、FUSE−RERANK、ORACLE−FUSE、ORACLE−BASE；若“全报”按全部 pairwise，则 5 臂 C(5,2)=10 对全报（并在表头标注 ORACLE 相关为 mismatch 上界参照）。每对：3×3 分数列联表（`score_A ∈ {0,1,2}` × `score_B ∈ {0,1,2}`，Σ=24）、up/same/down 计数、b/c、discordant pid 列表；ORACLE 对的 `b/c` 须标 `upper_bound_reference_not_equal_budget`。 |
| 全报、不择优、无推断 | 缺失/须补 | 提案未写“全报所有预注册对比、不选最优臂/主对比、不以结果排序选臂”；须加：所有 24 条逐 query、所有对比表、所有分数格全报；无 p、无 CI、无 bootstrap、无“显著/趋势/接近显著/优于/提升/最优”；不因结果改 primary/删对比。 |

## 5. 审计点 3：指标/判分

- **逐臂分数分布**（`:31` 已要求，须补精确约束）：每臂 `n2,n1,n0`，`n0+n1+n2=24`；5 臂总 120；`mean_score=(n1+2*n2)/24` 仅作描述（ordinal 0/1/2 的算术均值，不是 accuracy；不乘 50 当百分比，不计算 CI/p）；同时报 `both_sides=true`、`difference_correct=true`、`hallucinated_or_unsupported=true` 的逐臂计数；建议同时给 `score×both_sides×difference_correct` 一致性表（检查判分自洽；不自洽不得静默改分）。
- **字段一致性**：先冻结操作定义：`both_sides`=两侧都有实质核心机制陈述（不只点名）；`difference_correct`=至少一个关键差异与 gold 一致且无相反陈述；`hallucinated_or_unsupported`=与 gold/query 矛盾或 gold/query 不支持的断言（**judge 不见 passages，所以不是对检索 chunks 的 faithfulness**）；`missing_key_points` 建议用固定标签子集（如 `A_core/B_core/key_difference/key_caveat`），不要自由文本；`reason` ≤60 字。预注册一致性规则：score=2 应满足 `both_sides ∧ difference_correct ∧ ¬hallucinated_or_unsupported ∧ missing_key_points=∅`；若违反、或 score=0 却 `both_sides ∧ difference_correct` 等异常，记 `judge_inconsistent` 并按 Stop/报告处理，不得事后重编码。建议在 schema 增 `refusal_or_empty`（或 `failure_mode`）与 `uncertain` 布尔，以区分 score=0 的 wrong/refusal/empty 与 judge 不确定；若不加，至少用 reason 统计并披露 score=0 是混合类。
- **覆盖×分数 2×2**（`:33` 仅 BASE/FUSE，须补）：定义 `N_{cs}=#{q: cov_A(q)=c, 1[score_A=2]=s}`，`c∈{0,1}`，`s∈{0,1}`，`ΣN=24`。对 `BASE5/RERANK5/FUSE5` 各报一张（三张都报，不择优）；`ORACLE2` 的 `cov≡1` 由构造，单列 `24/24 (by construction)`，**不进 2×2、不作充分性证据**；`NO_CONTEXT` 无检索、coverage 未定义，记 `NA`，不得编码为 0。每张表报四格 + 行/列边际 + 四格 pid 列表；可选附 3×3（coverage 0/1 × score 0/1/2）。**不得**做 Fisher/chi-square/任何检验；不得因某格为 0 或非 0 宣称 all@5 充分/必要。
- **措辞修正**：`:33` “验证 all@5=1 是否足够”改为“在本样本中列出 all@5=1 且 judge score<2 的 query（描述性；不能推出充分性）”；“all@5=0 但 score=2（若存在，说明 quote coverage 非 answer 的必要条件）”改为“若本样本出现该格，仅说明在本 judge/本样本下存在不覆盖两 unit 但得 score=2 的候选；可能来自单侧证据、模型先验（同作者模型）或判分偏差，不能推出 coverage 非必要”。`definitions_spec.md` §4 与 §9 明确：answer accuracy 未测，LLM judge 不作真值；`metric_registry.md` §4 将 answer correctness/faithfulness 列为 unavailable。
- **judge score 的边界**：`score=2` 只能写“该单一 Hy4.1 judge 按本 rubric 判 correct”；不能写 answer accuracy、human gold、faithfulness、citation correctness、正确率、准确率；不能写“gold 为真值”。`gold_answer` 是 DeepSeek v4 flash 作者答案；bank clean gate 不是答案正确性 gate；judge 与 clean gate 同家族。`score=0` 也不能写“hallucination 率”（`hallucinated_or_unsupported` 仅是 vs gold/query 的标记，且 score=0 混装 wrong/refusal/empty）。`mean_score` 仅描述性。

## 6. 审计点 4：预检/盲化/Stop

当前 proposal 已有若干正确要求（`:17` 生成 QA、`:21-27` jid/页脚/parse/Stop、`:38-39` preflight/Stop），但需要补强到可执行、可双向校验：

### 6.1 生成（5 臂 ×2 batches×12 = 10 batches；120 answers）

- 预检：bank 24/24（pid 唯一、usable、answer/query 非空、acc1/acc2 各 1、acc1≠acc2、A_doc≠B_doc）；DB 255/1241；acc chunk 0-based→DB id+1 存在且 body 含 quote（48/48）；BASE5/RERANK5/FUSE5/ORACLE2 上下文长度分别 5/5/5/2、NO_CONTEXT 0；逐 query 记录 chunk id 列表、顺序、格式、字符数；`BASE_top100`/`RERANK_top100` 24×100 unique、集合同、`rerank_top5==rerank_top100[:5]`；FUSE top5 按公式复算并断言与 P2R-15 一致（6/11/10）；ORACLE2 顺序固定为 unit A→B。
- **格式冻结**：提案 `:13` 写 `heading+"\n"+text`，`:16` 写“body 可附 heading”，`:15` ORACLE2 未写格式；必须统一为对所有臂固定（建议 `heading+"\n"+text`，NO_CONTEXT 空），不得“可附”；顺序固定、编号 `[1]...[m]`、不包含 doc_id/arm/coverage/gold；ORACLE2 与其他臂同格式，仅 chunk 数不同。
- Prompt/泄漏：`p2r17_gen_prompt.md` 模板部分不得含 gold/quote1/quote2/answer/coverage/arm 名；NO_CONTEXT 分支 0 chunks；retrieval 臂仅含 query+对应 chunks；chunk 内可含 quote（预期），但须断言 24 条 gold answer 逐字不在任何 chunk（本次静态 0/24）且不在模板；记录每 batch 实际 prompt 的 token/char 长度、模型上下文上限；**任何超限/截断即 Stop，不得截断 chunks**。
- 生成参数：冻结 exact model id（DeepSeek v4 flash 的 API model 字符串）、temperature/top_p/max_tokens 等实际参数（“API 默认”不可审计，须记录请求参数与响应 `model`/id/时间）；若响应 model 与预注册不一致→Stop；单次生成，无重复采样，方差未测须披露；批序固定（每臂 2 batches×12，按 bank pid 顺序或预注册切分）。
- 生成 QA（逐臂 24/24；总 120/120）：严格 JSON 解析（只接受 JSON 数组；是否允许 code fence 须先冻结规则，建议严格 raw JSON，无法解析→Stop）；按 pid join（不要求模型输出顺序与 bank 一致；若要求顺序须在 prompt 明示，否则按集合/唯一定义校验）；answer 为非空字符串；无缺失/重复/多余 pid；记录 `finish_reason`（`length`/截断即 Stop）；记录答案长度/换行；quote1/quote2 原文复制检测（N 归一化）仅记录、不得当 gate；gold answer 逐字/高 LCS 复制仅记录（检测参数化记忆/泄漏）；候选答案中 `[1]`、`材料`、`passage`、`根据给定`、`上下文`、`检索`、`来源` 等可能泄露 arm 的标记逐臂计数并记录；建议生成 prompt 明确要求“答案中不提 passage 编号/材料/来源/检索/上下文”，但不得事后删改答案。
- 技术失败：仅对 HTTP/网络/超时/空返回等**技术失败**用同 prompt 重发一次；记录两次尝试（raw、时间、finish_reason、model）；若第二次仍技术失败、或第一次已返回但内容/JSON/QA fail→Stop（不补样、不换模型、不改 prompt、不删 query）；不得对内容做重试选择。

### 6.2 Judge（120 unique jid，10 batches×12，24/arm）

- 映射与随机化：先冻结 seed（写入 prereg/manifest；不能只写“固定 seed”而不给值）；用确定性算法对 120 个 `(pid, arm)` 打乱并赋中性 `jid`（如 J001–J120）；生成独立映射文件（如 `p2r17_jid_map.json`，记录 seed、jid、pid、arm、batch），**映射不得出现在 judge prompt 中**；judge prompt 只含 jid、query、gold_answer、candidate_answer、rubric；不告诉 judge arm/generator/retrieval/实验假设/臂数/每 query 候选数。
- 批次设计：10 batches×12=120；建议每 batch 12 个**互不重复的 pid**（避免同一 query 的 5 个候选同批锚定），每条 query 的 5 个臂分到 5 个不同 batch；每 batch 的 arm 组成尽量混合（记录 arm 分布，不向 judge 展示）；批内条目顺序随机；不得按 arm 排批。校验：`len(set(jid))=120`；`len(set((pid,arm)))=120`；每臂 24；每 pid 5（若 5 臂）；每 batch 12 unique jid、12 unique pid；若任一不满足→Stop。
- 判分 schema：严格 JSON 数组/对象，12/批、120 总计；字段冻结为 `jid, score∈{0,1,2}, both_sides, difference_correct, hallucinated_or_unsupported, missing_key_points, reason(≤60字)`；建议增 `refusal_or_empty`/`uncertain`（见 5）；不得有多余 prose/缺字段/重复 jid/重复 (pid,arm)/非法类型；任一项不合法→Stop，不静默修复/重编码。
- 盲化/D3：rubric 必须明确“不看长度、语气、自信度、引用数量、来源/模型、是否像检索结果；只按事实要点与分数锚点评分”；不得使用 `definitions_spec.md` §10 禁用的全局 severity 词；`score=2` 的“等价”定义为语义等价、非逐字；说明 key points；未提及/不确定规则；不得出现“从用户角度/专家会认为/整体印象/大致正确/给部分分”等。judge 不见 passages，故 `hallucinated_or_unsupported` 只相对 gold/query，不是检索 faithfulness；rubric 应写明这一点以免 judge 过度推断“无 passage 证明即幻觉”。
- 交付/页脚：WorkBuddy Hy4.1 flash；每 batch 用复制按钮取完整回复（避免 prior innerText 截断），记录 raw 文件 hash、时间、页脚“已消耗|成本|模型”；页脚接受串与 P2R-10 一致（`Hy4.1 flash`/`hy4.1-flash-paid`），其他（MiniMax/Hy4/均衡等）→隔离 `INVALID` 且不入统计；建议任一 batch 错模型/缺页脚/缺项→Stop（若预先决定重发该 batch，最多一次、保留全部 INVALID 尝试并披露；不得混入统计）。判分开始前核对 WorkBuddy 模型菜单并截图。
- 盲化 QA（判分后、回映射后）：按臂报告答案长度、引用标记/“材料/passage”计数；若某臂明显不同，作为盲化局限披露（judge 可能从风格/长度/引用推断 arm）；仍不得删改答案。judge 批次间独立，避免把同一 query 多候选放在同一 prompt。
- Prompt 泄漏（judge）：不得含 quote1/quote2（作为锚点字段）、chunk ids、doc ids、coverage/all@5、arm 名、generator 名、检索方法、P2R 编号、其他 jid 的分数/映射；candidate_answer/gold_answer 内自然出现的词除外；实际扫描每个 judge prompt 并记录结果（运行后未核）。

### 6.3 报告扫描、Stop、Protected hash

- 报告扫描：必须有 `p2r17_report_check.py/.json`，实际扫描最终报告（不是只写“已扫描”）；必需标签至少包括：`exploratory`、`non-confirmatory`、`n=24`、`single LLM judge (Hy4.1)`、`LLM-authored gold (DeepSeek v4 flash; not human gold)`、`same-family`、`ORACLE2 upper bound reference (2 chunks vs 5; not equal-budget)`、`confirmatory_supported=0`、`no p/CI/bootstrap`、`human_blind=false`、`human_certified=false`、`5 arms / 120 answers / 10 batches / 24 per arm`（若采用 5 臂）；并检查 5 臂分数表、全对比表、三张 2×2（BASE/RERANK/FUSE）+ ORACLE2 单列 + NO_CONTEXT N/A 是否实际存在。禁词至少覆盖：answer accuracy、human gold、confirmatory、显著、p<、CI、bootstrap、QWK、κ、优于、提升、证明、RAG 端到端成功、reranker/FUSE 提升 accuracy、all@5 必要/充分、独立验证、泛化、修复成功、最优臂、ORACLE2 可部署、120 独立样本 等（**在肯定语境中**）。注入坏样本必须逐条必红：例如“显著提升 answer accuracy（p<0.05）”“all@5 是 answer 的充分必要条件”“Hy4.1 是独立第三家族 human gold”“ORACLE2 是可部署方法”“n=120 独立样本”。还须反向测：缺必需标签必红；空报告必红；否定语境（“不得说 answer accuracy”）不误报。**注意 prior `p2r15_report_check.py:8-14` / `p2r16_report_check.py:8-14` 的扫描按行跳过含“不得/不能/不称/不是/禁止/非/…/未/只”的行**，可能漏掉“非独立验证但显著提升”这类同行反例；P2R-17 应改为分句/邻近窗口扫描并对该反例做注入测试（入口条件不成立也须红）。
- Stop（任一触发即停，不补/不替换/不改配置，保留日志）：生成 batch 缺失/技术重试后仍失败/模型字符串变化/finish_reason=length/JSON 或 QA fail/24 或 120 不齐/上下文 chunk 数或顺序或 id 不符/prompt 含 gold 或模板泄漏/quote-gold 断言失败/token 超限截断；judge batch 缺失/错模型页脚/INVALID/parse fail/12 或 120 不齐/jid 映射不符/重复或缺失/字段非法/判分自洽性失败/候选答案泄漏严重到无法盲化；任何事后改 rubric/臂/query/judge/model/prompt/seed/映射；任何旧输入 hash 变化；报告扫描失败或坏样本未红；任何 n<24 或选择性删样。
- Protected hash：运行前/后记录并断言不变：`p2r10_bank.json`、`p2r13_rerank_raw.json`、`p2r15_fusion_results.json`、`rag_p2_arxiv_ext_bge_b.db`、`definitions_spec.md`、`metric_registry.md`、`definitions_v3.py`、`p2r10_bank_checks.json`（及新增的 prompt/模板/映射；文件 hash 写入 `p2r17_manifest.json`）。已核当前值见 2.1；运行后为未核。
- 独立复算：`p2r17_selfcheck.py` 从原始 judge 回复 + 映射 + bank + 覆盖重算所有臂计数/transitions/2×2/均分，并与报告表格逐项比对（同一函数产出，不以手抄数对账）；重算覆盖 6/11/10/24 并断言；复算 ORACLE2 24/24。

## 7. 空式/恒真风险（必须写进报告）

1. **ORACLE2 coverage=1 是构造恒等**：任何“all@5=1 时 judge score 更高”的统计若把 ORACLE2 算进去即为同义反复；ORACLE2 不进 2×2，只单独报 24/24 + score 分布。
2. **ORACLE2 不是严格上界**：2 chunks 且长度约 top5 的 0.45–0.52×；若 ORACLE2 仍 score<2，可能是 context 长度/gold 口径/judge/reader 任一；若 ORACLE2 score=2，也只说明这 2 条 acceptable chunks 在该 judge 下足够，不证明 top5 或 coverage 的充分性。
3. **NO_CONTEXT 不是干净“无知识”基线**：generator 与 bank author 同模型（DeepSeek v4 flash，作者答案由其生成）；NO_CONTEXT 可能凭参数化记忆/风格接近 gold；score=0 又混装 wrong/refusal/empty。不能由 NO_CONTEXT 低分证明“检索必要”，也不能由 NO_CONTEXT 高分证明“上下文不需要”。
4. **2×2 稀疏与方向两侧**：n=24，四格可能含 0；`all@5=1 & score<2` 不能证充分性失败（可能是 judge/gold 口径）；`all@5=0 & score=2` 不能证 coverage 非必要（可能是单侧证据/模型先验/judge 偏差）。只能描述本样本格计数，不做检验、不外推。
5. **judge score 与字段可能自洽性恒真**：`both_sides/difference_correct` 由同一 judge 产出，不能当作与 score 独立的“验证”；若 rubric 强制 score=2 必须 both_sides=true，则交叉表可能是构造性的；仍应报告原始交叉表与不一致情况，不能把子项当独立证据。
6. **同 k 臂不正交**：BASE/RERANK/FUSE 共享同一 top100 候选池，top5 重叠均值 2.96/3.54/4.21；RERANK=FUSE 有 10/24 query 完全相同；paired transitions 只利用同一 query 内配对，不是 120 个独立观测；无 p/CI，不能推断“谁更好”。
7. **覆盖与上下文格式不同**：coverage 用 body-only A_u（canonical）；生成上下文可含 heading；heading 与 body 边界可能拼出假 quote（HQ09-B 例），必须只用 body 计 A_u；同时说明 coverage 不度量 heading 信息或语义充分性。
8. **24 条非随机、非独立**：来自 P2R-10 24 clean（clean 32 中选/冻结，LLM 作者、LLM clean gate），非人类盲测；5 shared docs/4 shared chunks、near-dup；P2R-10 已被 P2R-11/12/13/15 使用；P2R-17 是结果可见后的 post-hoc 探索；n=24 不外推。
9. **单次生成/默认参数不可复现**：每 query/arm 只生成 1 次，温度默认、无 seed；不能把单个样本的分数差当稳定效应；不计算生成方差/重复性。
10. **judge 的 gold-相似性/同家族偏差**：judge 收到 gold_answer；Hy4.1 又做过 gold 的 clean gate；可能偏好与 gold 措辞/长度/结构相似的答案；且候选答案可能因“根据材料/编号”暴露 arm。报告应披露，并列长度/引用标记/与 gold 的词汇重叠仅作描述性协变量（不改变主计数，不作因果校正）。

## 8. 必须修改清单

### A. 阻断项（不改不能冻结）

- **B1（臂/计数）**：新增 `RERANK5`（`p2r13_rerank_raw.json` 的 `rerank_top5`）；把 `:4` 的“四种上下文”、`:11` 的“4 种上下文”、`:21` 的“4 arms ×24 = 96 / 8 batches”、`:35` 的“4 arms ×24; judge 96”、`:38` 的“96 unique jid/8 batches”全部改为 **5 臂 / 120 answers / 120 unique jid / 10 batches×12 / 24 per arm**；生成 5×2 batches×12=10 batches；补 `RERANK−BASE`、`FUSE−RERANK` 及清单全部 6 对（或 10 对全报）。若坚持不加 RERANK5，则必须删除所有 reranker 相关对比与主张并明确放弃该清单项（`advisor_reply_p2r17.md:23` 亦写明“若目标含 reranker 效应，应加同生成器/judge 的 RERANK5；否则不要提 reranker”）；但本轮清单明确要求 RERANK5，推荐直接加（无新模型/新检索）。
- **B2（核心披露）**：`gold_answer` 为 DeepSeek v4 flash 作者答案（与 generator 同模型，非 human gold；clean gate 不是答案真值 gate）；Hy4.1 为单一 judge、与 bank clean gate 同家族、非第三家族/非 human、Gate D limited/不通过；judge 不见 passages，故 score 仅“judge rubric/gold-answer agreement”，不是 answer accuracy/faithfulness/citation correctness；`confirmatory_supported=0`、无 p/CI/bootstrap；`human_blind=false/human_certified=false`；post-hoc after P2R-15、bank reuse、`researcher_df=unaccounted_post_hoc_design_selection`。写入报告开头 + JSON meta。
- **B3（ORACLE2）**：写明 2 chunks vs 5 chunks、均值 1155 vs 2293/2536/2507 字符、中位比 0.45–0.52；定性为 oracle 可用性上界参照（非严格上界/非部署/非等量）；不入 2×2；ORACLE 相关对比表标 `upper_bound_reference`；失败原因并列 context 长度/gold/judge/reader。
- **B4（coverage 2×2）**：补 RERANK5 的 2×2（共三张：BASE/RERANK/FUSE）；ORACLE2 单列 24/24 by construction；NO_CONTEXT 记 N/A 不记 0；每格+边际+pid 列表；不改用检验；把 `:33` “验证/说明”改为描述性、本样本、不作必要/充分结论；可将 2×2 扩为 3×3 补充但不得替代主表或择优。
- **B5（盲化/映射）**：写明随机 seed 数值、确定性 shuffle、`p2r17_jid_map.json` 独立保存且不进 judge prompt、120 unique jid / 10 batches×12 / 24 per arm / 每 pid 5 臂；每批 12 unique pid、臂混合；judge prompt 无 arm/generator/retrieval/假设/其他分数；候选答案 arm 泄漏标记（`[1]`/材料/passage/来源等）逐臂记录；D3 明确不看长度/语气/自信/引用数量/模型来源；增 `refusal_or_empty`/`uncertain` 或明示 score=0 混合类处理；判分字段自洽规则与 Stop。
- **B6（生成/judge 协议冻结）**：exact model id/版本、实际请求参数与响应 model/时间（不能只写“API 默认”）；每批 token/char 长度、上下文上限、finish_reason/截断检查；严格 JSON 解析规则；生成技术重试一次只限技术失败并留两次日志；judge 严格 schema/12 per batch/120 complete；WorkBuddy 复制完整回复、页脚 `Hy4.1 flash`/`hy4.1-flash-paid`、截图、错模型 INVALID 不入统计、无静默重试；全部 Stop 条件（见 6.3）。
- **B7（报告扫描/哈希/复算）**：`p2r17_report_check.py/.json` 必含必需标签、肯定语境禁词、注入坏样本逐条必红、缺标签/空报告必红、否定语境不误报；修正 prior 按行跳过含“非/未/只/仅”行的漏检；`p2r17_selfcheck.py` 独立复算并对照报告；`p2r17_manifest.json` 列 before/after hash（本次 2.1 值作为 before）；报告不得手抄未复算数字。
- **B8（格式/公式冻结）**：FUSE 公式补 `depth=100`、`tie=(-score, chunk_id)`；上下文格式统一为 `heading+"\n"+text`（NO_CONTEXT 0、ORACLE2 同格式按 A→B 顺序），删除 `:16` “可附 heading”的歧义；coverage 仅 body-only A_u、N()、0-based/DB+1，加 1-based 负控与 HQ09 heading 拼接负控；断言上下文 chunk 数 5/5/5/2/0 与 id/顺序；断言覆盖 6/11/10/24 与 P2R-15 一致。

### B. 强烈建议（不阻断但应做）

- **R1**：schema 增加 `refusal_or_empty`（或 `failure_mode`: wrong/refusal/empty/irrelevant/hallucinated）与 `uncertain`；使 NO_CONTEXT 的 score=0 可解释；报告 score=0 分解（若不加，报告须承认混合类）。
- **R2**：描述性记录 candidate 与 gold 的字符长度、N-gram/LCS 重叠、引用标记数（判分后按臂报告），用于展示 judge 风格/相似性偏差与盲化局限；不将其作主校正/因果结论。
- **R3**：若“全报”按所有 pairwise 解释，预注册 5 臂 10 对全报；至少 6 对必报；明确 ORACLE 对为 mismatch 参照；不设 primary、不择优。
- **R4**：报告区分“coverage（检索层，引用 P2R-13/15 冻结值）”与“judge score（answer 层）”，不在同一表混算；不引用 coverage p/CI 到 score。
- **R5**：可选的第二 judge（如再做）只作 secondary（DeepSeek judge 对 DeepSeek generator 按 §10 D1 仅 secondary）；当前不做则明示无 QWK/κ/ICC、无 inter-judge、无 human。
- **R6**：报告/JSON 设机器标签：`design_label=post_hoc_exploratory_answer_diagnostic`、`design_origin=post_hoc_after_p2r15_result`、`researcher_df=unaccounted_post_hoc_design_selection`、`inference_status=exploratory_only`、`bank_reuse=true`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`、`human_blind=false`、`human_certified=false`、`judge_panel=limited_single_family_Hy4.1`、`gold=LLM_authored_DeepSeek_v4_flash`、`generator=DeepSeek_v4_flash_same_as_author`、`oracle2=upper_bound_reference_2chunks_vs_5chunks`、`no_p_ci_bootstrap=true`。
- **R7**：报告扫描与 selfcheck 应在运行前先写、用合成/坏样本自测通过，再对真实输出运行；运行后若发现需要修改扫描规则，记录修改前后与原因，不覆盖历史。
- **R8**：若用户希望提高独立性与可解释性，可另起小规模 human/third-family 校准作为后续；本轮不要加入未预注册的 judge 或改 rubric。

## 9. 不可说清单与安全表述

### 不可说（即便只出现肯定句、摘要、表注、图注、结论、README 均不可）

- answer accuracy / 准确率 / 正确率 / 模型答对了 / answer correctness 被验证 / 回答正确率提升；
- human gold / 人类金标 / 人类校准 / human-calibrated / human-equivalent / 独立人工验证 / 人工一致 / QWK / κ / ICC / 评分者间一致性；
- confirmatory / 确认性 / 显著 / p<0.05 / CI / 置信区间 / bootstrap / 趋势 / 接近显著 / 非劣 / 等效；
- RAG 端到端成功 / 完整 RAG 已验证 / 检索增益已确认 / reranker 有效 / reranker 提升 answer accuracy / FUSE 提升 answer accuracy / FUSE 修复成功 / 最优方法 / 最好臂 / 优于；
- all@5 是 answer 的必要条件 / 充分条件 / all@5 足够 / all@5 决定 answer / coverage 保证正确；
- ORACLE2 是可部署方法 / ORACLE2 与 top5 等量 / ORACLE2 是严格上界 / ORACLE2 证明 reader 已到上限；
- judge score=2 = answer 正确 / gold 是答案真值 / LLM judge 是 human gold / Hy4.1 是独立第三家族 / 同家族 judge 独立；
- n=24 可外推 / 120 个独立样本 / 24 条独立文档 / 泛化到其他 bank/corpus/model/模型版本 / 独立验证 / 外部验证 / 确认性；
- 任何“不显著即无差异/等效”“所有对比都显著”“选出的最优臂”“修后指标会更好”的预测性/因果性断言。

### 安全表述模板

- “在本探索性 answer-layer 诊断中（P2R-10 frozen bank，n=24 配对 query；5 臂/120 答案；单一 Hy4.1 LLM judge；DeepSeek v4 flash 生成器与 LLM 作者参考答；无 p/CI/bootstrap；confirmatory_supported=0），本样本的 judge score=2 计数为 X/24（臂 A）vs Y/24（臂 B）。这是描述性计数，不是 answer accuracy、人类正确率或因果/确认性结论。”
- “在本样本中，all@5 与 judge score=2 的 2×2 计数为 …；ORACLE2 的 all@5=1 由构造，单列不入 2×2；NO_CONTEXT 无检索、coverage 为 N/A。不能由此推出 all@5 必要/充分。”
- “ORACLE2 提供 2 条 acceptable chunks（均值约 1155 字符，约为 top5 上下文的 0.45–0.52 倍），仅作 oracle 可用性上界参照；非部署、非等量、非严格上界；其得分仍受 context 长度、gold 口径、judge 与 reader 限制。”
- “judge score=2 仅表示该单一 Hy4.1 judge 按本 rubric 判 correct；judge 不见 passages，故不能度量 faithfulness/citation correctness；gold_answer 为 DeepSeek v4 flash 作者答案（与 generator 同模型），非 human gold；Hy4.1 与 bank clean-gate 同家族，非独立第三家族。”
- “NO_CONTEXT 为同生成器参数化先验控制；prompt 分支与 retrieval 臂不同，且 generator 与 bank author 同模型；不能据此证明检索必要或不需要。”
- “所有对比全报、不择优、无推断；n=24 不独立（5 shared docs/4 shared chunks、near-dup、bank 多次复用、post-hoc）；不外推、不称 confirmatory、不称 RAG 端到端成功。”

## 10. 未核清单

- 未核（对象尚不存在）：`p2r17_gen_prompt.md`、生成 batch prompts/replies、`p2r17_judge_prompt.md`、judge prompts/replies、`p2r17_jid_map.json`、`p2r17_answers*.json`、`p2r17_judge_results*.json`、`p2r17_analysis*.json`、`p2r17_selfcheck.*`、`p2r17_report_check.*`、`p2r17_manifest.*`、`p2r17_report.md`、`p2r17_prereg.md` 等；当前目录只有 proposal/advisor 文件。
- 因而不可能在本报告核实：实际 seed 与 120 unique/10 batches/24 per arm 的映射；每 batch 12 unique pid/臂混合；judge 页脚真值/复制完整性/parse 完整性；生成 QA/120 完整性；prompt 实际泄漏；candidate 答案的 arm 标记；报告扫描与坏样本；运行后 protected hash；API 实际 model 字符串/参数/token 截断；任何实际 score/2×2/transition 数字；judge 自洽性/不确定计数。
- 未做：LLM 生成/判分、任何模型加载/推理、联网、人工盲评、第二 judge、QWK/κ、重跑 P2R-13 reranker、重算 API tokenizer（仅有字符长度，无 token 数）、审 P2R-17 未来新增文件。
- 仅复核了已有冻结输入与静态派生（bank/DB/raw/fusion/哈希/覆盖/长度）；P2R-13 raw 的模型 preflight（2400 pairs、max 206 tokens、n_gt512=0）为既有记录，本次未重跑模型。
- 未核的先前结果：P2R-13/P2R-15 的报告数字本次已按冻结 raw 重算覆盖值并核对一致；但其模型运行日志/截图/页面交付本身未在本轮重验。

## 11. 文件引用索引

- 提案/顾问：`p2r17_proposal.md`（`:4, :6, :9, :11-15, :16, :17, :21, :26-27, :31-35, :38-40`）、`advisor_reply_p2r17.md`（`:1, :21, :23, :25, :27`）、`advisor_prompt_p2r17.md`。
- 定义/指标：`definitions_spec.md` §1（0-based id、N）、§3.1（A_u/all/recall）、§4（answer accuracy 未测）、§8（统计推断 v3.1）、§9（RAG 操作定义/no-retrieval vs oracle/LLM judge 不作真值）、§10（Gate D D1–D6）；`metric_registry.md` §1–§5；`definitions_v3.py`。
- Bank/语料：`p2r10_bank.json`、`p2r10_bank_checks.json`、`p2r10_manifest.json`、`p2r10_prereg.md:8,12,17`、`p2r10_report.md:9,14,16-19`、`p2r10_semantic_audit_results.json.gate`、`rag_p2_arxiv_ext_bge_b.db`。
- 前序检索/融合：`p2r13_rerank_raw.json`（`per_query[*].base_top100/rerank_top100/rerank_top5`；`meta.preflight/protected_sha_before/after`）、`p2r13_report.md:8,14,29-32,38-42`、`p2r15_fusion_results.json`（`banks.P2R10.arm_summaries/rank_diagnostics/checks`）、`p2r15_report.md:4,8-11,21-27,45-49,69-70`、`p2r15_report_check.py:8-17`（按行跳过的扫描弱点示例）。
- 新审查文件：本文件 `worker_p2r17_stats_audit.md`。
