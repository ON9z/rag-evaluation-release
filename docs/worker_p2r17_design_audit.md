# P2R-17 独立设计/资产审计（Worker28）

- 审计对象：`p2r17_proposal.md`、`advisor_reply_p2r17.md`、`p2r10_bank.json`、`p2r13_rerank_raw.json`、`p2r15_fusion_results.json`、`rag_p2_arxiv_ext_bge_b.db`、`p2r17_prereg.md` 以及审计开始后已落地的 P2R-17 资产（contexts、gen prompts/replies、answers、judge prompts、jid map、judge replies）。未调用 LLM/WorkBuddy，未联网，未修改任何旧文件，未生成或判分。
- 审计时间：2026-12-28 02:38–02:49（+0800）。**审计期间运行已启动**：`p2r17_prereg.md` 02:39:18 → 生成 prompts 02:39:41 → 生成 replies 02:40:10–02:43:15 → `p2r17_answers.json` 02:43:21 → judge prompts/jid map 02:43:28 → `p2r17_judge_reply_1.md` 02:45:00、`p2r17_judge_reply_2.md` 02:45:46、`p2r17_judge_reply_3.md` 02:47:24、`p2r17_judge_reply_4.md` 02:48:41 → Worker29 报告 02:45 → 本报告。故本报告既审运行前设计，也审已落地资产；凡“未核”均标明。
- 规范依据：`definitions_spec.md` §4（answer accuracy 未测）、§8（统计条款）、§9（RAG 操作定义/no-retrieval vs oracle/LLM judge 不作真值）、§10（Gate D D0–D6）；`definitions_v3.py` 的 `N()`。

## 摘要（≤500字）

静态核对提案、预注册与已落地资产。数据层：bank 24/24、48 units 与 gold/DB 一致；5 臂上下文、FUSE5 公式（all@5=6/11/10）、ORACLE2 coverage 24/24 正确。阻断：①提案 4 臂/96/8 vs prereg/实际 5 臂/120/10；②prereg quote Stop 不可满足（ORACLE2 24/24、BASE6/RERANK11/FUSE10 两侧 quote 可见）；③NO_CONTEXT 24/24 含“无材料”，reply1 J001/J010 理由亦然，文本盲化失效；④2×12 batch 跨条目 quote 暴露（ORACLE2 b2 HQ17/HQ26 共享 chunk562）；⑤reply2=reply1（J001–J012），Stop 后 reply3 仍继续；⑥缺 manifest/QA/负控/报告扫描，rubric 缺 D3；HQ18 FUSE 平局 all@5 10↔11；ORACLE2 1155 字 vs top5 2293–2536。结论：数据可复算，但不可称冻结/完成，先修 P0。

## 1. 总体判定

| 对象 | 判定 | 说明 |
|---|---|---|
| 冻结输入与哈希（bank/raw/gold/DB） | 通过 | 与 P2R-13/P2R-15 记录一致（§2.1） |
| Bank/gold/quote/chunk 一致性 | 通过 | 24/24、48/48、文档/引文/0-based id 全部一致（§2.2） |
| 5 臂上下文与生成 prompts（结构） | 通过（有缺陷） | 数量/顺序/文本正确；跨条目暴露、NO_CONTEXT 文本线索、quote Stop 规则等见 §2/§3 |
| FUSE5 与 P2R-15 公式 | 通过（有平局敏感性） | 公式一致；HQ18 第 5/6 名精确平局（§2.4） |
| 生成实际产物 | 可解析、可读 | 10/10 batch、120/120 答案、模型头均为 deepseek-v4-flash；有协议偏差（§3） |
| Judge 实际产物 | 失败/已触发 Stop | 10/10 prompts 与 jid map 结构正确；reply 1、3、4 合法（J001–J012、J025–J036、J037–J048）；**reply 2 与 reply 1 完全相同（J001–J012）；batch2（J013–J024）缺失；run 在 Stop 后仍继续到 batch4**（§4.4） |
| 预注册/提案一致性 | 不通过 | 提案 4 臂 vs prereg 5 臂；prereg 引用尚未存在的审计；缺 manifest/QA/负控（§2.9、§6） |
| 定义/充要条件/禁语 | 多数合规，有措辞缺口 | 见 §5 |

**结论：不能按当前 prereg 称“已冻结并完成”。** 若继续使用已生成的 120 个答案，必须把它们标为“预注册偏离后的探索性运行”，并逐项披露 §3/§4 的偏差；judge 必须按 prereg 的 Stop 规则停在 batch 2 重复事件上，不应把 reply 2 计入 120。

## 2. 数据与上下文臂核对

### 2.1 冻结输入与哈希（本次实测 sha256）

| 文件 | sha256 | 核对 |
|---|---|---|
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | 与 P2R-13 `meta.bank_sha256`、P2R-11 gold `bank_sha256` 一致 |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | 与 P2R-13 `gold_sha256` 一致 |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | 与 P2R-13 `protected_sha_before/after` 一致 |
| `definitions_v3.py` | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | 与 P2R-13 protected 一致 |
| `p2r13_rerank_raw.json` | `b8a44469f919f7bb4654042729ebad2c5b858cd7fe38ca475a67e3c4574f7e65` | 与 P2R-15 `banks.P2R10.raw_sha256` 一致 |
| `p2r15_fusion_results.json` | `b70ad06e47b2f3f4c66544890c1151f74b616551feab38e81200e5d734e8b0c5` | 本次读取；P2R-17 prereg 未记其 hash |
| `p2r17_contexts.json` | `f850cb06c551295c5e297bb78acfe6b46752fa11646f475d6625ebe8d81cd443` | 生成 prompts 前冻结 |
| `p2r17_prereg.md` | `2c0d228101979a72cbffcd8ebba770dbe0e7c7832e00d4bda3e43b7ef92a4ef7` | 无配套 manifest |
| `p2r17_proposal.md` | `079443f80b2d15a5627eecd313fe6e0c3761a66257e714826b23312f9d6d349b` | 与 prereg 不一致（§2.9） |

### 2.2 Bank/gold/DB/语料核对（全部通过）

- Bank：24 条，pid 唯一（HQ01…HQ27 中 24 个）；`usable` 24/24 为 true；`flags` 全空；`answer` 24/24 非空（86–180 字）；`quote1/quote2` 全非空；`acc1/acc2` 均为长度 1 的列表（24/24）。
- Gold/units：48 units；每 pid 恰好 2 units，label 为 A/B；`acceptable` 每条恰 1 个（48/48）；bank `acc1/acc2`、`quote1/quote2`、`A_doc/B_doc` 与 gold units 逐项相等（mismatch=0）。
- Corpus：SQLite `chunks` 表 1241 chunks / 255 distinct docs；id 1-based（0-based = id−1）；所有 1241 chunk 的 heading 与 text 均非空。
- 引文一致性：48/48 unit 的 quote 在自身 acceptable chunk 的 body text 中按 `N()` 匹配；doc_id 一致；引文均不在 heading 中单独匹配（0 例）；同一 query 的 acc1≠acc2（无同 chunk）；quote1/quote2 不跨 acc chunk 出现（0 例）。
- 语料背景：48 个 acceptable slot 只有 44 个 distinct chunks（4 个共享）；5 个共享 docs / 10 queries；query-doc 连通分量 19/24（详见 §2.7）。

### 2.3 五臂定义、ID、上下文与覆盖（本次从 raw/DB 独立重算）

上下文来源：`build_p2r17_prompts.py` 读取 `p2r13_rerank_raw.json`、`p2r11_gold_units.json`、DB；`p2r17_contexts.json` 与 10 个 gen prompts 均按此生成。本次逐项重算结果：

| 臂 | 定义（逐 query） | 每 query chunk 数 | all_required_units@5（24 query 合计） | 每 query 上下文字符 min/med/max（均值） | 本条 query 两侧 quote 均可见（N） | 无 quote 可见 |
|---|---|---:|---:|---|---|---:|
| NO_CONTEXT | 无 passages，仅 query | 0 | N/A | 0 | 0/24 | 24/24 |
| BASE5 | `raw.base_top100[:5]` | 5 | **6/24** | 1556 / 2241 / 2885（2293） | 6/24 | 4/24 |
| RERANK5 | `raw.rerank_top100[:5]` | 5 | **11/24** | 1765 / 2619 / 2932（2536） | 11/24 | 2/24 |
| FUSE5 | 由 raw 重算 `RRF(k=60, tie=(-score,chunk_id), depth=100)` 的 `[:5]` | 5 | **10/24** | 2021 / 2512 / 2926（2507） | 10/24 | 1/24 |
| ORACLE2 | bank 两 unit 的 acceptable chunks（A→B 顺序） | 2 | **24/24（构造，实测成立）** | 1103 / 1162 / 1189（1155） | 24/24 | 0/24 |

