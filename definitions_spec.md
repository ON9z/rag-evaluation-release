# RAG 实验指标定义规格 v3（definition_version: `rag-def-v3-20261224`）

> 生效：2026-12-24。`supersedes` `definitions_spec_v2.md`（2026-12-23；v2 保留可读，不覆盖历史 annotation/results JSONL）。
> 变更触发：定义一致性审计 `audit_definitions_v3.py` + 外部顾问 `advisor_reply_rag_def_audit.md`。历史文件原样冻结；v3 派生映射/清单见 `canonical_units_v3.json`、`canonical_v3_manifest.json`、`canonical_recompute_v3.json`、`schema_validator_v3_report.json`。normalizer 依赖 Python Unicode `16.0.0`。

## 1. 数据集合、单位与归一化

- 语料版本与 chunk 数沿用 v2：`rag_expanded_bge_v2.db`（77 篇，7317 chunks）为当前默认；旧 55/77、c300/c800/ov0 上下文按结果文件 `corpus` 标签对应。SQLite `id` 为 1-based，实验中的 chunk id 一律为 **0-based = DB id − 1**（与 `run_eval.py` 一致）。
- **冻结 normalizer（v3 唯一规范）**：
  `N(s) = remove_unicode_ws(unicodedata.normalize('NFKC', str(s)).casefold())`，其中 `remove_unicode_ws` 删除所有 `ch.ispace()` 为真的 Unicode 空白。函数实现见 `definitions_v3.py`。
  旧实现只作为 legacy matcher 记录、不得再叫 canonical：`annotate_queries.py` 的 raw `.lower()` 子串；`parse_single2_expand.py`/`parse_multi3.py`/`eval_evidence_units.py` 的 `re.sub(r'\s+','',s)`（去空白、不 casefold/NFKC）。
- 一个 query `q` 的必需证据单位集 `U(q)`（`m(q)=|U(q)|`）：
  - multi39/multi21/multi_synth（并列双源）：`required_quotes` 的每个 unit；每 unit 有 `label/doc_id/quote`。
  - single24/para24/single12/para2：一条 `gold_quote` 锚定的单 unit（`m=1`）。
  - `queries_annotated.jsonl` 的 orig/para/new/expanded 旧集：一条 `gold_keyword` 锚定的单 unit（`m=1`），这是 legacy keyword-anchored 层，不得与 quote 层混写。
- 每个 unit `u` 显式带 `anchor_type(u) ∈ {required_quote, gold_keyword}` 与允许来源文档集 `D_u = {doc_id}`。本数据所有 `D_u` 为 singleton。
- **v3 acceptable set（唯一规范）**：
  `A_u(C) = {c∈C : doc(c)∈D_u ∧ N(anchor(u)) 出现在 N(text(c)) 中}`，`anchor(u)` 按 `anchor_type` 取 `quote` 或 `gold_keyword`；只在该 unit 的 `D_u` 内搜索。跨 unit 不得合并成单个 query-level union 代替 all 判定；quote 与 keyword 不得 union（quote 层不因 keyword 命中而放宽）。
- `outside_occurrence_u(C) = {c∈C: doc(c)∉D_u ∧ N(anchor(u)) 出现在 N(text(c)) 中}` 只是索引重复/歧义诊断，**不进入 A_u，也不得算命中**。v3 审计：旧 keyword 368 条上下文里 200 条存在 outside chunks（最大 163 个）；quote 层 multi39/single24/para24 目前 0 条 outside。
- 无必需要求：若 `m(q)=0`，`all_required_units`/`unit_recall` 记 **NA**（不入分母，报 `n_m0`），不得把空集 vacuous true 算成功。若某 unit `A_u(C)=∅`，视为 label/index defect：primary 分母仅含 eligible queries（`m>0` 且所有 `A_u(C)≠∅`），同时报告被排除 query/原因；不得静默删除。当前审计：`queries_annotated` 368 条中 1 条（old77 x21 短节被旧 MIN_CHARS=80 过滤）为 defect/excluded；其余 367 eligible；multi39 39/39、single24 24/24、para24 24/24 eligible。
- `gold_keywords` 字段历史瑕疵：single24/para24 的 `gold_keywords[*].occurrences` 全部为空；其中 single24 12 条 `lexical_support_presence="present"` 与空 occurrences 矛盾。**这 12 条 legacy 字段被 quarantine，不得用于 lexical-support 分析，也不默认改写成 absent**；派生 sidecar `canonical_units_v3.json.single24_para24_lexical` 给出 `derived_v3_acceptable_chunk_count`（机器派生，不是原 annotator occurrence）。原 JSONL 不原地补造。

