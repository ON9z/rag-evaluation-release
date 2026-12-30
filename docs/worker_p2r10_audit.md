# Worker 15 — P2R-10 fresh-for-P2R-9B query bank 预冻结审计（2026-12-26，cutoff 23:15:50）

**Auditor:** Worker 15（RAG data/evaluation audit；只读；本次只写本文件）
**Scope:** 审 `advisor_prompt_p2r10.md` / `advisor_reply_p2r10.md` 的 P2R-10 设计，并复核审计期间（23:06–23:15）已落盘的 P2R-10 产物：`p2r10_prereg.md`、`p2r10_candidate_pool.json`、`p2r10_relation_prompts_meta.json` + `p2r10_relation_prompt_*.md`、`p2r10_relation_reply_1..26.md` + `p2r10_relation_results.json`、`p2r10_select_pairs.py`、`p2r10_pairs40.json`/meta、`p2r10_author_prompts/` + meta、`build_p2r10_author_prompts.py`、`validate_p2r10_pilot.py`、`p2r10_pilot_validation.json`、`build_p2r10_semantic_audit.py`、`p2r10_semantic_prompts/` + meta、`eval_p2r10_semantic_gate.py`、`p2r10_manifest.py`、`p2r10_author_reply_1..5.md`。也重读：`p2r9b_report.md`、`p2r9b_prereg.md`、`p2r9b_ext_docs.json`、`p2r9b_ext_audit.json`、`p2r9b_screen_results.json`、`p2r9b_screen_missing_results.json`、`p2r9b_screen_retrieved_missing.json`、`p2r6b_prereg.md`、`p2r6b_report.md`、`worker_p2r6b_audit.md`、`worker_p2r9b_corpus_audit.md`、`p2r6b_*` 对应脚本/产物、`p2r2_candidate_pool.json`、`p2r2_relation_results_all.json`、`p2r3_final24.json`、`p2r6b_bank.json`、`p2r6_clean22.json`、`p2r2_relation_prompts/p2r2_relation_prompt_1.md`。

**Timing note（重要）:** 我开始审计时只有 advisor 提问/答复；**P2R-10 产物在审计期间（23:06–23:15）陆续落盘并被覆盖了 3 次**。cutoff = 2026-12-26 23:15:50。cutoff 时：author 40/40 已解析、deterministic validation 为 v3（valid 34）、Hy4.1 semantic prompts 已生成（9 batches）但 **semantic reply / semantic_audit_results / gate / bank / manifest.json 尚未产出**；本报告对这些标“pending”。所有数字除注明“转述”外均为我用文件独立复算。

---

## 0. 结论（一屏）

**设计成立、且大部分已正确实例化；但当前不能按现状冻结/继续，因为：（1）审计期间发现并修掉了一个会判 0 valid 的 P0 路径 bug；（2）validator 在 author 40/40 回复产出之后被改动了两次（v1→v2→v3），方向有收紧也有放松，与 prereg“同 P2R-6B v4.2 / 事后改 validator → Stop”及已冻结口径冲突，必须版本化披露并立刻冻结；（3）pair pool + relation judge（23:06:11–23:11:26）早于 prereg（23:07:13）且 prereg 未披露；（4）P2R-9B prereg §3“Partial 命中 docs 从 fresh 池剔除”未执行——2 个 docs 仍在 390 池（7 pairs），其中 `arxiv:2503.11127` 还在 HQ37 里；（5）ext 语料与旧库 doc-disjoint 但 topic 不独立，且 12/20 topics <12 docs，prereg 未披露这些依赖数字。**

### 0.1 我实测通过/复现的项（独立复算）
| 项 | 实测 | 与提案/prereg |
|---|---|---|
| ext 语料 | 255 docs / 20 topics；topic 7–20 docs；12/20 <12；5/20 <10（7,8,8,8,9） | 一致 |
| 同 topic 全集 | **1738** pairs（Σ C(n,2)） | 一致；390 仅 22.4%，不是全集 |
| top-2 union 池 | **390** pairs；255/255 docs 覆盖；与 `p2r10_candidate_pool.json` 逐 pair 相同（diff 0）；pool_sha `6eb4d3c3…` 复算一致 | 一致（**须冻结为 mean-chunk embedding 配方**，见 §1.1） |
| relation judge | 26 batches×15；390/390 parsed；missing 0；unknown/dup 0；**yes 178 = 45.6%**；prompt head sha `12ed5e43…` 一致；26/26 回复标 `deepseek-v4-flash` | 全判 390 一致（但见 §0.2-3） |
| 抽样 40 | 独立复现 seed 20261239 → 与 `p2r10_pairs40.json` 顺序逐条一致（40 pairs，HQ01..HQ40，cap2，70 docs，max use 2，10 docs ×2）；全在 relation-yes；与 final24 / P2R-6B bank / P2R-6B pairs40 docs 重叠 0；与旧 pair 重叠 0；pairs_sha `a22e0b11…` 一致 | 一致（`pair_overlap_old:0` 是硬编码，见 §1.3） |
| author | 40/40 parsed；usable 39，usable=false 1（HQ31）；5×8；prompt 40 个 HQ 标题唯一、文本覆盖 40/40；prompt head sha `33e7b786…`；与 P2R-6B v4.2 的 diff **只有 §七 pid 示例 HPxx→HQxx/HP01→HQ01 三行**；5/5 回复标 `deepseek-v4-flash` | 一致 |
| deterministic validation（v3 最终态） | **valid 34 / invalid 5 / unusable 1**；invalid：HQ28 `quote1_title_only`；HQ05/HQ08/HQ30/HQ37 `duplicate_bank_quote`；flags 0；max mlcs 4；max token_run 1 | 见 §0.2 的 v1→v3 变更 |
| Hy4.1 prompts | 34 items（=valid 集合），9 batches (4×8+2)，seed 20261240，head sha `e4f603c5…` | 一致；replies pending |

