# P2R-17B 独立设计审计（Worker30）

- 审计对象：`p2r17b_proposal.md`、`p2r17b_prereg.md`、`advisor_reply_p2r17b.md`、`p2r17_stop_report.md`、`worker_p2r17_design_audit.md`、`build_p2r17b_gen.py`、`p2r17b_gen_batches.json`、`p2r17b_gen_prompts/*.md`、`p2r10_bank.json`、`p2r11_gold_units.json`、`p2r13_rerank_raw.json`、`p2r17_contexts.json` 及 `rag_p2_arxiv_ext_bge_b.db`。
- 审计方式：只做静态/本地计算；未联网、未调用 LLM/WorkBuddy、未生成答案、未判分、未修改任何旧文件。审计时间：2026-12-28 21:03（+0800）。
- 时序注记：`p2r17b_prereg.md` 写于 21:00:06，`build_p2r17b_gen.py` 与 20 个 prompt 生成于 21:00:26；`worker_p2r17b_design_audit.md`（本报告）与 `worker_p2r17b_stats_audit.md` 在 prereg 写作时均不存在（后者截至本报告时仍不存在）。本报告为事后独立复核，不追认 prereg 为“审计先行”。

## 摘要（≤500字）

静态复核 P2R-17B 提案、预注册、gen 批设计与 20 个生成 prompt。数据/协议通过：bank/gold 为 24/48，5 臂上下文 ids 长度 0/5/5/5/2，all@5=6/11/10/24；judge 10×12 轮转满足每批 12 个唯一 pid、每臂 2–3、每 pid 五批遍历五臂、120 对全覆盖；提案/预注册 5 臂一致，quote 条款已修订，ORACLE2 2 vs 5 已披露；prompt 无 gold/元数据，quote 可见数 6/11/10/24。阻断项：现行 4×6 仅按 gold A/B doc 判不相交，实际 RERANK5 batch1/2 共享 doc/chunk，且 BASE5 batch1 的 HQ04 含 HQ06 的 quote2，跨条目污染未消除；提案“答案词出现即 Stop”与预注册“只记录”冲突；预注册 9 键/8 键自相矛盾，且引用尚未落盘的 Worker30/31；manifest、QA、judge batch/jid/prompt 均未落盘。须先修并重签，方可运行。

## 1. 总体判定

| 对象 | 判定 | 说明 |
|---|---|---|
| 冻结输入与上下文数据 | 通过 | bank/gold/raw/contexts 数值与 id 全部复算通过（§3.1） |
| 5 臂一致性与 ORACLE2 披露 | 通过 | 提案与 prereg 均为 5 臂/120 answers/10 judge batches；2 vs 5 chunk 亦已披露 |
| 生成 prompt 结构与泄漏扫描 | 通过（有文件风险） | 20/20 prompt 结构、顺序、passages、gold/元数据扫描通过；固定 `HQ01` 示例仍需修 |
| 生成 4×6 防跨条目污染 | **不通过** | 仅按 gold `A_doc/B_doc` 通过；按实际检索上下文与跨条 quote 口径不通过（§2.2、§3.2） |
| 答案词扫描条款 | **不通过（文档冲突）** | prereg 为“只记录不 Stop”，提案仍为“任一出现即 Stop”（§2.3） |
| quote 条款正式修订 | 基本通过（措辞需补） | 两文档已说明 quote 可合法来自 passages；需明确禁止 gold `answer` 文本及 quote 归属（§2.5） |
| Judge 10×12 平衡设计 | 通过（设计层） | 公式独立复算满足全部计数约束（§3.3）；批文件尚未落盘 |
| Judge 字段/D3 | **部分通过** | 8 键与 D3 已写，但 prereg 同段先列 9 键/`blind_notes?`（§2.6） |
| 页脚/缺失 Stop | 部分通过 | Stop 规则已写；但“错模型/INVALID 不入统计”与“页脚不符 Stop”冲突（§2.7） |
| 运行前 manifest/QA | **未落地** | 流程已写，`p2r17b_manifest_pre.json`、judge batch/jid/prompt、QA/负控均不存在（§4） |
| 无 p/确认性 | 通过 | 两文档均无 p/CI/bootstrap/显著性；`confirmatory_supported=0`（§2.8） |