核对结论：
- 5 个臂 × 24 query 全部存在；每臂 chunk 数为 0/5/5/5/2；无重复 id；全部 id 在 0..1240 且存在于 DB；`p2r17_contexts.json` 的 `ids` 与 `build_p2r17_prompts.py` 定义逐位相同（mismatch=0）。
- 文本：所有 passage 均精确等于 `heading + "\n" + text`（mismatch=0；20 个 title-only chunk 的 text 与 heading 相同，见 §2.6）；NO_CONTEXT passages 全空；无同一上下文内重复 passage；全部 passage 以 `[1]..[m]` 编号且顺序与 ids 一致。
- 顺序：BASE5=base 顺序；RERANK5=`rerank_top5` 且等于 `rerank_top100[:5]`（24/24）；ORACLE2=`acc1 + acc2`（A→B）；FUSE5 与 P2R15 一致。
- 覆盖：重算 BASE/RERANK/FUSE 的 all@5 = 6/11/10，与 `p2r15_fusion_results.json.banks.P2R10.arm_summaries` 逐项一致；`p2r17_contexts.json` 中 `coverage_all5` 与重算逐项一致；ORACLE2 24/24 由 `acc1/acc2` 各 1 个 acceptable chunk 保证。
- **五臂匹配用户/审计清单**：prereg、contexts、gen prompts、答案均为 5 臂（含 RERANK5）；**仅 `p2r17_proposal.md` 仍为 4 臂**（§2.9）。

### 2.4 FUSE5 公式一致性与 HQ18 精确平局（重要）

- `build_p2r17_prompts.py` 的 `rrf` 与 `eval_p2r15_fusion.py` 的 `rrf` 均为 `score=Σ1/(60+rank)`、`sorted(..., key=(-score, chunk_id))[:depth]`、depth=100；输入为 raw 的 `base_top100`/`rerank_top100`（各 100 unique、互为 permutation）。
- 本次对 24 query 重算 FUSE5 ids，与 `p2r17_contexts.json` 逐位一致；重算 all@5=10 与 P2R15 一致。
- **HQ18 平局**：FUSE 分数 rank 5 与 rank 6 完全相同：chunk 346 = chunk 348 = `0.030798389007344232`。按 prereg/P2R15 的 tie-break `(-score, chunk_id)`，346 进 top5，348 排第 6。HQ18 的 `acc1=[348]`、`acc2=[369]`：
  - 冻结 tie-break 下 FUSE5=`[347,368,369,351,346]`，all@5=0；
  - 若按 rerank 名次 tie-break（348 为 rerank rank 3，346 为 rerank rank 7），FUSE5=`[347,368,369,351,348]`，all@5=1，**FUSE all@5 从 10/24 变为 11/24**；
  - 这就是 P2R15 F2 `FUSE−RERANK all@5` 中 HQ18 为负例的直接原因；P2R17 的 FUSE5 上下文/FUSE vs RERANK 对比在 HQ18 上完全由该平局决定。
- 另有 6/24 query（HQ02、HQ04、HQ09、HQ14、HQ22、HQ27）在 FUSE top5 内存在分数平局（只改变上下文顺序、不改变集合，均由 chunk_id 决定）。P2R17 报告必须披露“FUSE5 的平局由冻结 tie-break 决定；HQ18 对 tie-break 敏感（10 vs 11）”，不得把 10/24 当唯一稳健值，也不得事后改 tie-break。

### 2.5 ORACLE2 与不等量上下文

- ORACLE2 实际为 2 个不同 acceptable chunks（每 unit 1 个；24/24 distinct，无同 chunk；顺序 A→B；coverage 24/24 由构造）。
- 不等量：ORACLE2 每 query 2 chunks、平均 1155 字符；BASE5/RERANK5/FUSE5 每 query 5 chunks、平均 2293/2536/2507 字符。ORACLE2 的 chunk 数、字符数均明显更少（均值约 0.46–0.50×），只能作“oracle 可用性上界参照”，不是严格上界、不是等量比较、非部署。
- `p2r17_prereg.md` §1/§3 已写明“2 vs 5 chunks 不等量、仅上界、非部署”；`p2r17_proposal.md` 只写“仅诊断/非可部署”，未写明 2 vs 5 不等量及字符/长度差，须补（§8）。
- ORACLE2 的 chunk 文本本身受语料切块影响：48 个 acceptable chunks 中 31 个长度恰 500 字符、32 个正文以小写字母开头（中段截断，如 HQ01 chunk 178 以 `amic Self-Verify...` 起始、HQ01 chunk 188 以 `om one model generation...` 起始）；quote 在 chunk 内的归一化起始位置 21–346 字符。即 ORACLE2 虽是“无检索误差的上界参照”，但其上下文首部可能被截断、长度约为 top5 一半；若 ORACLE2 仍不能 score=2，原因可能并列 context 长度/截断、gold 口径、judge、reader，不能只归 reader。

### 2.6 数据/上下文卫生问题（描述性，非改数据）

1. **Title-only chunk 重复**：159 个被使用 chunk 中 20 个的 `text == heading`（如 chunk 16/227/706/855/1010 等），passage 变成“标题\n标题”。按 slot 计：BASE5 20/120、RERANK5 13/120、FUSE5 17/120、ORACLE2 0/48；BASE5 有 17/24 query 至少含 1 个、3 个 query 含 2 个（HQ02、HQ07、HQ13），RERANK5/FUSE5 各有 2 个 query 含 2 个（HQ02、HQ17）。这降低了实际上下文信息密度；5 臂上下文格式统一保留 `heading+"\n"+text`，未按臂改动（正确），但报告应披露。
2. **Chunk 中段截断**：159 个使用 chunk 中 84 个正文以小写字母开头（mid-word 起始）；48 个 acceptable chunks 中 32 个如此；31/48 恰为 500 字符。属冻结语料切块属性，P2R17 不改；披露即可。
3. **HQ09-B 的 heading 拼接假匹配**：gold 的 `acceptable_if_heading_included` 对 HQ09-B 给出 `[902, 903]`，其中 903 是伪匹配——903 正文以 `uided by weight optimization...` 起始（缺首字母 g），而 903 的 heading 以 `...Model Merging` 结尾；`N(heading+"\n"+text)` 去空白后把 `Merging` 的尾字母 g 与 `uided` 拼成 `guided`，使 `N(quote2)` 误命中。该字段是 P2R-11 builder 的记录，**P2R15/P2R17 的 coverage 只用 body-only `acceptable`（HQ09-B 仍为 [902]）**，故覆盖计数不受影响（RERANK5/FUSE5 的 HQ09 都含 902）；但任何用 `N(heading+"\n"+text)` 扫 quote 的 QA/泄漏脚本都会把 903 误判为含 quote，必须只用 body text 做 A_u 判定，或把该拼接列为已知假阳性负控。
4. 上下文均无重复 passage（每 query 各臂内）。

### 2.7 共享文档/共享 chunk 与独立性问题

- 5 个共享 docs、10 个涉及 query：`arxiv:2506.23611`(HQ07/HQ15)、`arxiv:2507.05248`(HQ10/HQ21)、`arxiv:2509.13211`(HQ14/HQ22)、`arxiv:2502.19982`(HQ16/HQ20)、`arxiv:2510.00705`(HQ17/HQ26)。
- 4 个共享 acceptable chunks、8 个 query：chunk 23 (HQ07/HQ15)、664 (HQ10/HQ21)、859 (HQ14/HQ22)、562 (HQ17/HQ26)。
- 19 个 query-doc 连通分量/24 query；bank 已用于 P2R-11/12/13/15，P2R-17 为 post-hoc 复用的探索性诊断；n=24 不是独立样本。prereg 未列出这些共享结构（仅写了 n=24、无 p/CI），报告应逐项披露；虽然不做 p/CI，但 2×2 与 transitions 只应写作本样本描述。
- P2R-13 的 BASE/RERANK 检索使用 `query_en`（英文翻译 query）与 body-only 打分；P2R-17 生成用中文 `query`、上下文含 heading。这是“英文检索→中文生成”的管道属性，须在方法与局限中披露（不影响臂间相对比较，但影响外推/端到端解释）。

