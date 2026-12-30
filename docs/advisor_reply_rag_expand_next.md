# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请审查并给出下一步优先级（不要客套）。用户说“继续下一步（随时可以扩）”，但仍要求严格定义/充要条件、不能妄下断言；需要人工的可以交给你（LLM）但必须标 synthetic。
> 
> 现状（2026-12-23/24，小 pilot）：
> - 语料：77 篇私有技术文档（`rag_expanded_bge_v2.db`，7317 chunks，500 字符名义 chunk、MIN_CHARS=10、跳过纯标题、overlap=100）；55 篇 5813 chunks 也有。
> - 已修定义：canonical 主检索指标 `gold_doc_keyword_chunk_hit@5`（keyword-anchored，不是 semantic/answer accuracy）；`doc_first_occ_hit@5`/`doc_first_occ_mrr@10`（top50 chunk 去重 doc 排名）；`keyword_in_topk`；`answerability=not_assessed`+`lexical_support_presence`；`metric_registry.md` 冻结口径。
> - 切块消融：500 overlap 0 vs 100：rerank orig28 85.71 vs 85.71、para28 85.71 vs 82.14（−3.57, n=28, 不显著；overlap 改变 chunk 数 5813→5380）；300/500/800：rerank 82.14/85.71/89.29，但 800 截断（rerank 168/3959、BGE 373/3959），300 vs 800 差 7.15pp；均非严格单变量。
> - 原有 query：orig28+para28(共享事实)+new22(55篇)+expanded22(77篇)，均同作者写过文档，非盲；mmarco rerank 在 orig28 上 span@5 85.71、RRF 64.29、BM25 75.0。
> - Advisor-authored synthetic 12 条单证据：quote 32–84 字符，12/12 校验；77篇上 BM25 100%、mmarco rerank 100%、RRF 91.67%、dense 75% → **天花板，无区分度**。
> - Advisor-authored 8 条并列双源（conjunctive parallel，非 multi-hop）：每条 2 个必需 quote；77篇 top5：`evidence_recall@5` dense 12.5 / BM25 68.75 / RRF 37.5 / rerank 31.25；`all_evidence_completeness@5` 0/50/0/0%；top50 覆盖与 top5 相同；BM25 vs rerank all−50pp CI[−87.5,−12.5] p=.125 q=.25，n=8 不显著。
> - 无 generator/answer judge 评测；无 unanswerable/拒答标注；无第二人类标注者/独立人类作者。
> - 本轮查资料（已记 `research_notes.md`）：
>   - *Towards Understanding Bias in Synthetic Data for Evaluation* (CIKM 2025)：LLM 合成 test collection 会引入评测偏差；
>   - *Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation* (arXiv 2609.14579)：即使把合成 query 扩到 165 条，类别分布与真实 query 的 JS 距离仍远大于抽样噪声，扩量不能修复分布错配；
>   - *Bridging the Gap between Subsampled and Full-Corpus Evaluation* (2026)：只用相关+少量 distractors 的子语料会改变排序，未观测非相关文档的影响需建模；
>   - *Recall Is Not Completeness* (NLLP 2026)：recall 高 ≠ 所有必需证据被覆盖，completeness 影响 answer correctness。
> 
> 请回答：
> 1) 下一步优先级：A) 扩文档语料（如 77→150/200 篇，测 distractor 稳健性）；B) 扩 synthetic query（例如 12+8→50–100，分层含更多 low-lexical/多证据/受控不可答）；C) 做 answer generation + rubric 小规模 pilot（用固定 LLM generator，标 LLM-judge，未人工校准）；D) 换 reranker（BGE vs mmarco）在 multi8/扩展集上验证；E) 其他。给出排序、每步最小可执行设计与停止条件。
> 2) 哪些定义/充要条件还有问题？尤其：top50 候选覆盖与 top5 指标、all_evidence_completeness 的 quote 最小集、unanswerable 的受控定义、generator/judge 分开、corpus distractor 扩大时哪些结论不能比。
> 3) 在“随时可以扩”但无第二人类标注者的约束下，扩什么最有信息量、最不会制造虚假结论？请具体到样本量、分层、主指标和禁止说法。

---

## 顾问答复

**结论：排序 E0（定义/负控/证据单元）＞B（受控 synthetic 扩 query）＞A（distractor 扩 corpus）＞D（换 reranker）＞C（generation+judge）。若只能先做一步：先做 E0 并重算 multi8；不是先扩到 150/200 篇。**

理由：当前主要矛盾不是 corpus 小，而是证据单元/负例/分母未固定、multi8 n=8 无区分力、single12 已天花板、judge 无校准。先扩 A 会把 n=8 的 paired delta 做成更宽 CI；先做 C 会测到 generator/judge 噪声；先做 D 只有 8 条且 all-complete 0/50%，不能归因于 reranker。

---

## 1) 优先级、最小设计与停止条件