**结论：P2R-17B 的 judge 数学设计成立，但生成分批修复不完整、若干冻结条款自相矛盾、运行前审计/QA 资产尚未落盘；当前不能按现有文本冻结并启动生成/判分。**

## 2. P2R-17 缺陷修复对照

### 2.1 Judge 10×12 平衡设计：通过（公式层）

prereg §3 定义：G1=pids[0:12]、G2=pids[12:24]；每组 k=0..4；batch 中第 j 个 pid 分配 `arm=(j+k) mod 5`，arms 固定为 `['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']`。本次按该公式独立复算：

- 10 batches × 12 = 120；每 batch 的 12 个 pid 互不重复，同批无同题多臂。
- 每 batch 每臂 2–3 条（每批恰有两个 arm 取 3 条，其余取 2 条）。
- 每个 pid 出现 5 次，arm 集合恰为 5 个臂；120 个 `(pid,arm)` 对唯一且全覆盖。
- 因此 P2R-17 的“重复 pid/同题多臂/臂不均”缺陷在数学设计上已修复。

**仍需注意**：`p2r17b_judge_batches.json`、`p2r17b_jid_map.json`、`p2r17b_judge_prompts/` 尚未生成；上述仅为公式复算，不是实际文件验证（§3.3、§4）。

### 2.2 生成 4×6 文档不相交：不通过（仍可跨条目污染）

`p2r17b_gen_batches.json` 与 prereg §2 均宣称 `doc_disjoint=true`。但 `build_p2r17b_gen.py:7-12` 只检查每条的 gold `A_doc/B_doc` 集合，未检查实际上下文 passages，也未检查跨条 gold quote。独立复算发现：

| 位置 | 实际事实 | 后果 |
|---|---|---|
| RERANK5 batch1 | `HQ01` ids 含 223、`HQ06` ids 含 224，均为 doc `arxiv:2601.10810` | batch 内共享 doc（不同 chunk） |
| RERANK5 batch2 | `HQ12` 与 `HQ14` 均含 chunk 1201（doc `arxiv:2506.21035`） | batch 内共享 doc **且共享同一 chunk** |
| BASE5 batch1 | `HQ04` passages 的 chunk 224 正文包含 `HQ06` 的 quote2：`specific factual dependencies linearly undecodable via deep-layer gradient reversal` | 同 batch 出现另一条 query 的金标 quote；`HQ04/HQ06` gold doc 与 BASE5 检索 doc 均不重叠，doc-only 检查完全漏掉 |

- 5 对 shared-doc queries 确实被拆开：`HQ07/HQ15`、`HQ10/HQ21`、`HQ14/HQ22`、`HQ16/HQ20`、`HQ17/HQ26` 分属不同 batch（prereg 表格属实）。
- 但“5 对拆开”不足以消除跨条污染：实际检索上下文产生新的 doc/chunk 重叠，且 quote 泄露可在无 doc 重叠时发生（BASE5 HQ06→HQ04）。
- 因此按 prereg 自己声明的“不共享 doc/chunk / 防跨条目污染”口径，当前分批**不成立**；`p2r17b_gen_batches.json` 的 `doc_disjoint:true` 具有误导性（最多只能称 `gold_doc_disjoint`）。

**可行修正提示**：用“gold docs + 4 个检索臂实际 doc/chunk + 跨条 gold quote（body text 归一化）”构造冲突图后，存在 4×6 可行划分（本次搜索到示例：`[HQ16,HQ03,HQ07,HQ10,HQ12,HQ17]`、`[HQ06,HQ14,HQ20,HQ15,HQ21,HQ26]`、`[HQ01,HQ04,HQ22,HQ02,HQ09,HQ11]`、`[HQ13,HQ18,HQ19,HQ24,HQ25,HQ27]`）。若采用，必须先预注册、重建全部 20 个 prompt 并重算 hash，不能按结果选批。

### 2.3 答案词扫描“只记录不自动 Stop”：部分通过（提案冲突）