### 2.8 当前 2×12 batch 切分的跨条目证据暴露（重要）

生成 prompt 把 12 个 query 的全部 passages 放在同一条消息里；模型在回答某一条时能看到同 batch 其他条目的 passages。当前切分为 `bank[:12]` / `bank[12:]`（pid 顺序），实测：

- **同 batch 共享共享文档/共享 acceptable chunk**：batch1 0 对；batch2 有共享 doc 对 `(HQ16,HQ20)`（arxiv:2502.19982）与 `(HQ17,HQ26)`（arxiv:2510.00705），以及共享 acceptable chunk `(HQ17,HQ26, chunk 562)`。
- **跨条目金标 quote 暴露**（query i 的 quote1 或 quote2 出现在同 batch 其他 query 的该臂 passages 中，按 N 匹配）：
  - BASE5：batch1 `HQ06`（quote2）；batch2 `HQ17、HQ20、HQ26`（均 quote1）。
  - RERANK5：batch1 无；batch2 `HQ16、HQ20、HQ26`（均为 quote1）。
  - FUSE5：batch1 无；batch2 `HQ16、HQ17、HQ20、HQ26`（均为 quote1）。
  - ORACLE2：batch1 无；batch2 `HQ17、HQ26`（均为 quote1；二者共享 chunk 562，互相看到对方的 quote）。
- 影响：retrieved/oracle 臂的答案可能借用同 batch 其他条目的证据，使这些臂（尤其 ORACLE2 batch2 的 HQ17/HQ26）获得额外上下文；NO_CONTEXT 无 passages 不受此影响。该暴露已实际进入 `p2r17_answers.json`。
- **可行修复（仅建议，不改当前文件）**：在“仍保持 2×12”的约束下，已找到经静态图搜索的 12/12 切分，使 4 个非 NO_CONTEXT 臂的跨条目金标 quote 暴露为 0：
  - batch1 = `[HQ01,HQ02,HQ03,HQ04,HQ07,HQ09,HQ10,HQ11,HQ12,HQ14,HQ16,HQ17]`
  - batch2 = `[HQ06,HQ13,HQ15,HQ18,HQ19,HQ20,HQ21,HQ22,HQ24,HQ25,HQ26,HQ27]`
  - 该切分也把两对共享 doc/共享 chunk 拆开；它只基于冻结的 passage/quote 重叠结构选定，不依赖任何生成/判分结果（若采用，必须在 prompt 重新生成前写进 prereg，并重算所有 hash/重新生成 prompt）。更彻底的做法是逐条调用（24×5=120 次），但会偏离“2 batches×12 per arm”的既定要求。

### 2.9 提案 vs 预注册/实际产物的矛盾（P0）

| 项目 | `p2r17_proposal.md`（02:38） | `p2r17_prereg.md` / 实际（02:39+） |
|---|---|---|
| 臂数 | 4：NO_CONTEXT/BASE5/FUSE5/ORACLE2（无 RERANK5；§1 第 11–15 行） | 5：新增 RERANK5（`rerank_top100[:5]`）；`p2r17_contexts.json`、10 个 gen prompts 均为 5 臂 |
| 答案/判分 total | 4×24=96；judge 96（§2 第 21 行；§3 第 35 行） | 5×24=120；judge 120（prereg §2 第 21 行） |
| 生成批次 | 2 batches×12 per arm = 8（隐含） | 5×2×12 = 10 batches（实际 10 个 prompt） |
| judge 批次/jid | 8 batches、J001..J096（§2 第 21 行） | 10 batches×12、J001..J120（prereg §2 第 21–22 行；实际 jid map 120） |
| transitions | BASE5 vs NO_CONTEXT、FUSE5 vs NO_CONTEXT、FUSE5 vs BASE5、ORACLE2 vs BASE5、ORACLE2 vs FUSE5（无 RERANK5） | 6 对，含 `BASE5→RERANK5`、`RERANK5→FUSE5`（prereg §3 第 33 行） |
| coverage 2×2 | 仅 BASE5/FUSE5（§3 第 33 行） | BASE5/FUSE5/RERANK5（prereg §3 第 34 行） |
| preflight chunk 长度 | 5,5,2（§4 第 38 行） | 5,5,5,2（prereg §1） |
| gold_answer 性质 | 未明确写“LLM 作者答案、非 human gold”（§2/§4 只写 judge 非 human gold） | 明确写 `gold_answer 为 LLM 作者答案，非 human gold`（prereg §0 第 7 行） |
| ORACLE2 不等量 | 只写“仅诊断/非可部署”；未写 2 vs 5 chunks/字符不等量 | 明确写 2 vs 5 不等量、非部署、仅上界（prereg §1/§3） |
| Gate D | “Gate D panel limited（仅 Hy4.1；DeepSeek 为 generator 不独立）”（§2 第 27 行） | 明确“单一 LLM judge、非第三家族独立、非 human”；未显式写“Gate D 不通过/limited 标签” |

**必须修复**：更新 `p2r17_proposal.md`（或明确标注其被 `p2r17_prereg.md` 取代，且不得作为冻结设计记录）；所有引用 proposal 的说明均改 5 臂/120/10 batches。实际运行已按 5 臂执行，故 proposal 是过期文档，不能保留矛盾数字。

## 3. 生成协议与实际产物审计

### 3.1 Prompt 清单与结构（通过项）

- `p2r17_gen_prompts/`：10 个文件，5 臂 × 2 batch × 12 条（`p2r17_gen_{ARM}_{1,2}.md`）；每文件 JSON 块 12 项；batch1=bank[:12]、batch2=bank[12:]；pid 顺序与输入一致（24/24 核对通过）；键严格为 `pid/question/passages`；question 等于 bank query；passages 为 `[1]..[m]` 且与 contexts 逐字节一致。
- 10 个文件的指令头完全相同（`gen_head_sha256 = 6b8a063bab11f8457864b3bdab1a0ac33605d61d1e8b7558c90d3b17d215f208`；prompts 合并 sha256 = `67a2650c1ae8250a299964b012051f575b85874b60b1a0592c5d5d64b264512c`）。
- 泄漏扫描（本次独立重算）：24 个 gold `answer` 原样/归一化 `N()` 在 10 个 prompt 中出现 0 次（0/240 检查）；无 `"quote1"/"quote2"/"acc1"/"acc2"/"A_doc"/"B_doc"/"arm"/"coverage"` 键；无 5 个臂名；NO_CONTEXT 0 个 passage、0 个 quote。
- 但 **`answer` 字符串**只出现在指令模板示例 `{"pid":"HQ01","answer":"..."}` 中（所有 10 个文件，包括 batch2 不含 HQ01 的文件）；不是金标泄漏，但见 §3.3。

### 3.2 “prompt 不得含 quote”与真实情况（P0 条款冲突）

本次按每个 query 自己的上下文（而非全 batch）统计 `N(quote)` 是否出现：

| 臂 | 两侧 quote 均可见 | 仅一侧/无 |
|---|---:|---:|
| NO_CONTEXT | 0/24 | 0 侧 24/24 |
| BASE5 | 6/24 | 1 侧 14/24，无 4/24 |
| RERANK5 | 11/24 | 1 侧 11/24，无 2/24 |
| FUSE5 | 10/24 | 1 侧 13/24，无 1/24 |
| ORACLE2 | 24/24 | 0 |

