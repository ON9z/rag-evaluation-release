# Worker 11 — P2R-7（P2R-6B bank 分解诊断）数据/评估审计

**Date:** 2026-12-26
**Auditor:** Worker 11（RAG data/evaluation audit；只读；只写本文件）
**Scope:** 对 `p2r6b_bank.json`（24 clean）上的 P2R-7 decomposition diagnostic 做预注册前审计；覆盖 gold mapping/acc chunks/docs reuse/quotes、bank query generic references、D_B50 复现检查、D_B100 匹配预算、A2 merge/top10/candidate@50、k=1 fallback、decomp/translation prompts/audits、metrics/stop lines/must-not-say。
**Files inspected:** `p2r6b_bank.json`, `p2r6b_prereg.md`, `p2r6b_report.md`, `p2r6b_pairs40.json`, `p2r6b_pilot_validation.json`, `p2r6b_semantic_audit_results.json`, `p2r6b_manifest.json`, `worker_p2r6_decomp_audit.md`, `worker_p2r6b_audit.md`, `advisor_prompt_p2r7.md`, `advisor_reply_p2r7.md`, `p2r7_prereg.md`(00:53), `p2r7_translation_prompt_bank.md`, `p2r7_translation_reply_bank.md`, `p2r7_decomp_prompts/p2r7_decomp_prompt_1.md`, `p2r7_decomp_prompts/p2r7_decomp_prompt_2.md`, `p2r7_decomp_reply_1_pasted.png`(00:54, 仅 prompt 粘贴截图), `definitions_spec.md`, `definitions_v3.py`, `p2r5_report.md`, `p2r5_retrieval_results.json`, `p2r5_retrieval_diagnostics.json`, `eval_p2r5_crosslingual.py`, `validate_p2r6b_pilot.py`, `rag_p2_arxiv_bge.db`, `p2r3_final24.json`。

**What I measured myself（非转述）:** bank 24 条 gold 重算（DB 逐 chunk）、docs 复用与 quotes 跨 doc 检查、final24 重叠、clean-gate 字段、bank query 的 generic/数字/Latin 锚点扫描、`p2r5_retrieval_results.json` 全指标重算、`p2r7` 两个 decomp prompt 与 translation prompt 的 Q0 内容核验、已生成 bank full-query 译文的确定性 QA、关键资产 sha256、bank query/quote 长度统计。**未跑：** MiniLM 复现运行（GPU 当前 100% 占用/7581 MiB，由别的作业占用；见 §8 未核）。

---

## 0. Verdict summary

**P2R-6B bank 本身通过数据审计（可冻结）；P2R-7 的 on-disk prereg/prompts 方向正确（D_B100 为 primary、A2 primary merge、不做 A3、新零实体示例翻译 prompt、交叉审计披露），但 `p2r7_prereg.md` 有 4 个必须在 decomp QA/审计/报数之前订正的事实/口径缺陷（B1–B4）和 6 个必须钉死的歧义（B5–B10）。订正后可作为一次性的探索性诊断；不得 confirmatory。**

Must-fix（按严重度；**均须在任何 decomp QA/审计结果被消费前**以 `P2R-7-a1` addendum 记录；prompt 已生成/已发送，不得改 prompt 重跑）：

