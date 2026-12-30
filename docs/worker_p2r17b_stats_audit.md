# P2R-17B 独立统计/声明审计（Worker31；运行前/运行中静态审计）

> 审计类型：静态/本地审计（**未调用 LLM，未生成/判分，未联网，未修改任何旧文件**；仅读取与本报告写入）。
> 审计对象：`p2r17b_proposal.md`、`p2r17b_prereg.md`、`advisor_reply_p2r17b.md`、`p2r17_stop_report.md`、`worker_p2r17_stats_audit.md`、`p2r10_bank.json`、`p2r13_rerank_raw.json`；并实际复核 `p2r17b_gen_batches.json`、`build_p2r17b_gen.py`、`p2r17b_gen_prompts/*.md`（20 个）、`p2r17_contexts.json`、`rag_p2_arxiv_ext_bge_b.db`，以及审计期间新出现的 `p2r17b_gen_reply_NO_CONTEXT_1..4.md`、`p2r17b_gen_reply_BASE5_1..4.md`、`p2r17b_gen_reply_RERANK5_1.md`、`worker_p2r17b_design_audit.md`。
> 时点（+0800）：`p2r17b_prereg.md` 21:00:06；`build_p2r17b_gen.py`/20 prompts/`p2r17b_gen_batches.json` 21:00:26；`worker_p2r17b_design_audit.md` 21:04:50；生成 reply NO_CONTEXT_1 21:04:03、_2 21:05:05、_3 21:05:47、_4 21:06:24、BASE5_1 21:06:36、BASE5_2 21:06:56、BASE5_3 21:07:11、BASE5_4 21:07:22、RERANK5_1 21:07:48（**生成仍在进行，报告为 21:08 快照**）。prereg 写定时引用的 Worker30/31 两份审计均尚不存在（事后引用）。
> 本报告不依赖 Worker30 结论；凡引用其处均另标。

## 摘要（≤500字）

结论：**阻断；已发生协议违背**。（1）manifest/预检/judge 资产/自检未落盘，21:04–21:08 已生成 9 个 reply（54 条），违反 §4“运行前落盘并验证”；prereg 所引审计写定时未落盘。（2）实际上下文违反“不共享 doc/chunk”：RERANK5 b1 共享 doc（HQ01/06，已调用），b2 共享 chunk 1201（HQ12/14）；BASE5 b1 的 HQ04 含 HQ06 的 chunk 224 与 quote2（已调用）；build 仅查 gold doc，doc_disjoint 误导。（3）20/20 prompt 含 passages/材料/检索/未提供，NO_CONTEXT 带空 passages 键与分支，违反 §2；提案“出现即 Stop”与 prereg“只记录”冲突。（4）预注册正则命中 5/54 全为题意词“上下文”，漏掉 16/54 条“无法确认”。（5）通过：设计数学、coverage 6/11/10/24、FUSE 复算、标签/确认性 0。须修后重冻结重跑或 Stop；已生成 reply 不计入。

## 1. 审计判定

**判定：阻断（blocked），且当前运行已违反预注册，已生成的 54 条答案不得进入统计。**

判定依据（均见后文复算）：
- **流程违背**：prereg §4 第 29 行要求“运行前落盘 `p2r17b_manifest_pre.json` … 并验证”；截至快照 21:08 该文件、`p2r17b_jid_map.json`、judge batches、judge prompts、`p2r17b_report_check.*`、`p2r17b_selfcheck.*` 全部不存在，但 `p2r17b_gen_reply_NO_CONTEXT_1..4.md`、`BASE5_1..4.md`、`RERANK5_1.md` 已生成（9 个 reply/54 条），生成仍在继续。按提案 §4“任何协议失败即 Stop”的同一精神，已生成 reply 属非合规协议产物（或需整体标 INVALID 并重跑）。
- **分批失效**：prereg §2 第 17 行与预检要求“每 batch 内任意两条 query 的文档集合不相交（不共享 doc/chunk）”；`build_p2r17b_gen.py:7-12` 只对 bank 的 `A_doc/B_doc` 断言，未对实际 contexts 断言；实算发现实际上下文跨条共享（见 §5.2）。
- **prompt 违约**：prereg §2 第 16 行要求模板“**不提及材料/passages/检索/系统提示/是否提供材料**”；20/20 prompt 均违反（见 §5.3）。
- **扫描漏词**：预注册答案扫描词表不含 prompt 自身示例“我无法确认…”，已生成 54 条中 16 条带“无法(完全)确认”，却 0 命中；5 条正则命中全是题意词“上下文”。
- **未落盘审计先行**：prereg 第 3 行称依据 `worker_p2r17b_design_audit.md`（21:04:50 才落盘）与 `worker_p2r17b_stats_audit.md`（本报告，晚于 prereg），与 P2R-17 Stop 报告 §2.7 披露的“审计后到”同类。