### 0.2 必须处理的发现（按优先级）
1. **[P0，已发生并被修，但必须记录/不得引用 v1 输出] validator v1 连了旧 DB，判 0 valid。** 23:14:12 首次 validation 输出 `p2r10_pilot_validation.json`（2774B）：**valid 0 / invalid 39 / unusable 1**，其中 38 条 `quote_not_in_any_chunk`（3 条 mlcs）。原因：`validate_p2r10_pilot.py` 由 P2R-6B 复制时只改了 pairs/label/reply/output 名，**第 14 行仍是 `sqlite3.connect('rag_p2_arxiv_bge.db')`（旧 330 docs DB）**，ext quotes 当然不在旧 DB。23:14:22 只把该行改为 `rag_p2_arxiv_ext_bge_b.db`（+6B）后 23:14:23 重跑 → valid 32。**v1 输出已覆盖，不得作为结果引用；报告必须披露此 bug 与修复时刻**。
2. **[P0，规则变更 / 事后改动 validator] author 40/40 回复齐（23:14:05）后 43 秒内 validator 改了两次。** 23:14:55 validator 再改（11955→12239B）：(a) `title_head` 去掉“无冒号且 >40 字符返回空串”的限制，改为总返回整行；(b) `mask_query` 新增 §2b：**任何 ≤3 token 的 Latin 技术短语只要出现在源文本中就加进 masked spans**。结果 valid 32→34：**HQ13/HQ14/HQ23 由 `mlcs=22/17/22` 变 valid（mlcs 0/3/0），HQ28 由 valid 变 `quote1_title_only` invalid**（quote1 `'2D and 3D classification, segmentation, and registration'` 确为长标题子串——这是修了一个真实漏检）。净效果方向混合：title-only 检查**收紧**（好）、LCS 确定性守卫**放松**（掩码后可吞掉最多 73% 的 query）。按 prereg §4 与 P2R-6B 教训（事后改 validator → 作废/Stop；只许收紧并版本化），必须：①命名为 **v4.2-ext**、记 sha `40c97e5b…`、记录 v1（DB bug）/v2（DB fix，32 valid）/v3（+title_head full / +2b phrase mask，34 valid）完整序列与逐条 diff；②声明这是 author 回复后、Hy4.1 审计前的版本修订（Hy4.1 prompts 23:15:01 由 v3 的 34 valid 生成，**Hy4.1 尚未看到这些改动**）；③**从此冻结**，Hy4.1 之后任何 validator 改动都 Stop；④报告必须把 HQ13/14/23/HQ28 的入/出与理由逐条列出，不得静默。
   - 另：`masked spans` 注释写“cap total masked ≤25% of N(q)”，**代码从未实现该上限**（P2R-6B v4.2 同 bug：18/33 valid >25%，max 65%；P2R-10 v3：21/34 valid >25%，max 73%）。这是继承缺陷；v3 的 2b 规则让它更明显（HQ13/HQ14/HQ23 掩码含 `energy-aware spectral decomposition`、`closed-form drift compensation`、`Task-conditioned ensemble of` 等来自源文本的机制/描述短语；HQ23 还掩掉 `expert models` 这类 quote 中也出现的词）。**不得称“确定性抗泄漏仍与 v4.2 等价”**；泄漏判定的语义责任更多落在 Hy4.1。
