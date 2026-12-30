# Worker 13 — P2R-9 Phase A 外部 arXiv 新主题扩容审计（2026-12-26）

**Date:** 2026-12-26
**Author:** Worker 13（RAG data/corpus auditor；只写本文件）
**Scope:** 审计 P2R-9 Phase A 方案与已落盘产物：`p2r9_prereg.md`、`advisor_reply_p2r9.md`、`p2r8_report.md`、`advisor_reply_p2r8.md`、`p2r6b_report.md`、`arxiv_corpus_audit.md`、`definitions_spec.md`、`fetch_arxiv_corpus.py`、`build_arxiv_public_corpus.py`、`build_p2r9_ext_corpus.py`、`audit_p2r9_ext.py`、`p2r9_batch_1..20.json`、`p2r9_ext_docs.json`、`rag_p2_arxiv_ext_bge.db`、`corpus_stats_p2_arxiv_ext.json`、`p2r9_ext_audit.json`、`p2r9_screen_*`、`p2r9_screen_results.json`、`p2r9_report.md`、`p2r9_manifest.json`。**未跑任何新检索/模型/GPU 作业**；所有数字由我从冻结文件重算，不是转述（例外均显式标「转述」）。

---

## 0. 结论（一屏）

1. **语料构建本身通过**：20 主题×count20 → **364 new docs / 1724 chunks**（ext-only；`docs_sha256=759c92ed…`、`db_sha256=aefcc599…`、manifest 41/41 hash 复核一致）。我独立重算：旧 ID overlap **0**、归一化 title overlap **0**、抽象 8-gram Jaccard 最大 **0.0101**、**exact old-quote N 命中 0/306**（正控：同一检查在旧 330 上命中 arXiv-bank quotes **204/204**）、chunk/token 统计与旧库同分布且无 >512 token 截断、抽取污染 0（旧 330 有 3 篇）。
2. **但确定性审计脚本有 3 处失效检查，报告里两条「0」必须撤回**：
   - 8-token quote shingle 分支把 `N()`（去空白）结果再做 `[a-z0-9]+` 分词 ⇒ 每 chunk 只有 1 个 token，**恒不命中**。正控：在旧 330 上 exact 命中 129/129，而 8-token 分支命中 **0/129**（其中 113 条 ≥8 token）。⇒ `p2r9_report.md §2` 的「8-token shingle hits 0」不成立（是空式，不是通过）。
   - 旧 query/answer 13-token 分支同一 `N()` bug；且 186 条旧 query/answer **全是中文**（0 条全 ASCII），query 仅 **2/186**、answer **76/186** 有 ≥13 个 alnum token ⇒ 13-token 与 exact_norm 两支对中文均结构性失明。⇒ §2 的「旧 queries/answers 13-token shingle / normalized exact 0」不能当泄漏门槛，只能报「无 ASCII 串 verbatim 命中」。
   - 旧 quote 覆盖也只有 **129/204（63.2%）** arXiv-bank valid quotes（漏 p2r6_clean22 的 40 条及 p2r3/p2r6 valid 未进 final24 的 35 条），legacy 102 条中文 quote、135 keyword、sealed_b 240 required_quotes 均未查。
3. **语义 screening 触发的 Phase A Audit Stop 程序上成立，但 20.8% 不能当「旧答案可答性泄漏」报，也不能与旧 5% / 0/65 直接比**：48 条（final24 24 + P2R-6B 24）、**仅 query 不给 gold_answer**、**MiniLM top5**（报告自称 max_seq256；无 builder 脚本/模型 hash）、rubric 为「Partial=只提供部分/背景信息」；结果 **Full 0/48，Partial 10/48=20.83%，Not 38/48**。10 条 Partial 的 evidence **全部**写「未提/未比较 旧 query 的具体对象」（如「未提动态聚类压缩」「未比较 XIFBench 与 MCBench」）——按旧 arXiv 审计的 gold_answer-anchored rubric（「仅术语/主题重合 → not」），这些应是 Not。且旧 330 语料自身：BGE dense top5 只有 27/48（56%）能检索到 gold doc；旧库跨主题 doc-mean cos ≥0.85 的 doc 占比中位 **66%**（p90 0.84）；ext 对旧库 ≥0.85 占比 **50%**（max .9233 < 旧库内部 max .9492）⇒ 主题邻接是 arXiv→arXiv 的基线水平，不是本语料的异常。
4. **建议**：**保留 Stop 记录、本轮不 author、不称 fresh**；不要把 20.8% 写成泄漏率，也不要擅自改 rubric 翻案。若要继续：写 **P2R-9B 新预注册**（§5），二选一：(a) 改正 rubric（带 gold_answer + 严格 Partial + 同管线 BGE hybrid_rerank top10 + 全域旧答案 + 旧 330 正控）对同一 ext DB 做**新预注册审计**并同时保留本次 Stop 记录；(b) 换掉 3 个碰撞主题（#4/#14/#20）并把 #1/#15/#16 换成 6 个远离旧 18 的新主题重做 Phase A'。**ext-only 为主；本轮不建 combined；如建必须另文件、带 source、永不作 fresh 声明。**
5. 规模：Phase A 364 docs 足够支撑 24 clean（按实测产率需约 70–270 docs）；**480 final 需 2,500–3,000 docs（Phase B 60–100 主题）**，不能从 20 主题外推 480。