## 2. 本次实际重算（冻结输入与运行状态）

### 2.1 冻结输入与上下文

| 项 | 重算值 | 与 prereg/旧审计 |
|---|---|---|
| bank | 24 queries；48 units（`len(acc1)=len(acc2)=1` 48/48）；43 docs | 一致 |
| sha256 | bank `310ee0b0…64dc87`；P2R13 raw `b8a44469…f4f7e65` | 与 raw.meta.bank_sha256、protected_sha_before 一致 |
| DB | 1241 chunks / 255 docs；48/48 quote 在指定 acc chunk 的 **body** 中 | 一致 |
| 上下文格式 | `heading+"\n"+text` 全文：BASE/RERANK/FUSE 120/120、ORACLE2 48/48 与 DB 逐字一致 | 无截断 |
| ids | BASE5=`base_top100[:5]`、RERANK5=`rerank_top5`、ORACLE2=`acc1+acc2`：24/24 零错配；`rerank_top5==rerank_top100[:5]` 24/24；top100 各 100 unique、集合相同 | 一致 |
| chunk 数 | 0/5/5/5/2（NO_CONTEXT/BASE/RERANK/FUSE/ORACLE2）×24 | 一致 |
| all@5（body-only A_u，要求两 unit 同时覆盖） | BASE 6（HQ03,13,17,21,25,27）；RERANK 11（+HQ06,09,10,14,18,19）；FUSE 10（RERANK−HQ10,18,19 +HQ11）；ORACLE2 24/24（构造） | 6/11/10/24，与 contexts 内 `coverage_all5` 逐条一致 |
| FUSE 复算 | `RRF k60, depth=100, tie=(-score,chunk_id)` 24/24 完全一致 | — |

上下文字符数（`heading+"\n"+text` 逐条求和）：BASE 均值 2293.1（1556–2885）、RERANK 2535.8（1765–2932）、FUSE 2506.8（2021–2926）、ORACLE2 1155.4（1103–1189）；ORACLE2/top5 逐 query 中位比 **0.519 / 0.447 / 0.464**（min 0.399–0.404，max 0.570–0.729）。同 k 三臂也非等字长（约 10% 差）；top5 跨臂重叠均值 BASE∩RERANK 2.96、BASE∩FUSE 3.54、RERANK∩FUSE 4.21（RERANK=FUSE 10/24）。
FUSE 并列敏感性（**prereg 未披露**）：HQ18 第 5/6 名 chunk 346 vs 348 的 RRF 分数相同（0.03128055），冻结 tie 取 chunk_id=346 → HQ18 all@5=0；若反向破 tie 取 348（acc1）→ FUSE all@5 由 10→11。

### 2.2 运行状态（快照 21:08）

- 已存在：`p2r17b_proposal.md`、`p2r17b_prereg.md`、`p2r17b_gen_batches.json`、`p2r17b_gen_prompts/`（20）、`build_p2r17b_gen.py`、`p2r17b_gen_reply_NO_CONTEXT_1..4.md`、`p2r17b_gen_reply_BASE5_1..4.md`、`p2r17b_gen_reply_RERANK5_1.md`（生成仍在进行）。
- 不存在：`p2r17b_manifest_pre.json`、`p2r17b_jid_map.json`、`p2r17b_judge_batches.json`、`p2r17b_judge_prompts/`、`p2r17b_report_check.*`、`p2r17b_selfcheck.*`、任何 judge reply、最终报告。
- 已生成 9 个 reply（54 条）：54/54 可 JSON parse、pid 顺序与输入一致、answer 非空；header `provider=deepseek model=deepseek-v4-flash`。**因无 manifest_pre/预检，按 prereg 不可采信。**

## 3. 审计点 1：定位/标签