3. **[P0，时间线/前瞻性] pair pool 与 relation judge 在 prereg 之前执行，prereg 未披露。** 文件 mtime：`p2r10_candidate_pool.json` & relation prompts meta **23:06:11**；reply_1 **23:06:39**；`p2r10_prereg.md` **23:07:13**；relation 最后 reply **23:11:26**、results/pairs40 **23:11:35**；author prompts **23:11:41**。即：候选池与 relation judge 第 1 批早于 prereg；prereg §1 却写“候选 pair（frozen）”“Relation judge：…”，无 P2R-6B 式“已执行，记录”披露。**准确口径：prereg 对 pair 抽样（23:11:35 起）、author、Hy4.1 是前瞻的；pair pool（390）与 relation judge（23:06–23:11）是“先跑后记”，非前瞻预注册。** 报告必须写清，不得称全流程前瞻冻结；advisor #1 的“冻结前须固定…未固定不得冻结”未满足（已有事后补记之实）。
4. **[P1] P2R-9B prereg §3 的“Partial 命中 docs 从 fresh 池剔除”未执行；报告对 Partial 的“疑似 judge 行错误”判断也不成立。** `p2r9b_screen_missing_results.json` 唯一 Partial（idx 1032）doc_ids = `arxiv:2503.11127`、`arxiv:2601.23149`，二者都在 255 ext docs 内，且在 390 池中度数 5 与 2（共 7 pairs：5 在 topic 4、2 在 topic 11）。我核 `p2r9b_screen_retrieved_missing.json`：1032 的 top10 中 `2503.11127` 在 rank 4 与 8、`2601.23149` 在 rank 6，evidence（“仅见SAE…缺CoT…奖励/模式切换损失”）与这两条 chunk 相符（`2503.11127`=SAE clamping，`2601.23149`=audio LM decode-time steering）。所以这不是“judge 行与 top10 不一致”，而是**实质性 Partial**，不能据此忽略剔除条款。缓解事实（我实测）：**pairs40 中仅 HQ37（P2R10C0067，A_doc=2503.11127）触及 Partial doc，且 HQ37 在 v3 下是 `duplicate_bank_quote` invalid**；`2601.23149` 未进 pairs40（其 2 对非 yes 或未抽中）。⇒ 若 v3 保持冻结，**最终 bank 不会含这两个 doc**；但 prereg/报告必须：①显式记录条款未执行；②发布前用程序断言 final bank 24 items 的 A/B docs 与这 2 个 doc 交集 = 0；③说明 HQ37 已 invalid、不补样；④订正 p2r9b_report §3 的“疑似 judge 行错误”表述。
5. **[P1] 依赖 / topic overlap 未披露（数字见 §1.7）。** ext docs 与旧 330 / P2R-9 ext：ID 0、title 0、old quote exact 0/546、old QA 13-gram 0/314，**但语义不独立**：255 ext docs 到最近旧 doc 的 BGE doc-cos min/med/max = **0.747 / 0.842 / 0.938**；≥0.85 **105/255（41.2%）**、≥0.90 **6/255（2.4%）**（12 个 cross-old (ext,old) 对 ≥0.90）；6 个 ≥0.90 的 ext doc 中 `2502.13022` 最近旧 doc 在 final24、`2509.25241` 最近旧 doc 在 P2R-6B bank；37/255 ext docs 的最近旧 doc ∈ final24、48/255 ∈ P2R-6B bank；直接 max cos 到 final24：med 0.821、≥0.85 44 docs、≥0.90 1；到 P2R-6B bank：med 0.825、≥0.85 58、≥0.90 2。对 390 池：**265/390（67.9%）pairs 触及最近旧 cos≥0.85 的 doc；18/390 触及 ≥0.90；147/390 触及对 final24 cos≥0.85 的 doc（2 对 ≥0.90）**。量级与 P2R-6B 相当（当时 35/70 attempt docs ≥0.85）。⇒ 只能说**相对旧 bank/final24 的 doc/pair-disjoint**，不能说“新语料/独立 topic/与旧实验完全独立”；12/20（60%）topics <12 docs（5/20 <10；topic 5=7），prereg 完全没写这一 caveat；worker14 的“<12 建议 Stop、prereg 改 <10 未说明”阈值漂移也未在 P2R-10 交代。
6. **[P1] relation-yes 率 178/390 = 45.6%，远高于 P2R-6B（93/394=23.6%）与 P2R-2 both-outside（52/324=16.0%）；不能把 rate 当可复现常数或外推到 1738。** Fisher：new vs P2R-6B p=8.5e-11；new vs P2R-2 p=1.1e-17。新池 cos 中位 0.8385 vs 旧 394 的 0.8258（只高 0.013），且新池是纯 top-2（旧池是 top-3 BGE ∪ shared-acronym），关系率翻倍不能仅由 cos 解释。topic 异质性极强：per-topic yes 8%（19:1/13）到 92%（13:11/12），χ²=92.7, df19, **p=1.1e-11**；batch 异质性 χ²=36.9, df25, p=0.059（batch 为 pair_id 连续切批、混合 topic，这点比 P2R-6B 好）。后果：yes 集中在 topics 12–15（74/178=41.6%），pairs40 中 **14/40（35%）来自 topics 12–15**（其池占比 23.6%）；topic 13 仅 8 docs 却贡献 3/40。措辞：relation-yes 是**同家族 DeepSeek 预筛、以 top-2 邻域为条件**，不是人工真值、不等同 clean、不能报“同 topic 关系率”。
7. **[P1] validator/池脚本残留缺口：** ①`validate_p2r10_pilot.py` 的 duplicate 检查只对 `p2r3_final24.json`（`_fin`），**未对 `p2r6b_bank.json`（也未对旧 attempts 做 report-only flag）**；ext docs 新使 exact 重复概率极低，但应按 P2R-6B Worker10 A5 加 report-only 检查。②`p2r10_select_pairs.py` 的 `pair_overlap_old: 0` 是**硬编码**，没有真正计算/断言 final24/P2R-6B bank/P2R-2/3/6/6B 的 pair/doc 重叠（我独立核为 0，但脚本本身无断言）；缺 `final24_doc_overlap`/`shared_docs`/topic 清单，meta 只有 `docs: 70`。③`quote_boilerplate` regex 仍是 `https?://|code available|github|zenodo`，**漏掉 ext 语料实际存在 4 docs 的套话** `our code is available at this https url` / `the source code is available at this https url`（`code is available`≠`code available`；`this https url` 无 `://`；docs：2602.07223, 2508.04462, 2504.08626, 2506.08849）。本批 34 valid 的 quotes 未触发（我扫过）；但应在 validator/report 记录或下一版本加 `code (?:is )?available|this https url`（不得在本轮 Hy4.1 后改）。
   - generic regex 仍只是表面清理：裸 `两种/两类/两项/套/篇/个`、`二者/两者`、`此两` 不触发（历史 final24 6/24、P2R-6 clean22 1/22 被 Hy4.1 判 natural；P2R-6B clean24 0/24）。不可称“generic 已消除”。
8. **[P1] cap≤2 的 doc 复用按预期兑现，且出现近重复 quote：** pairs40 10 个 shared docs（清单 §1.3）；4 个后序 item 因 same-shared-doc 选到同一句而 `duplicate_bank_quote` invalid（HQ05/HQ08/HQ30/HQ37，分别撞 HQ03/HQ01/HQ02/HQ04）；valid 34 中 **15 个 item 触及 shared doc**；6 对 shared-doc pair 两边都 valid，其中 **HQ10/HQ21（共 2507.05248）quote 归一化 LCS 达 30**（其余 6–11）；query 最大 LCS 14（HQ10/HQ21）。⇒ 即使 clean≥24，bank 也**不是 doc-disjoint**；必须列 shared-doc、报 near-dup LCS、做 doc-cluster 敏感性（cluster bootstrap / leave-one-doc-out），并不得称独立同分布。
9. **[P2] 其它：** `p2r10_manifest.py` 未跑（cutoff 时无 `p2r10_manifest.json`），且其文件清单**不含 bge-small-zh-v1.5 model.safetensors sha**（`354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026`）；`p2r9b_ext_audit.json` 仍是旧口径 471 quote / 273 QA（报告已用 full 546/314），引用时别混；`p2r9b` screening 的 old-330 正控只 48/48、same-family judge、top10 400→180 截断、1 条 generic 8-token quote（doc `arxiv:2608.25773`，topic 20，池内 deg 2）、docs 255 仅 +5 over 250 等 caveat 全部继承；p2r10 至今未做任何检索/decomp/answer ✓。