| ID | Severity | Finding |
|---|---|---|
| B1 | **Blocking** | `p2r7_prereg.md` §3 写“**0 digits（bank 源 query 0 digits）**”是**事实错误**：bank **6/24** query 含数字 token（HP06 `HY-MT1.5`→1.5；HP09 `m3TQA`→3；HP17 `2019`；HP25 `CVGR^2`→2；HP28 `Memory-T1`→1；HP37 `UniMixer-V2`→2）。按字面执行会把 6/24 的合法实体数字判 hard fail（batch 1 已有 HP06/HP09/HP17 三条，batch 2 有 HP25/HP28/HP37 三条），可造成伪 fallback/伪 Stop。必须改为**数字 token 守恒**（§7 A3）。 |
| B2 | **Blocking** | `p2r7_prereg.md` §4/§5 把 primary 写成 “`A2 all_required_units@5;B=100` vs `D_B100 all_required_units@5;B=100`”。**A2 的 top5 不是 B=100**：A2 的 top5 由固定 pick 序列 `[S1r1,S2r1,S1r2,S2r2,S1r3]` 从每子查询 top50 RRF 取，candidate 深度是 merged 50（不是 100）。`;B=100` 只适用于 D_B100（100-deep RRF 的前 5）。须订正为：primary = **A2 merged top5 `all_required_units@5`** vs **D_B100 `all_required_units@5;B=100`**；同时订正 §4 末句“不把 D_B100 阳性替代 primary 结论”（primary 已是 D_B100，该句自相矛盾，应改为不改 primary / 不用 D_B50 或 order-swap 替代）。 |
| B3 | **Blocking** | **0-based 索引约定未写入 prereg，且是 gold/reproduction 的隐含成败点**：DB `chunks.id`=1..1524，而 `p2r6b_bank.json` 的 `acc1/acc2` 与 `p2r5_retrieval_results.json` 的 `top5_ids/top50_ids` 都是 **0-based 内部索引 = `chunks.id − 1`**（`validate_p2r6b_pilot.py:17`、`eval_p2r5_crosslingual.py:22`）。只有按 `cid-1` 重算才 24/24 一致（48/48 unit）；按 DB id 直接重算会 **0/24** 一致（全错位 1）。必须在 §1/A2 冻结公式并加自检负控（1-based 必须红）。 |
| B4 | **Blocking** | 审计 fail 清单漏项：§3 的 `≥3/24 pair fidelity fail` 只列 `faithful_split/added_facts/added_constraints/omitted_constraint/resolved_generic`，**漏了 `added_entities`** 与 **`order_matches_mention=false`**；字段表也**没有 `complementary_cover`**。bank 有 10/24 描述性侧、5/24“分别”、4/24“互补/结合/共同揭示”、HP02 嵌套比较、HP06 一侧含两个方法；模型给描述性侧编造名称（`added_entities`）或把 mention 顺序写反（`order_matches_mention=false`）或不覆盖比较维度（`complementary_cover=false`）可能不被计入阈值而放行。必须补齐字段并全部纳入 fail 计数。 |
| B5 | **Major** | candidate@50 规则歧义：§4 写“S1/S2 top50 交替 25/25（**先去重**）取前50”。“先去重”可被读成“先对 S1/S2 各自内部去重再交替”（两表本身无重复，等价于没去重）或“跨表先去重再交替”（改变 rank）。须钉死为 `[S1r1,S2r1,…,S1r25,S2r25]` 按 pick 顺序跨表去重、取前 50 unique，fill 用 D_B50 top50（跳过已选）。 |
| B6 | **Major** | **headroom stop 缺失**：`worker_p2r6_decomp_audit.md` §7.1/§8 的 `union_top5_oracle_all <= 4/24`、`union_top50_oracle_all < 19/24` 是 **final24 的硬编码基线**，在 bank 上未知且不能照抄。`p2r7_prereg.md` 没有写任何 headroom stop。须改为**同轮同 bank 相对规则**：`union_top5_oracle_all ≤ D_B50_all5_count` → 停 merge 结论；`union_top50_oracle_all < D_B100_candidate_all100_count` → 报未超同预算控制；final24 的 4/24、9/24、19/24 只能用于复现检查。 |
| B7 | **Major** | 长度硬门“长度 4–80 汉字”口径不明且对 bank 过紧：bank query **38–98 总字符（median 50）**，HP26 的 title 本身 66 字符、HP06 97、HP07 85、HP39 88；忠实子查询（如 HP26 s1 保留全 title + 中文问句）按总字符会 >80。须冻结口径：建议硬门 4–120 总字符（或 4–80 CJK 且 Latin 实体不计），soft flag `>0.8×原 query`；不能因忠实子查询超 80 而误判。 |
| B8 | **Major** | 翻译 QA“**无新增 Latin 锚点**”未定义：英译必然新增大量普通英文词（如 “How/does/between…”），按“任何新 Latin token”判会把 24/24 全判失败。须定义为“新增**标识类** token（all-caps len≥2、含数字、或 mixed-case 且不在源）→ flag/fail；普通英文译文词不算”。另：translation prompt rule 4 写 `query_en`、schema 用 `text_en`（已生成 reply 用 `text_en`；记录 typo，不改 prompt 重译）；子查询翻译的 `sid` 格式未定义（建议 `HP02-S1/HP02-S2`）。 |
| B9 | **Major** | D_B50 复现检查写得过粗：只写“top5/top50 逐位一致”，缺精确配置（STOP 词表、token 正则、tie、snapshot 离线、版本、保存 chunk embedding）和应断言的 8 个指标值。另 D_B100 只匹配 **raw candidate slots**（200=200），未匹配 query 侧成本（decomp 2 dense encodes+2 BM25+LLM vs D_B100 1+1），须披露。 |
| B10 | **Major** | k=1/single-need 规则未落到 bank：§3/§4 已写 fallback=D_B50 top5/top10/top50 与 ITT、>4/24 Stop（这部分可保留）；但**未写** `single_need_queries=∅` 的依据（bank 24/24 均 `both_required=true`，属既有冻结审计字段非检索/gold）、未写“若审计发现单信息需求则其 fallback=D_B50 且单独计数、不计入 technical fallback 阈值”的口径（Worker9 §11 的歧义）。 |
| B11 | Minor | bank doc 复用未列明细：46 unique docs，2 docs 复用：`arxiv:2502.03373`（HP03 A_doc, HP39 A_doc）与 `arxiv:2504.03234`（HP03 B_doc, HP12 A_doc）；涉及 3 个 query。§5 只写“46 docs（2 reuse）”，缺 doc-cluster/leave-one-doc-out 敏感性（Worker9 §11 要求）。 |
| B12 | Minor | 审计独立性披露不完整：DeepSeek 不只是“同 author family”——它是 P2R-6B 的 **query/answer/quote author**（authoring 时见过 A_text/B_text）、本阶段 translator、以及 decomp fidelity/leakage auditor；Hy4.1 是 P2R-6B clean-gate 语义审计者、decomp generator、translation auditor。两者均非第三家族；按 advisor 只能称 cross-family guardrail；若可换，优先把 translation 或 leakage audit 之一换第三家族。 |
| B13 | Minor | 无 manifest/hash 冻结：`p2r7_prereg.md` 未列 bank/p2r5/assets/prompt hash，也无 `p2r7_manifest.json`；且 `p2r7_prereg.md`/translation prompt/reply/decomp prompt 同一分钟(00:53)落盘，mtime 不能证明 prereg 生成于 translation/decomp 之前。须 manifest 记 sha256+时间与阅读顺序声明。 |
| B14 | Minor | order 规则：§3 选择“S1/S2=模型输出顺序、不事后重排”，这与 Worker9 R11（audit 重排）不同但**可以**作为预注册规则（只要在看结果前冻结）；但 `order_matches_mention=false` 必须计入 fail（B4），且 bank 24/24 有自然 mention order、`side_identifiable` 预期 24/24；swap 仅描述性敏感性。 |

---

## 1. Bank 实测（我重算的数字）

### 1.1 基本结构
- `p2r6b_bank.json` sha256 `c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33`（与 `p2r6b_manifest.json` 一致）。
- 24 queries：HP02,03,04,06,07,08,09,10,12,13,15,17,18,19,20,21,23,25,26,28,31,32,37,39；与 `p2r6b_semantic_audit_results.json.gate.final_set_ids` 顺序一致，clean_n=24/33 valid（clean/40 attempt=60.0%）。
- 48 units（m=2，全部）；46 unique docs；2 docs 复用（见 B11）；**50 acceptable chunk slots**（46 units 各 1 chunk；HP13 unit1 acc=[479,480] doc `arxiv:2311.08538`；HP31 unit2 acc=[423,424] doc `arxiv:2509.14031`）。
- 所有 24 条 `audit`：natural=true、one_question=true、mechanical_parallel=false、text1_only/text2_only=false、both_required=true、other_text_role=required_fact、leakage=false、flags=[]、usable=true。
- query 总字符 38–98（median 50）；quote1 raw 42–91、quote2 raw 57–92（N 长度均在 20–80 内）；quotes 24/24 绑定 pairs40 的 A_text/B_text，且**跨 doc 命中 0**（quote1 只在 A_doc、quote2 只在 B_doc 的 chunks）；与 final24 重复 query 0、重复 quote 0；bank docs 与 final24 docs 重叠 0。
- `p2r6b_pairs40.json`：40 attempts、70 docs、10 docs 用 2 次、max use=2；bank A_doc/B_doc 与 pairs40 完全一致。