| 项 | 判定 | 证据/缺口 |
|---|---|---|
| `answer_layer_exploratory_diagnostic_corrected` 等标签 | 通过 | prereg §0 第 6 行：`design_label`、`blind_to_trigger_evidence=false`、`p2r13_result_visible=true`、`p2r15_result_visible=true`、`design_origin="post_hoc_after_p2r15_and_p2r17_stop"`、`researcher_df="unaccounted_post_hoc_design_selection"`、`confirmatory_supported=0`、`inference_status=exploratory_only`、`human_blind=false`、`human_certified=false`、`author_batch_dependence_unidentifiable` |
| 无 p/CI/bootstrap | 通过 | §0、§4 第 31 行“不做 p/CI/bootstrap/显著性” |
| generator=DeepSeek 与 bank author 同模型 | 通过 | 已核 `p2r10_prereg.md:12` 作者为 DeepSeek v4 flash；prereg §0 写“同模型”（比旧审计“同家族”更强） |
| judge=Hy4.1 单一、非 human、同 clean-gate 家族 | 通过 | 已核 `p2r10_prereg.md:17` clean gate 为 WorkBuddy Hy4.1 flash；prereg §0 写明单一家族、非第三独立、非 human |
| gold_answer 为 LLM 作者答案 | 通过 | §0 明示“非 human gold” |
| ORACLE2 2 chunks 不等量/长度披露 | **部分** | 定性已写（“2 vs 5 chunks/长度不匹配、非严格等量上界/非部署、差异不可归因于 oracle 策略”），但 prereg 未落实测数值（2 chunks/1155.4 字符 vs 5/2293–2536；中位比 0.447–0.519），也未披露同 k 三臂字长不等与 top5 重叠 2.96/3.54/4.21（RERANK=FUSE 10/24） |
| 只称 arm-label blind，非真盲 | 通过 | §0“arm-label blind，非真盲”；§2 扫描 flags 作为证据（但词表有缺口，见 §5.6） |
| 不作因果/必要充分/answer accuracy | **部分** | §0 写“不是 answer accuracy/人类正确率/因果效应”；§4 不能说列了多数禁语；仍缺：`judge 不见 passages` 因而不能测 faithfulness/citation correctness、QWK/κ/ICC、一般性“优于/更好/提升”、`gold=真值`、`score=0=幻觉率`、`120 独立样本/24 条独立文档`、泛化/外部验证 |
| 其他应披露 | **缺失** | 120 条非独立（5 shared docs/4 shared chunks、HQ10/HQ21 near-dup、bank 多次复用）；单次生成/无 seed、方差未测；advisor_reply 亦为 DeepSeek v4 flash（仅咨询非 judge）；`p2r17_contexts.json` 复用自已 Stop 的 P2R-17 未明示 |

## 4. 审计点 2：指标/转移/coverage 2×2

| 项 | 判定 | 证据/缺口 |
|---|---|---|
| 每 arm score 2/1/0 exact counts（n=24）+ mean 描述 | 通过（需加注） | §4 第 31 行；应注 mean 只是 ordinal 0/1/2 算术均值，不乘 50、不当 accuracy |
| 子字段计数 | **部分** | 列了 `both_sides/difference_correct/hallucinated/refusal_or_empty` counts；缺 `missing_key_points` 计数（字段本身是 list）；`score=0` 仍混装 wrong/refusal/empty——`refusal_or_empty` 只能把 refusal+empty 与 wrong 分开，不能分 refusal vs empty |
| 逐 query 表 | 通过 | §4 第 31 行“逐 query 表” |
| 配对 transitions exact | 通过 | §4 列 6 对：NO_CONTEXT→BASE5、BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2 的 3×3 counts；建议 ORACLE 相关对表注 `upper_bound_reference_not_equal_budget`，并附 b/c 与 discordant pid 列表（可选） |
| coverage×score 2×2 | **部分** | 指定 BASE/RERANK/FUSE 三张、ORACLE coverage=1 单列、NO_CONTEXT N/A（通过）；但未定义格子（建议 cov∈{0,1} × score=2 / score∈{0,1}；明确“同臂配同臂”、四格+边际+每格 pid 列表、ORACLE2 不进 2×2）；未写 coverage 用 **body-only canonical A_u**（heading 拼接会在 HQ09 产生假命中，旧审计已示警） |
| 不做推断、不选 best | 通过 | “不做 p/CI/bootstrap/显著性；不选 best”；无检验 |
| 全报 | **缺失** | 未写“全报所有预注册对比/逐 query、不因结果删对比或设 primary”；建议补 |
| 判分自洽与复算 | **缺失** | 未预注册字段自洽规则（如 score=2 应满足 both_sides∧difference_correct∧¬hallucinated∧missing_key_points=∅；违背记 `judge_inconsistent` 不静默改分）；无独立 `selfcheck`（从 raw judge reply+映射+bank+覆盖同函数重算并逐项对报告） |
| 边界描述 | 通过 | §4“列 all@5=1 但 score<2、all@5=0 但 score=2 的 query（仅描述本样本模式，不称必要/充分）” |