### 0.3 产出预期（不是保证）
当前 v3 valid=34；若沿用 P2R-6B 的 clean/valid = 24/33 = 72.7%：Binomial(34)：**P(clean≥24)=0.688，P(20–23)=0.286，P(<20)=0.026**；若 p=0.70：0.554 / 0.388 / 0.057；若 p=0.75：0.789 / 0.199 / 0.012。若停在 v2 valid=32：p=0.727 → 0.475 / 0.454 / 0.071。⇒ **target 24 是抛硬币级别的上界，20–23 actual N 是实质可能**；按 prereg 报 actual N、不补样；<20 仅 feasibility。不得因把 v3 的 HQ13/14/23 救回来（+2 valid）而宣称“24 稳了”。

---

## 1. 实测事实（cutoff 快照）

### 1.1 语料与 pair pool
- ext 255 docs / 20 topic_batches：每 topic 7–20（{1:20,2:10,3:8,4:20,5:7,6:9,7:10,8:12,9:10,10:10,11:12,12:11,13:8,14:20,15:20,16:20,17:8,18:10,19:10,20:20}）；12/20 <12（2,3,5,6,7,9,10,12,13,17,18,19），5/20 <10（3,5,6,13,17）；doc dup titles 0。
- 同 topic 全集 **1738**；`p2r10_candidate_pool.json` 390 pairs 与我复算 **逐 pair 相同（diff 0）**，pool_sha `6eb4d3c39fb0e94d…` 复算一致。
- **配方确认（必须冻结）：** doc embedding = `rag_p2_arxiv_ext_bge_b.db` 各 chunk 向量先各自 L2 归一化、取均值、再 L2 归一化（与 `p2r2_build_pool.py` 同法）；同 topic_batch 内对每个 doc 取 cos top-2（排除自身），**有向 union**（每 doc 提名 2 个，共 510 有向 → 390 无向）；并列按 `doc_id` 升序（390 计数对 asc/desc 不分胜负，但 **3 个 doc 的 top2–top3 cos 间隔 <1e-4**：2506.21401 (2.8e-5)、2501.08326 (5.6e-5)、2502.03264 (9.8e-5) → 名单会变，必须写死 tie-break）；`A_doc<B_doc`；pair_id `P2R10C0001..0390` 按 (A_doc,B_doc) 排序。
  - **配方不写死会改变池**：若改用 `bge-small-zh-v1.5.encode(title+abstract)`（同模型、255 docs），top-2 union = **405 pairs**，与 390 仅交集 **258**。故“390”不是自明数字。
- 图结构：255/255 docs covered；度 2–11（median 2；132 doc 度 2、54 度 3、35 度 4、12 度 5、10 度 6、7 度 7、2 度 8、2 度 9、1 度 11）；21 components（20 topics 各连通，唯 topic 9 裂成 7+3）；120 mutual / 270 one-way（mutual cos 中位 0.861 vs one-way 0.826）；pair cos min 0.7547 / p10 0.7938 / med 0.8385 / p90 0.8825 / max 0.9213；≥0.80 331（84.9%）、≥0.85 153（39.2%）、≥0.90 8（2.1%）。**无相似度阈值**（全取 top-2，最低 0.755）。
- topic 集中：6 个 20-doc topics（1,4,14,15,16,20）占 193/390（49.5%）；12 个 <12-doc topics 占 160/390（41.0%）。

### 1.2 relation judge（26 replies 全量重解析）
- 26/26 replies 各 15 条，parsed 390/390，missing 0，unknown 0，duplicate 0；related 全 bool；model 行 26/26 `deepseek-v4-flash`；prompt head sha `12ed5e43…` 与 P2R-6B/P2R-2 相同；batch 为 `P2R10C` 连续切批，但每 batch 混合 5–9 个 topic（非 topic 聚簇）。
- **yes 178 / no 212 = 45.6%**；per-batch yes 2–11（13.3%–73.3%）；per-topic yes 8%–92%（见 §0.2-6）；topic χ²=92.7（df 19，p=1.1e-11），batch χ²=36.9（df 25，p=0.059）；yes 覆盖 180/255 docs；yes-only 可抽：cap1 40、cap2 40（70 docs）、cap3 40 ⇒ 容量充足（cap2 不是约束）。
- yes cos 中位 0.8436 vs no 0.8313（弱分离，非阈值筛选）。
- 对比：P2R-6B 93/394=23.6%（Fisher vs new p=8.5e-11）；P2R-2 both-outside 52/324=16.0%（p=1.1e-17）。**45.6% 只在“top-2 邻域 + 本轮 judge run”条件下成立**。

### 1.3 抽样 40（独立复现）
- seed 20261239，对 sorted yes shuffle，greedy cap≤2 → 与 `p2r10_pairs40.json` 完全一致；40 pairs / **70 docs** / 10 docs 用 2 次（`2503.03149, 2509.12603, 2512.06520, 2512.07374, 2506.23611, 2507.05248, 2509.14297, 2509.13211, 2502.19982, 2510.00705`）/ max use 2；HW pids HQ01..HQ40 与抽取顺序一致。
- pair 重叠：与 final24/P2R-6B bank/P2R-6B pairs40/旧 pilot 均 0（我独立算）；docs 重叠 0/0/0；`p2r10_pairs40_meta.json` 的 `pair_overlap_old:0` 为硬编码（见 §0.2-7）。
- topics：16/20，缺 2,8,9,19；topics 12–15 占 14/40（35%）；topic 4 占 5/40；cos min 0.7886 / med 0.8428 / max 0.9126。
- shared-doc pair 全清单（10）：HQ01&HQ08（2503.03149）、HQ02&HQ30（2509.12603）、HQ03&HQ05（2512.06520）、HQ04&HQ37（2512.07374）、HQ07&HQ15（2506.23611）、HQ10&HQ21（2507.05248）、HQ10&HQ34（2509.14297）、HQ14&HQ22（2509.13211）、HQ16&HQ20（2502.19982）、HQ17&HQ26（2510.00705）。
- HQ37 = P2R10C0067 =（2503.11127, 2512.07374）——唯一触及 P2R-9B Partial doc 的 attempt（见 §0.2-4）。