- quote 文本本身来自 DB chunk（`quote1/quote2` 是 bank 里的英文引文），retrieved 臂会自然检索到含 quote 的 acceptable chunk；ORACLE2 按定义就是由含 quote 的 chunk 组成。因此：
  - `p2r17_prereg.md` 第 16 行“生成 prompt 不得含 gold answer/quote1/quote2；运行前扫描断言”与第 39 行 Stop“prompt 含 gold/quote”**按字面不可满足**：ORACLE2 24/24 必含两侧 quote，BASE5/RERANK5/FUSE5 分别有 6/11/10 个 query 两侧 quote 均可见；若按字面执行，所有 ORACLE2 批次都应 Stop。
  - `build_p2r17_prompts.py` 第 52–58 行实际只断言 `q['answer'] not in txt` 和 quote/acc/doc 字段名不出现，没有断言 quote 文本不出现；它把“quote 文本可合法出现在 passages”写进了注释，但该放宽没有写进 prereg。
  - **必须改写**：Stop/预检条件改为扫描 (a) gold `answer` 值（原样+N）；(b) gold 元数据键/臂名/coverage/chunk id 等；(c) prompt 中出现的 quote 字符串必须仅位于对应臂的 passages 内，并记录每个臂/每 query 的 quote 可见计数（上表），不得把 passages 内 quote 作为 Stop；另加“注入一条 gold answer 到临时 prompt 必红”的负控。`p2r17_prereg.md` 第 16/39 行与 `build_p2r17_prompts.py` 必须一致。
  - 另：全 batch 扫描会把其他 query 的 quote 也算进来（例如 BASE5 batch 中 quote 命中比自身上下文多 2–4 条）；必须做“归属 query/归属臂 passages”的归属检查，不能只看整文件是否含字符串。

### 3.3 生成 prompt 的其他问题

1. **batch2 模板示例含 HQ01**：所有 prompt 头都有 `{"pid":"HQ01","answer":"..."}`；batch2 的 12 条不含 HQ01。虽然实测 10/10 batch 输出 pid 顺序完全正确、无多余 HQ01，但这是一处可避免的诱导。建议示例改为 `{"pid":"<按输入原样>","answer":"..."}` 或使用该 batch 的首个 pid（若重新生成）。
2. **NO_CONTEXT 文本级臂标签（P0/P1）**：prompt 指令 2 要求“若 passages 为空（未提供材料）：依据你已有的知识尽力作答，**并明确这是无材料回答**”。实际 `p2r17_answers.json` 中 NO_CONTEXT 24/24 含“无材料”（或“未提供材料”），其他四臂 0/24；例如 HQ01 NO_CONTEXT 以“无材料回答：”开头。这使 judge 即使看不到 arm 字段，也能从候选答案文本识别 NO_CONTEXT；`p2r17_judge_prompt` 头却写“blind：不知道候选答案来自哪个系统或是否有检索材料”。**元数据盲化成立，文本盲化不成立**。
3. **批次跨条目暴露**：见 §2.8；这是实际已发生的上下文混入，不是理论风险。
4. **`build_p2r17_prompts.py` 的稳健性缺口**：未断言 bank/raw/gold/DB 的 sha256；未断言 `len(units[p])==2`、A/B label、各 unit `acceptable` 长度 1、quote/doc 匹配；ORACLE2 的 `coverage_all5` 是硬编码 1（未实际用 cov 检查，虽本次实测为 1）；未把 6/11/10 与 `p2r15_fusion_results.json` 自动比对；未断言 heading 非空（本次实测 1241/1241 非空）；未写 prompt/leak 扫描结果 JSON 或 manifest。以上建议在重跑/修订脚本时补齐；当前 contexts 经本次独立复核是正确的。

### 3.4 生成实际产物（replies/answers）

- 10 个 `p2r17_gen_reply_*.md`：全部存在；首个 header 均为 `# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28`；均含 `## 顾问答复` 段。
- 每个 reply 的答复段均只含 1 个 JSON 数组；10/10 文件各 12 项；每项键严格 `{pid, answer}`；pid 顺序与 batch 期望逐位一致；answer 全部非空字符串；无截断/空项（`parse_p2r17_gen.py` 断言 + 本次独立复算）。
- `p2r17_answers.json`：5 臂 × 24 = 120 条；pid 集合与 bank 完全一致；无重复/缺失；答案长度（字符）：
  - NO_CONTEXT 94–148（中位 110）；BASE5 98–173（中位 136）；RERANK5 110–212（中位 175）；FUSE5 117–245（中位 181）；ORACLE2 134–211（中位 167）。
- 复制/格式诊断：120 条答案中 `N(quote1)`/`N(quote2)` 原样出现 0 次（0/120 引文逐字复制，按本检测）；gold answer 原样出现 0 次；无 `[n]` 引用标记；无换行；无 `quote1/quote2` 键；5 臂之间同一 query 没有完全相同答案。
- 文本线索：除 NO_CONTEXT 24/24 “无材料”外，含“不足/无法/不能”等不足表述的条数：NO_CONTEXT 5、BASE5 7、RERANK5 5、FUSE5 5、ORACLE2 1；含“材料/passage”字样：24/7/7/6/3。候选答案确实带臂/材料状态线索，judge 可能据此调整标准（须披露/限制）。
- 协议缺口：
  - `_ask_advisor.py` 只在 `finish=="length"` 时中止，不把 `finish_reason` 写入 reply 文件；prereg 第 17 行要求“记录模型/finish”，实际文件仅有 model/date header，**finish 未记录**；若要求可审计，需在 wrapper 记录两次请求的 finish/usage/时间/响应 model。
  - `_ask_advisor.py` 位于 `C:/Users/<USER>/finagent/scripts/`（非本工作目录），prereg 只写 `_ask_advisor.py`；需固定调用路径/版本/哈希。
  - 无 `p2r17_manifest.json`，未记录 replies/answers/prompts/contexts 的 hash 及 before/after protected hash。
  - 没有生成 QA 的持久化 JSON（当前只有 `parse_p2r17_gen.py` 的 print），没有对 header 模型名做断言、没有对 prompt/answers 泄漏做失败负控；parse 脚本仅检查 pid 顺序/非空/长度<5，未检查额外键/答案内容。本次独立复核已确认当前产物结构合规，但脚本本身“机制”不完整。

## 4. Judge 协议与实际产物审计

### 4.1 实际 judge prompts / jid map（通过项）

- `p2r17_jid_map.json`：`seed=20261250`、`n=120`、mapping 120 条；jid `J001..J120` 唯一且按序；每臂 24 条；120 个 `(arm,pid)` 覆盖完整、唯一；`arm` 分布 `NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2` = 24 each。
- `p2r17_judge_prompts/`：10 个文件，每文件 12 项；10 个 head 完全相同（`judge_head_sha256 = 0535b81b2cf6cfb6d013da1410806a7b28caa310eced49bf1bf6312ef0e8f786`）；每项键严格 `{jid, question, gold_answer, candidate_answer}`；全部 120 个 jid 唯一、按 map 顺序；每项 question/gold/candidate 与 bank/answers 逐项一致（mismatch=0）。
- 盲化（元数据层）：扫描 10 个 prompt，未出现 5 个臂名；未出现 `coverage/chunk_id/quote1/quote2/acc1/acc2/A_doc/B_doc/arm/retrieval/passages/contexts` 字样；judge 只收到 jid、问题、gold、候选答案。**此层通过**。
- 仍存在文本层线索：24 个 NO_CONTEXT 候选答案含“无材料”，judge prompt 不做任何去标识；因此“blind”仅指不提供 arm 元数据，不是内容盲化（§4.5）。

### 4.2 Judge 批次组成问题（P1）

- 每批 12 项，10 批；但随机打乱后 **10/10 批都出现同一 pid 至少 2 次**（即同一问题+同一 gold 的 2 个臂候选在同一 batch，例如 batch1 HQ16 两次、batch2 HQ06、batch3 HQ26/HQ17/HQ11、batch4 HQ14/HQ27、batch5 HQ27、batch6 HQ25、batch7 HQ04/HQ02、batch8 HQ21/HQ22、batch9 HQ22、batch10 HQ15/HQ12）。judge 在同一批可看见同一问题的两个候选，可能产生相对比较/锚定。
- 臂在各 batch 分布不均：batch5 有 6/12 ORACLE2，batch4 有 0/12 ORACLE2；batch7 有 4/12 BASE5，batch10 有 4/12 BASE5；batch8 无 BASE5，batch5 仅 1 RERANK5。若 WorkBuddy 每次会话（batch）存在评分漂移，臂与 batch 会混杂。
- 若尚未完成全部 judge：建议采用预先写定的分层/轮转分配，保证 (a) 每 batch 12 个**不同 pid**（每 pid 的 5 个臂分属不同 batch）；(b) 每臂每 batch 约 2–3 条；(c) 批内顺序随机、jit 仍由固定 seed 生成且不与 arm 相关。当前已发出的 batch 1–2 使用的是旧分配；若继续，必须把“每批重复 pid/臂不均”记为限制（或停止重排后重跑）。本次不再改动任何文件。

