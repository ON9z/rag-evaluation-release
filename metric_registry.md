# RAG 实验 Metric Registry v3（`rag-def-v3-20261224`）

> 生效 2026-12-24；`supersedes` `metric_registry_v2.md`（保留可读）。定义细节与 normalizer 见 `definitions_spec.md` v3。**每个指标输出必须带 definition_version、name、k、B（候选深度）、模型/索引 manifest**；历史结果不覆盖，旧字段仅 legacy alias。任何 `@k` 不得脱离 `B` 比较。

## 1. 规范指标（v3）

| canonical metric_id（示例） | 定义（精确） | 输入/候选深度 | 不是什么 |
|---|---|---|---|
| `unit_cov(k;B,q)` | `1[∃c∈R_{B,k}(q)∩A_u(C)]`；`A_u(C)={c∈C: doc(c)∈D_u ∧ N(anchor(u)) in N(text(c))}`；`N= remove_ws(NFKC(casefold(s)))` | 完整索引 C；`R_{B,k}=L_B(q)[:k]`；0-based id | unit 原子性；可同 chunk 覆盖多 unit；不是答案正确 |
| `all_required_units@k;B` | `1[∀u∈U(q) cov_u=1]` 的样本比例；`m>0`；`m=0` 记 NA 不入分母 | 同上；必须标 B、k | 不是 any-hit/answer accuracy；非独立多证据/multi-hop 证明 |
| `unit_recall_micro@k;B` | `Σ_q Σ_u cov_u / Σ_q m_q` | 同上 | 非 query 独立 n；CI 按 query 聚类 |
| `unit_recall_macro@k;B` | `mean_q(Σ_u cov_u / m_q)` | 同上 | 与 micro 在等长且无缺失时相同；须分别报 |
| `any_unit@k;B` | `1[∃u cov_u=1]` 的样本比例 | 同上 | OR；all 的必要非充分条件 |
| `candidate_any_unit@B` / `candidate_all_units@B` | 将 top-k 换成完整 `L_B(q)` | top-B 候选 | 与 top-k 差度量排序/截断；不是检索召回率 |
| `distinct_acceptable_source_all@k;B` | 每 unit 被 acceptable chunk 覆盖且存在互异来源文档的覆盖指派 | 同上 | 仅诊断；本数据源 doc 不同时等价于 distinct 版 all；不是 multi-hop |
| `doc_represented@k;B` | `∪_u D_u` 每个文档在 top-k 任一 chunk 的 doc 中出现 | 同上 | 必要非充分（任意 chunk 出现不等 acceptable 出现）；multi39 decomp 82.05→89.74 |
| `doc_coverage@B` | 全部 gold_docs 出现在 top-B chunk 所属 doc 集合 | top-B | doc 级候选覆盖，不等价 unit |
| `doc_first_occ_docrank@k;B` | `docs_B(q)`=完整 `L_B` 按 doc 首次出现去重序列；`hit=1[gold_doc∈docs_B[:k]]` | 完整候选 L_B | 不是“最早 occurrence chunk 在 top-k”；不是 chunk MRR；B50 vs B100 不同配置（36/39 vs 35/39 hit@5，无配对检验不称优劣） |
| `doc_first_occ_docrank_mrr@10;B` | gold_doc 在 docs_B 的 1-based rank≤10 时 1/rank，否则 0 | 同上 | 非 chunk MRR；须标 B |
| `gold_doc_keyword_chunk_hit@k;B` | legacy keyword-anchor 单 unit：`1[R_{B,k}∩A_unit≠∅]`（旧 queries_annotated 层；v3 N() 审计与 legacy 0 mismatch） | 旧 keyword 层 | 不是 quote-anchored；不套 single24/para24/multi39；非 semantic recall/accuracy |
| `keyword_in_topk@k;B` | v3 legacy word diagnostic: `∃c∈R_{B,k}: norm_legacy(text(c)) 含 norm_legacy(keyword)` 不限 doc | top-k | 证据指标？不是；旧 keyword 200/368 有 outside occurrence；非 recall/accuracy |
| `gold_doc_quote_chunk_hit@k;B` | quote-anchored 单 unit：`1[R_{B,k}∩A_u≠∅]`（single12/single24/para24） | quote 层 | 非 answer correctness/semantic entailment |
| `random_chunk_keyword_hit_top5` | 无放回随机取5至少含 keyword 概率 `1−C(N−M,5)/C(N,5)` | C 全库 | 不是随机检索器基线 |
| `top5_unique_docs` / `top5_repeat_slot_rate` / `top5_gold_acceptable_slots` | top5 chunk doc distinct 均值 / 重复槽位比例 / acceptable slots 均值 | top5 | 仅冗余诊断；overlap 可占多槽；重复 acceptable chunk 对 unit 只记一次覆盖 |
| `latency_ms` | 单查询 CPU 方法耗时（rerank 含候选生成+rerank） | 同机同次 | 并行争用不可比；未测 p95/显存 |