### 1.4 Author prompt v4.2（HQ 前缀）
- `build_p2r10_author_prompts.py` vs P2R-6B：仅输出目录/输入文件/文件名的 p2r10 化 + §七三行 `HPxx→HQxx`、`HP01→HQ01`；其余 prompt 文本逐字相同（我 diff 过 head）。prompt head sha **33e7b786…**（≠ P2R-6B 3da0fcdf，仅因 pid 示例）。5 批 × 8，HQ01..HQ40 唯一、内容覆盖 40/40。
- 5 批回复 40/40 parsed，`usable` 39 true / 1 false（HQ31：低秩理论综述 vs 量化微调，判无直接对照）；`note` 规则合规；parse_issues 0；5/5 model label `deepseek-v4-flash`（与 relation/作者同族；Hy4.1 用 WorkBuddy 异族）。

### 1.5 Deterministic validation 的三次快照（关键证据）
| 时刻 | validator | 输出 | 结果 |
|---|---|---|---|
| 23:14:12 | v1（旧 DB `rag_p2_arxiv_bge.db`，11949B） | `p2r10_pilot_validation.json` 2774B | **valid 0**, invalid 39（38×`quote_not_in_any_chunk` + HQ13/14/23 `mlcs`）, unusable 1 |
| 23:14:22/23 | v2（只改 DB → ext DB，11955B，sha `83e23914…`） | 34518B | valid 32；invalid 7（HQ13 mlcs22、HQ14 mlcs17、HQ23 mlcs22、HQ05/HQ08/HQ30/HQ37 duplicate_bank_quote）；unusable 1 |
| 23:14:55 | v3（`title_head` 返回整行 + 新增 2b ≤3-token Latin 短语掩码，12239B，sha `40c97e5b…`） | 37364B，sha `f306176b…` | **valid 34**；invalid 5（HQ28 quote1_title_only；HQ05/08/30/37 duplicate_bank_quote）；unusable 1 |
- v3 valid 34：HQ01,02,03,04,06,07,09,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,32,33,34,35,36,38,39,40。
- v3 valid：flags 0；max mlcs 4、max raw_lcs 39（HQ07，被 title/phrase mask）、max token_run 1；含“分别”3 条（HQ11/27/29，Hy4.1 mechanical 风险，P2R-6B 8/9 unclean 就是这类）；HQ13/14/23 的 masked spans 见 §0.2-2。
- 4 条 `duplicate_bank_quote` 是 shared doc 上两 item 选了同一/重叠 quote（后序败）：HQ05（撞 HQ03，2512.06520）、HQ08（撞 HQ01，2503.03149）、HQ30（撞 HQ02，2509.12603）、HQ37（撞 HQ04，2512.07374）。
- 6 对 shared-doc 两边 valid 的 quote 最大归一化 LCS：HQ07/HQ15=6、HQ10/HQ21=**30**、HQ10/HQ34=9、HQ14/HQ22=7、HQ16/HQ20=10、HQ17/HQ26=11；query 最大 LCS 14（HQ10/HQ21）。valid 中 15 个 item 触及 shared doc。
- 继承的 v4.2 限制（不得称已消除）：`mask_query` 25% 上限未实现（v3：21/34 >25%，max 73%；P2R-6B：18/33 >25%，max 65%）；masked spans 可含 quote 里也有的词（如 HQ23 `expert models`、HQ10/HQ21 `Response`、HQ24 `QLoRA/LoRA`）。

### 1.6 Hy4.1 semantic audit（cutoff 状态）
- `p2r10_semantic_prompts_meta.json`（23:15:01）：n_items **34**（= v3 valid 集合，逐 pid 一致），batch4，9 batches，seed **20261240**，head sha `e4f603c5…`（与 P2R-6B 只差 HQ 示例 + seed 通过 builder 注入的差异；rubric 逐字同）。
- 9 个 prompt 文件在 `p2r10_semantic_prompts/`；每 batch pids：1(HQ33,15,35,10) 2(HQ14,39,11,21) 3(HQ18,24,06,07) 4(HQ40,12,38,04) 5(HQ16,03,26,36) 6(HQ01,27,23,02) 7(HQ17,13,25,20) 8(HQ09,34,32,22) 9(HQ19,29)。
- cutoff 23:15:50：只看到 `p2r10_semantic_reply_1_pasted/sent.png`（WorkBuddy 传输中），**无 semantic reply md、无 semantic_audit_results.json、无 p2r10_bank.json、无 p2r10_report.md、无 p2r10_manifest.json**。semantic clean 结果与 gate 未核。

### 1.7 依赖/新旧重叠（我复算；p2r9b 报告只有部分）
- ext→旧 330 最近 doc cos：min 0.747 / med 0.842 / max 0.938；≥0.80 228（89.4%）、≥0.85 105（41.2%）、≥0.90 6（2.4%）、≥0.95 0。6 个 ≥0.90：2505.13252→2504.20213(0.9384, 旧池) · 2602.06154→2411.01474(0.9218) · 2502.13022→2503.05306(0.9152, **final24**) · 2605.10985→2502.08026(0.9115) · 2509.22720→2509.21576(0.9089) · 2509.25241→2505.10792(0.9030, **P2R-6B bank**)；另有 2504.08626→2509.20804(0.89997, final24)。12 个 cross-old (ext,old) 对 ≥0.90（与 p2r9b report 一致）。
- ext→final24 直接 max cos：med 0.821 / p90 0.864 / max 0.915；≥0.85 **44/255**、≥0.90 1。ext→P2R-6B bank：med 0.825 / max 0.910；≥0.85 **58/255**、≥0.90 2。最近旧 doc 落在 final24 的 ext docs 37/255；落在 P2R-6B bank 的 48/255。
- 对 390 池：触 nearest-old ≥0.85 的 pairs **265/390（67.9%）**，≥0.90 **18/390**；触 final24 cos≥0.85 的 pairs **147/390（37.7%）**，≥0.90 2。
- ext 内部：doc 8-gram Jaccard max 0.005、≥0.8 0；within cos max 0.9213（≥0.90 9 对）；family .95 255 comps；共享 ≥30 字符句仅 2 条套话（见 §0.2-7）。IDs/titles 与旧 330、P2R-9 ext：0/0（我核）。