## 2. 检索方法与输出（带候选深度 B）

- `dense_B(q)`：BGE-small-zh-v1.5 + query instruction `为这个句子生成表示以用于检索相关文章：` 的 cosine top-B chunk ids。
- `bm25_B(q)`：jieba 分词、BM25(k1=1.5,b=0.75)、索引含 heading 的 top-B。
- `hybrid_B(q)`：RRF(k=60) 融合 dense_B 与 bm25_B 的 top-B：`score(c)=Σ_{r}1/(60+rank_r(c))`。
- `hybrid+rerank_B(q)`：以 hybrid_B 的 top-B 为候选，cross-encoder（mmarco 或 `BAAI/bge-reranker-base`）打分取 top-k（k=5 为主；`top5_ids`/`top50_ids` 字段名沿用旧 `.json`，B=100 时 `top50_ids` 实为长度 100 的候选列表；以 `candidate_depth` 字段为准）。
- 所有方法输出有序 chunk id 列表 `L_B(q)`；下文 `R_{B,k}(q)=L_B(q)[:k]`。**任何 `@k` 指标都必须同时标明 B**（或由 run manifest 固定），B50 与 B100/B150 是不同配置，不可合并比较。

## 3. 指标（canonical v3；`metric_id` 应含 definition_version/name/k/B）

### 3.1 unit 覆盖与 all/recall/any
- `cov_u(k;B,q)=1[∃c∈R_{B,k}(q)∩A_u(C)]`。判定原子是 **unit**，不是 chunk：同一 chunk 可同时覆盖多个 unit，且这是允许的（当前 multi39 两 unit 源 doc 不同，同 chunk 覆盖 0 题；72 units 有 1 个 acceptable chunk、6 units 有 2 个重叠 chunk）。若将来要“证据独立”，必须另加 `require_distinct_docs/chunks`，不能默认从 all_required 推出 multi-hop/独立证据。
- `all_required_units@k;B(q) = 1[∀u∈U(q), cov_u=1]`（`m(q)>0`；否则 NA）。这是「按当前 unit 模型，top-k 覆盖全部 required units」的充要布尔判定；**不是 answer correctness**，也非「证据语义充分」的充要条件（quote 只是 synthetic anchor）。
- `unit_recall@k;B(q) = (Σ_u cov_u)/m`；报告时区分 micro（跨 query 汇总：Σcovered/Σm，multi39 为例 66/78）与 macro（逐 query 平均），两者在 m=2 且无缺失时相同；CI 必须按 query 聚类，78 units 不是独立 n。
- `any_unit@k;B(q)=1[∃u, cov_u=1]` 是 OR；是 all 的必要非充分条件，不是 recall/accuracy。
- `candidate_any_unit@B` / `candidate_all_units@B`：把上式 top-k 换成完整 top-B 候选列表；其与全库 `A_u(C)` 的差是检索 miss（不是 label 缺失）；与 all_required_units@k;B 的差度量排序/截断损失。`candidate_*@B` 不可与 top5 指标混称。

### 3.2 来源诊断（非 primary）
- `distinct_acceptable_source_all@k;B`：每个 unit 被某个 acceptable chunk 覆盖，且存在一个覆盖指派使各 unit 的命中来源文档互不相同的样本比例（本数据源 doc 不同时等价于 all_required_units 的 distinct-source 版）。仅诊断；不是 multi-hop 证明。
- `doc_represented@k;B`：`D(q)=∪_u D_u` 中每个 doc 均出现在 `R_{B,k}` 的任一 chunk 所属 doc 中；它只是「doc 出现过」，不保证出现的是 acceptable chunk；对 all_required 是必要非充分。当前 multi39：baseline BGE all=71.79 → doc_represented=71.79；decomp primary all=82.05 → doc_represented=89.74；para24 all=79.17 → doc_represented=83.33（显示两者不可互换）。
- `doc_coverage@B`：全部 gold_docs 在 top-B chunk 所属文档集合中的样本比例；doc 级候选覆盖，不等价 unit 覆盖。

