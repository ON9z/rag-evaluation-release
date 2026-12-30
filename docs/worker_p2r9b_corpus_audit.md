# Worker 14 — P2R-9B Phase A' 语料与 screening 审计（2026-12-26）

**Date:** 2026-12-26（快照 cutoff 约 15:42；旧-330 正控当时仍在产出中，3/4 批已回）
**Author:** Worker 14（RAG corpus auditor；只写本文件）
**Scope:** 审计 `p2r9b_prereg.md`、`p2r9b_queries.json`、`p2r9b_batch_1..20.json`、`build_p2r9b_ext_corpus.py`、`p2r9b_ext_docs.json`、`rag_p2_arxiv_ext_bge_b.db`、`corpus_stats_p2_arxiv_ext_b.json`、`p2r9b_ext_audit.json`、`audit_p2r9b_ext.py`、`p2r9b_old_qa.json`、`p2r9b_screen_retrieve.py`、`p2r9b_screen_retrieved.json`、`p2r9b_screen_prompts/`、`p2r9b_screen_reply_1..19.md`、`p2r9b_screen_results.json`；以及 15:39 后出现的旧-330 正控产物 `p2r9b_screen_retrieved_old48.json`、`p2r9b_screen_old_prompts/`、`p2r9b_screen_old_reply_1..2.md`。
**方法：** 所有数字由我从冻结文件重算（除非显式标「转述」）；未跑新的 GPU/模型作业。旧-330 正控是另一个进程在 15:39–15:42 生成的，我只读其落盘产物。独立复算用脚本见本节各表；未写入除本文件外的任何文件。

---

## 0. 结论（一屏）

1. **构建本身通过且可复算**：20 batch × 30 = 600 结果 → 255 docs / 1241 chunks；`docs_sha256=1800925d…`、`db_sha256=eb31ae65…` 与我重算一致；`dup(old_id 261 + within_id 14 + cap_over20 39)`、`skip(not_2025_26 31)`、category skip **0** 全部复算一致；per-topic 与 stats 一致；ID/title 与旧 330+P2R-9 ext 重叠 **0/0**；DB 255 doc_ids 全覆盖、chunk 2/5/6、dim 512、norm=1、NaN=0、抽取污染 0。
2. **修正后的主题集正确，但 P2R-9B 自己的报告有两处数字错 + 一处阈值漂移**：`p2r9b_queries.json` 20 条与 Worker13 §5.2 逐字一致；但 prereg §1「16 topics 10–20, 5 topics 8–10」实为 **15 topics ≥10、5 topics <10，且 topic 5 = 7（不是 8–10）**；若沿用 Worker13 §5.4/§5.5 推荐的「<12 记 underpowered、≥1/3 主题 <12 即 Stop」，本轮 **12/20=60% 主题 <12**，会触发 Stop；prereg 未说明把 12 改成了 10。
3. **旧 ID skip 261 的真实构成不是「新主题撞旧库」**：260/261 来自 `p2r9_ext_docs.json`（上一轮 ext 364），只有 **1** 条来自旧 330（topic 15）；且 260 条集中在 **保留的 14 个主题**（每主题 16–21 条被 dedup），这正是 topic 2/3/5/6/7/9/10/12/13/17/18/19 掉到 7–11 篇的原因；新换的 6 个主题（1/4/14/15/16/20）几乎不撞库。
4. **确定性审计主数字复算一致，但「full universe」两条都是过度声明**：
   - quote：审计只覆盖 **471** 条（其中 129 条 arXiv-bank + 342 条 FinAgent/其它）；真正全量（含 p2r6_clean22 / p2r6 / p2r3 / p2r6b valid）是 **546** 条，**漏 75 unique（仍含 Worker13 点名的 p2r6_clean22 40 条）**；471 的 old330 正控 129/129，546 的 old330 正控 **204/204**。补跑 546：exact_new 仍 **0**，8-token_new 出现 **1** 条通用短语命中（MemGAS quote: `outperforms state of the art methods on both`），6-gram 最大覆盖 0.333（同一条，>0.5 为 0）⇒ **实质无 quote 复用，但审计没查那 75 条**。
   - old QA：审计只覆盖 **273**（66 arXiv-native + 207 FinAgent 衍生）；全量去重 **314**（107 arXiv-native + 207 FinAgent），**漏 41 条全部是 arXiv-native、且 gold doc 都在旧 330**（p2r6_clean22 22、p2r6_pilot 27、p2r3 valid 补 5、p2r6b valid 补 9；重叠后 unique 41）。补跑 314：new ascii-13 / cjk-13 仍 **0/0**。arXiv-native 覆盖率只有 **66/107=61.7%**。
   - 13-gram 正控：273/314 在 old330 上 ascii-13 命中 **0**、cjk-13 命中 **0**（旧 docs 全英文）⇒ 两分支在记录内都**没有被证明能红**；合成注入测试证明 cjk 分支代码可红（注入 13 个旧 answer 汉字即命中）。prereg「旧 QA 中文/无 ≥13 alnum」不准确：546 个 item 中 **89 个有 ≥13 alnum**，只是不匹配。