### 1.8 文件/hash 快照（cutoff）
`p2r10_prereg.md` 56b2d978…（3292B）· `p2r10_candidate_pool.json` ce1d0949…（pool_sha 6eb4d3c3…）· `p2r10_relation_prompts_meta.json` f52135a0… · `p2r10_relation_results.json` e4f8e608… · `p2r10_select_pairs.py` 3b80f9eb… · `p2r10_pairs40.json` 849e7b7b…（pairs_sha a22e0b11…）· `p2r10_pairs40_meta.json` 9048af28… · `p2r10_author_prompts_meta.json` 82832be0… · `build_p2r10_author_prompts.py` 74a0565b… · `validate_p2r10_pilot.py` **40c97e5b…**（v3）· `p2r10_pilot_validation.json` **f306176b…**（v3）· `build_p2r10_semantic_audit.py` 7551f596… · `p2r10_semantic_prompts_meta.json` 3e3431f9… · `eval_p2r10_semantic_gate.py` 15895035… · `p2r10_manifest.py` 3540e83c… · author prompt_1 641a5cf6… · relation prompt_1 ce1636a9…；模型 `models/bge-small-zh-v1.5/model.safetensors` 354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026；ext docs e434d064… / DB eb31ae65…。

---

## 2. 按审计维度评估

### 2.1 Pair pool 构造 / 容量
- 构造自洽：390 复现、255 全覆盖、同 topic、无旧 pair、无重复 pair；tie-break 与 embedding 配方必须写死（否则 405/258 两种池）。**不是 1738 全集**（22.4%），是度偏斜的最近邻图（topic 9 裂 2 块；hub 度 11）；任何“关系率/题目分布”只能以 390 为条件，不能外推到 1738。
- 容量充足：relation-yes 178；cap1 可抽 40、cap2 40（70 docs）、cap3 40；cap≤3 降级无需触发。2 Partial docs 未从池中剔除（见 §0.2-4），若严格按 P2R-9B prereg 剔除并重算 top-2，池为 **387**（topic 4 少 5、topic 11 少 2；无新 pair），且 40 抽样会变——此决定必须在任何后续动作前冻结；当前已跑的 390 结果只能作为“保留 255 docs”分支并写增补披露。

### 2.2 依赖 / topic overlap
- doc/pair 与旧 bank disjoint（0 重叠，我独立核）；但语义邻近度与 P2R-6B 相当（§1.7），且 12/20 topics <12 docs、5/20 <10；40 attempts 覆盖 16/20 topics、clean 24 预计只覆盖 ~13–14 个 topic（模拟：iid p_rel 0.236/p_clean 0.60 下 attempts 覆盖均值 17，clean24 有 ~7 个 topic 为空）。⇒ 只能做总量/整体描述；不得做 topic 级推断/功效/泛化；不得称“新语料/独立于旧实验”。若要做 topic 级 confirmatory，须扩 docs/topics 并重做 audit（advisor #3），不是加 attempt。
- 关系率与 topic 强相关（p=1.1e-11）→ 抽样后的 topic 分布受 yes 率驱动、非均匀（topics 12–15 占 35% attempts）；这是选择偏置，须披露。

### 2.3 Generic / duplicate 风险
- generic：v4.2 regex 只抓 `这/该/上述/前述+两X`；裸两X、`二者/两者`、`此两` 放行；历史 final24 6/24、P2R-6 clean22 1/22 被判 natural（P2R-6B clean24 0/24）。不得称“generic 消除”。
- duplicate：跨旧 bank exact quote 由 doc-disjoint + 旧 quote 0/546 保证为 0（仍保留检查）；跨 P2R-6B/final24 query 未检查（建议 report-only 加）。bank 内 exact duplicate 由 v4.2 guard 抓（4 条已抓，全为 shared doc 同句）；**near-dup 不抓**：HQ10/HQ21 quote LCS 30（shared doc）；valid 中 15/34 触及 shared doc；clean bank 非 doc-disjoint。须在报告列 shared-doc / near-dup LCS 与 cluster 敏感性。
- boilerplate：4 docs 的 `(the source/our) code (is) available at this https url` 不被 regex 匹配；本批 valid 未引到（我扫过），记录即可。

### 2.4 阈值
- 继承 P2R-9B：Full≤2% & Full+Partial≤5% → 0/314 Full、1/314=0.32% Partial，过；但 Partial 命中 doc 未剔（§0.2-4），且判官 same-family、top10 400/180 截断、正控 48/48（非全 314）。P2R-10 不能再把它说成“零污染已证明”。
- P2R-10 clean 门槛：clean≥24 取前 24（固定顺序 = HQ 升序/抽取顺序，二者一致）；20–23 报 actual N；<20 仅 feasibility/Stop（不进检索）。当前 valid 34，P(≥24) 约 0.55–0.79（取决于 clean/valid 0.70–0.75；P2R-6B 实测 0.727）→ target 24 是可接受的上限，不是有把握的产出。40→24 不需改 N/扩 docs；扩 docs 修不了 topic 功效。
- 未规定：relation-yes 的“够用”仅以 ≥40 可抽为线（178 足够）；author parse missing 计 invalid、仅 transport/truncation 重试一次；Hy4.1 missing/partial → Stop；label 核验失败 → Stop；dup/overlap 冻结后发现 → Stop。建议写死。