- 预注册 §2（18 行）写：**文本暴露扫描只记录，不自动 Stop**；若某臂 24/24 全含相关词，标 `textual_arm_exposure=true`。这符合顾问“避免 NO_CONTEXT 自然拒答导致系统性中止”的意见。
- 但提案 §2（14 行）仍写：出现 `无材料|...|passages` 任一文本 → 该臂标记文本暴露并 **Stop**；且词表少于 prereg（缺 `根据材料|提供的材料|上下文|资料不足|无法判断` 等）。
- 两文档必须统一；若实现按提案执行，将可能因自然措辞系统性中止。建议以 prereg 的“只记录”为准，补全精确正则、逐答案 flag、每臂计数与输出 JSON 路径；不要用答案扫描触发 Stop。

### 2.4 ORACLE2 2 vs 5 披露：通过

- 提案 §0/§1、prereg §1 均写明 ORACLE2 为 2 chunks、top5 为 5 chunks，属不等量；prereg 明确“仅 oracle 可用性参照，非严格等量上界/非部署”。提案仍用“非等量上界参照”，建议改为“非严格上界/仅可用性参照”。
- 本次复算的上下文总字符数（`heading+"\n"+text`）均值：ORACLE2 1155.4；BASE5 2293.1；RERANK5 2535.8；FUSE5 2506.8。该组数字及 chunk 数应写入 `manifest_pre` 与最终报告；只写“会披露”不足以固定口径（需明确是否含 heading）。
- ORACLE2 `coverage_all5=24/24` 是构造恒等（每 query 必含两条 acceptable chunk），不是检索命中率；prereg 已单列，报告不得将其当测量值。

### 2.5 quote 条款正式修订：基本通过，措辞需补

- 两文档均明确：ORACLE2 与检索命中 acceptable chunk 自然包含 quote 文本，属上下文而非注入；生成 prompt 只由 query+passages 构成；禁止 `quote1/quote2/acc1/acc2/A_doc/B_doc` 元数据字段。P2R-17 的“字面禁 quote 不可满足”已在意图上修复。
- 但 prereg §1 只写“禁止注入 `gold_answer` 字段及…元数据”，字面可被读成只禁止键、不禁止 gold answer 文本；且未写明“quote 文本只能出现在本臂该 query 的 passages 内”。必须改为：
  - 禁止 gold `answer` 文本（原样 + 空白归一化 `N()`）与所有元数据键/臂名；
  - quote 文本允许仅在本臂该 query 的 passages 内出现，并记录每臂两/一/无 quote 可见计数（本次实测 BASE5 6/14/4、RERANK5 11/11/2、FUSE5 10/13/1、ORACLE2 24/0/0、NO_CONTEXT 0/0/24）；
  - 增加“注入 gold answer 必红”“注入臂名/元数据必红”“合法 passages quote 不误报”负控。
- 注意：仅做“自身 passages”归属检查不能发现 §2.2 的跨条 quote 泄露，必须另做跨条扫描。

### 2.6 Judge 字段 8 键/D3：部分通过（9 vs 8 冲突）

- 提案 §3（20 行）与 prereg §3（24 行末）均给出 8 键：`jid, score, both_sides, difference_correct, hallucinated_or_unsupported, refusal_or_empty, missing_key_points, reason`；`score∈{0,1,2}`；`missing_key_points` 为 list；`reason<=60字`。D3“不看长度/语气/自信/引用数量/模型来源、不脑补、gold-relative”已写入 prereg。
- **但 prereg 同段先写“字段 9 键：… `blind_notes?` … 不要额外字段——确定为 8 键”**。这是明显的未清理草稿：若 builder 照 9 键或允许可选 `blind_notes`，会与 8 键校验冲突，或让 judge 输出未预注册字段。必须删除 9 键句与 `blind_notes?`，只保留确定的 8 键 schema，并明确解析器拒绝额外字段。
- “gold 本身若有误也不改判（记录）”未说明记录字段；应规定仅写入 `reason`（或明确不改分、不新增字段），并在报告中披露，而不是让 judge 自创字段。
- `score=2` 与 `missing_key_points` 非空、`hallucinated_or_unsupported=true` 等跨字段组合未规定处置；至少应在 prereg 写明“保留原始交叉表、不事后改分/不改 judge 输出”，并决定是否将自相矛盾组合标为 `schema_flag`。