5. **dup/family**：文档 8-gram Jaccard max **0.00524**（≥0.8 = 0）；within doc-mean cos max **0.9213**（q95 0.8189），**9 对 ≥0.90、0 对 ≥0.95**；family .95 = 255 comps/largest 1；cross-old max **0.9384**，**12 对 ≥0.90、0 对 ≥0.95**。≥0.90 清单未写入报告（Worker13 §5.4 要求列清单）；我列出并看了标题：均为同主题不同论文（如两篇医学影像 FM 综述 .9213、LLM formal logic .9384），无同篇/标题/ID 重叠；未做 chunk-level >0.95、first-author family。
6. **screening 数值通过（0/273），但程序上仍未闭合**：19 批回复、273/273 解析、**Full 0 / Partial 0 / Not 273**（0% ≤2%、0% ≤5%）。三点必须同时记录：
   - **(a) 旧-330 正控（prereg §3 必做）截至 15:42 只回了 3/4 批（36/48）**：已回 **Full 4 / Partial 23 / Not 9**，证明判官不是恒 Not、管线非空转；但仍需 **48/48** 完成并写入报告才能关掉这一项。
   - **(b) top10 以 400 字符截断送判**：新 screening 2730 条中有 **1199 条（43.9%）恰好 400 字（被截断）**；旧正控 276/480（57.5%）。方向是**只能少报命中、不能多报**（对 leakage 闸是放水方向）；旧正控在截断下仍出 Partial/Full，说明判官可用，但正式口径应披露为「截断 top10」而非「top10 chunks」。
   - **(c) 判官是 DeepSeek v4-flash（same-family），不是独立 judge**；prereg 未写明 same-family 限制，报告不得称 independent。
7. **按 prereg §4 自己的规则（「审计不完整/实现偏离 ⇒ Stop」）**：当前不能宣布 Phase A' 审计通过 / fresh；需补：旧-330 48/48 正控、quote 546 + QA 314 重跑记录、缺的 41 条旧答案是否补筛（或显式披露覆盖 66/107）、prereg 数字订正（16→15、8–10→7–9、12 vs 10 阈值说明）、以及冻结 manifest/hash/provenance。

---

## 1. 独立复算：构建与库（全部我重算）

### 1.1 batch → filters → cap
- 20/20 batch 存在，每个 `results` 长度 **30**（共 600）；`p2r9b_batch_i.json` 无 query 字段，但 20 个批目的 top-2 标题逐批与 `p2r9b_queries.json` 主题对应（不是 off-by-one；实测）。
- 过滤复算（按 build 顺序）：

| 步骤 | 计数（我重算） | 与 stats 一致 |
|---|---:|---|
| results 总数 | 600 | — |
| non_abs / no_id | 0 / 0 | 一致 |
| not_2025_26 skip | **31** | 一致 |
| old_id（旧 330 ∪ P2R-9 ext 364） | **261**（明细：prev_ext **260** + old330 **1**） | 一致 |
| within_id | **14** | 一致 |
| category skip | **0** | 一致（见 §1.3） |
| short_abstract / no_title / old_title / within_title | 0 / 0 / 0 / 0 | 一致 |
| pre-cap 保留 | **294** | — |
| cap_over20 | **39**（topic 1:9, 4:4, 14:7, 15:2, 16:10, 20:7） | 一致 |
| 最终 docs | **255** | 一致 |