### 4.3 Judge rubric 头部审计（对照 definitions §10 D3）

`build_p2r17_judge_prompts.py` 的 head 现状：
- 已有：三档 score 定义；`both_sides`、`difference_correct`、`hallucinated_or_unsupported`、`missing_key_points`、`reason<=60字`；`只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识`；严格 7 键 JSON 示例；逐项 blind 声明；输出顺序/无缺失/重复/额外项。
- **缺 D3 明示项**：没有“不要看答案长度/语气/自信程度/引用数量/模型来源”；没有“语义等价即可，不要求与 gold 逐字相同；不因更简/更详或额外一致细节扣分”；没有“逐项独立评分，不参考本批其他条目”；没有 judge 不确定/abstain 规则；没有 `score=0` 内“明确拒答/空白/无关/错误/矛盾/编造”的分类拆分。按 §10 D3，这些是 rubric 可审计性的硬要求，须在后续 judge prompt（或重跑）补齐。
- `hallucinated_or_unsupported` 的定义是“gold 与 question 不支持的事实/数字/名称”——这是**相对 gold 的口径**，judge 看不到 passages，无法判定“对语料是否编造/是否忠实于语料”；它不是 faithfulness/hallucination 相对语料真值的测量。prereg §2 也写明不给 quote/chunk；因此报告不能把它写成“faithfulness/hallucination 率”，只能写“gold-relative unsupported flag”。若需要语料级 faithfulness，是另一设计（需给 judge 源 chunks，但这会破坏当前盲化/上下文数量披露，且未预注册）。
- `score=2` 的“与 gold 等价”需改为“核心结论与关键差异在语义上等价（不要求逐字；允许表述/详略差异，只要不矛盾、不实质添加未支持的 fact）”。当前措辞可能惩罚合法的不同表述/更详细答案；judge reply 1 中已出现 score=2 但 `missing_key_points` 非空（7 个 score=2 中 J002/J003/J006/J007/J008 各列 1–2 个“缺失”，J005/J012 空），说明 judge 自己在按“遗漏”扣分与三档定义间存在解释空间；报告必须报原始交叉表，不能事后改分。
- 另：`score=0` 含 refuse/empty，而 prompt 又要求 retrieved 臂在材料不足时说“给定材料不足以确认…”。需明确“明确说材料不足、给出部分比较”应落 score=1 还是 0；否则 refusal 与 wrong 混合。当前 head 把“明确拒答或空白”归 score=0；若答“材料不足”但有一侧信息，可能被不同 judge 解释。

### 4.4 Judge 实际 replies（关键：reply 2 重复 → Stop）

- `p2r17_judge_reply_1.md`（sha256 `67e8dc02d75004a811662741a4a6168078a6a9720674dc4a52a866465a0f1a24`）：
  - 含 12 项，jid J001–J012；键严格为 7 键；score ∈ {0,1,2}（7 个 2、3 个 1、2 个 0）；布尔/列表类型正确；所有 `reason` ≤60 字；页脚含 `已消耗 0 Hy4.1 flash 02:44`，无 MiniMax/均衡字样（本次用正则复核；截图未读，标未核）。
  - 2 个 NO_CONTEXT 项（J001=HQ03、J010=HQ18）均为 score=0，reason 明确写“无材料编造…”、“无材料臆测…”。这是 judge 利用文本线索识别 NO_CONTEXT 的直接证据。
  - 自洽性（本次抽检）：score=2 项均 `both_sides=true & difference_correct=true`；score=1/0 项均 `both_sides=false & difference_correct=false`；无 schema 矛盾。`hallucinated_or_unsupported=true` 仅在两个 NO_CONTEXT 项。
- **`p2r17_judge_reply_2.md` 与 `p2r17_judge_reply_1.md` 字节完全相同**（sha256 同为 `67e8dc02d750...`，均为 4730 bytes；内容均为 J001–J012，而非 batch2 的 J013–J024）。`p2r17_judge_reply_2_sent.png` 02:45:14、pasted.png 02:45:11、reply 02:45:46；疑似 WorkBuddy 窗口仍显示上一批答复或粘贴/复制时序导致旧文本被保存（截图未读，具体 UI 原因未核）。
- 按 prereg §2/§4：“任一 judge batch 缺失/parse fail/incomplete → Stop（不补判）”“120 unique jid、每 arm 24 条映射后齐全”。当前 batch2 实际未产出，且已有重复文件；**必须 Stop，不得把 reply 2 当作 batch2 计入**。截至本报告完成时（02:49），目录中有 reply 1、2、3、4：reply1（J001–J012）与 reply3（J025–J036，sha256 `dc2429cdab32abc3…`）与 reply4（J037–J048，sha256 见 §11）合法；reply2 与 reply1 字节相同；**batch2 的 J013–J024 缺失**；batches 5–10 尚未产出。run 在 reply2 重复后仍继续发出并收到了 batch3、batch4。
- 另：无 `p2r17_judge_results.json`/judge parse 脚本/selfcheck；`wb_send_prompt.py` 的 `model_ok` 正则能匹配本文件页脚（`已消耗\n0\nHy4.1 flash`），但 `wb_send_prompt` 的稳定性判定只看文本含 `jid`、`已完成/已消耗`，**不能区分“新答复”与“窗口残留的上一批答复”**——这是 reply2 重复的直接机制风险；后续应在发送前清空/确认新会话，并在保存后校验 jid 是否等于该 batch 期望的 jid（reply2 的 J001–J012 与期望 J013–J024 不符即可被 QA 捕获）。

### 4.5 盲化结论

- 元数据盲化（无 arm/generator/retrieval/coverage/quotes/chunk ids）在 10 个 judge prompt 上通过。
- 文本盲化不成立：NO_CONTEXT 24/24 含“无材料”或同义句；judge reply 1 已在 2/2 NO_CONTEXT 项中明确以“无材料”作为理由；retrieved 臂 5–7/24 含“材料/无法确认”类表述。judge 可据此推断是否有材料，且可能影响 score=0 的“编造/拒绝”判断。
- 因生成已按含该要求的 prompt 完成，若不重新生成 NO_CONTEXT 回答，则只能把设计改标为“judge 仅对 arm 元数据盲、候选文本不盲”，并在报告中披露；不能继续声称“arm blind”无保留。

## 5. 定义/充要条件与禁语核对

| 审计点 | 现状 | 判定 |
|---|---|---|
| `all@5` 是 context coverage、非 answer correctness 充要 | 定义 v3 §3.1/§4 明确；proposal §0(a)、prereg §3 均写；P2R17 计算复用 P2R-13/P2R-15 定义 | 通过 |
| 2×2 coverage×judge 仅描述本样本模式 | prereg §3 第 34 行明确“只能描述本样本模式，不能称必要/充分”；prereg 列 3 个同 k 臂并列出双向例外；proposal 第 33 行“验证 all@5=1 是否足够”措辞偏强，应改“探索性描述/检查” | 基本通过，措辞要改 |
| ORACLE2 只能作不等量上界 | prereg §1/§3 明写 2 vs 5、非部署、非等量；proposal 缺 2 vs 5 与字符差；且 `coverage_all5=1` 是构造恒等，ORACLE2 不进 2×2 | prereg 通过；proposal 须补 |
| NO_CONTEXT 控先验 | proposal/prereg 写“无 passages、parametric prior”；但 NO_CONTEXT prompt 强制“明确这是无材料回答”，与其它臂的分支不同；且生成器与 bank author 同模型（DeepSeek v4 flash），NO_CONTEXT 不是“无知识”基线 | 披露加强（见 §3/§4） |
| 禁语/禁称 | prereg §4 列 answer accuracy/人类校准/human gold/独立验证/confirmatory/第三家族/RAG 端到端/reranker/FUSE 提升 accuracy/all@5 必要充分/LLM judge score=human 正确率/ORACLE2 可部署/n=24 外推/选 best；proposal §4 类似，但缺“gold_answer 为 LLM 作者答案非 human gold”的正面披露、缺 ORACLE2 不等量；proposal §3/§4 用“验证”“提升”需按 §8 修 | 基本通过，需补齐 |
| `confirmatory_supported=0` / human_blind=false / human_certified=false / 无 p/CI | proposal/prereg 均写；实际无 p/CI 计算（分析未做） | 通过 |
| Gate D 定位 | 仅 1 个 judge 家族 Hy4.1、非第三家族、非 human、与 bank clean gate 同家族；prereg 应明确写“Gate D limited/不通过（D1/D4 不满足）”，不能只写“single judge” | 需补明确标签（P1） |