### 2.7 页脚/缺失 Stop：部分通过（规则冲突）

- 提案 §3（21 行）与 prereg §3（25 行）均规定：每 batch 12 unique jid、顺序一致、parse/字段完整；任一 batch 缺失/重复/parse fail/页脚不符 → Stop，不补判、不继续后续 batch、不分析部分结果。方向正确，也覆盖了 P2R-17 reply2 重复的根因。
- 但 prereg 同句又写“仅接受 `Hy4.1 flash`/`hy4.1-flash-paid` 的合法数字文件；错模型/INVALID 不入统计”，与“页脚不符 → Stop”冲突：应明确**错模型/错误页脚/INVALID 均触发 Stop，不是跳过计入**。
- “每 batch 新建任务（独立会话）”已写，但未要求记录会话标识/清空确认/发送前核对该批期望 jid 集合；P2R-17 的重复回复正是窗口残留/未校验期望 jid 造成的。运行前必须把“期望 jid 序列逐批比对”写进 gate。

### 2.8 提案/预注册 5 臂一致、无 p/确认性：通过

- 两文档均为 5 臂（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）、120 answers、10 judge batches、20 gen calls；提案历史句中的“4 arms”仅是对 P2R-17 的回顾，不是 P2R-17B 设计。
- 两文档均写 `confirmatory_supported=0`、不做 p/CI/bootstrap/显著性，报告不得称 answer accuracy/真盲/人类 gold/因果效应/RAG 端到端成功/all@5 必要充分；上述通过。提案未逐项重复 prereg 的 `human_blind=false`、`human_certified=false`、`design_origin` 等标签，建议提案明确指向 prereg 元数据或在提案补全。

### 2.9 预注册引用与版本：不通过（审计时序）

- prereg 第 3 行写“依据 `worker_p2r17b_design_audit.md`（Worker30）、`worker_p2r17b_stats_audit.md`（Worker31）”，但 21:00 写定 prereg 时这两份报告均不存在；截至本报告完成，stats audit 仍不存在。这与 P2R-17 的 P0-6（prereg 引用尚未存在的审计）同型。
- prereg 自述“在任何生成/判分调用前写定”；虽然目前尚无 gen/judge replies，但 20 个 gen prompts 已在本审计前生成。本审计发现的问题要求修改分批/模板/条款，故必须重签版本、重算 prompt/batch hash 后再冻结，不能保留旧版本声称已按审计冻结。

## 3. 独立预检结果

### 3.1 数据与上下文（全部复算）

- `p2r10_bank.json`：24 条、pid 24 个唯一；`usable` 24/24；`flags` 空 24/24；`answer` 非空 24/24（86–180 字）；`quote1/quote2` 非空 24/24；`acc1/acc2` 长度 1 均为 24/24。
- `p2r11_gold_units.json`：48 units，每 pid 恰 2 units（A/B），每 unit `acceptable` 长度恰 1；共 4 个共享 acceptable chunks（23: HQ07/HQ15；664: HQ10/HQ21；859: HQ14/HQ22；562: HQ17/HQ26）与 5 个共享 docs（见 §2.2 的 5 对）。
- `p2r13_rerank_raw.json`：24 个 `per_query`；每 query `base_top100`、`rerank_top100` 均 100 个唯一 id；`rerank_top5` 为前缀。
- `p2r17_contexts.json`（复用 P2R-17 文件，非新 `p2r17b_contexts`）：24×5 臂；ids 长度 `NO_CONTEXT=0`、`BASE5/RERANK5/FUSE5=5`、`ORACLE2=2`；每条 ids 无重复；5 臂均无重复 id。
- 重算 `all_required_units@5`：BASE5 **6/24**、RERANK5 **11/24**、FUSE5 **10/24**；ORACLE2 **24/24**（构造）；与 proposal/prereg 的 6/11/10/24 一致。
- 上下文字符（`heading+"\n"+text` 总计，min/med/max/mean）：BASE5 1556/2233/2885/2293.1；RERANK5 1765/2597/2932/2535.8；FUSE5 2021/2489/2926/2506.8；ORACLE2 1103/1162/1189/1155.4；NO_CONTEXT 0。ORACLE2 均值约为 top5 的 0.46–0.50×。
- 自身 passages 内 quote 可见性（body text，`N()` 匹配）：NO_CONTEXT 0/0/24（两/一/无），BASE5 6/14/4，RERANK5 11/11/2，FUSE5 10/13/1，ORACLE2 24/0/0。与 P2R-17 审计一致。