- 每主题（docs）：1:20, 2:10, 3:8, 4:20, 5:7, 6:9, 7:10, 8:12, 9:10, 10:10, 11:12, 12:11, 13:8, 14:20, 15:20, 16:20, 17:8, 18:10, 19:10, 20:20。
  - `<10`：**[3,5,6,13,17]**（5/20=25%）；其中 **topic 5 = 7**。
  - `<12`：**[2,3,5,6,7,9,10,12,13,17,18,19]**（**12/20=60%**）。
  - prereg §1 写「16 topics 10–20, 5 topics 8–10」：**两处均错**（15 个 ≥10；5 个为 7–9）。
- 被 dedup 掉的 260 条 prev_ext 集中在保留主题：topic 2/3/5/6/7/8/9/10/11/12/13/17/18/19 各 **16–21** 条；新换主题 1/4/14/15/16/20 的 prev_ext skip 为 **0/0/0/0/0/2**，old330 skip 仅 topic 15 有 **1**。⇒「新主题仍与旧库有重合」的表述应改为「保留主题撞上一轮 ext」。
- docs 文件：255 条、doc_id 唯一 255、归一化 title 唯一 255；date：2025=122 / 2026=133；size min 568；无空 title。

### 1.2 DB / chunks / hashes
- `p2r9b_ext_docs.json` 重算 docs_sha256 = stats `1800925d…`（一致）；DB 文件 sha256 = `eb31ae65…`（一致）。
- DB：1241 chunks、id 连续 1..1241；doc_id 集合 = docs 集合；chunks/doc min2 / median5 / max6（hist：2:1, 3:5, 4:64, 5:142, 6:43）。
- chunk 字符：min 11 / med 499 / p95 500 / max **570**（**1 条 >500**；meta 只记 `max_chars: 500`，实际最大 570，因 100-char overlap + 段落拼接可超 500；不影响 token≤512 的判断但应披露）。
- title-only chunks：**255**（每篇首 chunk，20.5%），len<100 共 267，len<50 tail 35；`heading_only` 0；`Subjects:/Cite as/View a PDF/arXivLabs/Submitted on` 污染 **0**；所有 chunk 都是 doc text 的子串。
- 嵌入：shape (1241, 512)，NaN 0、Inf 0，norm 0.99999994–1.00000012。
- 元数据缺口：stats 只有 `license_note` 文本，无 ToU URL、无 fetch 时间戳、无 20 个 batch 的 sha256、无脚本/模型 sha、无 `p2r9b_manifest.json`（P2R-9 曾有 41 项 manifest）。

### 1.3 类别过滤（实现了，但本轮 binding=0）
- `ALLOWED={cs.CL,cs.LG,cs.CV,cs.IR,cs.SD}`，build 用 `set(cats) & ALLOWED`（**any-match**）。
- 600 个结果中 `Subjects:` 解析失败 **0**；`cats ∩ ALLOWED = ∅` 的候选 **0** ⇒ 过滤在任何阶段都没剔掉一篇（skip['category']=0）。245 篇（含保留后 97 篇）带至少一个 allowlist 外类别（cs.RO 7、eess.AS 6、cs.AI 70、stat.ML 8…）但都附带至少一个 allowlist 类别。
- 结论：按 prereg「category 含 …」字面实现正确；但它是**名义过滤**，不是筛选出 255 篇的原因；若本意是「主类别」allowlist，则有 97/255 会被剔。prereg 应明确 any-match 语义。

---

## 2. 确定性审计复算

### 2.1 ID / title / quote
- ID overlap（旧 330 ∪ ext 364）：**0**；归一化 title overlap：**0**（我重算）。
- quote universe 复算：

| 口径 | 数量 | exact_new | exact_old330 正控 | ≥8-tok | 8-tok_new | 8-tok_old330 正控 |
|---|---:|---:|---:|---:|---:|---:|
| 审计口径（471） | 471 | **0** | **129** | 235 | **0** | **113** |
| 补齐全量（546） | 546 | **0** | **204/204** | 305 | **1**（通用短语） | **183** |