---

## 1. 独立复算：旧库 vs ext 库（全部我从文件重算）

| 指标 | 旧 `rag_p2_arxiv_bge.db` (330) | 新 `rag_p2_arxiv_ext_bge.db` (364) |
|---|---|---|
| docs / chunks | 330 / 1524 | 364 / 1724（dim 512，norm 全 1.0，NaN 0） |
| chunks/doc | min2 / med5 / max8（2:1, 3:14, 4:138, 5:136, 6:40, 8:1） | min1 / med5 / max6（1 篇 1 chunk：`arxiv:2508.18911`, size 327） |
| chunk 字符 | min15 / med499 / max503 | min10 / med499 / max500 |
| BGE token（tokenizer 实算） | min5 / med150 / p95 176 / max193；>512 **0** | min5 / med152 / p95 176 / max221；>512 **0** |
| title-only chunk | 330（21.7%；每篇首 chunk 都是 title-only 或含摘要） | 362（21.0%；2 篇首 chunk 含摘要）；len<100 chunk 372 |
| 抽取污染（Subjects/Cite as/View a PDF/arXivLabs/Submitted on） | **3/330**（2612.35459、2612.34377、2411.03888） | **0/364** |
| 摘要 8-gram Jaccard（within） | max **0.021**，≥0.5: 0 | max **0.0068**，≥0.5: 0 |
| doc-mean cos（within） | p50 .766 / p95 .836 / p99 .865 / **max .9492**；≥.95: 0 | p50 .7453 / p95 .8222 / p99 .8531 / **max .9561**；≥.95: **1**；≥.90: 52；≥.85: 801 |
| 跨库 doc-mean cos | — | **max .9233**；≥.90: **9**；≥.85: 181（50%）；≥.80: 326 |

- 旧库自身跨主题基线（供校准）：每篇到「其它 topic batch」旧 doc 的 max cos p50 .858 / p90 .887 / p95 .902 / max .924；**198/330（60%）≥0.85**；18 个旧主题内部「跨 batch 最近邻 ≥0.85 占比」中位 0.66 / p90 0.84 / max 0.90。⇒ 新库跨旧库的 50% ≥0.85 **不高于**旧库内部跨主题基线，不能据此判「主题重叠过多」。
- 旧库 330 的年份：2025–26 共 291（259+32），pre-2025 39（2024 35、2023 3、2022 1）——旧 18 query 里写「2025」**不是**日期过滤（旧库 11.8% 非 2025 仍入库）；P2R-9 按 ID prefix 25/26 过滤正确。

### 1.1 P2R-9 抓取产线复算
- 20/20 batch 返回、各 20 results；`p2r9_queries.json` 与 `p2r9_prereg.md` 20 条一致；`_ds_search --count 20 --content --json`。
- 400 − `not_2025_26` 14 − `old_id` 3 − `within_id` 19 = **364**；无 non_abs/no_id/short_abstract/no_title skip。
- 3 条 `old_id` 跳过：`arxiv:2504.15253`（batch 4 rank5 与 rank18，同一篇 JETTS LLM-as-Judge benchmark）、`arxiv:2612.34193`（batch 14 rank19，DualSpec，旧 batch 9 sequential rec）。⇒ 主题 **#4 与 #14 实际撞到旧库文档**（#14 正是旧 batch 9 的 seq-rec 主题）。
- 每主题 docs 16–20（1:19, 2:17, 3:20, 4:18, 5:17, 6:18, 7:18, 8:19, 9:16, 10:20, 11:19, 12:17, 13:17, 14:17, 15:17, 16:20, 17:17, 18:19, 19:19, 20:20）；无 <12。
- ID 年：25xx 208 / 26xx 156；`date` 字段 2025:146 / 2026:218，无 2025–26 外。
- **类别（prereg §2 写「过滤…类别」，build 脚本未实现）**：由 summary 主类别统计 cs.CL 140、cs.LG 103、cs.CV 41、cs.IR 32、cs.SD 19、cs.RO 10、cs.AI 3、cs.CR 2、stat.ML 2、q-bio 1、cs.LO 1、**无法解析（summary 首行是 `# Title:`）约 10**；落在 {cs.CL,LG,CV,IR,SD} 之外合计 **29/364（8.0%）**。下一版 prereg 必须显式列出 allowlist（含 cs.RO/stat.ML/cs.AI 或按主题列）或真的过滤并重报。
- hash：`p2r9_manifest.json` 41 个文件逐个 sha256/bytes 复核 **41/41 一致**；`corpus_stats_p2_arxiv_ext.json` 的 docs_sha256 / db_sha256 与重算一致；20 个 batch JSON 的 sha 在 manifest 中（fetch 时刻未单列，仅 created_at）；模型 `models/bge-small-zh-v1.5/model.safetensors` sha256 `354763b9…`。