### 3.3 doc 排名（深度依赖，必须带 B）
- `doc_first_occ_docrank@k;B`：对完整候选列表 `L_B(q)`（长度 B）按 `doc_id` 首次出现去重得 `docs_B(q)`；`rank(q)=docs_B(q)` 中 gold_doc 的 1-based 位置（不在为 0）；`hit@k=1[1≤rank≤k]`；`mrr@10=1/rank`（rank≤10 否则 0）。
- 定义澄清（顾问指出两种可能解释）：v3 采用 **gold_doc 在去重文档序列中的位置**（实现本义），**不是**“最早 occurrence chunk 必须出现在 top-k”，也不是 chunk MRR。必须写 `doc_first_occ_docrank@5;B=50` 等；multi39 BGE：B=50 hit@1=35.90/hit@5=92.31/mrr10=0.6186；B=100 hit@1=33.33/hit@5=89.74/mrr10=0.6007；两者是不同配置，不能宣称 B100 更差/更优（无配对检验）。
- 旧字段 `doc_first_occ_hit@k`/`doc_hit@k`/`doc_first_occ_mrr@10` 仅作 legacy alias，读时须附结果文件的 `candidate_depth`（B）；不得跨深度直接比较。

### 3.4 关键词层与旧集指标（legacy anchor）
- `gold_doc_keyword_chunk_hit@k;B`（旧 `evidence_span_hit`）：对 `queries_annotated.jsonl` 的 keyword-anchor 单 unit，`1[R_{B,k}∩A_unit≠∅]`（A_unit 为 gold_doc 内匹配 gold_keyword 的 chunk；legacy matcher raw `.lower()` 子串；v3 canonical 用 N() 并审计 0 mismatch）。这是 keyword-anchored 操作性 hit，不是 semantic span hit/标准 recall/answer accuracy；不得套用到 quote-anchored single24/para24/multi39 上改名。
- `keyword_in_topk@k;B`（旧 `evidence_hit`）：`1[∃c∈R_{B,k}: norm_legacy(text(c)) 含 norm_legacy(keyword(q))]`，**不限 doc**；只是词面诊断，不是 evidence recall/accuracy；v3 审计显示旧 keyword 368 上下文有 200 条在 gold_doc 外出现同关键词（最多 163 个 chunk），说明该指标可被错误文档/通用词污染，不能当证据指标。
- `gold_doc_quote_chunk_hit@k;B`：quote-anchored 单 unit 的 `1[R_{B,k}∩A_u≠∅]`（用于 advisor single12 / single24 / para24）；不是 answer correctness/semantic entailment。
- `random_chunk_keyword_hit_top5`：`N=|C|, M=#{c: keyword in text(c)}`，无放回随机取5至少一个命中概率 `1−C(N−M,5)/C(N,5)`（M=0→0；仅辅助，不是随机检索器基线）。
- `top5_unique_docs` / `top5_repeat_slot_rate` / `top5_gold_acceptable_slots`：仅冗余诊断，不是 recall；overlap 可致同一 evidence 占多槽；同一 unit 的重复 acceptable chunk 只贡献一次覆盖。
- `latency_ms`：同机同版 CPU 单查询；rerank 含候选生成+rerank；并行争用下不可跨运行比较；未测 p95/显存。

## 4. 非定义/未测项（避免误读）