## 2. Legacy alias 与历史文件（不得混写）
- 旧 `doc_first_occ_hit@k`/`doc_hit@k`/`doc_first_occ_mrr@10` ≡ `doc_first_occ_docrank@k;B` / MRR，读时 B=结果文件 `candidate_depth`；旧字段文本 "top-50" 仅对 B=50 成立；B=100 的 `top50_ids` 实为长度100候选（以 candidate_depth 为准）。
- 旧 `evidence_hit@k` ≡ `keyword_in_topk@k`（全局词面，不是 gold chunk hit）。
- 旧 `evidence_span_hit` / `chunk_hit@5` → `gold_doc_keyword_chunk_hit` legacy 层；以 annotation_eval 重算为准。
- `all_evidence_completeness@5`/`evidence_recall@5` 旧名 → `all_required_units@5;B`/`unit_recall_*@5;B`（multi39 层）。
- 结果文件 `results*.json` 中 `candidate_depth` 字段为 B；历史结果缺 `metric_definition_version` 时按 v3 legacy 对照表读，不补造。

## 3. 固定比较口径与统计
- 候选深度：main B=50（rerank 在 RRF top-50 上取 top5）；B=100 为另一预声明配置，不可与 B50 合并比较（multi39 BGE B50 all@5=71.79、B100=71.79；doc_first hit@5 B50=92.31 vs B100=89.74）。
- 查询集：orig28/paraphrase28 共享事实不合并 n；multi39 含旧 21 非独立重复；single24/para24 非独立；不 pool 层。
- Evidence unit 覆盖规则：unit 被 top-k 覆盖=存在 top-k chunk ∈ A_u(C)；不跨 chunk 拼合 quote（跨 chunk 是 chunk-boundary 假阴性，需审计 A_u=∅ 区分 label defect）；可同 chunk 覆盖多 unit；不得把 unit 当独立样本（39 queries/78 units；CI 按 query 聚类）。
- m=0：NA，不入分母；`A_u(C)=∅`：label/index defect，primary 只含 eligible（所有 unit A 非空且 m>0），报 excluded；当前 old77 x21 defect/excluded，其余 eligible；不得静默删 hard case。
- 所有比较报告：a_only/b_only（discordant）与 paired exact McNemar、query-cluster bootstrap CI；净 discordant 数本身不是显著性规则；multiplicity 用预注册/Holm/BH 并声明；n=24 的“不显著”不是非劣。
- 统计/作者限制：synthetic/LLM only；human_certified=false、human_blind=false；LLM-LLM consensus 不是 human κ / answer accuracy；跨模型/跨深度/跨 corpus 外推禁止。

## 4. 当前 unavailable / 未测
- 标准 Recall@k / 完整 qrels（需人工完整相关集合）
- semantic evidence span hit / answer correctness / faithfulness / citation correctness / refusal（需 generator + human-calibrated judge）
- 真 multi-hop、跨文档泛化、独立 author blind test、hidden test contamination 控制
- 原始子查询 rerank 分数（仅在重跑并持久化后可做 score-aware 诊断；当前无）
- OR 逻辑/多 aspect 布尔公式（当前全部 single 或 AND；未来需显式存公式）

## 5. 统计推断标签 v3.1（`rag-stats-v3.1-20261224`；硬性）
- 指标值本身不变；所有配对比较必须带：`mcnemar_p_descriptive_unclustered`（只要存在 doc/fact/author 共享）、`query_bootstrap_CI_unclustered`、`pigeonhole_CI_doc_cluster_sensitivity_posthoc`、`node_single_weight_CI_doc_cluster_sensitivity_posthoc`、`LODO_range_pp`、`discordant_unique_docs`、`discordant_doc_components`、`doc_reuse`、`author_dependence`、`tags`。
- 有效独立不一致簇 <10 或 doc 删除变号 ⇒ 不得确认性 cluster 结论；只可 `exploratory_only`/`descriptive_unclustered`；禁止 `trend/marginal/接近显著`; `frac_positive` 不是后验概率。
- multi39 实测（`cluster_aware_v3_1_results.json`）：52 unique docs、26 docs 复用（max 2）、A/B 端 unique 34/33、跨端重叠 15；C vs baseline +5/-0 exact p=.0625 描述、query CI[2.56,23.08]、pigeonhole CI[0.00,34.69]、node CI[0.00,33.33]、LODO 10.53–13.51pp、独立不一致簇5；primary vs baseline +5/-1 p=.2188、query CI[0,23.08]、pigeonhole CI[−8.57,34.00]、node CI[−8.57,32.26]、LODO 7.89–13.51、簇6；C vs primary +1/-0（仅 R03）p=1.0、pigeonhole CI[0.00,15.15]、LODO 0–2.7、簇1；全部 `posthoc_exploratory`/`descriptive_unclustered`，不称显著/趋势/非劣/机制成立。