## 6. 预检/负控/Stop/protected hash 现状

| 项目 | 当前是否存在/是否可核 | 判定 |
|---|---|---|
| 输入 hash 核对 | 本次已核 bank/gold/DB/definitions 与 P2R-13 protected 一致；raw 与 P2R-15 raw_sha256 一致 | 通过（本次实测） |
| `p2r17_manifest.json`（before/after hash、contexts/prompts/answers/judge map/replies） | **不存在**；prereg §3/§4 要求 protected hash/日志完整；无法证明运行前后未改 | 缺（P1） |
| 生成 prompt 泄漏扫描（持久化 JSON + 负控） | build 脚本内断言仅在内存；无结果文件；无“注入 gold answer 必红”等负控；且 quote 规则与 prereg 冲突 | 缺（P0/P1） |
| 生成 QA 脚本 | `parse_p2r17_gen.py` 存在，但只检查 pid 顺序/非空/长度<5；不查 header model、额外键、prompt 泄漏、finish；无负控 | 部分（P1） |
| arm 映射/上下文混入 | 本次独立复核 5 臂 ids/passages/coverage 全部通过；但无独立脚本持久化断言，且 batch 内跨条目暴露实际发生（§2.8） | 部分/有缺陷（P0） |
| jid 随机 seed 与预检 | `seed=20261250`、120 unique/24 arm/10 batch×12 已存在，本次复核通过；但无“每 batch 无重复 pid/臂平衡”预检（且实际都不满足） | 部分（P1） |
| judge 盲化映射分离 | jid map 独立、prompt 无 arm/meta；但文本线索使盲化失效；`p2r17_judge_prompt` 头仍声称 blind | 部分/有缺陷（P0） |
| judge QA/parse/selfcheck | 无 `parse_p2r17_judge.py`/`eval_p2r17*`；reply1/3 可人工/本次解析；reply2 重复未被自动拦截 | 缺（P0/P1） |
| 报告扫描/坏样本注入 | 无 `p2r17_report_check.py/.json`；无 required-label/forbidden-term/坏样本必红测试；无报告 | 缺（P1） |
| Stop 条件执行 | prereg 列了 Stop，但未在 batch2 重复时自动停（本报告完成时 judge 仍在进行/已发 batch3 截图）；且 quote 条款字面不可用 | 失败（P0） |
| 日志/模型/finish | gen replies 有 model/date header，无 finish；judge replies 有 footer Hy4.1（reply1 复核），无 batch-level 清空/新会话保证（reply2 重复）；无图审计（未读 PNG） | 部分（P1） |

## 7. 风险与问题清单（按严重度）

### P0（阻断冻结/阻断按 prereg 继续）

- **P0-1 提案与 prereg/实际 4 vs 5 臂冲突**：`p2r17_proposal.md` 仍写 4 臂、96 答案、8 batches、无 RERANK5；实际 prereg/contexts/prompts/answers/judge 均为 5 臂/120/10。两份冻结文档不能并存（引用行见 §2.9）。
- **P0-2 prereg 的 quote 泄漏/Stop 条款字面不可满足**：`p2r17_prereg.md` 第 16/39 行“prompt 不得含 quote1/quote2 / prompt 含 gold/quote 即 Stop”，而 ORACLE2 24/24 含两侧 quote、BASE5/RERANK5/FUSE5 各 6/11/10 含两侧 quote（来自合法 passages）。按字面执行所有 ORACLE2 批次应立即 Stop；按 build 脚本执行则 prereg 未如实描述扫描口径。必须改 Stop/扫描规则。
- **P0-3 文本级盲化失效**：NO_CONTEXT 24/24 回答含“无材料”，judge reply 1 的 J001/J010 理由直接出现“无材料编造/无材料臆测”，judge prompt 却声明 blind；不能再称“arm-blind judge”无保留。因生成已完成，修复=改标限制或重生成（并改 prompt 去掉“明确这是无材料回答”）。
- **P0-4 当前 batch 切分存在跨条目金标 quote 暴露**：同 batch 12 条 passages 共享给模型；batch2 有 ORACLE2 HQ17/HQ26 共享 chunk 562 及 BASE5/RERANK5/FUSE5 多条目 quote 互现（§2.8 表），已实际进入答案；使 retrieved/oracle 臂有额外证据。若要保持“2 batches×12”，可采用已验证零暴露切分（§2.8）并重生成；否则只能把当前答案标为受污染探索性运行（不能作干净的臂间对比）。
- **P0-5 judge reply 2 与 reply 1 字节相同（J001–J012 重复）**：违反 prereg Stop；batch2（J013–J024）实际未产出；当前无法得到 120 完整合法判分。必须停、记录为 protocol failure，不得补计；查清 UI/粘贴时序后再决定是否按预注册重跑（重跑须保留失败记录，不覆盖）。实际运行在 reply2 之后仍继续发出了 batch3（reply3=J025–J036，合法），说明 Stop 未被自动执行；batch2 仍然缺失。
- **P0-6 prereg 的审计依据在写作时不存在且未回填**：prereg 02:39:18 写“依据 worker_p2r17_design_audit.md（Worker28）、worker_p2r17_stats_audit.md（Worker29）”，而 Worker29 报告 02:45、Worker28 本报告 02:46 才落盘；生成 02:40:10 已开始。P0/P1 要点尚未进入 prereg/运行。prereg 不能自称已按两份审计冻结；至少应更新引用、版本和 hash，并明确“审计晚于生成/judge 阶段”。

### P1（必须在分析前修或明确披露；部分已影响已生成产物）