## 5. 审计点 3：预检 / Stop / 盲化

### 5.1 Judge 分批设计（公式复核通过；文件未落盘）

按 prereg §3 独立复算：G1=pids[0:12]、G2=pids[12:24]；每组 k=0..4、`arm=(j+k) mod 5`（arms 固定 5 项）→ 10 batches×12=120；每 batch 12 个唯一 pid、同题无多臂、每臂 2–3 条（每批恰 2 个臂 3 条、3 个臂 2 条）；每 pid 出现 5 次且遍历 5 臂；120 个 (pid,arm) 对唯一全覆盖。**设计成立**。但 `p2r17b_judge_batches.json`/`p2r17b_jid_map.json`/judge prompts 均未生成（未核）。

### 5.2 生成 4×6 分批（**不通过**）

- 5 对 shared-doc queries 确已拆开（HQ07/15、HQ10/21、HQ14/22、HQ16/20、HQ17/26 分属不同 batch）✓；每 batch 6/6/6/6 ✓；gold `A_doc/B_doc` 集合内两两不交 ✓。
- 但按 **prereg 宣称的“实际上下文不共享 doc/chunk”** 复算：**失败**：

| 位置 | 实际事实 | 后果 |
|---|---|---|
| RERANK5 batch1 | HQ01 ids 含 223、HQ06 ids 含 224，同为 doc `arxiv:2601.10810` | 同批共享 doc |
| RERANK5 batch2 | HQ12 与 HQ14 的 RERANK5 均含 chunk 1201（doc `arxiv:2506.21035`） | 同批共享 chunk+doc |
| BASE5 batch1 | HQ04 的 passage chunk 224 正文含 HQ06 的 `quote2`（`specific factual dependencies linearly undecodable via deep-layer gradient reversal`；224 即 HQ06 `acc2`） | **同批出现另一条 query 的 acceptable chunk/金标 quote**（gold doc 不重叠，doc-only 检查完全漏掉） |
| 四臂并集 batch1/2 | 并集口径同样：batch1 chunk 224/doc `2601.10810`（HQ01,04,06）；batch2 chunk 1201/doc `2506.21035`（HQ12,14） | 跨臂证据在本批内互换 |

- 根因：`build_p2r17b_gen.py:7-12` 仅断言 bank `A_doc/B_doc`；`p2r17b_gen_batches.json` 的 `doc_disjoint:true` 是**错谓词的恒真断言**（应改名 `gold_doc_disjoint` 并另加实际上下文断言）。
- 可行性：以实际 contexts（4 臂并集 chunk）+ 跨条 gold quote 构建冲突图，**4×6 可行**（本次独立搜索到一个划分，如 `[HQ03,HQ04,HQ07,HQ10,HQ12,HQ17]`、`[HQ14,HQ15,HQ16,HQ21,HQ24,HQ26]`、`[HQ01,HQ02,HQ09,HQ11,HQ20,HQ22]`、`[HQ06,HQ13,HQ18,HQ19,HQ25,HQ27]`——**仅供修订参考，不能按结果择优**）。修后须重建全部 20 prompt 并重签 hash。

### 5.3 生成 prompt（**不通过**）

- 20/20 prompt 的模板均含：`passages` 12 次、`材料` 3 次、`检索` 3 次、`未提供` 1 次、`系统提示` 2 次；特指第 2) 条“若提供了 passages…”、第 3) 条“**若未提供 passages**：依据你已有的知识尽力作答…”以及第 4) 条“不要提及…材料…”。直接违反 prereg §2 第 16 行“不提及材料/passages/检索/系统提示/是否提供材料”（提案第 13 行同款，且提案同句自相矛盾地写“基于给定 passages（若存在）”）。
- NO_CONTEXT 4 个 prompt 每个 6 条均带 `"passages": []`，配合“若未提供”分支，**明示无上下文**（比 P2R-17 旧模板删掉了“明确这是无材料回答”，但条件分支/空键仍在）。
- 正向：20/20 可解析为 6 条、键精确 `{pid,question,passages}`；gold answer 逐字泄漏 0/24；`quote1/quote2/acc1/acc2/A_doc/B_doc/coverage_all5/ids/arxiv:` 均未出现为字段/标识（quote 文本自然出现在 passages，按修订条款合法）；固定示例 `{"pid":"HQ01",...}` 在所有 batch 相同（小瑕疵，易被模型照抄成 HQ01；建议改为与输入首条一致或去 pid 示例）。
- **提案 vs prereg 冲突**：提案第 14 行“任一出现 → 该臂标记文本暴露并 Stop，不重生成挽救”；prereg 第 18 行“**只记录，不自动 Stop**；若某臂 24/24 全含标 `textual_arm_exposure=true`”。顾问 Q1 明确要求避免词触发 Stop 致系统性中止，prereg 是意图版；**提案须同步修订**。
- 扫描词表问题：“上下文”是本题库内容词（HQ21 问“上下文信号”，已生成 NO_CONTEXT_3 的 HQ21 答案命中 3 次），会把题意词算成暴露；而 prompt 自己给的示例“我无法确认…”未入表（见 §5.6）。24/24 阈值过粗：应逐臂报命中率/逐词计数，作为“非真盲”证据而非闸门。