---

## 2. 确定性审计缺陷（带正控）

### 2.1 旧 quote 泄漏检查
- **唯一有效的词面检查**：`N(quote) ∈ N(chunk)`（N=NFKC+casefold+删 Unicode 空白）。我独立对 **全量 306 条旧 quote**（102 legacy 中文 quote + 204 arXiv-bank valid quotes [p2r2 18 / p2r3 29 / p2r6 27 / p2r6b 33]）在 ext chunks 上重算：**0/306**。正控：同一检查在旧 330 上 arXiv-bank quotes **204/204 命中**（legacy 102 条中文对英文 arXiv 天然 0/102）。
- **覆盖缺口**：`audit_p2r9_ext.py` 只取 `p2r3_final24`+`p2r6b_bank`+`p2r2_pilot_validation.valid` = 66 条记录的 129 unique quotes（**63.2%**）；漏 75 unique（含 p2r6_clean22 40 条）；未查 legacy 102 quotes / 135 keywords / sealed_b 240 required_quotes。
- **8-token 分支是坏的**：`tok(' '.join(N(c['text']) …))` —— N() 已删空格，`[a-z0-9]+` 对整段只返回 1 个 token，`' '.join(ts[i:i+8])` 永不可能命中。正控实测：旧 330 上 exact 129/129、8-token **0/129**（113 条 quotes ≥8 token）。修法：对**未删空白**的 NFKC+casefold 文本分词，再做 `min(6,len)`-gram；正控应 ≥201/204。
- **近邻 reuse**：204 条 arXiv-bank quotes 在 ext chunks 上的 6-gram 最大覆盖比例 **0.222**（唯一 >0.2 是通用句 "…outperforms state-of-the-art methods on both question answer and retrieval"）；**199/204 = 0.0**；>0.5 为 0。⇒ 无整句复用；旧/新 abstract 8-gram Jaccard max 0.0101。

### 2.2 旧 query / answer 13-gram 检查（报告 §2 那条 0 无效）
- `audit_p2r9_ext.py` 的 `check_13`：(i) `tok(s)=[a-z0-9]+` 对中文 query/answer 近乎为空；(ii) `doc_tok_stream` 同样由 `N(text)` 生成 ⇒ 13-token 分支与 8-token 一样恒不命中；(iii) exact_norm 拿中文 `N(s)` 去比只含 `[a-z0-9]` 的串 ⇒ 不可能命中。
- 实测旧集合：186 条 query + 186 条 answer（66 arXiv-bank + 120 sealed_b）；**0/186 query、0/186 answer 是全 ASCII**；query ≥13 alnum token 仅 **2/186**，answer **76/186**。
- 旧 `arxiv_corpus_audit` 的「old query 13gram 0/159」同样对中文 query 空转；`p2r8_subq_en.json` 48 条英译子查询 vs 旧 330 的 13-gram 命中也是 **0/48**——译文是改写，13-gram 只查 verbatim 复制。
- 结论：13-gram 只能作为「verbatim 复制」检查，且必须 CJK-aware（N() 后 **CJK 字符 13-gram** 或 jieba token；英文用 word 13-gram；短串用 full N 包含），外加合成正控（把旧 query/quote 注入测试 doc，检测器必须红）。**不得**把「13-gram 零命中」写成新鲜度通过。