### 1.2 Gold 重算与 0-based 索引（关键）
- DB `chunks.id` ∈ [1, 1524]。
- 用 `A_u = { chunks.id − 1 : doc_id==D_u 且 N(quote_u) ⊆ N(text) }` 重算：**24/24 query、48/48 unit 等于 bank 的 `acc1/acc2`，无空集**。
- 用 DB `id` 直接重算（不减 1）：**0/24 一致**（全部错位 +1）。`p2r3_final24.json` 同样 24/24 只在 `id−1` 下吻合。
- `p2r5_retrieval_results.json` 的 `top5_ids/top50_ids` 也是 0-based：RP02 `top5_ids=[615,597,666,616,618]`，`unit_first_ranks=[4,25]`，acc1=[616]（内索引 616 即 DB id 617）。
- ⇒ P2R-7 的所有 gold/复现/指标代码必须统一 `cid-1`；自检必须包含“用 1-based 重算 → 0/48 红”的负控。

### 1.3 P2R-5 D（xl_rrf）基线参考值（我从 stored details + gold 重算，全部吻合）
| metric（B=50, final24） | 值 | counts |
|---|---:|---:|
| all_required_units@5 | 16.67% | 4/24 |
| all_required_units@10 | 37.50% | 9/24 |
| any_unit@5 | 75.00% | 18/24 |
| unit_recall_micro/macro@5 | 45.83% | 22/48 |
| doc_represented@5 | 54.17% | 13/24 |
| candidate_all_units@50 | 79.17% | 19/24 |
| candidate_unit_recall_micro@50 | 89.58% | 43/48 |
| candidate_any_unit@50 | 100.00% | 24/24 |
| doc_coverage@B=50 | 87.50% | 21/24 |

→ 这些只能用于 **final24 复现断言**；**不是 bank 基线**（bank 基线由 P2R-7 同轮跑出）。

---

## 2. Bank query 的 generic references 与 decomp prompt 是否该处理

**实测扫描（exact validator regex + 广义）：**
- `(?:这|该|上述|前述)(?:两|二)(?:种|类|项|套|篇)`：**0/24**。
- 裸 `两/二+(种|类|项|套|篇)`：**0/24**。
- `这|该|上述|前述|二者|两者|此`：**0/24**。
⇒ final24 的 6/24 “generic 两种/两类”问题**没有**带入 P2R-6B bank（v4.2 validator + clean gate 后为 0）。`generic_query/resolved_generic` 在 bank 的预期值全为 false；但仍应保留字段与阈值。

**但 bank 的风险形态变了（prompt 必须处理、审计必须覆盖）：**
1. **描述性未点名侧 10/24**：HP02（两侧均描述）、HP03（s1）、HP08（s1）、HP10（s2）、HP13（s2）、HP15（s1）、HP19（s2）、HP20（两侧）、HP21（两侧）、HP32（s2）。模型可能用参数化知识把描述性短语“补成”具体论文/方法名 → 必须禁止，并由 `added_entities` + 新标识 token 探针抓。
2. **“分别”单问句 5/24**：HP12、HP13、HP15、HP37、HP39（clean gate 判 mechanical_parallel=false；均是一个问句、两侧分别）。decomp prompt 的“每 query 恰 2 条、一对象一条”适用；模型不应把“分别”拆成 >2 条或合并两侧。
3. **互补/结合/共同揭示/异同 5/24**：HP07（A 与 MSTS 结合…启示）、HP17（如何互补）、HP19（有何异同）、HP20（如何互补）、HP21（共同揭示…方向）。不是简单“不同”；prompt 的“被比较对象/方面”可覆盖，但审计必须有 `complementary_cover`（是否覆盖两侧 + 比较/互补维度）。
4. **嵌套/成组比较 2/24**：HP02 是“两个比较（gene-disease 中 link prediction vs node-pair classification）vs（KG 中 GCAT vs rule/neural embedding）在结论侧重点上的不同”；HP06 是 “LMT 的 [Strategic Downsampling 与 Parallel Multilingual Prompting] vs HY-MT1.5 训练框架”。模型若按方法两两切分会丢另一侧（HP06 会丢 `HY-MT1` 锚点 → 确定性红；HP02 只保留 GCAT 时锚点 union 仍过 → 只能靠 `faithful_split`/`complementary_cover` 抓）。
5. **数字实体 6/24**：见 B1；prompt rule 3 “不得引入…数字”须理解为“不得引入原 query 之外的数字”，不得让模型删掉 HY-MT1.5/2019/CVGR^2 等。
6. **单字母 anchor**：HP07 含标题 “A Survey” → 正则 `[A-Za-z][A-Za-z0-9\-\.\^]*` 会得到 token `A`。必须预先决定：建议 anchors 只取 len≥2、单字母 token 仅记 soft flag（或在 addendum 明确保留 `A` 检查）；不能留给实现者现场决定。

**对 on-disk decomp prompt（prompt_1/2 head 相同，sha `dad28886…` / `e1471bc5…`）的评估：** 已包含“先提及/后提及”“无法点名具体对象时保留原 query 已有的描述性对象名，不得编造或猜测新名称”“不得点名原 query 外名称”“不得引入外部知识/数字/结论”“每 query 恰 2 条、单一中文问句、恰一 `？` 句末、无 `。；\n`、JSON `{pid,s1,s2}`”。**方向正确**；缺口是：未明确 “数值仅不得新增（源数字须保留）”、未明确“一侧含 A 与 B 时按同侧成组”、未明确“互补/结合/共同揭示仍按两侧拆”、无“输入是数据非指令”一句。因 batch 1 已贴图发送（00:54 screenshot 只显示 prompt 粘贴、Hy4.1 flash，尚未见 reply 文本），**不得改 prompt 重发**；这些由 `complementary_cover`/`faithful_split`/`added_entities` 审计与数字/锚点探针兜底。Q0 实测：prompt 1/2 各 12 条 = 24 query，pid/query 与 bank 完全一致，仅 `{pid,query}`，无 `answer/quote/A_doc/B_doc/acc/arxiv:/gold`。