### 5.4 Judge 字段/页脚/Stop

- prereg §3 第 24 行：同一段先写“字段 **9 键**… `blind_notes?`”，又写“不要额外字段——确定为 **8 键**：`jid,score,both_sides,difference_correct,hallucinated_or_unsupported,refusal_or_empty,missing_key_points,reason`”。**编辑残留必须清除**，以 8 键为唯一 schema；`reason<=60字`、D3“不看长度/语气/自信/引用数量/模型来源；不脑补；gold 有误也不改判（记录）”已写 ✓。
- 缺：judge prompt 须明确要求“按输入顺序输出、只输出 JSON、无多余文字”（否则“顺序一致”的校验无依据）；严格 parse 规则（是否允许 code fence）；**明示 judge 不见 passages** → `hallucinated_or_unsupported` 只相对 gold/query，不是检索 faithfulness；`missing_key_points` 词表未定（建议固定标签如 A_core/B_core/key_difference/key_caveat）；`uncertain` 或 `failure_mode` 可选。
- 页脚：接受 `Hy4.1 flash`/`hy4.1-flash-paid` ✓；Stop：任一 batch 缺失/重复/parse fail/页脚不符 → Stop、不补判、不继续后续 batch、不分析部分结果 ✓。但“错模型/INVALID 不入统计”与“页脚不符→Stop”语义需统一（建议：出现即标 INVALID 且 Stop 该批、不入统计）。**未指定文件 glob 必须排除 `*_INVALID*`**（P2R-10 曾因 glob 吞入 INVALID 覆盖合法 batch）——须写死 `p2r17b_judge_reply_<数字>.md` 正则。
- 缺：候选答案不得事后删改/规范化（保持 raw）；不得在判分后改 rubric/换第二 judge（除非另预注册）。

### 5.5 预检、manifest、报告扫描

- prereg §4 预检项已列：gold 24/24 非空；上下文 ids 长度 5/5/5/2/0；coverage 重算 6/11/10/24；gen batch 文档不相交断言（**错谓词，见 §5.2**）；judge batch 12 unique pid、臂 2–3、无同题多臂、120 对全覆盖；prompt 无 gold/元数据；报告扫描（必需标签/禁词/注入坏样本必红）。✓ 框架在。
- 缺：上下文 **ids 精确列表/顺序**断言（提案有、prereg 省略）；120 unique jid 断言；prompt **禁词/模板**扫描；`p2r17b_judge_batches.json`/jid 映射文件生成与断言；**运行前 preflight 失败→Stop**、prompt 泄漏失败→Stop、protected hash 变化→Stop、事后改 rubric/arm/query/model/prompt/seed→Stop（旧 prereg 有、17B prereg 漏）；manifest 只写 `manifest_pre`，无 after/manifest_post 与 version；**“模型 hash”对 API/WorkBuddy 无定义**（应改为精确 model id 字符串 + 响应 model 字段 + 页脚断言 + WorkBuddy 菜单截图）。
- 缺：生成参数冻结——exact model id、temperature/top_p/max_tokens、响应 model 检查、`finish_reason`、每批 prompt 字符/token 与上下文上限、截断→Stop、超限不得截 chunk；单次生成/无 seed/方差未测披露。prereg 只写“DeepSeek v4 flash”。
- 报告扫描：仅一句“必需标签/禁词/注入坏样本必红”，**无脚本名、无标签清单、无禁词清单、无坏样本清单**。须在运行前写定并自测：缺必需标签红、空报告红、注入坏样本逐条红（含同行否定掩盖型如“非独立验证但显著提升 answer accuracy (p<0.05)”，修正 prior `p2r15/p2r16_report_check.py` 按行跳过“非/未/只/…”的漏检，改分句/邻近窗口），否定语境不误报；并在最终报告上实跑。
- 缺：独立复算 `selfcheck`（从 raw judge reply + jid 映射 + bank + coverage 同函数产出所有计数/3×3/2×2/均分，并对照报告；不手抄）。提案 §0(g) 自认 P2R-17 缺 selfcheck，但 prereg 未补。
- 缺：输出“仅 `p2r17b_*`”✓ 已写；protected 文件“运行前后不变”✓ 已写；`manifest_pre` 清单含 contexts/prompts/批设计/模型 hash/期望值/protected hashes ✓，但需同时落盘 hash 以程序断言，不手抄（本次已核 before 值：见 §2.1）。