- 471 的构成：**129 条 arXiv-bank quote（全部命中 old330）+ 342 条 FinAgent/其它 quote**；缺的 75 unique 全部是 arXiv-bank（p2r6_clean22 40、p2r6_pilot_validation 50、p2r6b_pilot_validation 18、p2r3_pilot_validation 9，overlap 后 unique 75）。这正是 Worker13 §2.1/§5.4 点名的缺口（129/204 = 63.2%），**本轮没有修**，但 prereg 写成「full old quote universe 471」——过度声明。
- 补跑 546 的唯一 8-token 命中来自 `p2r6_clean22.json quote2`：`MemGAS outperforms state-of-the-art methods on both question answer and retrieval tasks`，共享 shingle `outperforms state of the art methods on both`（通用句，Worker13 上轮也见过）；6-gram 最大覆盖 0.333、p95 0.0、>0.5 为 **0**、0 覆盖 380 条。⇒ 仍是「无实质整句复用」。
- 正控有效性：Q471 的 113/129 说明 8-token 检查能红；但「471 条正控 129」是因为只有 129 条 arXiv-bank 在 471 内，并非 471 全可命中。

### 2.2 old query / answer 13-gram
- **273 口径**（旧 QA pairs 273 = **66 arXiv-native** [p2r3_final24 24 + p2r6b_bank 24 + p2r2 valid 18] + **207 FinAgent 衍生** [sealed_b 120 + multi/para/single/multi2/3/21/advisor_synth 87]）：
  - new：ascii-13 **0**，cjk-13 **0**（546 items 中有 ≥13 alnum 89 个、≥13 CJK 540 个）。
  - old330 正控：ascii-13 **0/89**，cjk-13 **0/540**（旧 docs 全英文，cjk 天然 0）。⇒ 两分支在记录内**都没有正控能红**。
  - 我做的合成正控（非新检索）：把旧 answer 的 13 个汉字 `结构化输入方法先把查询中的` 注入测试文本，cjk 分支立即命中（True）⇒ 分支代码有效，但**正式审计文件没记这一步**。
- **全量 314**（273 + 缺的 41；41 = p2r6_clean22 22 + p2r6_pilot 27 + p2r3 valid 补 5 + p2r6b valid 补 9，unique 41；**41 条全部 arXiv-native，A_doc/B_doc 全在旧 330**）：
  - new：ascii-13 **0**、cjk-13 **0**（628 items：≥13 alnum 89、≥13 CJK 622）；old330 正控仍 0/0。
- 结论：verbatim 13-gram 在 273 和 314 上都是 0（补跑支持「无 verbatim 复用」），但 (i) 覆盖率只 66/107 arXiv-native（61.7%），(ii) 正控对 273/314 为空式，(iii) 不能替代语义审计。
- 补充（不在 prereg，但现存 470 条旧 330 答案）：`p2_arxiv_queries.jsonl` 有 **470 条 AR 查询+gold_answer**（作者模板同 sealed_b_v2，gold doc 均在旧 330），完全不在 `p2r9b_old_qa.json` 中。我粗跑 13-gram：new ascii-13 **0**、cjk-13 **0**；old330 正控 ascii-13 **10**（分支能红）。是否纳入「旧答案全域」应由 prereg 明确；若不纳入需说明理由，不能用 13-gram 0 代替语义筛。

### 2.3 duplicate / family / cos
- 文档 8-gram Jaccard（title+abstract）：max **0.00524**（abstract-only 0.00549），≥0.5 = 0，≥0.8 = 0 ⇒ 复算一致。
- within doc-mean cos：32385 对，max **0.9213**、q95 **0.8189**、**≥0.90 = 9 对、≥0.95 = 0**；family .95 = **255 comps / largest 1**（doc-mean 口径）。
  - 9 对 ≥0.90 的标题人工看：2510.16973–2603.14271（两篇医学影像 FM 综述 .9213）、2510.16411–2606.04284（MoE 两篇 .9169）、2609.34842–2610.06936（QiYao 系列 .9165）等——**同主题不同论文，无 same-paper 迹象**；但报告未列清单（Worker13 §5.4 要求）。