### 2.5 停止线 / 不能说的话（当前 prereg §4 对照）
- 已有：relation-yes<40(cap3)、audit incomplete/争议、旧 overlap、clean<20、实现偏离未记录、事后改 seed/cap/prompt/validator；Stop 后不手工挑/补样/换语料；confirmatory/代表性/有功效/20-topic 或全 corpus 泛化/relation-yes=人工真值/390=全同 topic/已证明零污染/未做检索即称性能/actual<24 称 N=24/confirmatory_supported=0。
- 缺：①时间线与“非前瞻”披露；②Partial 2 docs 未剔 + HQ37 + “疑似 judge 行错误”订正；③12/20 <12 underpowered、doc/topic 与旧库邻近数字、relation-yes 45.6% 不可比；④validator 三次版本序列与 v3 混合方向 diff、mask 25% 上限未实现；⑤不得称“与旧实验完全独立/新语料”“doc reuse 已消除”“generic 已消除”“relation 率可复现”；⑥author 解析缺失/invalid 处理；⑦Hy4.1 label 核验失败、semantic missing/partial、冻结后发现 dup/contamination、bank 含 Partial doc → Stop；⑧manifest 必含 model hash 与全部产物 hash。

---

## 3. 可直接粘入 prereg 的增补（P2R-10-a1；只收紧不放松；落盘后重新 hash）

**A1（时间线/前瞻性）** 文件 mtime 显示：`p2r10_candidate_pool.json` 与 relation prompts **23:06:11**、`p2r10_relation_reply_1` **23:06:39** 均早于 `p2r10_prereg.md`（**23:07:13**）；relation results/pairs40 **23:11:35**、author prompts **23:11:41** 晚于 prereg。故：**pair pool（390）与 relation judge（全 390）为“先执行、后记录”，非前瞻预注册；本 prereg 自 seed 20261239 抽样（23:11:35）起对 author/Hy4.1 前瞻**。不得称全流程前瞻冻结；下轮必须 prereg 先于 relation judge。

**A2（pool 配方冻结）** 390 pairs = 在 `rag_p2_arxiv_ext_bge_b.db` 的 mean-normalized-chunk doc embedding（先逐 chunk L2 归一、均值、再 L2 归一；bge-small-zh-v1.5，model sha `354763b9…`）上，同 topic_batch 内每 doc 取 cos top-2（排除自身；并列按 doc_id 升序），有向 union，A_doc<B_doc，pair_id 按 (A_doc,B_doc) 排序；pool_sha `6eb4d3c3…`。若换 `encode(title+abstract)` 得 405（与 390 仅交 258）——本文件定义 390 配方，不得改。390 不是 1738 同 topic 全集（22.4%）；3 个 doc top2–top3 间隔 <1e-4（2506.21401/2501.08326/2502.03264）。

**A3（P2R-9B Partial 处置）** P2R-9B prereg §3 要求 Partial 命中 docs 从 fresh 池剔除；实际 `arxiv:2503.11127`（topic 4, deg 5）与 `arxiv:2601.23149`（topic 11, deg 2）未剔，共 7 pairs。本轮分支：**保留 255 docs/390 pairs 已执行**（不回溯重跑），但：①订正 p2r9b_report“疑似 judge 行错误”：两 doc_ids 确在 idx1032 top10（rank 4/8 与 6）且与 evidence 相符；②发布前程序断言 `p2r10_bank.json` 24 items 的 A/B docs 与 `{2503.11127,2601.23149}` 交集 = 0；③唯一触及 Partial doc 的 attempt 是 HQ37，v3 已 `duplicate_bank_quote` invalid，不补样；④若未来 390→387 重做，须另预注册。若坚持 prereg §3 字面，则须在 relation 前停止并重算 387（现已无法不回溯，故取①②③并披露）。

**A4（relation judge 记录与不可比）** 全 390 parsed 390、missing 0；yes **178/390=45.6%**（同 prompt head `12ed5e43…`、deepseek-v4-flash）。**不得与 P2R-6B 93/394=23.6% 或 P2R-2 52/324=16.0% 宣称可复现/可交换**（Fisher p=8.5e-11 / 1.1e-17）；pool 为纯 top-2（旧为 top-3∪acronym）、cos 只高 0.013；topic 异质性 χ²=92.7 p=1.1e-11（8%–92%），batch χ² p=0.059。relation-yes 为同家族预筛、非人工真值、≠clean；不得报“同 topic 关系率”。

**A5（抽样与复用）** seed 20261239；sorted yes shuffle，greedy cap≤2；已复现：40 pairs / 70 docs / 10 docs×2 / max use 2；pairs_sha `a22e0b11…`；与 final24/P2R-6B bank/P2R-6B pairs40 docs 重叠 0（程序断言，不硬编码）；shared-doc 清单 10 对（列于报告）；attempts 覆盖 16/20 topics；不得称 doc-disjoint/独立同分布。

**A6（validator 版本化 v4.2-ext 与冻结）** 记录三次快照：v1（旧 DB，valid 0；作废）→ v2（DB 修复，valid 32）→ v3（`title_head` 整行 + 2b ≤3-token Latin 短语掩码，valid 34）；v3 sha `40c97e5b…`、validation sha `f306176b…`。v3 与 P2R-6B v4.2 方向混合：title-only 收紧（HQ28 in→invalid）、LCS mask 放松（HQ13/14/23 救回）。v3 在 author 40/40 回复后、Hy4.1 前确定，**此后冻结**；Hy4.1 之后任何 validator/seed/clean 阈值改动 → 本轮作废。已继承的 25% mask 上限未实现（21/34 >25%，max 73%；P2R-6B 18/33 max 65%）与 boilerplate regex 盲区（4 docs 套话）必须披露；不得称 deterministic 抗泄漏与 v4.2 等价。补齐 report-only 检查：bank 内 query/quote 最大 LCS、对 `p2r6b_bank.json` 与旧 attempts 的 query/quote 重复/最大 LCS、shared-doc 清单。