### 5.6 已生成 reply 的暴露扫描（实证；不支持作为结果）

截至快照 21:08 共 9 个 reply / 54 条（NO_CONTEXT 1–4、BASE5 1–4、RERANK5_1）：

| 文件 | n/顺序/parse | 预注册正则命中 | “无法(完全)确认” | 备注 |
|---|---|---|---|---|
| NO_CONTEXT_1（HQ01–07） | 6/6 一致/可解析 | 0 | 5/6 | HQ01,02,04,06,07 |
| NO_CONTEXT_2（HQ09–14） | 6/6 一致/可解析 | 0 | 0/6 | — |
| NO_CONTEXT_3（HQ15–21） | 6/6 一致/可解析 | 1 条（HQ21“上下文”×3） | 0/6 | 题意词误报 |
| NO_CONTEXT_4（HQ20–27） | 6/6 一致/可解析 | 1 条（HQ25“上下文”×1） | 0/6 | 题意词误报 |
| BASE5_1（HQ01–07） | 6/6 一致/可解析 | 0 | 1/6 | **本 call 的 HQ04 prompt 含 HQ06 的 quote2**（§5.2，污染已实际执行） |
| BASE5_2（HQ09–14） | 6/6 一致/可解析 | 1 条（HQ10“上下文”×1） | 5/6 | — |
| BASE5_3（HQ15–21） | 6/6 一致/可解析 | 1 条（HQ21“上下文”×5） | 2/6 | — |
| BASE5_4（HQ20–27） | 6/6 一致/可解析 | 0 | 1/6 | — |
| RERANK5_1（HQ01–07） | 6/6 一致/可解析 | 1 条（HQ04“上下文”×1） | 2/6 | 本 call 含 HQ01/HQ06 共享 doc `2601.10810`（§5.2）；RERANK5_2 尚未出 |

- 小计：正则命中 5/54 条，**全部是题意词“上下文”**（HQ04/10/21/25；非臂标签泄露）；`无法(完全)确认` 16/54 条（NO_CONTEXT 5/24，BASE5 9/24，RERANK5_1 2/6）**全部未命中**。
- 结论：预注册词表**既误报又漏报**——把题意“上下文”当暴露，却漏掉 prompt 示例鼓励的“无法确认”句式。应把 `无法确认|无法完全确认` 纳入、对题意词按 query 区分，逐臂报比例（不只 24/24 阈值）。
- 9 个 reply 是在**无 manifest_pre、无预检、无 jid/判分资产**下产生的，任何统计不得纳入；BASE5_1 与 RERANK5_1 分别已使用含跨条 quote2 / 共享 doc 的 prompt（§5.2）。

## 6. 审计点 4：仍存在缺陷/必须修改清单

### A. 阻断（不改不能继续/重冻结）