- cross-old：84150 对，max **0.9384**，**≥0.90 = 12 对**、≥0.85 = 718（0.85%）、≥0.95 = 0。top：2505.13252–2504.20213（LLM formal logic, .9384）、2505.13252–2502.05795（.9228）等；2505.13252 出现在 top12 的 5 对里（survey 型），标题看非同篇。
- 未做：chunk-level >0.95 family components、first-author family、≥0.90 清单入报告、abstract-only § 分布。

---

## 3. 语义 screening（新语料）

### 3.1 检索实现核对（`p2r9b_screen_retrieve.py`）
- 输入 `p2r9b_old_qa.json` 273 条；DB `rag_p2_arxiv_ext_bge_b.db`；BGE-small-zh-v1.5 + query instruction `为这个句子生成表示以用于检索相关文章：`；dense top50；BM25 jieba（k1=1.5, b=0.75；`f*(k1+1)/(f+k1*(…))` 写法正确）heading+text top50；RRF k=60；候选 top50 → `bge-reranker-base`（CUDA, max_length=512）→ top10。产出 `p2r9b_screen_retrieved.json`：273 条、idx 0..272、每条 top10=10；文本全部等于原 chunk 的 `[:400]`。
- 与冻结组件对照：P2R-4 `eval_p2r3_retrieval.py` 的 BM25 用 **text-only**，P2R-5/P2R-7 用 heading+text；本轮用 heading+text，**与 prereg 自身规格一致，但「同 P2R-4/P1 冻结组件」的引述不精确**（P2R-4 的 BM25 不是 heading+text）。reranker 只喂 `text`（不含 heading）与 P2R-4 一致。
- 其它核对：无 id 越界；top10 覆盖 241/255 docs；top10 内同 doc 多 chunk 重复 404 次（允许，但应披露）。
- **截断**：2730 条 top10 中 **1199 条（43.9%）长度=400（截断）**；prompt 也写「截断展示」。prereg §3 写「top10 chunks」，实际是「top10 chunk 前 400 字符」——口径偏离，方向只会漏报（对 leakage 闸是放水方向）。

### 3.2 prompt / judge / 结果
- 19 个 prompt（18×15 + 1×3），idx 0..272 连续，273 条都含 `query + gold_answer + 10 条 top10`；与 retrieved 文本一致。
- 19 个 reply（`provider=deepseek`, `model=deepseek-v4-flash`），均解析出 1 个 JSON 数组；**273/273 项、4 键齐**；**Full 0 / Partial 0 / Not 273**。`p2r9b_screen_results.json` = `n 273, counts {Not:273}, hits_n 0, hit_docs []`，与回复一致。
- 细节：1 条 evidence 62 字（>60 上限，idx 92）；30 条 Not 仍带 doc_ids（均在 top10 内，不影响命中，但「doc_ids 非空」不能当命中）。
- rubric：prompt 明确「Full：完整回答且与 gold_answer 关键结论一致；Partial：含与 gold_answer 相关具体信息但不足以完整回答/未覆盖关键结论；Not：不能回答；不要仅因同主题/同术语就给 Partial」；相比 P2R-9 的宽松「背景=Partial」显著收紧。全 Not 与严格 rubric 一致，但不能单独证明「语料无泄漏」。
- 数值门槛：Full 0/273=0.0% ≤2%；Full+Partial 0.0% ≤5% ⇒ **数值通过**。