### 2.3 其余确定性项（均我复算，成立）
- canonical ID overlap old 0（`arxiv:(\d{4}\.\d{4,5})`）；归一化 title（`[^a-z0-9]` 去符号）overlap old 0；within-ext ID 0/title 0。
- within-ext 8-gram Jaccard ≥0.8: 0。
- family（doc-mean cos ≥0.95）：363 components，largest 2 —— 唯一对 `arxiv:2604.27598` vs `arxiv:2507.00920`，cos **.9561**；标题/作者不同（Gaurang Sharma vs Dang Qua Nguyen），8-gram Jaccard **0.0**，主题均 federated learning privacy → **建议记录为「人工判非同篇」，但当前报告没列该对**。
- 跨旧 ≥0.90 的 9 对（需人工过一遍，均 <0.95、无旧 ID/title/quote）：2603.10143–2409.12941 (.9233)；2511.20644–2503.03854 (.9209)；2601.01885–2505.19549 (.9186)；2512.02772–2508.17184 (.9177)；2511.18740–2501.18724 (.9151)；2512.22416–2505.15291 (.9058)；2612.22364–2503.07539 (.9057)；2512.12167–2505.12831 (.9051)；2505.23754–2505.20101 (.9002)。
- first-author family（从 summary `by X and N other authors` 解析，2 条缺失、1 条误解析）：ext 内 4 对同名第一作者（Mingyang Song / Fengran Mo / Tingwei Xie / Nouha Karaouli；常见名可能撞名）；5 篇与旧 330 的第一作者同名（含 Chang Liu 等常见名）→ 只作诊断，需人工核。报告未报 author/family 簇。

---

## 3. 语义 screening 审计（Stop 触发项）

### 3.1 实际执行（我从 `p2r9_screen_results.json` / prompts / replies 重算）
- 样本 48：`p2r3_final24` 24 + `p2r6b_bank` 24（p2r2 valid 18、p2r6_clean22 22、P1+multi39 159、sealed_b 120 未入）。
- 输入 = 旧 query + ext chunks **top5 文本**（无 gold_answer、无旧 gold doc）；judge = DeepSeek `deepseek-v4-flash`（replies 1–4 头一致；same-family，仅 screening）；4 批×12 条，48/48 解析。
- 结果：**Full 0/48；Partial 10/48（20.83%）；Not 38/48**（p2r3：7 Partial/17 Not；p2r6b：3 Partial/21 Not）。
- 10 条 Partial 原文 evidence 全部是「仅背景、未提/未比较旧对象」，例：RP18「属线索锚定；未提动态聚类压缩」、HP04「仅提供可验证代码指令及 LLM 评判等通用方式，未比较 XIFBench 与 MCBench」、HP08「仅示零样本无上下文评判常最佳，未比较自适应 RAG 与 Zero-RAG」。命中 docs 14 篇（3.8%）：topic 4 有 6 篇、topic 20 有 4 篇、topic 1/2/6/9 各 1 篇。
- 按 prereg §4「>5% Stop」：**程序上触发 Stop，记录成立；不 author、不称 fresh-for-P2R-9**。