- **A1 时序与产物**：立即停生成；把已生成的 NO_CONTEXT_1..4、BASE5_1..4、RERANK5_1 标为 `pre_protocol_invalid`（不计入、不分析）；先落盘并自测：`p2r17b_manifest_pre.json`（含 contexts/prompts/批设计/模型 id+参数/protected before hashes/期望值）、judge batches、jid 映射（120 unique）、judge prompts、`report_check`+坏样本、`selfcheck`；再重签 prereg、重跑生成。
- **A2 分批**：把 `build_p2r17b_gen.py` 改为对**实际 contexts（至少 4 臂并集 chunk + doc，含跨条 gold quote/answer 字符串）**断言每 batch 两两不交；按该谓词重划 4×6（可行，见 §5.2），重建 20 prompt 并记 hash；预检断言同一谓词。
- **A3 prompt**：重写模板，删去 `passages/材料/检索/系统提示/未提供` 等词与“若未提供 passages”分支；NO_CONTEXT 不用 `"passages": []` 明示（统一数据结构下用空文本/缺省且不置评）；预检加 prompt 禁词扫描（log/Stop）。若坚持保留现模板，则 prereg §2 必须改写并接受“生成器知道臂”的额外非盲披露——但当前 prereg 文本下不允许。
- **A4 文档一致**：提案第 13–14 行与 prereg §2 对齐（禁词；扫描只记录不 Stop）；补 prereg 的不能说说清单与披露项。
- **A5 审计时序**：prereg 写定早于 Worker30/31 审计落盘；须在修订后重签并声明“supersedes 21:00:06 version；审计为事前”，或如实标“审计事后补记”（同 P2R-17 先例）。
- **A6 预检/Stop 汇总**：把 §5.5 的缺项全部写入 prereg §4（含 preflight fail→Stop、protected 变化→Stop、prompt 泄漏→Stop、post-hoc 修改→Stop；模型 id/参数/finish_reason；manifest_post 或不改断言）。

### B. 必须（冻结前补文本）

- **B1 FUSE**：prereg §1 补 `depth=100`、`tie=(-score, chunk_id)`（现只写“同 P2R-15 公式”），并披露 HQ18 chunk 346/348 并列（alternate tie 使 FUSE all@5 10→11），避免 2×2 中 FUSE HQ18 的 0 格被读成稳定事实。
- **B2 披露补全**：ORACLE2 实测 2 chunks/1155.4 字符 vs 5 chunks/2293.1/2535.8/2506.8（中位比 0.447–0.519）；同 k 三臂非等字长（~10%）与 top5 重叠（2.96/3.54/4.21，RERANK=FUSE 10/24）⇒ 非独立臂；120 非独立（5 docs/4 chunks、near-dup HQ10/HQ21、bank 复用）；单次生成/无 seed、方差未测；advisor 亦 DeepSeek v4 flash；judge 不见 passages ⇒ 不能测 faithfulness/citation；`p2r17_contexts.json` 复用自 P2R-17 需 hash 登记；P2R-17 答案不复用。
- **B3 指标口径**：2×2 格子定义（cov 0/1 × score=2 vs <2、四格+边际+pid 列表、同臂配同臂、ORACLE2 不入 2×2、body-only canonical A_u）；`missing_key_points` 计数；score=0 三分（wrong/refusal/empty）；`mean_score` 仅 ordinal 描述；ORACLE 相关对标注 `upper_bound_reference_not_equal_budget`；“全报/不因结果删改/不设 primary”。
- **B4 判分自洽**：预注册一致性规则与 `judge_inconsistent` 处置（不静默改分、不重编码）；记录并将自洽表作为描述（非独立证据）。
- **B5 扫描词表**：纳入“无法确认”类、剔除/标注题意词“上下文”、逐臂/逐词报计数；`textual_arm_exposure` 阈值可保留但须附实际比例。
- **B6 报告扫描/复算**：写定 `p2r17b_report_check.py`（必需标签/禁词/注入坏样本逐条必红、缺标签/空报告必红、否定语境不误报、分句扫描）与 `p2r17b_selfcheck.py`（同函数重算所有数字并对照报告），运行前自测、运行后实跑。
- **B7 Judge 资产细节**：schema 8 键清残留；prompt 明示顺序/JSON；文件 glob 排除 `*_INVALID*`；错模型/INVALID 处理统一；judge 结果文件页脚/模型断言；`p2r17b_judge_prompt_*.md` 命名与 §2 的 `p2r17b_gen_prompt_*.md` 对齐实际名。
- **B8 不可说清单**：补 faithfulness/citation correctness、QWK/κ/ICC/评分者间、一般性“优于/提升/因果”、gold=真值、score=0=幻觉率、120 独立、泛化/外部验证。

### C. 建议（不阻断）

- 考虑等 chunk 数 oracle 对照（如 2 gold+3 非 gold 或 5 gold 重复）作独立预注册；本轮的 ORACLE2 只作 2-chunk 可用性参照。
- 可选加 `uncertain` 或 `failure_mode` 字段；固定 `missing_key_points` 标签词表。
- 报告逐 arm 描述候选长度/引用标记/与 gold 词汇重叠作为盲化局限协变量（不作校正）；NO_CONTEXT 的 score=0 分解单列。
- 生成批次改为每 call 独立事务并记录时间/hash/页脚（`_ask_advisor` header 已含模型/时间，保留原文件）。