- **P1-1 HQ18 FUSE 边界平局敏感性**：chunk 346 与 348 同为 0.030798389007344232；冻结 tie 下 FUSE5 取 346（错过 HQ18 acc1=348），FUSE all@5=10；按 rerank tie 则取 348，FUSE all@5=11。P2R17 的 FUSE5 上下文与 FUSE−RERANK/HQ18、2×2 中 FUSE 的 cell 均受此影响；必须披露并至少给出 tie 敏感性描述（不改冻结臂、不事后择优）。
- **P1-2 Judge rubric 缺 D3 等操作项**：缺“不看长度/语气/自信/引用数量/模型来源”、缺语义等价规则（防止逐字/详略偏置）、缺独立逐项评分、缺 judge 不确定/abstain、缺 score=0 的 failure_mode 拆分；`hallucinated_or_unsupported` 只能解释为 gold-relative，不是语料级 faithfulness；score=2 与 `missing_key_points` 非空已在 reply1 出现（7 个 score=2 中 5 个列缺失点），须报告原始交叉表并说明 judge 解释。必须在任何后续 judge/重跑前补齐；已判 reply1 无法追溯。
- **P1-3 Judge 批次设计**：10/10 batch 有同 pid 重复（同一问题两个臂同批）；臂分布不均（batch5 6 ORACLE2、batch4 0 ORACLE2）；若 batch 存在 judge 漂移，臂与 batch 混杂。建议预注册“每批 12 unique pid + 臂配额（约2–3/臂）+ 批内随机”，并保留 jid 与 arm 独立；当前已发批次不能改，只能披露。
- **P1-4 缺 manifest/protected hash**：无 `p2r17_manifest.json`；无法证明 bank/raw/gold/DB/contexts/prompts/answers 在运行前后未变；prereg §3/§4 要求。需在报告前写 before/after（至少把本次 2.1 值记入）。
- **P1-5 缺 QA/负控/报告扫描/自检脚本**：无 `eval_p2r17*`、`parse_p2r17_judge.py`、`p2r17_selfcheck.py`、`p2r17_report_check.py/.json`；无注入坏样本必红测试（gold answer 注入、arm 名注入、错误 jid/重复 jid、错页脚、缺失字段、禁词注入、protected 改动）。prereg §3/§4 要求；目前不可核“机制真的会红”。
- **P1-6 生成 QA/模型记录缺口**：无 finish_reason/usage/响应 model 落盘；`_ask_advisor.py` 路径在本目录外；parse 脚本无 header 断言、无额外键/泄漏/负控、无答案级审计 JSON；无 answers 与 replies/contexts 的 hash 关系记录。本次复核结构通过，但脚本需补。
- **P1-7 提案缺核心披露**：gold_answer 为 LLM（DeepSeek v4 flash）作者答案、非 human gold；ORACLE2 2 chunks vs 5 chunks 不等量及字符/长度差；2×2 只描述本样本、`验证`改`探索性检查`；Gate D limited/不通过；`human_blind=false/human_certified=false`；`researcher_df=unaccounted_post_hoc_design_selection`/post-hoc after P2R-15；n=24 不独立（5 shared docs/4 shared chunks/19 components）。prereg 有部分，proposal 缺；两文档都要在报告/JSON meta 统一。
- **P1-8 上下文/语料属性披露**：20/159 title-only chunks（BASE 20、RERANK 13、FUSE 17 slot）；84/159 mid-word 起始、48 个 acceptable 中 32 个 mid-word/31 个恰 500 字符；HQ09-B 903 是 N(heading+"\n"+text) 边界假匹配；P2R-13 用 query_en 检索而生成用中文 query、reranker 用 body 而 passages 含 heading；应写进方法/局限，避免把答案层差异全归 reader/检索。
- **P1-9 `reply2` 重复的机制根因未修**：`wb_send_prompt.py` 的稳定性判定仅看文本含 jid/已完成/已消耗，不校验“本批期望 jid 集合”；此类重复以后还会发生。后续任何 batch 保存前必须比对 jid 与该 batch 的期望集合；否则不能保证 120 完整。当前必须先停。

### P2（建议/描述性）

- **P2-1 prompt 模板示例固定 HQ01**：batch2 不含 HQ01；改 placeholder/批内首个 pid，减少模型多输出 HQ01 的风险。
- **P2-2 提案/prereg 命名与措辞**：`p2r17_gen_prompt_*.md` 实际为 `p2r17_gen_{ARM}_{batch}.md`；`可附 heading` 实际恒为 `heading+"\n"+text`；`_ask_advisor.py` 路径；`p2r17_prereg.md` 第 34 行 `score=2` 与 `all@5` 措辞；`提升/持平/下降`需标明是 rubric score 的方向而非 accuracy 提升；`mean score` 对 0/1/2 ordinal 只作描述。
- **P2-3 judge 回复解析脆弱**：`p2r17_judge_reply_1.md` 前面含 UI 文本/提示片段，依赖 `re.findall(r'\[\s*\{.*?\}\s*\]')`；若字符/方括号出现在 reason/missing 可能截断。建议从“已完成/答复”后定位首个合法 JSON 数组并逐项 schema 校验，拒绝重复/额外 jid。
- **P2-4 judge 自洽性/缺失点**：reply1 中 7 个 score=2 有 5 个 `missing_key_points` 非空；报告应列 `score × both_sides × difference_correct × hallucinated` 原始交叉表，不把子字段当独立验证，也不事后改分。
- **P2-5 无第二 judge/human 校准**：prereg 已声明不做；报告写 `judge_panel=limited_single_family_Hy4.1`、无 QWK/κ/ICC、human_blind=false/human_certified=false；不得称独立/第三家族。
- **P2-6 生成/判分 API 参数**：默认 temperature/seed 未固定/未记录（`_ask_advisor.py` 只传 model/messages/max_tokens；无 seed/temperature）；prereg 只写“默认参数”；报告须写明不可复现/单次生成方差未知，不能把单次差异当稳定效应。

## 8. 必须修改清单

### A. 阻断项（在继续 judge 或重跑之前）

1. **修 `p2r17_prereg.md` 的 quote/gold Stop 与泄漏扫描条款**（§3.2）：把“prompt 不得含 quote1/quote2 / 含 quote 即 Stop”改为：
   - 禁止：gold `answer` 值（原样及 `N()`）、gold 元数据键/臂名/coverage/chunk id/其他臂上下文；`NO_CONTEXT` 不得含任何 passage。
   - 允许但记录：quote 文本只能出现在本臂该 query 的 passages 内；每臂记录“两侧/一侧/无 quote 可见”的计数（当前 6/11/10/24）。
   - 负控：临时注入 gold answer 必须红；注入 arm 名必须红；合法 passages 内 quote 不得误报。
2. **修 `p2r17_proposal.md` 或声明其作废**（§2.9）：统一 5 臂（含 RERANK5）、120 answers、10 batches×12、J001–J120；补 gold_answer 为 LLM 作者答案（非 human）、ORACLE2 2 vs 5 不等量/字符差、Gate D limited/不通过、2×2 描述性、human_blind/certified=false、post-hoc/bank reuse。
3. **NO_CONTEXT 文本盲化**（§3.3/§4.5）：若重跑生成，去掉“并明确这是无材料回答”要求（或至少不要在候选文本中强制 arm 标签）；若保留现有答案，报告必须把 judge blinding 改为“metadata-only blind; candidate text reveals NO_CONTEXT 24/24; judge reasons cite 无材料”，并考虑把 NO_CONTEXT 结果单列/敏感性说明；不得继续无保留写 arm-blind。
4. **批次跨条目暴露**（§2.8）：采用已给出的零暴露 2×12 切分（或逐条调用），重新生成 prompts/answers 并重算 hash；若保留现有生成答案，必须标注“batch 内跨条目 passage 可见（ORACLE2 b2 HQ17/HQ26 共享 chunk 562 等）”，不得作为干净比较。切分变更必须在 prereg 中预注册，不按结果选择。
5. **Judge reply 2 重复**（§4.4）：立即按 prereg Stop；记录 `p2r17_judge_reply_2.md` 与 reply 1 sha256 相同、jid 重复；不补判。若继续，须先修 `wb_send_prompt`/批间清理与“期望 jid 集合”校验，再按新 prereg 重跑完整 10 批（保留失败日志）；不得静默覆盖。
6. **Judge rubric 补齐**（§4.3）：加 D3“不看长度/语气/自信/引用数量/模型来源、不脑补”；加语义等价/不逐字、允许合理详略；加逐项独立评分；加 judge uncertain/abstain 规则；score=0 增加 failure_mode（wrong/refusal/empty/irrelevant）；把 `hallucinated_or_unsupported` 明确为 gold-relative 并改写名称或加注释（不称语料级 faithfulness）。
7. **Prereg 引用/版本**（§0/P0-6）：prereg 02:39:18 写了尚未存在的 worker 报告；需更新为实际 Worker28/29 文件名/哈希并注明审计晚于生成；或新建 v2 prereg 明确哪些是运行前、哪些是偏离后追认。不能把旧 prereg 当“审计后冻结”。

### B. 分析/报告前必须补齐

1. `p2r17_manifest.json`：记录本次 2.1 的所有输入 hash（含 `p2r17_contexts.json`、10 gen prompts、10 judge prompts、`p2r17_answers.json`、`p2r17_jid_map.json`、gen/judge replies、scripts/prereg）及 before/after protected hash；运行后 protected hash 必须一致。
2. `eval_p2r17_qa.py` / `parse_p2r17_judge.py` / `p2r17_selfcheck.py` / `p2r17_report_check.py`：
   - 生成 QA：10 文件、12/批、pid 顺序、答案非空、键精确、header model=`deepseek-v4-flash`、无 gold answer、无臂名/元数据键、quote 归属检查；失败即 Stop。
   - Judge QA：10 文件、12/批、J001–J120 唯一且与 jid map/期望 jid 完全一致、页脚 `Hy4.1 flash`/`hy4.1-flash-paid`（拒绝 MiniMax/均衡）、7 键类型/score∈{0,1,2}/reason≤60、每臂 24；失败即 Stop。
   - 自检：从原始 judge replies+map+bank 独立重算 counts/transitions/2×2；与报告逐项比对（同一函数，不手抄）；包含坏样本注入必红的负控（gold 泄漏、arm 名、错 jid、重复 jid、错页脚、缺字段、禁词、protected 改动）。
   - 报告扫描：必需标签/禁语/数值一致性；对注入坏样本必须红；否定语境不误报。