- **answer accuracy**：未测；需要 generator + gold answer + 独立/人工校准 judge；`all_required_units` 只是 retrieval evidence coverage。
- **标准 Recall@k / qrels**：未测；每 query 只有 required synthetic quote units，不是完整相关集。
- **citation correctness / faithfulness / refusal**：未测；answer pilot 的 LLM judge 一致性只是 LLM-LLM consensus，无 human κ，不称 human-calibrated accuracy。
- **RAG 广义定义**：检索器 + 生成器/读者使用检索结果；向量库/BM25/RRF/rerank/引用都不是逻辑必要条件；本实验是工程组合，不是 RAG 普遍定义。
- **multi-hop**：multi39 是并列双源（两个必需 quote，不同 doc），不是多跳推理；不得把 all_required_units 称为 multi-hop coverage。
- **独立作者/人类盲测**：尚未满足；所有 query 为 synthetic_llm（advisor_authored/human_blind=false, human_certified=false）；独立 author heldout 仍被 gate（见 `heldout_prompt_audit.md`、`advisor_reply_rag_heldout.md`）。

## 5. 可实现自检与 v3 审计结果

- `definitions_v3.py` 提供 canonical N()、unit coverage、doc-first、B-tagged metric id 工具；`audit_definitions_v3.py`、`build_canonical_v3.py`、`validate_schema_v3.py`、`recompute_canonical_v3.py` 可复跑。
- v3 全量审计：9 个 annotated 文件、520 records、588 units，legacy acceptable sets vs v3 canonical **mismatch=0**；`schema_validator_v3_report.json` duplicate key/schema errors=0；`canonical_recompute_v3.json` 重算：multi39 BGE B50 all@5=71.79、recall micro/macro=84.62、B100 all@5=71.79；decomp primary all@5=82.05、recall=88.46、distinct_acceptable_source=82.05、doc_represented=89.74；union top50 oracle all=89.74、recall=94.87；single24 quote-hit@5=100、para24=79.17（doc_represented=83.33）；以上在 canonical mapping 下与旧报数一致（由于 588/588 unit sets 逐项相同，任何确定性由 A_u 派生的旧数保持不变；此为 hash/集合等价证明，不是“定义永远不变”）。
- 已知历史例外：old77 x21 无 acceptable chunk（旧 MIN_CHARS=80 短节被滤），v3 标 ineligible/excluded；single24 12 条 `present`+空 occurrences quarantine；旧 keyword 200 条 outside occurrence 只作诊断。
- 截断：BGE-small embedding max_seq_length 512，mmarco/BGE reranker max_length 512；v2 500 字 chunk 实测 BGE token max 504、reranker chunk max 423、query max 29、pair max 455，当前 500 字主配置截断 0；800 字配置有截断，跨 chunk 配置不可直接比。

## 6. 定义分层（架构选择 ≠ 定义）
- **RAG 系统**：检索器 + 生成器/读者使用检索结果；向量库、BM25、hybrid、rerank、引用都不是逻辑必要条件。
- **全栈工程清单**：本文档选择的文档→chunk→embedding→SQLite→BM25+dense→RRF→reranker→LLM/引用，是对比工程方案，不是 RAG 普遍定义。
- **评测要求**：qrels/gold span/recall/judge 是评测选择，不是 RAG 组件；缺评测不能说“不是 RAG”，有检索层也不能说“完整 RAG 已验证”。

## 7. v3 changelog（相对 v2）
1. 明确三套 anchor（legacy keyword / quote single & para / unit-level quote multi），不再把 `acceptable_chunks` 统一写成 keyword 公式；禁止 quote/keyword union。
2. 冻结唯一 N()（NFKC+casefold+去 Unicode 空白），旧 matcher 标 legacy；v3 mapping 588/588 与 legacy 逐项相同（0 diff）。
3. 明确 `D_u` allowed doc 与 `outside_occurrence` 诊断（旧 keyword 200/368），不并入 acceptable。
4. 明确 unit 原子性/同 chunk 覆盖/`m=0` NA/`A_u=∅` defect 分母/区分 micro-macro recall。
5. `doc_first_occ_hit` 改名 `doc_first_occ_docrank@k;B`，显式写 B 并报告 B50 vs B100 差异；旧字段仅 legacy alias。
6. 拆 `distinct_acceptable_source_all` 与 `doc_represented`；后者为必要非充分诊断。
7. 修正 evidence units 计数：90 units = 89 exact + 1 whitespace_stripped（旧 27/28 是早期子集）；single24/para24 occurrences 矛盾标 quarantine + 派生 sidecar。
8. 修正 annotated 协议 duplicate answerability / 缺 required_quotes schema；schema 校验器拒绝 duplicate key。
9. 定义所有指标输出须带 definition_version、name、k、B、候选池/模型/索引 manifest；历史结果不覆盖。