| 排序 | 行动 | 最小可执行设计 | 停止/不升级条件 |
|---|---|---|---|
| **1** | **E0：证据单元与负例协议冻结；重写 multi8 指标** | 建 `evidence_units.jsonl`：`query_id, stratum, unit_id, doc_id, char_start, char_end, quote, required, AND/OR, author=LLM synthetic/human_author, human_certified=false`。对 multi8 每条定义 2 个 AND 必需 unit；程序校验 quote 精确落在 canonical doc；计算 `required_unit_recall@5`、`all_required_units@5`、`candidate_any_unit@50`、`candidate_all_units@50`、`candidate_doc_coverage@50`。再加 8 条 paired designed negatives（LLM 生成，标 synthetic），只做 lexical absence 与负例命中诊断。 | quote span 非 100% 精确匹配，停止扩量；AND 的 remove-one 必要性不能按模板说明（至少 8/8 或明确标 not_certified），停止；若 `candidate_all_units@50` 与 `all_required_units@5` 对所有方法都同为 100%/0%，说明该层天花板/地板，先改难度或负例，不扩 corpus。 |
| **2** | **B：受控 synthetic query 扩到 96 条，不是随机扩到 100** | 8 条 ceiling assay controls（验证管线）；24 条 single-evidence low-lexical/paraphrase；40 条 conjunctive dual-evidence AND（20 同 doc、20 跨 doc；每条 2 个必需 quote）；24 条与 answerable twin 配对的 designed negatives（同一模板，只改一个必需 slot）。全部 LLM 生成/复核，标 `synthetic_llm`、`human_certified=false`。主指标预注册为 **40 条 AND 层的 `all_required_units@5`**；次指标 `required_unit_recall@5`、negative lexical hit@5；不跨层 pool 成总平均。 | 精确 quote 校验必须 100%；若 40 条 AND 中候选方法间 discordant pairs <8，只报描述，不报显著性、不再加同分布 100 条；若主层某方法 ≥95% 或所有方法 ≤5%，改难度而不是扩量；若 24 negative 中 banned evidence 词在 corpus 全量出现，判负例污染，重做。 |
| **3** | **A：77→154 篇的 distractor-only 扩 corpus** | 只加 77 篇匹配领域/长度的 distractor；过滤规则：新 doc 不含任何 required unit 精确 span、不含新增 duplicate gold evidence；不能随机抽样时明确标 `author-selected distractors`。旧 77 篇和旧 query 固定，同一 96 query 做 paired 77 vs 154。主看 paired Δ`all_required_units@5`（AND 层）与 Δ`required_unit_recall@5`；cluster bootstrap 按事实/模板簇，不按 unit 独立。不要直接 77→200。 | 新 doc 含重复证据或明显域漂移，拒绝该 batch；若 154 后 paired Δ CI 仍宽于 ±10pp 且无 primary rank flips，停止继续堆 corpus，只写“到此 distractor set 下无证据”；不要由一批 distractor 写“稳健/不稳健”。 |
| **4** | **D：BGE vs mmarco reranker** | 只在 B 的 40 AND + 24 low-lexical 上做，固定同一 first-stage top50 chunk pool、同一 chunker、同一 qrels；paired McNemar 看 `all_required_units@5`，同时报 unit recall。 | n=40 且 discordant <8 或 CI 跨 ±10pp，禁止“X 优于 Y”；不要按层调参后再报总体；n=8 旧 multi 只能作 smoke，不能作结论。 |
| **5** | **C：generation + rubric pilot** | 仅 12 条（8 multi + 4 designed negative）×2 arms：oracle required units vs retrieved top5。固定 generator 版本/prompt/temperature/seed/context packing；judge 必须独立模型/实例、独立 prompt、盲 retriever 名、JSON 输出 `all_required_supported/unsupported_claims/abstain_correct`。全部标 LLM-judge uncalibrated。 | oracle arm 仍大量 judge fail（如 >2/12 或 judge 无法给 citation-level JSON），停止解释 retrieved arm；judge 与 generator 同模型自评，判无效；无论结果如何不得写 answer accuracy，只写 synthetic diagnostic。 |

---

## 2) 仍有问题的定义/充要条件

1. **`gold_doc_keyword_chunk_hit@5` 不是语义命中，也不是充分证据。** 必须固定 keyword 集合、匹配规则（大小写/词形/短语/是否 all keywords）、chunk 与 doc 口径。它只能叫 lexical anchor proxy；不能写 answer accuracy / semantic recall。扩 corpus 后若新 doc 含同 keyword，gold doc 集合必须更新，否则 hit 会串。

2. **top50 与 top5 不能混口径。** 现在若“top50 覆盖与 top5 相同”指的是 any-unit/any-hit，则不能推出 candidate pool 饱和。必须分别报：
   - `candidate_any_unit@50`：每个 required unit 是否有 ≥1 chunk；
   - `candidate_all_units@50`：是否所有 unit 都在候选池；
   - `all_required_units@5`：rerank 后是否所有 unit 在 top5；
   - `doc_coverage@50` 只能作 doc 级候选，不等价 chunk 级证据覆盖。  
   若 `candidate_all_units@50` 真的等于 `all_required_units@5`，才能说在这个 first-stage pool 下 reranker 无法增加 all-complete，但仍需 n 足够。