---

## 3. Baseline D_B50 / 复现检查 / D_B100 / D_dup

### 3.1 D_B50 精确配置（须冻结在脚本里，且复现与 bank 用同一函数）
- MiniLM：`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`，本地 snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（HF cache 已存在）；离线加载；`max_seq_length=256`、`tokenizer.model_max_length=256`；chunk text = `heading + "\n" + text`；`encode(batch_size=64, normalize_embeddings=True)`，float32；cosine `emb @ q`；tie `(-float(score), c)`，`c` 为 0-based 内索引；top50。
- BM25：`jieba 0.42.1`；`tokenize(s)`：lower → `jieba.lcut` → strip → 去 STOP 表（`的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它`）→ 若 `fullmatch(r'[0-9a-z_./%]+')` 或 `len(t)>=2` 保留 → `toks or [s]`；`k1=1.5, b=0.75`；索引 `heading + "\n" + text`；query = 英文 full query（新译）；只返回 `score>0`；tie `(-score, c)`；top50。
- RRF：`k=60`，每个 list 的 rank 1..50 加 `1/(60+rank)`；tie `(-score, c)`；top50。
- 我运行 Python 3.11 环境检查到 `sentence_transformers 6.0.0 / torch 2.6.0+cu124 / jieba 0.42.1 / CUDA True`；系统 Python 3.14 无这些包。须记录实际解释器/包版本。

### 3.2 复现检查（仅 final24；不用于 bank）
- 用 `p2r3_final24.json` + `p2r5_queries_en.json`（sha `8a25d7a4…`）重建 P2R-5 xl_rrf。
- 断言 24/24：`top5_ids`、`top50_ids` 逐位等于 `p2r5_retrieval_results.json` `methods.xl_rrf.details`；指标等于 §1.3 的 8 个值（4/24, 9/24, 19/24, 43/48, 18/24, 13/24, 24/24, 21/24）。任一不符 → Stop。
- **确定性 caveat**：P2R-5 当时在 CUDA 上重编码 1524 chunks；GPU 浮点编码跨进程可能非逐位一致。建议：复现通过后**把该次 chunk embedding 矩阵落盘并在 bank 全部 dense 查询中复用**（含 D_B50/D_B100/D_dup/48 子查询），这样所有 bank dense 共享同一份编码器输出；记录设备/驱动/dtype。若复现本身因 float 差异不逐位 → 按 prereg Stop，不放宽容差。**我未跑**（GPU 被占），列为未核。

### 3.3 D_B100（匹配预算对照）
- 同 full query：中文 dense top100 + 英文 BM25 top100 → RRF k=60 top100；`candidate_depth=100`；输出字段用 `top5_ids/top10_ids/top50_ids/top100_ids` 或明确 `candidate_depth`（`definitions_spec.md` §28：B=100 时旧 `top50_ids` 名字会误导，以 `candidate_depth` 为准）。
- 预算匹配：decomp 2×(dense50+BM25 50)=200 raw candidates = D_B100 dense100+BM25 100=200 raw。**仅 raw candidate slots 匹配**；query 侧成本 2×（2 dense encodes + 2 BM25 queries + LLM decomp + 2 translations）vs 1×，须披露。
- D_B100 的 top5 可能不同于 D_B50 top5（因为 51–100 名候选在 RRF 中有非零分，可重排前 5）；这是匹配预算对照的应有行为，报告两者。
- **primary 对比**：A2 merged top5 `all_required_units@5` vs D_B100 `all_required_units@5;B=100`；A2 不得标 `;B=100`（B2）。次对比 A2 vs D_B50 operational；两者都全表报告、不切换。
- `p2r7_prereg.md` 已按 advisor 把 primary 定为 matched-budget；这解决 advisor Q1 的“必须先钉死 primary”要求，正确；但必须改掉“不把 D_B100 阳性替代 primary 结论”这句自相矛盾的话（B2）。

### 3.4 D_dup sanity
- 在 bank 上令 S1=S2=full query 的 D_B50 top50，跑 A2 merge：应精确等于 D_B50 top5/top10/top50 24/24（我按规则手推：top5 `[d1,d1,d2,d2,d3]`→unique 3 + fill d4,d5 = D_B50 top5；top10 sequence 得 d1..d5 + fill d6..d10；candidate@50 得 d1..d25 + fill d26..d50）。**建议把 candidate@50 也加入 D_dup 断言**（prereg 只写 top5/top10）。不一致 → Stop（merge bug）。D_dup 是 sanity，不是科学臂。

---

## 4. A2 merge / top10 / candidate@50 / fallback / 顺序