3. 报告必须披露（即使 run 继续）：judge reply2 失败与 Stop；NO_CONTEXT 文本线索；batch 跨条目暴露；HQ18 tie 敏感性；ORACLE2 2 vs 5 及字符差；title-only/mid-word chunks；5 shared docs/4 shared chunks/19 components；query_en 检索 vs 中文生成；单次生成/默认参数/同模型作者；judge 单家族与 gold 相对 hallucination；无 p/CI、n=24 不外推、`confirmatory_supported=0`。

### C. 若作为探索性结果继续运行（不能改写的部分）

- 不允许事后改 arm/query/rubric/model/prompt/seed；已生成答案与已判 reply1 保留原样；任何重跑/重判都须另存并标 `post_hoc_revision`。
- 所有数字只称“本样本 judge rubric score 计数/转移”，不称 answer accuracy/correctness 率、human gold、RAG 端到端、reranker/FUSE 提升 accuracy、all@5 必要/充分、ORACLE2 可部署；评分只代表单一 Hy4.1 judge 与 LLM 作者参考答的 agreement。
- 因当前 5 臂、单次生成、batch 暴露、NO_CONTEXT 线索、judge batch2 失败，整个 P2R-17 只能标为“预注册偏离后的探索性诊断”，不能标“按 prereg 完成”。

## 9. 阻止 prereg 的缺陷（汇总）

按“是否阻止 prereg 作为可执行、可审计的冻结协议”排序：
1. **P0-1** 提案/prereg/实际 4 vs 5 臂、96 vs 120、8 vs 10 batch 不一致；提案未含 RERANK5。
2. **P0-2** prereg quote Stop 条款字面不可满足，且与 build 脚本实际扫描口径不一致（ORACLE2 24/24、BASE 6、RERANK 11、FUSE 10 两侧 quote 合法可见）。
3. **P0-3** NO_CONTEXT 文本线索 24/24 已使“arm blind”声明不成立；judge reply1 已据此写理由。
4. **P0-4** 2×12 batch 跨条目证据暴露已实际发生（尤其 ORACLE2 batch2 HQ17/HQ26）；未预注册切分规则/归属检查。
5. **P0-5** judge reply2 与 reply1 字节相同（J001–J012）→ 按 prereg 必须 Stop；当前无完整 120 judge。
6. **P0-6** prereg 自称依据尚未存在的 Worker28/29 报告，且生成早于审计；prereg 未被修订为“偏离后”版本。
7. **P1 级但阻断“可审计完成”**：缺 manifest/protected hash、QA/负控/自检/报告扫描脚本；judge rubric 缺 D3/uncertain/等价规则；p2r17_proposal 缺核心披露；HQ18 tie 与 ORACLE2/语料属性未披露。

若不修 1–6 而直接出报告：该报告只能作为“未冻结的探索性草稿”，不能称 prereg 遵守/完成/确认。

## 10. 未核清单

- 未核（尚未产出或未读）：judge batches 5–10 的 replies（截至 02:49 有 reply 1–4；reply2 重复、batch2 缺失）；`p2r17_judge_results*`/`eval_p2r17*`/`p2r17_selfcheck*`/`p2r17_report_check*`/`p2r17_manifest*`/`p2r17_report.md` 均不存在（本次截止时）。
- 未读：所有 PNG 截图（`p2r17_judge_reply_*_pasted/sent.png`），故无法核对 UI 是否实际发送 batch2/3、是否粘贴失败；只根据文件内容/时间戳判断 reply2 重复。
- 未核：`_ask_advisor.py` 实际 HTTP 响应 model/usage/finish（文件只保存 header/date；本次未调用）；P2R17 生成 API 参数（temperature/seed）与 context token 长度；P2R-13 模型运行本身（本次只读 raw/结果，未重跑 reranker）；judge 后续回复的页脚/字段/分数。
- 未核：P2R-17 的最终统计数字（未做分析/判分）；任何 human/第三家族 judge；任何 QWK/κ/ICC；任何因果/确认性结论。
- 未核：`worker_p2r17_stats_audit.md` 中的数字细节本轮未逐项复算（其 02:45 文件为 Worker29 工作）；本报告所有数字均为本次直接从冻结 JSON/DB/上下文/answers/judge reply1 复算或读取（哈希见 §2.1/§11）。
- 未核：p2r17_gen_reply_* 的 API 原始 JSON（只读了 `_ask_advisor.py` 写出的 md）；未核其 header 以外的传输层记录。

## 11. 文件与哈希索引

| 文件 | 说明/本次观测 |
|---|---|
| `p2r10_bank.json` | sha256 `310ee0...e64dc87`；24 query/48 units/43 docs；bank/gold/quote 全一致 |
| `p2r13_rerank_raw.json` | sha256 `b8a444...f7e65`；24×base_top100/rerank_top100 合法；`rerank_top5` 前缀一致 |
| `p2r15_fusion_results.json` | sha256 `b70ad0...8b0c5`；P2R10 BASE/RERANK/FUSE all@5=6/11/10；FUSE 公式 tie=(-score,chunk_id) |
| `rag_p2_arxiv_ext_bge_b.db` | sha256 `eb31ae...b060f`；1241 chunks/255 docs；heading 1241/1241 非空 |
| `p2r11_gold_units.json` | sha256 `8d8889...e57c`；48 units，acceptable 48/48 长度 1；4 shared chunks |
| `p2r17_contexts.json` | sha256 `f850cb...cd443`；24×5 臂；ids/顺序/passage 全部复核通过；coverage 6/11/10/24 |
| `p2r17_prereg.md` | sha256 `2c0d22...2a4ef7`；02:39:18；有 quote Stop 冲突与未落地审计引用 |
| `p2r17_proposal.md` | sha256 `079443...d349b`；仍为 4 臂/96/8 batch，过时 |
| `build_p2r17_prompts.py` | sha256 `30cb18...7a5893`；生成 contexts/10 prompts；leak 断言范围与 prereg 不一致 |
| `p2r17_gen_prompts/*.md` | 10 文件，合并 sha256 `67a265...512c`；head sha `6b8a06...5f208`；5 臂×2×12 |
| `p2r17_gen_reply_*.md` | 10 文件，合并 sha256 `ddd334...3c07b`；header 均 deepseek-v4-flash；10×12 合法 JSON |
| `p2r17_answers.json` | sha256 `6a959c...d8b3`；5×24=120；长度表见 §3.4；NO_CONTEXT 24/24 含“无材料” |
| `build_p2r17_judge_prompts.py` | sha256 `09ff62...4ba1`；seed 20261250；120 items；head 缺 D3 等 |
| `p2r17_jid_map.json` | sha256 `dfdd54...371c`；120 unique jid，24/arm，10 batch×12 |
| `p2r17_judge_prompts/*.md` | 10 文件，合并 sha256 `d640e2...e2cbe2`；head sha `0535b8...e8f786`；无 arm/meta 泄漏；10/10 batch 有重复 pid |
| `p2r17_judge_reply_1.md` | sha256 `67e8dc...0f1a24`；12 项 J001–J012；7×2/3×1/2×0；footer Hy4.1 flash；schema 合法 |
| `p2r17_judge_reply_2.md` | sha256 `67e8dc...0f1a24`（与 reply1 相同！）；仍为 J001–J012；违反 Stop |
| `p2r17_judge_reply_3.md` | sha256 `dc2429cdab32abc3…`（12 项 J025–J036，合法；footer Hy4.1 flash；score 2/1/0=7/3/2） |
| `p2r17_judge_reply_4.md` | sha256 `bf21bc9ebe9daa1ecebe2bdb3cc57303f650c9697fc1392a6744aa53f306a31c`（12 项 J037–J048，合法；footer Hy4.1 flash；score 2/1/0=2/7/3） |
| `worker_p2r17_design_audit.md` | 本文件（Worker28） |
| `worker_p2r17_stats_audit.md` | Worker29 报告（02:45）；本设计审计与之独立，未逐项复算其所有表 |