3. **`all_evidence_completeness` 的 quote 最小集必须操作化。** 建议改叫 `all_required_evidence_units@k`。定义 unit 为 doc 内字符 span `[s,e)`；被 top-k 覆盖 = top-k 中该 doc 的 chunk 文本并集连续覆盖该 span（或整 quote 在某一 chunk；二者选一并冻结）。对 AND 查询：  
   `unit_recall@k = 平均_i 1[unit_i covered]`；  
   `all_required_units@k = 1[∀i covered]`。  
   “最小集”不是最短 quote，而是每个 unit 在查询模板/评分 rubric 下 remove-one 后答案不再充分。没有 answer rubric，就只能说“模板声明必需”，不能叫严格充要。OR/备选证据要存 Boolean formula，不能硬塞进 AND。

4. **unanswerable 不能绝对定义。** 只能相对固定 corpus snapshot：`designed_corpus_absent_negative`。操作条件：与 answerable twin 同模板，只改一个必需 slot；该 slot 的答案/实体/关键词在 corpus 全量 lexical absent；语义 absent 只能由 LLM 复核并标 synthetic；`human_certified=false`。不能叫“真不可答”。负例不进 hit@5 分母；单报 `negative_lexical_hit@5` 或 `negative_support@5`（后者仅 LLM，未校准）。拒答率必须等 generator，且不能现在测。

5. **generator/judge 必须分开。** Generator 固定版本、prompt、温度、seed、top-k、context packing；judge 独立模型/实例，盲 retriever 名，看 q + required units + context + answer，输出结构化 citation-level verdict。不能 generator 自评；同家族自评至少标 self-judge，不作结论。无人工校准时 judge 分数只能叫 LLM-judge diagnostic，不能叫 accuracy。

6. **统计单元问题。** orig28+para28 共享事实，不是 56 个独立样本；multi8 的 16 个 unit 也嵌套在 8 query 内。CI/bootstrap 必须按事实/模板簇，不能把 unit 当独立 n。n=8 的 p=.125/q=.25 不能写趋势显著。

7. **chunk 消融仍不能当严格单变量。** 500 overlap 0 vs 100 改变 chunk 数；300/500/800 同时改变 chunk 数、边界、截断和 rerank 输入量，800 还有截断。只能叫 sensitivity，不能写“800 最优”。

8. **扩 corpus 后不能比的东西。** 不能直接比较 77 vs 154 的 raw hit@5/raw recall/MRR 绝对值；BM25 的 IDF/长度归一化会变，dense index 和 candidate pool 也变。只能同 query 同 qrels 的 paired Δ。不能拿扩 corpus 前结论说 distractor robust；不能把新增 doc 中同事实复制当 distractor；不能把不同 query 集的 raw 指标相减。

---

## 3) 无第二人类标注者时，扩什么最有信息量且最不制造虚假结论

**扩受控 synthetic query，不扩自然分布主张；优先 AND 必需证据 + paired negatives，不优先堆 single-evidence。**

具体：
- 首批 **96 条**：8 assay controls + 24 low-lexical single + 40 AND dual-evidence（20 同 doc/20 跨 doc）+ 24 paired designed negatives。全部 `author=synthetic_llm`、`human_certified=false`、quote offsets 程序校验。
- 主指标：40 条 AND 层的 `all_required_units@5`（query-level，cluster bootstrap）。次指标：`required_unit_recall@5`、negative lexical hit@5、原 canonical `gold_doc_keyword_chunk_hit@5` 仅作兼容报告。不要跨层 pool 成“总分”。
- 样本量说明：40 条 AND 只足以看大效应/管线区分，不足以证 10–15pp 小差异；若首批 discordant pairs ≥8 且 CI 仍宽，才条件性把 AND 层扩到 80–100；否则停，不扩同分布。
- 我可直接生成这 96 条候选、quote、AND/negative 模板和校验脚本，但全部标 **LLM synthetic**，不能当人工 gold。

**禁止说法：**
- “synthetic 扩到 96/165 后代表真实 query 分布/修复分布错配”；
- “all-complete 100% = answer correct”；
- “unanswerable 已验证/拒答率 X%”（无 generator 和人工校准）；
- “BM25/reranker X 最优/显著优于 Y”基于 n=8 或 discordant<8；
- “LLM judge 分数 = 准确率”；
- “扩到 154 篇后仍稳健/不稳健”由单批 author-selected distractor；
- “800 chunk 最优”；
- “top50 与 top5 相同所以 reranker 无效”若未按 unit/all 同口径；
- 把作者非盲 query 叫 natural/real query；把 LLM 复核叫人类标注。