### 3.2 生成 prompt（20/20 文件）

- `p2r17b_gen_prompts/` 实有 20 个文件 = 5 臂 × 4 batches × 6 pids；一个完全相同的 head（20/20），无臂名/metadata 字段。
- 逐文件解析：pid 顺序均等于 `p2r17b_gen_batches.json` 对应 batch（6/6/6/6）；item 键严格 `{pid, question, passages}`；`question` 等于 bank `query`；`passages` 与 `p2r17_contexts.json` 对应 arm/pid 逐项一致。
- 泄漏扫描：20/20 无 gold `answer`（原样及 `N()`）；无 `"quote1"/"quote2"/"acc1"/"acc2"/"A_doc"/"B_doc"/"coverage"/"doc_id"`；无 5 个臂名；item 键无多余字段。**通过**。
- 但全 20 个 head 均含固定示例 `{"pid":"HQ01","answer":"..."}`；batch2–4 不含 HQ01，属于可避免的诱导（P2R-17 的 P2-1 未修）。另外 `build_p2r17b_gen.py:31` 只做原样 `q['answer'] not in txt`，未做 `N()` 归一化与负控；本次独立 `N()` 扫描虽通过，脚本机制不完整。
- 跨条污染：见 §2.2；当前 `p2r17b_gen_batches.json` 仅记录 `batches` 与硬编码 `doc_disjoint:true`，没有任何 per-batch 的 doc/chunk/quote 证明。

### 3.3 Judge 设计复算（设计通过，资产未核）

- 按 prereg 公式（arms 顺序固定，G1/G2 各 12）复算：每 batch 12 unique pid；每 batch 臂计数均为 `3,3,2,2,2` 的某个置换；每 pid 出现 5 次且 5 臂各一次；120 对唯一全覆盖。**设计层通过**。
- `p2r17b_judge_batches.json`、`p2r17b_jid_map.json`、`p2r17b_judge_prompts/` 均不存在；seed 20261251、jid 映射分离、batch 内 seed 随机顺序均仅停留在 prereg 文本（未核）。
- 需在生成这些文件时验证：jid 是 120 个中性 id 的随机双射；jid/批内顺序与 arm 的分配相互独立（不能按 arm 顺序生成 jid）；每个 batch 保存期望 jid 序列；judge prompt 仅含 `jid/question/gold_answer/candidate_answer`，不含 arm/generator/retrieval/coverage/quotes/chunk ids。
- 设计注意：`arm=(j+k)%5` 是确定性轮转而非随机臂表；在“每 pid 五批遍历五臂”下边际完全平衡，可接受，但需把“jid/顺序随机独立于臂”落盘验证，否则不能声称随机化隔离。

### 3.4 运行前 manifest/QA/Stop 资产

| 文件/机制 | 当前状态 | 说明 |
|---|---|---|
| `p2r17b_manifest_pre.json` | 不存在 | bank/gold/raw/db/contexts/prompts/批设计/模型标识/protected hashes 均未落盘 |
| `p2r17b_judge_batches.json` | 不存在 | 10×12 设计仅公式层通过 |
| `p2r17b_jid_map.json` | 不存在 | seed/映射分离未核 |
| `p2r17b_judge_prompts/` | 不存在 | 8 键/D3 还停留在 prereg |
| QA/预检/负控脚本与结果 JSON | 未发现 | 无“注入 gold/臂名/错 jid/错页脚/缺字段/protected 改动必红”的运行记录 |
| gen/judge replies | 不存在 | 尚无 LLM 调用产物；当前可修 |

**流程文字已有但必须落地**：manifest_pre、batch/jid/prompt 生成、逐 batch 期望 jid 校验、每 batch 新会话确认、结果 JSON、负控运行记录，均须在任何 LLM 调用前完成并落盘。