### 3.2 为什么 20.8% 不能当「旧答案可答性泄漏」或与旧 0/65、5% 比（4 轴漂移）
| 轴 | 旧 arXiv 审计（`arxiv_corpus_audit.md`） | P2R-9 实际 screening |
|---|---|---|
| 输入 | query + **gold_answer** + top10 | **仅 query** + top5 |
| 检索 | BGE hybrid（dense+BM25+RRF+rerank）B=50 → top10 | 报告称 **MiniLM** top5（max_seq256）；无 builder 脚本/model hash/retrieval manifest |
| rubric | Full/Partial 须支持 **gold_answer key units**；「仅术语/主题重合 → not」 | Partial =「只提供部分/**背景信息**」⇒ 主题邻接即 Partial |
| 样本 | 65/159（P1 120 + multi39 39，FinAgent 答案） | 48（R2R-3 final24 + P2R-6B，arXiv 答案） |

- 10 条 Partial 都被 judge 明确写「未提/未比较 旧 query 目标」——正是旧 rubric 归 Not 的情形。20.8% 度量的是**主题邻接**，不是「旧答案能从新语料导出」。
- 5% 阈值原出自 FinAgent→arXiv 跨域审计（旧答案是 FinAgent 实验结论，对任何 arXiv 语料天然 ~0）；P2R-9 的旧 query 本身就是 arXiv cs.CL/LG 主题，任何 2025–26 cs.* 语料都会主题邻接。旧 330 自身用 BGE dense top5 也只见 27/48（56%）query 能取到 gold doc；旧库跨主题 ≥0.85 占比中位 66% —— 绝对 5% 阈值在 arXiv→arXiv 扩展上无区分度。
- 因此 `p2r9_report.md §3` 的「说明新主题与旧 query 主题重叠较多」只有弱支持：10 条里 7 条集中在 topic **#4（3）** 与 **#20（4）**，不是「长上下文/幻觉/LLM judge/低资源/评估」全面重叠；且跨旧 cos 的 50% ≥0.85 低于旧库内部 66% 基线，不能用 cos 断言重叠。

### 3.3 处置建议（不翻案）
- **保持 Phase A Audit Stop**，报告须把 §3 的措辞改成「screening 在未预注册的宽松 rubric 下判 20.8% Partial；全部 10 条为『目标未出现』的背景邻接；不可与 5% 旧阈值/旧 0/65 比较」。
- 若继续用此 ext DB：新写 **P2R-9B 预注册**，审计口径全部先冻结：(1) rubric 逐字沿用旧 gold-answer-anchored 定义（Full/Partial 必须引支持 chunk；仅主题重合=Not）；(2) prompt 必须含 gold_answer；(3) 检索用与语料同管线的 BGE hybrid_rerank B=50→top10；(4) 旧答案全域（§5.4）或 seed-fixed 分层样本；(5) **旧 330 正控**：同 rubric/同管线在旧 330 上跑，报告其 Full/Partial 率，用来标定阈值；(6) 门槛先写死：Full ≤2% 且 Full+Partial ≤5%（严格 rubric），>5% Stop；命中 docs 剔除后重筛、重报。不得把本次 20.8% 静默改判为通过。
- 若换主题：按 §5.2 重做 Phase A'（新 batch 文件、新版本号），不混用本轮停止语料作 fresh 声明。

---

## 4. 报告逐条核对（`p2r9_report.md`）

| 报告行 | 审计结论 |
|---|---|
| §1「20 个新主题（避免旧 18 主题）」 | **不成立/部分成立**：#14 抓到旧库文档（DualSpec，旧 batch 9）；#4 抓到旧库 2504.15253；#4/#14/#20/#15/#16/#1 的跨旧最近主题分别是旧 batch 4/9/4/17/15/5（§5.2 表） |
| §1「过滤…类别」 | **未实现**：build 无类别过滤；29/364（8.0%）落在 core 5 类外或无法解析 |
| §1「旧 ID 3、within ID 19、非目标年份 14」 | 复核一致（400−36=364） |
| §2「normalized exact quote 0」 | **成立**（全量 306 也 0；正控 204/204） |
| §2「8-token shingle hits 0」 | **撤回**：分支恒空（旧 330 正控 0/129） |
| §2「旧 queries/answers 13-token / normalized exact 0」 | **撤回**：对中文结构性失明（2/186、76/186 有 ≥13 token）；改报「verbatim 检查对中文不适用」或修好后再跑 |
| §2「duplicate 8-gram ≥0.8: 0；family .95 363/largest2；cross-old max .9233」 | 复核一致；但需补：(.9561 对的人工处置、跨旧 9 对 ≥.90 列表、50% ≥.85 vs 旧内部 66% 基线) |
| §2「旧 quotes 129 unique」 | 覆盖率 63.2%（129/204）；应扩到全量 306 + sealed_b 240 |
| §3「Full 0/48；Partial 10/48=20.83%」 | 数字复核一致；**Stop 程序成立** |
| §3「按既有保守阈值 >5% → 不通过」「说明主题重叠较多」 | 阈值取自不同 rubric/样本/检索；20.8% 不能当答案泄漏率；18 字面「无法称 fresh」保留，但理由应改写为「screening rubric 未预注册 + 未标定；按保守原则停」 |
| §4「或先剔除命中 docs 并在新样本上重新 screening」 | 命中 14 docs；剔除=350 docs（topic4→12、topic20→16 仍 ≥12）；但**必须先新预注册**，且原 Stop 仍保留在记录中 |
| §1/§4 未 author/未 relation/未实验检索 | 我核对文件时间与目录：除 20 次 `_ds_search` 抓取与 4 批 screening 外无 author/relation/实验检索产物；`confirmatory_supported=0` 维持 |

---

## 5. 对 P2R-9B / 后续阶段的建议（可执行）

### 5.1 ext-only vs combined
- 主产物只留 `rag_p2_arxiv_ext_bge.db`（ext-only；doc_id 与旧 330 交集 0 已验证）。
- **本轮不建 combined**。若日后要建：单独 `rag_p2_arxiv_all_bge.db`，chunks 加 `source ∈ {old,ext}`、保留原始 ID/版本/hash，manifest 标 `fresh=false`，**永不用 combined 做 fresh/held-out 声明**。

### 5.2 主题：执行结果 + 建议 20 条（14 保留 + 6 替换）
按我计算的「该主题 docs 到旧 330 最近邻 cos ≥0.85 占比 / max / 最近旧 batch / screening Partial 数 / 旧 ID 撞库」评估：

| # | 执行主题 | ≥.85 占比 | max | 最近旧 batch（命中数） | Partial | 判定 |
|---|---|---|---|---|---|---|
| 1 | long context window | 14/19 | .919 | 5/12/13 | 1 | **换**（旧 b5 已有 long-context 训练不稳论文） |
| 2 | LLM agents tool use planning | 7/17 | .888 | 2/14/4 | 0 | 留 |
| 3 | hallucination factuality verification | 12/20 | .923 | 1/4/7 | 0 | 留（且旧 b1 邻接，注意） |
| 4 | instruction following LLM as judge | 11/18 | .906 | **4 (4)**；旧 ID 撞 1 | **3** | **删**（旧 b4 已含 XIFBench/instruction-following、旧 b10 含 LLM-as-Judge） |
| 5 | efficient fine-tuning LoRA quantization | 9/17 | .892 | 5 | 0 | 留 |
| 6 | diffusion image/video generation | 4/18 | .869 | 18/10/9 | 1 | 留 |
| 7 | GNN molecular protein | 10/18 | .898 | 11 (8) | 0 | 留（邻接旧 b11 KG） |
| 8 | federated learning privacy | 9/19 | .877 | 9/14 | 0 | 留（含 1 对 .9561 family 待记录） |
| 9 | causal inference uncertainty | 7/16 | .873 | 1/2/11 | 0–1 | 留 |
| 10 | video understanding multimodal | 7/20 | .921 | 9/15 | 0 | 留（邻接旧 b15 VLM） |
| 11 | speech audio language models | **1/19** | .870 | 9 | 0 | 留（最远） |
| 12 | safety jailbreak red teaming | 7/17 | .887 | 10 | 0 | 留 |
| 13 | math formal theorem proving | 8/17 | .900 | 8/18 | 0 | 留（邻接旧 b8 CoT） |
| 14 | sequential recommendation systems | 13/17 | .915 | **9 (8)**；旧 ID 撞 DualSpec | 0 | **删**（旧 b9 已含 sequential rec） |
| 15 | conversational search query understanding | 14/17 | .896 | **17/1/15** | 0 | **换** |
| 16 | document layout OCR understanding | 15/20 | .899 | **15 (4)** | 0 | **换**（OCR/文档 VLM 邻接旧 b15） |
| 17 | time series forecasting foundation | 6/17 | .886 | 16 | 0 | 留 |
| 18 | embodied AI robot planning | 6/19 | .882 | 14 | 0 | 留 |
| 19 | AI for scientific discovery | 6/19 | .875 | 11 | 0 | 留 |
| 20 | data contamination benchmark leakage | 15/20 | .895 | **4 (7)** | **4** | **删**（旧 b3/b4 评测/污染主题；4 条 Partial） |

**建议新 20 条（逐字 query；`count=20` 已实测给 16–20 篇/主题；如 API 容许可 `count=30` 并存全部再按 `sha256(arxiv_id+P2R9B_SALT)` 确定性抽 ≤20/主题，记录返回 n）**：

1. `site:arxiv.org/abs cs.CV 2025 2026 3D point cloud Gaussian splatting neural rendering`（替 #1）
2. `site:arxiv.org/abs cs.CL 2025 2026 LLM agents tool use planning`
3. `site:arxiv.org/abs cs.CL 2025 2026 hallucination factuality verification`
4. `site:arxiv.org/abs cs.LG 2025 2026 knowledge editing model unlearning`（替 #4）
5. `site:arxiv.org/abs cs.LG 2025 2026 efficient fine-tuning LoRA quantization`
6. `site:arxiv.org/abs cs.CV 2025 2026 diffusion models image video generation`
7. `site:arxiv.org/abs cs.LG 2025 2026 graph neural networks molecular protein`
8. `site:arxiv.org/abs cs.LG 2025 2026 federated learning privacy preserving`
9. `site:arxiv.org/abs cs.LG 2025 2026 causal inference uncertainty quantification`
10. `site:arxiv.org/abs cs.CV 2025 2026 video understanding multimodal reasoning`
11. `site:arxiv.org/abs cs.SD 2025 2026 speech audio language models`
12. `site:arxiv.org/abs cs.CL 2025 2026 safety jailbreak red teaming`
13. `site:arxiv.org/abs cs.CL 2025 2026 math formal theorem proving`
14. `site:arxiv.org/abs cs.LG 2025 2026 speculative decoding inference serving efficiency`（替 #14）
15. `site:arxiv.org/abs cs.LG 2025 2026 continual learning model merging`（替 #15）
16. `site:arxiv.org/abs cs.CV 2025 2026 medical image segmentation diagnosis foundation models`（替 #16）
17. `site:arxiv.org/abs cs.LG 2025 2026 time series forecasting foundation models`
18. `site:arxiv.org/abs cs.LG 2025 2026 embodied AI robot planning`
19. `site:arxiv.org/abs cs.LG 2025 2026 AI for scientific discovery`
20. `site:arxiv.org/abs cs.LG 2025 2026 mixture of experts sparse training`（替 #20）

备选（若某条撞旧/underpowered）：`cs.CL ... tabular structured data language models`、`cs.CL ... clinical biomedical NLP patient notes`、`cs.LG ... neural operator PDE scientific simulation`、`cs.CL ... mechanistic interpretability circuits`、`cs.CV ... anomaly detection industrial inspection`、`cs.CL ... linguistic theory syntax probing`、`cs.CV ... remote sensing earth observation vision`。**冻结前先跑预检**：把候选 query 的 20 条结果与旧 330 比，(i) 旧 ID 命中 >0 → 该主题标重叠并替换；(ii) 报告 ≥.85 占比/最近旧 batch；但**不得**把 ≥.85 占比当硬闸（旧主题自身 26–90%）。

### 5.3 目标 docs 与规模（用实测产率）
- 实测产线：20 主题×20 → 364 net（18.2/主题；旧 18 主题为 18.3/主题、14–20）。Phase A 目标 300–360 达成；stop 线 <250 合理但偏低（离 24 clean 需求近）。
- 24 clean held-out：p2r6b 实测 394 pairs/269 docs → 93 relation-yes（23.6%）→ 40 attempts → 33 valid → 24 clean（attempt→clean 60%）。按 0.35–0.70 relation-yes/doc（旧池区间）→ 需 50–95 relation-yes → **约 70–270 docs**；364 docs 预计 130–250 relation-yes → 足够 24 clean（但 Phase A 未跑 relation judge，需下一轮测）。
- 480 final usable：按「用尽 relation-yes + doc cap≤2」约 0.18 clean/doc（269 docs→~48 clean）→ **~2,700 docs**；按保守 0.3–0.5 audit 保留率 → **2,500–3,000 docs（约 130–165 主题×20）**；若 480 仅指 relation-yes 候选 → 1,200–1,500 docs。**Phase B = 60–100 新主题 → 1,200–2,000 docs；不一次宣称 480。**

### 5.4 审计门槛（写进 prereg 的精确口径）
**硬零（任一 >0 即 Stop）**
1. canonical arXiv ID（regex `arxiv\.org/abs/(\d{4}\.\d{4,5})`，去 v/query/fragment；旧格式另行记录）vs 旧 330 与 within new = **0**。
2. 归一化 title（NFKC+casefold，去非 alnum）= **0**。
3. 旧 quote：`N(quote) ∈ N(chunk)` 对 **全量旧 quote**（legacy 102 + arXiv-bank valid 204 + sealed_b required_quotes 240）= **0**；**正控**：旧 330 上 arXiv-bank quotes 必须 204/204 命中。次级 6-gram（未删空白分词，`min(6,len)`）正控 ≥201/204。报告近邻最大 6-gram 覆盖比（本轮 0.222）。
4. 旧 query/answer verbatim：CJK 字符 13-gram（N 后）或 jieba 13-gram + 英文 word 13-gram + 短串 full N；**合成正控**必须红；报告为「verbatim only」。
5. 抽象 8-gram Jaccard ≥0.8 = **0**（≥0.5 人工审）；报告 max。
6. 跨旧/within doc 近重：doc-mean cos ≥0.95 pairs **逐对列出并人工处置**（本轮 1 对 .9561 待记录）；≥0.90 列清单；chunk-level >0.95 family components 报告。
7. 抽取污染（Subjects/Cite as/View a PDF/arXivLabs/Submitted on）= **0**；abstract ≥200 字符；charset/编码正常。
8. 数据 provenance：每 batch raw JSON sha256、query 串、count、抓取时间戳；docs sha、DB sha、model 文件 sha、脚本 sha；ToU 记录（arXiv API ToU `https://info.arxiv.org/help/api/tou.html`，descriptive metadata CC0；不下载全文；非法律意见）。本轮缺 fetch 时间戳、ToU URL、screen builder hash。

**语义 screening（Phase A 的 fresh 门槛，必须预注册后跑）**
- 输入 = 旧 query + **旧 gold_answer** + top10 contexts；检索 = 与语料同管线 BGE dense + jieba BM25 → RRF → rerank，B=50→top10；judge = 预注册模型（DeepSeek v4 flash可作 same-family screening；如称独立需异家族/Hy4.1 并披露 family）；rubric 逐字沿用旧定义（Full/Partial 须引支持 chunk；仅主题重合=Not）。
- 样本：全部旧答案（见下）或 seed-fixed 分层（全部 13-gram/near 阳性 + 随机阴性，n≥65）；**旧 330 正控**同 rubric 跑一遍并报告。
- 旧答案全域（建议在 prereg 穷举）：P2R-2/3/6/6B valid 记录 18+29+27+33=107（query+answer+quotes 204 unique）；P1 120 + multi39 39 = 159；sealed_b 120；去重后按 pid 列表冻结。
- 阈值：**Full ≤2% 且 Full+Partial ≤5%**；>5% Stop；命中 docs 从 fresh 池剔除并在剔除后池重筛（本轮命中 14 docs / 3.8%）。
- 不得用 13-gram 零命中替代语义审计；不得把审计 top-k 当实验检索结果。

**主题/family/统计**
- 每主题 valid docs ≥**12**（统一 prereg 里 12 与 10 两个数；建议 Stop=≥1/3 主题 <12；<12 记 underpowered）。本轮 16–20。
- 类别 allowlist 预先写死（cs.CL/LG/CV/IR/SD + 主题特定 cs.RO/stat.ML/cs.AI/eess.AS…），报告各类计数；不得「query 里写了类别」当过滤。
- family/duplicate 报告：ID/title/Jaccard/cos/first-author 簇（解析自 summary，注明撞名风险）；每 doc chunks 分布（min/med/max、title-only、tail-fragment）；chunk token >512=0；DB dim/norm/NaN。

### 5.5 停止线
- Phase A：净 docs <250；或 ≥1/3 主题 valid docs <12；或任一硬零门槛 >0；或旧答案 screening（预注册严格 rubric）Full >2% 或 Full+Partial >5%；或 doc 近重 ≥0.95 未闭合；或 license/ToU 未记录 → **Stop，不进入 author/relation/实验检索**。
- 本轮按 prereg「screening >5%」已 Stop；记录保留，不 author、不把 ext DB 称 fresh。下次未过审计不得 author；`confirmatory_supported=0`；P2R-7/P2R-8 结论不触碰。

---

## 6. 不能说的话

- 不能说「P2R-9 Phase A 通过全部审计 / ext 语料 fresh / leakage-free」——Stop 在案，且 rubric 未预注册。
- 不能说「20.8% 旧答案可答性泄漏 / 新语料能回答 20.8% 旧答案」——全部 10 条 Partial 自述「未提/未比较旧目标」，是宽松 rubric 下的主题邻接；也不能与旧 0/65、5% 阈值直接比（4 轴漂移）。
- 不能说「8-token shingle 0 / 13-token shingle 0 证明无泄漏」——前者分支恒空（旧 330 正控 0/129），后者对中文 query/answer 结构性失明；只有 exact N quote 0（正控 204/204）成立。
- 不能说「20 个主题都避开了旧 18」——#14/#4 抓到旧库文档，#4/#14/#20/#15/#16/#1 与旧 batch 邻接。
- 不能说「cross-old cos 0.9233 证明主题不重叠 / 或 0.85 占比高证明重叠」——旧库内部跨主题基线中位 66% ≥0.85、max .9492，ext 50% 低于基线。
- 不能说「Phase A 可支持 480 / 480 ready」「combined 可当 fresh」「confirmatory / independent model family / human-verified / 法律意见」。
- 不能说「审计是独立人工 / DeepSeek judge 为独立 judge」——是 same-family screening。
- 不能说「旧 quotes 已全查」——覆盖率 63.2%（129/204），且 legacy/sealed_b quotes 未查。
- 不能说「P2R-7/P2R-8 结论改变」；`confirmatory_supported=0`。

---

## 7. 关键产物与 hash（复核）

- `rag_p2_arxiv_ext_bge.db` sha256 `aefcc59944a8a152442e64cc4cfcbef046363857292e527bd52442cdbfbdc426`（7,086,080 B）；`p2r9_ext_docs.json` sha256 `c7d504dd…`（docs_sha256 `759c92ed…`）。
- `p2r9_manifest.json` 41 项全部复核一致；`p2r9_batch_1..20.json` 20/20、各 20 results。
- 模型：`models/bge-small-zh-v1.5/model.safetensors` sha256 `354763b9…`；旧 `rag_p2_arxiv_bge.db` sha256 `96d6a115…`、`arxiv_public_docs.json` sha256 `5bf7d753…`。
- 待补 hash：screening 的 MiniLM 模型/脚本（manifest 无）；fetch 时间戳。