### 3.3 旧-330 正控（prereg §3 必做项；15:39 后才开始产出）
- 落盘（cutoff 15:42）：`p2r9b_screen_retrieved_old48.json`（48 条 = p2r3_final24 24 + p2r6b_bank 24；全为 arXiv-native；top10=10；top10 doc_id 全部 ∈ 旧 330（480/480）；**276/480=57.5% 截断 400**）；`p2r9b_screen_old_prompts/` 4 个 prompt（12×4，idx 0..47 连续，均含 gold_answer+top10）；`p2r9b_screen_old_reply_1..3.md` **3/4 批**。
- 已回 36 条：**Full 4 / Partial 23 / Not 9**（reply1: F2/P6/N4；reply2: F1/P8/N3；reply3: F1/P9/N2）；所有引用 doc_id 都在该条 top10 内；例：idx 3 Full（FinBERT vs VTA）、idx 7 Full（ParamMute/FaithfulRAG）、idx 0/2/9 Partial。
- 解读：正控**非空转**（判官能说 Full/Partial；36 条里 27 条命中；截断下也可命中），与全 273 Not 形成鲜明区分。但**尚未 48/48 闭合**，未写汇总文件；且该正控只覆盖 66 条 arXiv-native 中的 48 条（p2r2 valid 18 未入），并且「或全部 273」的写法本身有设计缺陷：273 中 207 条是 FinAgent 衍生（gold doc 不在旧 330），全 273 跑旧 330 会把正控稀释成空式；**必须用 arXiv-native 子集**（本轮选 48 合理）。
- 截至 cutoff，prereg §3「Old-330 正控报告命中率」**未完成**；按 §4「审计不完整 ⇒ Stop」，目前不能宣布通过。

### 3.4 旧答案 universe 缺口（screening 覆盖）
- 273 = 66 arXiv-native + 207 FinAgent；**缺 41 条 arXiv-native**（p2r6_clean22 22 全部未筛、p2r6_pilot 27 全部未筛、p2r3 valid 补 5、p2r6b valid 补 9；unique 41）。缺的 41 条 gold doc 全在旧 330，是最相关子集；screening 未覆盖。补跑 13-gram 为 0 不等于语义通过。
- `p2r9b_old_qa.json` 无构建脚本、无 hash/manifest、无选取规则记录（source 字段是文件溯源但未说明去重顺序与为何漏 p2r6 与 valid 非 final 子集）。

---

## 4. Bugs / omissions 清单（按优先级）

**P0（阻断通过/需 Stop 按 prereg §4）**
1. 旧-330 正控在 cutoff 时仅 3/4 批（36/48）；必须补完 48/48、汇总并写入报告；否则「审计不完整」。
2. 「full old quote universe 471」不是全量：全量 546，漏 75（含 p2r6_clean22 40）；应把 75 补入并重写 `p2r9b_ext_audit.json`（补跑结果我给出：exact 0、8-tok 1 通用句、6-gram max .333）。
3. 「全量 273 old QA pairs」不是全量：全量 314，漏 41 条全部 arXiv-native（gold doc 在旧 330）；screening 未覆盖，应补筛或显式披露 66/107 覆盖并说明不能当全量语义审计。
4. 13-gram 的 ascii/cjk 分支对 273/314 无正控（old330 均 0）；须加合成正控（注入已知旧句必须红）并记录；现在只有我临时验证（cjk 可红）。
5. 旧-330 正控的 prereg 写法「固定样本（或全部273）」：全 273 会掺入 207 条 FinAgent、把正控变空；须写死 arXiv-native 子集（如 48 或 107）。

**P1（口径/报告需订正）**
6. prereg §1 数字错：16→**15** topics ≥10；5 topics **7–9**（不是 8–10）；topic 5=7。
7. 阈值漂移：Worker13 建议「<12 underpowered、≥1/3 主题 <12 Stop」；本轮 12/20=60% <12，prereg 改用 <10 且未说明；应明示本轮采用了更宽阈值，或按 <12 记 Stop/underpowered。
8. 旧 ID skip 261 的归因错误：260 来自 prev_ext 的保留主题、1 来自 old330（topic 15）；不是「新主题撞旧库」。
9. screening 证据是 **400-char 截断**（43.9% 新 / 57.5% 旧），prereg 写「top10 chunks」；prompt 也写截断。应写成「截断 top10」，并对截断可能漏报做披露/补跑（至少对 top10 含长 chunk 的条目）。
10. 「同 P2R-4/P1 冻结组件」不精确：P2R-4 BM25 是 text-only；本轮 heading+text（符合 prereg 文字与 P2R-5/P2R-7）。只需订正表述或说明版本。
11. 判官为 DeepSeek v4-flash（same-family）；prereg 未写 same-family、不得称 independent/confirmatory；全 273 Not 只可作 same-family screening。
12. 未报告 ≥0.90 cos 对清单（9 within + 12 cross）与人工处置；缺 chunk-level >0.95、first-author family；缺 title-only chunks / tail 统计；缺 1 条 >500 字符 chunk 披露。
13. provenance 缺口：无 `p2r9b_manifest.json`（prereg/docs/db/batches/scripts/models 的 sha）、batch 无 query 字段/抓取时间戳、stats 无 ToU URL、old_qa / prompts / results 无构建脚本或 hash、screening 检索脚本未记模型 sha（模型文件存在，bge-small sha `354763b9…`、bge-reranker sha `ced967c4…` 我已算）。
14. `p2_arxiv_queries.jsonl` 470 条 AR 旧答案未纳入旧答案全域也未说明；如不算旧答案，应写理由。