## 4. 必须修改清单（运行前阻断）

1. **重做生成分批**：把“不相交”定义落实到 4 个检索臂的实际 passages doc/chunk + 跨条 gold quote（body `N()`），不能只用 gold `A_doc/B_doc`。当前 RERANK5 batch1/2、BASE5 batch1 已违反；`p2r17b_gen_batches.json` 的 `doc_disjoint:true` 必须删除或改为分口径证据。重建 20 个 prompt，写入 per-arm/per-batch 证明并重算 hash。若保留当前分批，按提案自身“若无法满足不相交则 Stop”的条款应停止。
2. **统一答案词扫描合同**：把提案 §2 的“出现即 Stop”改为与 prereg 一致的“只记录、不自动 Stop”，补全精确正则、逐答案 flags、每臂计数、`textual_arm_exposure` 规则与输出路径；答案扫描不得与生成技术失败 Stop 混用。若确实要 Stop，必须另行论证并预注册，不能两文档并存。
3. **修正 prereg 引用与版本**：删除或注明“待补”对 `worker_p2r17b_design_audit.md`/`worker_p2r17b_stats_audit.md` 的未来引用；在审计后重签版本、记录本报告 hash，并说明 20 个 prompt 已在审计前生成、哪些文件因本审计重建。不得声称审计先行冻结。
4. **清理 judge schema**：删除 prereg 中“9 键/`blind_notes?`”草稿，锁死 8 键、类型、`score∈{0,1,2}`、`reason<=60`、拒绝额外字段；明确 gold 自身有误仅在 `reason` 记录且不改分；明确 `score=2 + hallucinated_or_unsupported=true` 等跨字段组合的记录/保留规则（不事后改分）。
5. **统一页脚/错模型规则**：`错模型/错页脚/INVALID` 必须按 Stop 处理，删除“不入统计”这种可继续执行的表述；每 batch 发送前确认新会话/清空，保存期望 jid 序列，收到 reply 后先校验 12 unique jid、顺序、8 键、页脚，再允许下一批。页脚合法格式的“合法数字文件”措辞也需改清楚。
6. **落盘 manifest 与 QA/负控**：在任何生成/判分调用前创建 `p2r17b_manifest_pre.json`（至少 bank/gold/raw/db/contexts/20 prompts/gen batches/judge batches/jid map/judge prompts 的 sha256、protected before/after、模型标识或 wrapper hash）；实现并运行预检、负控与报告扫描，保留 JSON 结果。当前这些文件均不存在，不能标“按 prereg 完成”。
7. **修 prompt 模板与精确泄漏口径**：把固定 `{"pid":"HQ01"}` 改为占位符或该 batch 首 pid；生成后重扫 gold `answer`（原样+N()）、元数据键、臂名；对 quote 做“仅本臂本 query passages 合法”的归属检查，并单独做跨条 quote 检查；同步修正 proposal/prereg 的 `p2r17b_gen_prompt_*.md` 与实际 `p2r17b_gen_{ARM}_{batch}.md` 命名不一致。

## 5. 仍存风险与需披露项