## 8. 统计推断条款 v3.1（`rag-stats-v3.1-20261224`；2026-12-24 增补；不改历史数值）

依据 `advisor_reply_rag_cluster_inference.md` 与 `cluster_aware_v3_1_results.json`。以下为**硬性条款**；不满足时只能降级标签，不得确认性表述。

- **S0 依赖登记**：record/unit 需登记 doc_id、fact_id（若可识别）、author/advisor、batch、model/checkpoint、seed、split；主聚类单元必须在看结果前预注册为最高可识别依赖层。未记录 batch 的旧数据标 `author_batch_dependence_unidentifiable`。
- **S1 exact McNemar 前提**：确认性使用须固定 N、单一预注册 primary contrast、paired binary outcome、跨 query 无未建模共享 doc/fact/author-batch/model-seed 依赖、不一致对符号独立且 P(+)=P(−)=1/2、预注册 two-sided α、无选择性报告。任一共享依赖存在 ⇒ exact McNemar p 标 `descriptive_unclustered`；`b+c=5` 时双侧 exact p 最低 .0625，不可能 < .05，不得写显著；未预注册单侧 p 禁用。
- **S2 共享文档/事实降级**：任何跨 query 或跨 arm 的 doc/fact 复用触发：exact McNemar → `descriptive_unclustered`；query bootstrap → `unclustered_display`；主推断须 cluster-aware；簇不可识别或独立簇过少 ⇒ 全组 `exploratory_only`。single24/para24 共享事实，不得合并为 n=48 或独立重复。
- **S3 主聚类推断**：query bootstrap 仅 query 独立时有效；共享依赖下只能作未聚类展示。doc 端点交叉使用 two-way pigeonhole bootstrap（endpoint A/B 文档分别有放回抽样；加权比率 `ΣW_A(i)W_B(j)d_ij/ΣW_A(i)W_B(j)`，禁止固定除以 n），并补 single physical-doc weight node bootstrap 敏感性；并列报告，不择优。two-way/dyadic-robust CRVE 仅交叉核验；cluster permutation/sign-flip 不补信息量；wild cluster bootstrap 只作回归敏感性。
- **S4 Doc reuse / LODO / 信息量**：必须报告 unique docs、复用 docs 数、max reuse、端点 A/B unique、端点重叠 docs、每 doc query 数、discordant 总 query 数及涉及的独立 doc/fact 簇数、LODO 最小/最大/是否变号。任一 doc 删除变号或有效独立不一致簇 <10 ⇒ 禁止确认性聚类结论；10–19 仅描述并警告。LODO 是稳健性描述不是 CI/p。
- **S5 Author/batch**：author/advisor/batch 高于 doc；若同 advisor/同批不可分离或簇数不足 ⇒ 标 `author_batch_dependence_unidentifiable`，不得声称 author-cluster robust。
- **S6 Multiplicity**：预注册 primary contrast 与 family；所有 pairwise contrast 均报告；确认性 family 用 Holm/Bonferroni/层级 gatekeeping 并报调整前后 p；post-hoc C vs baseline 不进确认性 family，不得因 p 较小改称 primary。
- **S7 Noninferiority**：不显著 ≠ 非劣/等效；NI 须预注册 margin δ、样本量/功效、cluster-aware CI 全落非劣界内；n=24 且共享事实的 single24/para24 禁止 NI 结论。
- **S8 Post-hoc 边界**：C 全标 `posthoc_exploratory`；禁止事后切聚类单元/bootstrap/单双侧/终点/分母；禁止 `trend/marginal/接近显著`；`frac_positive` 不是后验概率；历史数值加 tag 不覆盖。
- **S9 必报字段**：b,c、two-sided exact p（标描述性或否）、query bootstrap CI（标 unclustered）、doc-cluster CI、LODO 范围、doc reuse、discordant doc/fact 簇数、family、posthoc 标签、有效簇警告。