**P2（小项）**
15. 1 条 evidence 62 字超 60 上限（idx 92）。
16. 30 条 Not 带 doc_ids（虽均在 top10）；建议 Not 强制空 doc_ids 或说明。
17. build 的 `title+abstract≥200` 实际只检查 abstract≥200（docs size min 568，无影响），文字应改。
18. `category` 过滤是名义的（0 剔除）；应写 any-match 及 97 篇带 allowlist 外二级类别。
19. 缺口：`p2r9b_ext_audit.py` 未检查 build 自身产物（docs 过滤/DB/sha 一致性），本次由我复算通过；建议把自检并入脚本。

---

## 5. 阈值 / 停止线对照

| 项 | prereg/建议口径 | 本轮实测 | 判定 |
|---|---|---|---|
| docs 总量 | ≥250（Worker13 Stop <250） | **255** | 过（仅 +5） |
| 每主题 valid docs | prereg 用 <10=5/20=25%<1/3；Worker13 建议 <12 | <10: 5/20；<12: **12/20=60%**；topic5=7 | 按 prereg 过；按 Worker13 <12 **Stop**；prereg 未说明改阈值 |
| 主题集 | 20 条 Worker13 §5.2 | 逐字一致 | 过 |
| ID/title overlap | 0 | 0/0 | 过 |
| quote exact new | 0（全量） | 0/471；补跑 0/546 | 过（但 471 非全量） |
| quote 8-tok new | 0（正控非空转） | 0/471；补跑 1 通用句/546 | 补跑下为 1 通用短语，需人工记录（非实质复用） |
| QA 13-gram new | 0（含正控） | 0/273；补跑 0/314 | 数值过；正控缺（记录内 0 正控） |
| dup 8-gram ≥0.8 | 0 | 0（max .00524） | 过 |
| within/cross cos ≥0.95 | 0 对并列清单 | 0；≥0.90 9/12 未列 | 缺清单 |
| 抽取污染 | 0 | 0 | 过 |
| screening Full | ≤2% | **0/273=0%** | 数值过；old-330 正控未闭合 |
| screening Full+Partial | ≤5% | **0/273=0%** | 数值过；同上 |
| 审计完整性/实现偏离 | 任一 ⇒ Stop（§4） | 正控 3/4、quote/QA 非全量、截断 400 | **当前按 §4 应 Stop/待补** |

---

## 6. 不能说的话（对报告/后续的约束）

- 不能说「full old quote universe 471 已全查 / 旧 quotes 全量 0」——471/546；缺的 75 里含 p2r6_clean22 40 条；补跑后才有 0/546（且有 1 通用 8-token）。
- 不能说「全量 old QA 273 已语义筛过 / 旧答案泄漏=0」——全量 314，缺 41 条 arXiv-native；screening 只覆盖 66/107 arXiv-native；正控未闭合；判官 same-family；且 0% 是「严格 rubric + 400 字截断 + 新主题远离」下的读数。
- 不能说「13-gram 0 证明无泄漏」——273/314 的 ascii/cjk 正控均为 0（无证明能红），只能报「verbatim 0」。
- 不能说「old-330 正控已报告」——截至 15:42 仅 3/4 批（36/48，F4/P23/N9）；必须补完并汇总。
- 不能说「topic 5 有 8–10 篇 / 16 个主题 10–20」——实为 7；15 个 ≥10；12/20 主题 <12。
- 不能说「新主题仍与旧库重合」——260/261 skip 是保留主题撞 prev_ext；old330 只 1 条。
- 不能说「screening top10 chunks」——是 400-char 截断（43.9% 截断）。
- 不能说「independent judge / human-verified / leakage-free / fresh / 480 ready / confirmatory」；`confirmatory_supported=0` 维持；P2R-7/P2R-8 不翻案。
- 不能说「category 过滤筛掉了不合类别候选」——binding 0；它是 any-match 名义过滤。
- 不能说「P2R-9B 审计已通过」——按 §4 审计不完整/实现偏离即 Stop；需补齐后再判。