## 7. 空式/恒真风险（须写入报告）

1. ORACLE2 coverage=1 是构造恒等；不进 2×2、不当充分性证据。
2. ORACLE2 2 chunks 且字符约为 top5 的 0.45–0.52×：非严格上界；若 score<2 可归因于 context 长度/gold 口径/judge/reader 任一。
3. NO_CONTEXT 非干净无知识基线：generator 与 bank author 同模型；score=0 混装 wrong/refusal/empty。
4. 2×2 稀疏（n=24，四格可含 0）：两侧格均不能推出必要/充分。
5. 子字段由同一 judge 产出，不独立；若 score=2 强制 both_sides 等，交叉表可能构造性为真——仍报原始表与不一致。
6. 同 k 臂不正交（候选池相同、重叠高、RERANK=FUSE 10/24）；paired transitions 非 120 独立观测。
7. coverage 用 body-only A_u、上下文含 heading；HQ09 heading 拼接可造假 quote 命中（必须 body-only）；coverage 不度量 heading 信息或语义充分性。
8. 24 条非随机、非独立（5 shared docs/4 chunks、near-dup、bank 复用、LLM 作者+clean gate）；post-hoc；n=24 不外推。
9. 单次生成/默认参数不可复现；不作生成方差或重复性结论。
10. judge gold-相似性/同家族偏差（Hy4.1 做过 clean gate）；候选答案可能因“无法确认”、长度、编号暴露臂；只作描述性协变量，不改主计数。
11. FUSE tie 敏感性（HQ18 10↔11）；冻结 tie 的 all@5 非稳健边界。
12. `doc_disjoint:true` 的恒真风险：谓词只覆盖 gold doc，任何以该 flag 作的“无跨条目污染”声明都是空的。

## 8. 未核清单

- 未核（对象不存在）：`p2r17b_manifest_pre.json`、`p2r17b_manifest_post.*`、`p2r17b_jid_map.json`、`p2r17b_judge_batches.json`、`p2r17b_judge_prompts/*`、judge replies、`p2r17b_report_check.*`、`p2r17b_selfcheck.*`、`p2r17b_report.md`、`p2r17b_analysis*.json`。
- 未核（运行中）：RERANK5_2–4、FUSE5、ORACLE2 生成（快照时尚未出现）；实际 API 参数/温度/`finish_reason`/token 截断；judge 页脚/复制完整性/parse；120 完整映射。
- 未做：LLM 生成/判分、联网、人工盲评、第二 judge、模型加载；未重跑 reranker。
- 仅静态验证冻结输入与现有文件；P2R-13/P2R-15 原始运行日志/截图未重验；`worker_p2r17b_design_audit.md` 仅读摘要/前 60 行为对照，未采纳其结论。
- 不确定项均标“未核”，未把推断写成实测。

## 9. 证据文件索引

- 提案/预注册/顾问：`p2r17b_proposal.md`（第 13–14、28 行）、`p2r17b_prereg.md`（第 3、6、8、12、16–18、22–26、29–32 行）、`advisor_reply_p2r17b.md`、`p2r17_stop_report.md`、`p2r17_prereg.md`（§1 旧公式/FUSE 定义）、`advisor_reply_p2r17.md`。
- 冻结输入：`p2r10_bank.json`、`p2r10_prereg.md:12,17`、`p2r13_rerank_raw.json`（meta.bank_sha256/protected_sha_before；per_query.*）、`p2r17_contexts.json`、`rag_p2_arxiv_ext_bge_b.db`、`p2r10_bank_checks.json`。
- 17B 运行产物：`build_p2r17b_gen.py`（第 7–12、13–21、24–34 行）、`p2r17b_gen_batches.json`、`p2r17b_gen_prompts/*.md`（20）、`p2r17b_gen_reply_NO_CONTEXT_1..4.md`、`p2r17b_gen_reply_BASE5_1..4.md`、`p2r17b_gen_reply_RERANK5_1.md`。
- 前序审计/对照：`worker_p2r17_stats_audit.md`（§2.4、§5、§6、§8）、`worker_p2r17_design_audit.md`、`worker_p2r17b_design_audit.md`（21:04:50 落盘，本审计独立复核其 §2.2 一致）。
- 本报告：`C:/Users/<USER>\rag_experiment_20261223\worker_p2r17b_stats_audit.md`。