## 9. RAG 操作定义与消融条件 v3.1（2026-12-24 增补）

- **RAG 操作层必要要素**：外部非参数语料/索引 + query-time retrieval + evidence 注入生成 + 生成输出对证据敏感；缺任一只能称 LLM+context、retriever-only 或 extractive reader，不称完整 RAG 已确认。
- **声称检索增益的必要消融**：同生成器下 **no-retrieval**（无检索）与 **oracle-retrieval**（提供 oracle required chunks）消融；oracle 结果单列，不作为可部署方法；retrieval coverage 与 answer correctness/faithfulness 分开报告，LLM judge 不作真值。
- **统计依赖**：fact/doc 聚类或交叉随机效应；paired/paraphrase 不得独立合并；全局 fact/doc overlap 与跨 split 泄漏要报告；父集/子集（multi39 vs multi21/multi_synth8）不得同池/双计；410 统计字段须标 descriptive/posthoc/confirmatory 与 selection/multiplicity；cluster 数、ICC、小簇 bootstrap；p 与 cluster CI 同口径；NI 须预注册 margin；不显著≠等效。
- **当前状态**：检索层/提取式 reader/小规模 LLM-judge pilot 已有（answer pilot n=8 LLM-only），**无完整 no-retrieval vs oracle-retrieval 同生成器消融链**，不能宣称完整 RAG 已确认有效；详见 `claims_ledger_v3_1.md`（status `frozen_no_confirmatory`，confirmatory_supported=0）。

## 10. Gate D v3.2 修订：无可靠人工评分约束下的 LLM-panel 审计（2026-12-24 增补）

- 前提：用户明确当前人工评分比不过 LLM；human calibration 不再作为 Gate D 唯一前置，但“以人的视角”必须是可审计 rubric 干预，不得用 persona/severity 词。
- **D0**：旧/新 rubric 同批 paired 报告，版本化/hash，不覆盖旧结果。**D1**：primary panel 至少 3 个独立模型家族且排除 generator 同家族；不足写 limited（DeepSeek judge 对 DeepSeek generator 仅 secondary）。**D2**：JID 盲化、顺序随机/平衡、不给 arm/generator/其他 judge 分数。**D3**：rubric 操作化（事实清单、分数档锚点、uncertain/abstain 规则、不看长度/语气/自信/引用数量/模型来源、不脑补）。**D4**：报 pairwise QWK/ICC/κ、分数分布、item disagreement、leave-one-judge-out、旧 vs human-perspective rubric、顺序敏感性；预注册 QWK≥0.80 且 LOTO 不翻转主 arm 排序，否则 indeterminate。**D5**：人工锚点仅外部 audit/bound，不作唯一否决 gate。**D6**：Gate D 通过也只允许 `LLM-panel-mediated conditional diagnostic evidence`，不得写 human-calibrated/human-equivalent/gold/confirmatory/部署有效。
- 必须避免的全局 severity 词：宽容/大致正确即可/有用就行/不要吹毛求疵/从用户角度觉得合理/专家会认为/常识上成立/整体印象/给部分分/宁可严格或宽松/critical expert-style/只要不误导；用分数锚点+事实清单替代。1–2 个人工示例不足以校准 ordinal scale；需显式 rubric 锚点，示例仅在双人裁定/盲化/边界覆盖下作 directional calibration。
- 实测（`gate_d_v3_2_report.md`）：旧 vs v3.2 human-perspective paired：Hy4.1 flash QWK .9898（exact 62/64, within1 64/64）、DeepSeek secondary QWK .9860；所有 judge/rubric arm 排序一致（oracle>retrieved>N1>N2），无 rank flip；v3.2 独立 family 仅 1（Hy4.1）≈ limited/not full Gate D pass；无 human κ；`status=frozen_no_confirmatory`、`confirmatory_supported=0` 不变。