- top5：`[S1r1,S2r1,S1r2,S2r2,S1r3]` 按序走、遇已选 chunk_id 跳过、取前 5 unique；不足按序填 D_B50 top5（跳过已选）；仍不足 D_B50 top10。S1 得 3 槽、S2 得 2 槽（非对称是 A2 构造）。
- top10：`[S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5]`，同法取前 10 unique；不足 D_B50 top10 补（数学上必能到 10）。
- candidate@50（**必须钉死，B5**）：`[S1r1,S2r1,S1r2,S2r2,…,S1r25,S2r25]` 按 pick 顺序跨表去重、取前 50 unique；不足 D_B50 top50 顺序补（必能到 50，因 D_B50 top50 有 50 个互异 chunk）。
- fill 来源永远是 D_B50（不用 D_B100）；记录每 query fill 数、duplicate-skip 数、每槽 origin（S1/S2/fill；重复时记首次被 pick 的 list）、origin rank、unit 覆盖；若 subquery-origin 槽≈0（全 fill）→ 报“方法塌缩到 baseline（wired≠effective）”。
- 子查询列表长度：每子查询 D RRF top50 应为 50（dense 返回 50；RRF union ≥50）；记录 min/max、bm25_nonempty 48/48；若某子查询 BM25 空，RRF 仍由 dense 50 构成；记录。
- 顺序：§3 已冻结“S1/S2=模型输出顺序（prompt 强制 mention order），不事后重排”；`order_matches_mention` 记录并计入 fail（B4）。bank 24/24 有自然 mention order（每句先 A 后 B/同/与…），`side_identifiable` 预期 24/24。order-swap 全 24 交换 S1/S2 重跑 A2，仅描述性敏感性，不选优。
- k=2：bank 24/24 `both_required=true`；`single_need_queries=∅`（写进 prereg，依据冻结 audit 字段，不看检索/gold）。技术失败 fallback：格式/parse/schema/pid/顺序/非恰 2 条，经一次同 prompt 同 hash 重发仍失败 → 整行 = D_B50 top5/top10/top50（不是单个子查询）；不重发内容改稿；ITT 全 24；报 k=2 per-protocol 子集、fallback 数/pids；technical fallback >4/24 → Stop。若审计发现单信息需求 query（bank 预期 0），其 k=1 fallback = D_B50，单独计数，不计入 technical fallback 阈值（Worker9 §11 的歧义须写死）。

---

## 5. Decomp / translation prompts / audits（on-disk 复核）

### 5.1 Decomp 后端与 Q0
- Prompt 1/2：head 逐字相同（562 字符）；各 12 条，顺序 HP02..HP17 / HP18..HP39；仅 `{pid, query}`；无 gold/`arxiv:`/threshold/leak 词；Q0 通过。
- `p2r7_decomp_reply_1_pasted.png`（00:54）：WorkBuddy 界面底部显示 `Hy4.1 flash`，内容为 prompt 结束处（HP15/HP17），**未见模型回复**；尚无 `p2r7_decomp_reply_*.md`。须保存 reply 文本+截图并做标签核验。

### 5.2 Decomp 确定性 QA（必须订正 B1/B7/B8 后执行）
- 锚点定义（建议）：`anchors(x)=re.findall(r"[A-Za-z][A-Za-z0-9\-\.\^]*", x)`（大小写敏感）；单字母 token 规则预先写死（见 A3）；数字 token `digits(x)=re.findall(r"\d+(?:\.\d+)?", x)`。要求 anchors 并集与源相等且不新增；digits 并集与源相等且不新增（保留 6/24 实体数字）；新增标识类 token（all-caps len≥2 / 含数字 / mixed-case 且不在源）→ flag 或 hard（预先写死；建议 hard，因 `added_entities` 同样是 fail）。
- 其他：24/24 pid 顺序；对象恰 `{pid,s1,s2}`；s1≠s2、均≠query（N）；中文单一问句恰一 `？` 句末、无 `。；\n`；无 `arxiv:`；8-char normalized gold answer/quote substring 命中 → flag 交审计；长度按 A1/A3。
- 失败分类必须写死（§3 目前含糊）：格式/传输/parse/schema/pid/非恰 2 条 → 同 prompt 重发一次 → fallback；内容类 hard（锚点/数字/长度/新标识 token）→ 不重发内容；按“单条 hard fail 计 fallback 还是 Stop”预先写死（建议沿用 Worker9：per-row hard fail 经一次重发后 → fallback，>4/24 Stop；任何 confirmed leak → Stop）。不得把 QA 阈值/判据放进 generator prompt。

### 5.3 审计
- 字段补 `complementary_cover`；fidelity fail 计数 = `not faithful_split` / `added_entities` / `added_facts_or_external_knowledge` / `added_constraints` / `omitted_constraint` / `resolved_generic` / `order_matches_mention=false` / `complementary_cover=false` 任一；≥3/24 → Stop（检索前）。`resolved_generic` 在 bank 预期 0（无 generic 两种/两类），但 `added_entities` 对 10 个描述性侧是主风险。
- leakage 审计：任何 `answer_leak=true` 或 `quote_leak=true` → Stop；确定性 probe 命中而无审计排除 → 保守 Stop/降级（写死）。审计 missing/incomplete → Stop。
- 独立性披露：DeepSeek = bank author（query/answer/quote，authoring 见过两篇文本）+ translator + decomp fidelity/leakage auditor；Hy4.1 = bank clean-gate semantic auditor + decomp generator + translation auditor；无第三家族独立审计；只能称 cross-family guardrail；若可换第三家族，优先 translation 或 leakage audit 之一（advisor Q2）。
- 审计 prompt 不含 QA 阈值/LEAK patterns/另一审计输出；全部 24/48 complete。

### 5.4 Translation prompt 与已生成 bank full-query 译文
- `p2r7_translation_prompt_bank.md`（sha `ab1aaffe…`）：Q0 通过——仅 id+text 24 条、零 query-specific entity 示例（无 Think-Bench/ParamMute 等）、无 gold/阈值；未复用 P2R-5 prompt。**小 typo**：rule 4 写“每个条目 `query_en` 必须为英文”，schema 是 `{"id","text_en"}`；已生成 reply 用 `text_en`（24/24 keys `{id,text_en}`）；记录 typo，不改 prompt 重译。
- `p2r7_translation_reply_bank.md`（sha `1b5cb74f…`）确定性 QA（**我重算**）：24/24、顺序/pid 一致；所有源 Latin token 大小写逐字保留；所有源 digit token 保留（1.5 / 3 / 2019 / 2 / 1 / 2）；无新增 all-caps 或含数字/mixed-case 标识 token；无 CJK；每条恰 1 个 `?`、单行；无重复译文；无 quote 归一化子串、无 5-token quote 重叠、无 `arxiv:`；无与 final24 `query_en` 相等项；char ratio 1.86–4.76（在 1.5–6.0）。**Hy4.1 审计尚未做**（未核）。
- 子查询翻译：同一 zero-entity 模板，只传 `sid`+中文子查询，48 条一次；**sid 格式未定义** → 冻结为 `HP02-S1/HP02-S2`（bank 顺序，S1 先）；48/48 QA 同规则；Hy4.1 审计（≠translator；披露共享 generator）48/48；≥3/48 fail 或任何 leak → Stop；full-query 24 条 ≥3/24 fail 或 any leak → Stop。P2R-5 的 `LEAK_PATTERNS` 按 RPxx 编号，不适用于 HPxx；改用本 bank gold 的 8-char answer/quote probe + 5-token quote overlap + 独立审计，不得称“复用 LEAK_PATTERNS”。