- **FUSE HQ18 平局敏感性未写入 P2R-17B**：冻结 tie-break 下 FUSE all@5=10；若按 rerank 名次 tie-break 可变为 11。P2R-17B 复用同一 `p2r17_contexts.json`，报告必须披露该 10↔11 敏感性，不得把 10 当唯一稳健值。
- **既有语料属性未带入 P2R-17B 文档**：title-only chunk、chunk 中段截断、5 shared docs/4 shared chunks、P2R-13 `query_en` 检索 vs 中文 query 生成；建议在 manifest/报告的 limitations 中继承披露，否则容易把差异全归 reader/检索。另：本轮按当前 0-based contexts 直接复核 title-only 计数与 P2R-17 审计旧记录不一致（旧记录口径/数字未核），报告前应以统一 0-based 口径重算。
- **NO_CONTEXT 文本暴露只记录**：即使无“无材料”强制句，候选文本仍可能通过长度/语气/内容暴露无检索；只能称 `arm-label blind`，不能称真盲。`24/24` 阈值是二值且较粗，建议同时报告每臂逐条命中数与类型。
- **Judge 臂表为确定性轮转**：平衡性已通过，但应验证 jid/批内顺序随机独立于臂；跨 batch 同 pid 的 5 个臂分散在 5 个 batch，新会话是隔离声明，仍应记录会话标识/清空证据，并在局限中说明无法完全排除跨批记忆/顺序效应。
- **精确 ORACLE2 字符口径**：上述均值含 `heading+"\n"+text`；prereg 只写“披露字符数差”，需固定口径并把数值写入 manifest；提案“非等量上界参照”建议明确为“非严格上界、仅 oracle 可用性参照”。
- **文件命名/小项**：prereg 写 `p2r17b_gen_prompt_*.md`、`p2r17b_judge_prompt_*.md`，实际生成用 `p2r17b_gen_{ARM}_{batch}.md`；`G2=（HQ15..HQ27）` 建议枚举；`p2r17b_manifest_pre.json` 的“模型 hash”对托管模型可能不可得，应定义为模型标签/footer+调用 wrapper hash；`p2r17b_prereg` 的“合法数字文件”措辞需修。
- **提案标签**：提案未重复 `human_blind=false`、`human_certified=false`、`design_origin`、`p2r13_result_visible=true` 等 prereg 元数据，建议指向 prereg 或补齐；标题“盲 judge”建议统一为“arm-label-blind judge”。

## 6. 未核清单

- 未调用任何 LLM/WorkBuddy；未生成 `p2r17b_*` 答案；无 gen/judge replies。
- `p2r17b_manifest_pre.json`、`p2r17b_judge_batches.json`、`p2r17b_jid_map.json`、`p2r17b_judge_prompts/` 均不存在；judge 10×12 仅公式复算，未做实际批文件/映射/prompt 检查。
- `worker_p2r17b_stats_audit.md` 截至本报告时不存在；未核其内容。
- 未读任何 PNG/UI 截图，未核 API 层 `finish_reason`/响应 model/usage；模型参数（temperature/seed）未在 P2R-17B 文档中固定（仅 P2R-17 经验提示）。
- 未重跑 P2R-13 reranker 本体；仅读 raw 验证 top100 唯一、coverage 与 FUSE5 RRF 复算。
- 未做任何统计/判分结果（当前设计阶段）。

## 7. 文件哈希（本次实测）

| 文件 | sha256 |
|---|---|
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` |
| `p2r13_rerank_raw.json` | `b8a44469f919f7bb4654042729ebad2c5b858cd7fe38ca475a67e3c4574f7e65` |
| `p2r17_contexts.json` | `f850cb06c551295c5e297bb78acfe6b46752fa11646f475d6625ebe8d81cd443` |
| `p2r17b_proposal.md` | `34ba920d5c61ffa4b47f21e35303cf4362251de8efef25d0529d991c10584781` |
| `p2r17b_prereg.md` | `56cecdebf174b27102f2ae7d54bec4e9c2778ae5a6e43f917fe9edae99475b04` |
| `p2r17b_gen_batches.json` | `0278283bcc7157fb207d2d031a0ab1d25bfb0ff2dfee378c72df46e58332c84d` |
| `build_p2r17b_gen.py` | `6bb59f89968d3bb8fa6368c84636d74924a34f6c40379140ac9d3d6e51114726` |
| `p2r17b_gen_prompts/*.md`（20 个拼接） | `72c94ecd6ca5787cd92b2c7a47e31e1f576314a06c49a826e1a4327131108113` |

## 8. 结论

- **设计层可保留**：judge 10×12 的平衡轮转、5 臂一致、数据/coverage、quote 合法说明、ORACLE2 披露、无 p/确认性均成立。
- **不能按现文冻结**：生成分批仍有跨条目共享 doc/chunk 与 quote 暴露（P2R-17 的 (f) 未完全修复）；答案扫描 Stop 条款、9/8 键 schema、页脚规则相互冲突；manifest/QA/judge 资产生成前未落地；prereg 引用尚未存在的审计。
- 先完成 §4 的 7 项修改、重生成 prompts/批文件、落盘 manifest/QA 并重签 prereg，才可按 P2R-17B 启动任何 LLM 调用。