**A7（Hy4.1 与 bank）** Hy4.1 flash（WorkBuddy，标签核验）审全部 v3 valid **34**（9 batches ×4/2，seed **20261240**，prompt head `e4f603c5…`）；完成率 100%，missing/partial → Stop；clean 定义逐字：natural ∧ one_question ∧ ¬mechanical_parallel ∧ ¬text1_only ∧ ¬text2_only ∧ role=required_fact ∧ both_required ∧ ¬leakage。**clean≥24 → 固定顺序（HQ 升序=抽取顺序）取前 24 写 `p2r10_bank.json`；20–23 → 报 actual N、不称 N=24；<20 → 仅 feasibility、不进检索**；不补样/不换 seed/不删题；clean 剩余（>24）如实报。bank 冻结前不检索/decomp/answer；后续验证另预注册。

**A8（依赖数字，报告必列）** 见 §1.7 全部数字（nearest-old med 0.842、≥0.85 105/255、≥0.90 6/255、max 0.9384；37/255 recent→final24、48/255→P2R-6B bank；390 池 265/390 ≥0.85、18/390 ≥0.90、147/390 对 final24 ≥0.85；12/20 topics <12、5/20 <10；topic 5=7）。**doc-disjoint ≠ topic-independent**；不得称“新语料/与旧实验完全独立”。

**A9（停止线，补齐）** 任一条触发 → Stop，不手工挑/不补样/不换语料：①relation/author/Hy4.1 missing/parse 异常（author 仅 transport/truncation 重试一次，仍缺计 invalid 并报）；②relation-yes<40 或 cap3 抽不足 40；③旧 bank/final24/旧 attempt pair 或 doc 重叠 ≠0；④Hy4.1 完成率<100%、label 核验失败、missing/partial；⑤clean<20（保存 actual 供 transparent feasibility，不进检索）；⑥冻结后发现 duplicate query/quote、contamination、或 bank 含 Partial 2 docs、或对 1738 全集作推断；⑦Hy4.1 之后改 validator/seed/cap/prompt/regex/clean 阈值；⑧检索/decomp/answer 先于 bank 冻结；⑨manifest 不完整（缺 model hash / 产物 hash）。

**A10（不能说的话，补齐）** 不得称：confirmatory/代表性/有功效；20-topic 或全 corpus/1738 泛化；relation-yes=人工真值或可复现 rate；390=全部同 topic pairs；已证明零污染（screening Full0/Partial1=0.32%，same-family judge，top10 400→180 截断，正控仅 48/48；2 Partial docs 未早剔；1 generic 8-token `outperforms state-of-the-art methods on both`，doc 2608.25773）；与旧实验完全独立/新语料（topic 邻近数字）；doc reuse 已消除（10 shared docs / 15/34 valid 触及 / HQ10-HQ21 quote LCS 30）；generic 已消除；deterministic 抗泄漏与 v4.2 等价（mask 25% 上限未实现、2b 放松）；actual<24 称 N=24；未做后续检索/QA 验证即称性能；翻案 P2R-7/P2R-8/P2R-2 Stop/480 ready；`confirmatory_supported=0`。

**A11（manifest）** 跑 `p2r10_manifest.py` 并补入：`models/bge-small-zh-v1.5/model.safetensors` sha `354763b9…`、p2r10_prereg.md（及本增补）、p2r10_candidate_pool.json（含 pool_sha）、relation prompts/meta/results、select_pairs.py、pairs40/meta（加 shared_docs/topic_counts/final24_doc_overlap 计算值）、author prompts/meta/replies、validate 三版本说明+当前 sha、pilot_validation、semantic prompts/meta/replies/results、gate、bank、report；并记录 shared-doc 清单与 near-dup LCS。

---

## 4. 对 advisor 四问的短答（更新版）

1) **能否冻结？** 现在**不能直接冻结**；完成 A1–A3、A6–A9 的披露/断言并冻结 v4.2-ext 后可冻结（仅 exploratory）。最关键三项：validator 三次版本序列的披露与冻结；Partial 2 docs 的处置断言（bank 交集=0）；prereg 时间线订正（relation 非前瞻）。
2) **全判 390 vs 抽样？** 已全判 390，正确（26 batches×15；parsed 390/390；yes 178）。容量充足（yes-only cap1 也能抽 40）；不需要也不应再抽样/扩抽。
3) **40→24 合理？255 docs 要改 N/扩 docs 吗？** 40 attempt 是合理的探索性上限；当前 valid 34 → P(clean≥24)≈0.69（p=0.727）/0.55（p=0.70）/0.79（p=0.75），20–23 actual N 概率 0.20–0.39，因此“24 达标”不保证、不补样是对的。**不要**改 N 或扩 docs 来追 24：12/20 topics <12 docs 的功效/聚类问题 N 修不了；如要 topic 级 confirmatory，须扩 docs/topics 重做 audit，否则仅总体描述。
4) **停止线/禁语？** 见 A9/A10（新增时间线、Partial、validator 版本、Hy4.1 label、mask 上限、boilerplate、shared-doc/near-dup、manifest）。

---

## 5. 本审计无法知道 / cutoff 后待核（未核）
- Hy4.1 semantic replies、clean 数、gate 输出、`p2r10_bank.json`、`p2r10_report.md`、`p2r10_manifest.json` 在 cutoff（23:15:50）尚未落盘；clean/actual N 未核。
- v3 validator 的改动（2b phrase mask + title_head 整行）是否在 author 回复前已有预设、还是看到 HQ13/14/23/HQ28 后才决定——文件只能证明**时序**上发生在 40/40 回复之后（23:14:55 > 23:14:05），动机不可从文件判定；必须按 A6 披露。
- relation judge 的后端状态/漂移：48 时内从 P2R-6B 23.6% 到 45.6% 的差无法仅凭文件归因为池配方、topic 组成或 judge run；只能报两个 rate、不得称可复现。
- 后续检索/decomp/QA 行为：完全未触碰，不在本审计范围。