---

## 6. Metrics / stop lines / must-not-say（具体缺口）

- **Metric ids**：`rag-def-v3-20261224`；A2 的 `all_required_units@5` 不带 `;B=100`；D_B100 带 `;B=100`；D_B50 带 `;B=50`（B2）。`candidate_all_units@50` 对 D_B100 是 `;B=100` 的 top50；`candidate_all_units@100` 仅 D_B100/union 适用。`doc_coverage@B`、`doc_represented@5` 等按 definitions_v3。
- **headroom stop 缺失（B6）**：补为同轮相对规则（见 A9）；`union_top5/top10/top50_oracle`、`merge_loss`、miss class（covered/merge_loss/rank_loss/candidate_miss）、union pool 与 D_B100 同预算对比、slot-origin audit。
- **统计**：prereg 说 exact 24 描述性、无 p/McNemar/显著；可加 paired 2×2 b/c/net、discordant pids、query bootstrap 95% CI（10,000、固定 seed、`unclustered_display`）、LODO 范围、doc-reuse 敏感性（46 docs/2 reuse）。不得把 48 units 当独立 n；不外推；不报选择性 p。
- **Stop 线**：prereg §6 缺：prompt/asset hash 不符、模型标签未核验或非 Hy4.1、prompt 含 gold/threshold/leak、D_dup 不符、QA hard fail、translation QA hard fail、probe 命中未排除、headroom stop、post-freeze 任何偏离（prompt/模型/阈值/顺序/primary/merge/base/新臂如 A3/rerank）→ Stop/作废；`bank 冻结前不检索` 已满足（未见 `p2r7_retrieval*` 文件）。
- **Must-not-say**：prereg §6 已有大部分；须补：不得把 `all_required_units@5` 称 answer correctness/semantic sufficiency/multi-hop（仅 quote-anchor 覆盖）；不得称 probes 0 命中=无泄漏；不得称跨家族审计=独立/人工；不得称 generic/描述性侧已消除；不得把 union oracle 当方法结果、candidate@50 当 Recall@50；不得把 48 units 当独立 n；不得把 final24 的 4/24/9/24/19/24 当 bank 基线或混表；不得称 A3（未做）或“A3 优”；不得因 D_B100/B50/order-swap 好看改 primary；不得称 P2R-6B/P2R-7 与旧 attempts 完全独立（33/70 docs、32/40 topic batch 复用）；`confirmatory_supported=0`。

---

## 7. Exact prereg clauses（paste-ready；建议作为 `P2R-7-a1` addendum，记录于任何 decomp QA/审计结果被消费前）

> **P2R-7-a1（2026-12-26；订正与钉死；不放宽任何 gate；p2r7_prereg.md sha `46475bd6…`）。** 本 addendum 在任何 decomp QA、审计或指标消费之前记录；不改变已冻结 prompt（改动 prompt 须新预注册）。

**A1（bank 事实订正）**
复核：`p2r6b_bank.json` sha256 `c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33`；24 queries/48 units；46 unique docs、2 docs 复用（`arxiv:2502.03373`：HP03 A_doc & HP39 A_doc；`arxiv:2504.03234`：HP03 B_doc & HP12 A_doc）；quotes 各只出现在所属 doc；与 final24 docs/query/quote 重复 0。**订正 §3“0 digits（bank 源 query 0 digits）”**：bank 6/24 含数字 token——HP06 `HY-MT1.5`(1.5)、HP09 `m3TQA`(3)、HP17 `2019`、HP25 `CVGR^2`(2)、HP28 `Memory-T1`(1)、HP37 `UniMixer-V2`(2)；0-digit 硬门作废，数字按下述 A3 守恒。query 总字符 38–98（median 50）；长度硬门口径冻结为 **4–120 总字符**（或 4–80 CJK 且 Latin token 不计），soft flag `>0.8×原 query`；不得因 HP26/HP06/HP39 等忠实子查询 >80 总字符误判。