---

## 7. 关键产物 / hash（cutoff 快照）

- `p2r9b_prereg.md` 3667B sha256 `038d0201fed2ba54…`；`p2r9b_ext_docs.json` 478523B `e434d064a4e03822…`；`corpus_stats_p2_arxiv_ext_b.json` 984B `20be450449153c4e…`；`p2r9b_ext_audit.json` 1352B `5b7f41bf73f09d0d…`；`p2r9b_old_qa.json` 145868B `b7dfd152066437c8…`。
- `rag_p2_arxiv_ext_bge_b.db` 5,103,616B sha256 `eb31ae65…`（stats 一致）；docs sha256 `1800925d…`（一致）。
- `p2r9b_screen_retrieved.json` 1,091,542B `9d967e7815bceec7…`；`p2r9b_screen_results.json` 55,998B `6c05f2e42d3e9821…`；`p2r9b_screen_retrieve.py` `7214d8ff73365ea2…`；`audit_p2r9b_ext.py` `2bf4526cf18496cc…`；`build_p2r9b_ext_corpus.py` `1eb3835a1e506931…`。
- 模型：`models/bge-small-zh-v1.5/model.safetensors` 95,827,648B `354763b9b1357bc9…`（与 Worker13 记录一致）；`models/bge-reranker-base/model.safetensors` 1,112,206,140B `ced967c45fd1902e…`。
- 旧-330 正控（进行中）：`p2r9b_screen_retrieved_old48.json` 211,241B（48 条，480 top10）；`p2r9b_screen_old_prompts/` 4 文件；`p2r9b_screen_old_reply_1..3.md`（36/48 条，F4/P23/N9）。
- 未存在：`p2r9b_manifest.json`、old_qa/prompt/results 构建脚本、独立 judge / human 审计产物。

---

## 8. 建议（最小补齐路径，不翻案）

1. 完成旧-330 正控 48/48（先补 reply 3/4），汇总 Full/Partial/Not 与命中 doc，写入报告（明确只作正控、不作 fresh 门槛）；把「或全部 273」改成 arXiv-native 子集并说明理由。
2. 跑一次确定性补齐脚本：quote 用 546（全量，含 75）重报 exact/8-tok/6-gram 与正控（204/204）；QA 用 314 重报 13-gram；加入合成正控（注入旧 quote/answer 必须红）；更新 `p2r9b_ext_audit.json` 与 prereg 对应数字。
3. screening 二选一：补筛缺的 41 条 arXiv-native（推荐，扩大 old_qa 至 314，重跑 BGE hybrid top10 + 同一 rubric；若判官回复仍 0 则 0/314）；或显式披露「覆盖 66/107 arXiv-native、未覆盖 41 条，不能称全量」并保留 Stop。同时把 top10 截断 400 改成全文（或至少补跑长 chunk 的 400–500 尾段敏感性），重算命中。
4. 订正 prereg §1/§2 数字与口径：15 topics ≥10、topic5=7、<12=12/20 及阈值选择；471→546；273→314；「同 P2R-4/P1」改为 P2R-5/P2R-7 BM25 heading+text 或说明；旧 ID skip 归因；400-char 截断；same-family judge。
5. 建 `p2r9b_manifest.json`（prereg/docs/db/20 batch/脚本/模型 sha、batch query/count/时间戳、ToU URL、license_note）；补 ≥0.90 cos 对清单、chunk-level >0.95、title-only 统计。
6. 上述完成且无新异常后，才可写「Phase A' 审计通过（审计口径，非 fresh-for-experiment 结论）」；在此之前保持 `confirmatory_supported=0`、不 author/relation/实验检索、不称 fresh/480 ready。