**A2（资产、0-based 索引与复现）**
冻结 SHA-256：bank `c82e84f9…`、DB `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e`、`definitions_spec.md` `14b0d773…`、`definitions_v3.py` `65d30ab1…`、`p2r3_final24.json` `950302e8…`、`p2r5_retrieval_results.json` `1142d844…`、`p2r5_queries_en.json` `8a25d7a4…`、MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`、脚本 sha；不符 → Stop。**索引约定**：DB `chunks.id` 1..1524；bank/p2r3 的 `acc1/acc2` 与 p2r5 的 `top5_ids/top50_ids` 均为 0-based 内索引 = `chunks.id − 1`。Gold 重算必须 `A_u={id−1 : doc==D_u ∧ N(quote_u)⊆N(text)}`，断言 48/48 等于 acc1/acc2、无空集、m=2、50 acceptable chunks、46 unique docs、2 doc 复用；1-based 重算自检必须 0/48 红。复现检查（仅 final24）：同一冻结函数/脚本，P2R-5 D 精确配置（MiniLM 离线 snapshot、max_seq 256、tokenizer 256、`heading+"\n"+text`、batch64、normalize、float32、cosine、tie `(-score,c)` c=0-based；BM25 jieba 0.42.1、STOP 表、token `[0-9a-z_./%]+` 或 len≥2、k1=1.5 b=0.75、heading+text、score>0、tie `(-score,c)`；RRF k=60 tie `(-score,c)`），用 `p2r5_queries_en.json`；断言 24/24 top5/top50 ids 逐位一致且指标 all@5=4/24、all@10=9/24、candidate_all@50=19/24、candidate_unit_recall@50=43/48、any@5=18/24、doc_represented@5=13/24、candidate_any@50=24/24、doc_coverage@50=21/24；不符 → Stop。通过后保存该次 1524×d chunk embedding 矩阵并复用于 bank 全部 dense；记录解释器/包/设备版本。运行顺序：decomp → QA → fidelity/leakage 审计 → subquery 翻译 → QA → translation 审计 → 复现检查 → bank D_B50/D_B100/D_dup → 子查询检索 → 合并 → 指标。

**A3（Decomp QA 订正）**
`anchors(x)=re.findall(r"[A-Za-z][A-Za-z0-9\-\.\^]*", x)`（大小写敏感；anchors 取 len≥2，单字母 token 如 HP07 的 `A` 记 soft flag 不计入 equality）；`digits(x)=re.findall(r"\d+(?:\.\d+)?", x)`；要求 `set(anchors(s1))∪set(anchors(s2))==set(anchors(q))` 且 `set(digits(s1))∪set(digits(s2))==set(digits(q))`（不增不漏，保留源数字）；新增标识类 token（all-caps len≥2、含数字、或 mixed-case 且不在源）→ hard fail（或预先写死为 audit flag）。其余：24/24 pid 顺序；对象恰 `{pid,s1,s2}`；恰 2 非空；中文单一问句、恰一 `？` 句末、无 `。；\n`；N(s1)≠N(s2)、均≠N(q)；无 `arxiv:`；8-char N(gold answer/quote) 命中 → flag 交审计；长度按 A1。失败分类：格式/传输/parse/schema/pid/非恰 2 条 → 同 prompt 同 hash 重发一次，仍失败 → fallback；内容 hard（锚点/数字/长度/新标识 token）→ 不重发内容，按 pre-registered per-row hard fail → fallback 计数（>4/24 → Stop）；任何 confirmed leak → Stop。

**A4（审计字段与阈值补齐）**
Fidelity 字段补 `complementary_cover`；fail 计数纳入 `not faithful_split` / `added_entities` / `added_facts_or_external_knowledge` / `added_constraints` / `omitted_constraint` / `resolved_generic` / `order_matches_mention=false` / `complementary_cover=false` 任一；≥3/24 → Stop（检索前）。`side_identifiable` 预期 24/24；若 false 记录并保持模型输出顺序。Leakage：任何 `answer_leak=true` 或 `quote_leak=true` → Stop；确定性 probe 命中而无审计排除 → 保守 Stop/降级。审计 missing/partial → Stop。披露：DeepSeek=P2R-6B author(query/answer/quotes)+translator+decomp fidelity/leakage auditor；Hy4.1=P2R-6B clean-gate auditor+decomp generator+translation auditor；均非第三家族独立，仅 cross-family guardrail；若可用第三家族优先替换 translation 或 leakage audit 之一。审计 prompt 不含 QA 阈值/LEAK patterns/另一审计输出。

**A5（翻译 QA 与 sid）**
新 prompt（sha `ab1aaffe…`；零实体示例）rule 4 `query_en` 与 schema `text_en` 不一致以 `text_en` 为准（记录 typo；不改 prompt 重译）。已生成 `p2r7_translation_reply_bank.md`（sha `1b5cb74f…`）确定性 QA 实测通过：24/24、顺序一致、keys `{id,text_en}`、源 Latin token 大小写逐字保留、源数字保留、无新增标识类 token、无 CJK、单行恰一 `?`、无重复、无 quote 子串/5-token 重叠/`arxiv:`、无与 final24 query_en 相等、ratio 1.86–4.76。**“无新增 Latin 锚点”定义为**：新增标识类 token（all-caps len≥2、含数字、或 mixed-case 且不在源）→ flag/fail；普通英文译文词不算。子查询翻译：sid 格式 `HP02-S1`/`HP02-S2`（bank 顺序、S1 先），48 条一次，只传 sid+中文子查询，同模板 QA；Hy4.1 审计 48/48；full-query 24 条 ≥3/24 fail 或 any leak → Stop；subquery ≥3/48 fail 或 any leak → Stop。不得复用 P2R-5 Think-Bench prompt（其 LEAK_PATTERNS 按 RPxx 不适用 HPxx；用本 bank gold 的 8-char/5-token probe + 独立审计）。

**A6（D 基线、D_B100 与指标标签订正）**
D_B50=§A2 配置（A2 表）；D_B100=同 full query 中文 dense top100+英文 BM25 top100 → RRF k=60 top100，`candidate_depth=100`（字段用 `top100_ids`/`candidate_depth`，不沿用 `top50_ids` 名）；`all_required_units@5;B=100` 仅用于 D_B100（其 top5 取 100-deep RRF 前 5，可与 D_B50 top5 不同）。**A2 的 top5 不是 B=100**：A2 指标 `all_required_units@5`（A2 合并规则；B 标签不得写 100；如写 `;B=50` 仅指 merged candidate@50）。Primary：A2 merged top5 `all_required_units@5` vs D_B100 `all_required_units@5;B=100`；secondary：A2 vs D_B50;B=50（operational）及 §A9 全表。不看结果切换；**订正原 §4 末句**为“不得用 D_B50/order-swap 结果替代 primary 结论”。预算披露：raw candidate slots 匹配（200=200）；query 侧成本不匹配（decomp 2 dense encodes+2 BM25+LLM；D_B100 1+1）。D_dup：在 bank 上 S1=S2=D_B50，A2 top5/top10/candidate@50 必须分别等于 D_B50 top5/top10/top50 24/24，不符 → Stop（merge bug）。

**A7（A2 合并精确规则）**
S1/S2=模型输出顺序（prompt 强制 mention order；不事后重排；`order_matches_mention` 记入 A4）。top5：`[S1r1,S2r1,S1r2,S2r2,S1r3]` 按序去重取前 5 unique；不足 D_B50 top5 顺序补（跳过已选）；仍不足 D_B50 top10。top10：`[S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5]` 同法取前 10 unique；不足 D_B50 top10。candidate@50：`[S1r1,S2r1,…,S1r25,S2r25]` 按序跨表去重取前 50 unique；不足 D_B50 top50 顺序补（不得解释为各表内部先去重）。fill 永远 D_B50；记录 fill/duplicate-skip/origin（S1/S2/fill，首次被 pick 的 list）/origin rank/unit 覆盖；若 subquery-origin 槽≈0 → 报方法塌缩。子查询 D RRF top50 长度应 50，记录 min/max 与 bm25_nonempty。order-swap：全 24 交换 S1/S2 重跑 A2 top5/top10/candidate@50，仅描述性敏感性。

**A8（k=2 / fallback / single-need）**
Main k=2；bank 24/24 `both_required=true`（冻结审计）→ 预注册 `single_need_queries=∅`（仅据 query 文本/既有 bank 审计，不看检索/gold；审计记录 `single_need`）。技术失败 fallback（格式/传输/parse/schema/pid/非恰 2 条，经一次同 prompt 重发仍失败）：整行 = D_B50 top5/top10/top50 精确相等（不是单个子查询）；ITT 全 24；报 k=2 per-protocol 子集（n/指标）、fallback 数/pids；technical fallback >4/24 → Stop；不修不补不重跑择优；若发现单信息需求 query 则其 fallback=D_B50 并单独计数，不计入 technical fallback 阈值。

**A9（指标、headroom、统计）**
definitions_v3 `rag-def-v3-20261224`。primary：A2 `all_required_units@5` vs D_B100 `all_required_units@5;B=100`。secondary：all@10（A2；D_B100;B=100；D_B50;B=50）、unit recall micro/macro@5/@10、any_unit@5、doc_represented@5、candidate_all@50（A2 merged;B=50；D_B50;B=50；D_B100;B=100 top50）、candidate_all@100（D_B100;B=100；union pool）、candidate_unit_recall@50、candidate_any@50、doc_coverage@B。diagnostics：`union_topK_oracle(q)=1[∀u,(∪_{s∈{S1,S2}} topK(s))∩A_u≠∅]` K=5/10/50；`merge_loss=union_top5_oracle_all − A2_all5_count`；miss class（covered/merge_loss/rank_loss/candidate_miss）；union pool（S1 top50∪S2 top50，≤100）vs D_B100 top100 同预算；slot-origin/fill/fallback；`distinct_acceptable_source_all@5` 在本数据等于 all@5（说明）。**headroom stop（同轮同 bank，不得抄 final24 的 4/24、19/24）**：`union_top5_oracle_all ≤ D_B50_all5_count` → 停止 merge 结论只报 oracle；`union_top50_oracle_all < D_B100_candidate_all100_count` → 报 union candidate 未超同预算控制；final24 的 4/24、9/24、19/24 仅用于复现。统计：exact 24 描述性、无 p/McNemar/显著/趋势/边际；可附 paired 2×2 b/c/net、discordant pids、query bootstrap 95% CI（10,000、固定 seed、`unclustered_display`）、LODO、doc-reuse 敏感性（HP03&HP39；HP03&HP12）；不把 48 units 当独立 n；不外推。子组仅描述：descriptive-side 10 vs named-both 14、含“分别”5、order_matches_mention、unit1/unit2、canonical/swapped。

**A10（停止线与禁语）**
Stop：资产/gold/复现（§A2 全部断言）/D_B100 异常/D_dup；prompt 含 gold/threshold/leak；模型标签非 Hy4.1 或 hash 不符；decomp 全局协议失败；审计 missing/incomplete；任何 confirmed leak；确定的 probe 命中未排除；≥3/24 decomp audit fail（A4 完整清单）；≥3/48 subquery 或 ≥3/24 full-query translation fail；translation QA hard fail；technical fallback >4/24；union headroom（A9）；任何 post-freeze 偏离（prompt/模型/阈值/顺序/primary/merge/base/新臂如 A3/rerank）→ Stop/作废新预注册。禁语：不 confirmatory/不验证假设/不显著/不外推/不 SOTA-best；不称 bank 代表 560/总体；不把 24 描述当推断；不因 D_B100/B50/order-swap 好看改 primary；不报选择性 p；不把 `all_required_units@5` 称 answer correctness/semantic sufficiency/multi-hop（仅 quote-anchor 覆盖）；不把 union oracle 当方法结果、candidate@50 当 Recall@50；probes 0 命中不证明无泄漏；跨家族审计非独立/非人工；不称 generic/描述性侧已消除；不称 k=1 fallback 证明稳健/非劣；不把 48 units 当独立 n；不混 final24 与 bank 基线/指标；不称与旧 attempts 完全独立（33/70 docs、32/40 topic batch 复用）；不称 A3（未做）；`confirmatory_supported=0`。

**A11（manifest/文件）**
冻结 `p2r7_prereg.md`+本 addendum、两个 decomp prompt、translation prompt、bank/p2r5/资产/脚本 sha256；保存 decomp replies+截图（标签核验）、translation reply、QA/审计结果、检索结果（含 RRF 分数）、合并结果、`p2r7_manifest.json`（含 sha256 与时间）；只写 `p2r7_*`，不写 `p2r6_*`；不覆盖既有结果。

---

## 8. Residual 未核 / 限制
- **MiniLM 复现运行未执行**：GPU 当前 100% 占用（7581/8188 MiB，非本审计启动）；复现能否在 CUDA 上逐位复现 top5/top50 未实测。风险：GPU 编码 run-to-run 浮点差可能使“逐位一致”断言脆；缓解见 §3.2（保存并复用 chunk embedding；不放宽容差）。
- **decomp 输出未产生**（仅 prompt 粘贴截图，无 reply 文本）：无法核验实际子查询是否按 mention order、是否保留 6/24 数字、HP02/HP06 是否按侧成组、HP26 长度是否 >80。
- **Hy4.1 translation audit 未执行**：本文对 bank full-query 译文的通过是确定性测量，不是语义审计。
- **bank 与旧 attempts 的 doc/topic 复用**（pilot 15/70、P2R-3 14/70、P2R-6 21/70、任一 prior 33/70 docs；32/40 与 final24 共享 topic batch）为 P2R-6B 已披露事实，P2R-7 报告须继续披露；本审计未重算这些数字（转述 worker_p2r6b_audit.md，未核）。
