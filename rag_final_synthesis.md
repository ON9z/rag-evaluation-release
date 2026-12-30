# RAG 研究最终综合报告（2026-12-24；按顾问 `advisor_reply_rag_synthesis.md`）

> 本报告汇总定义/充要条件审计、检索/生成实验、Gate D 修订、P1 新 item 结果与 P2 最终 No-Go。核心状态：**confirmatory_supported=0；P1 primary=null/uncertain；P2 confirmatory=No-Go（冻结协议+现有本地外部资源+cap4+power 不足）；本地 confirmatory 尝试关闭**。不把 No-Go 写成“RAG 无效/无效应/等价”，不把探索性 Partial 信号写成确认性阳性。

## 1. 定义、充要条件与统计条款（v3 / v3.1 / Gate D v3.2）
- 定义版本：`rag-def-v3-20261224`；统计 `rag-stats-v3.1-20261224`；Gate D v3.2 `answer_eval_rubric_v3_2.md`。
- 唯一 normalizer：`N(s)=remove_unicode_ws(NFKC(s).casefold())`（Unicode 16.0.0）；`A_u(C)={c∈C: doc(c)∈D_u ∧ N(anchor(u)) in N(text(c))}`；anchor_type ∈ {required_quote, gold_keyword}；不由 quote/keyword union 放宽。
- unit 是覆盖判定原子：`cov_u=1[∃c∈R_{B,k}∩A_u]`；`all_required_units@k;B=1[∀u cov_u]`（m=0 记 NA；A_u=∅ 为 label/index defect，eligible 分母排除并报 excluded）。`unit_recall_micro/macro` 区分；`distinct_acceptable_source_all` 与 `doc_represented` 只作诊断（后者必要非充分）。
- `doc_first_occ_docrank@k;B`：gold_doc 在按首次出现去重的 docs_B 序列 rank（不是最早 occurrence chunk在top-k）；B50 vs B100 不可当同一指标比较。
- 覆盖/分母/深度历史审计：9 files 520 records/588 units，v3 vs legacy 0 mismatch；schema validator 0 errors；old77 x21 1/368 ineligible；旧 keyword 200/368 outside occurrence 仅诊断；single24 12 lexical 矛盾 quarantine；evidence_units 90=89 exact+1 whitespace。
- 统计 v3.1：共享 doc/fact 下 exact McNemar 仅 `descriptive_unclustered`，query bootstrap 仅 `unclustered_display`；主推断用 pigeonhole/node doc-cluster bootstrap、LODO、doc reuse/独立不一致簇；独立不一致簇<10 不确认；不显著≠等效；n=24 NI 禁止。
- Gate D v3.2：human 不唯一前置；人视角必须是操作化 rubric（事实清单/分项锚点/不看长度语气来源/禁 severity 词），旧/新 rubric paired；独立 family panel <3 只可 limited；不得写 human-calibrated/confirmatory；LLM-LLM consensus≠human κ。
- RAG 操作定义（definitions_spec §9）：外部非参数语料+query-time retrieval+证据注入生成+生成对证据敏感；声称检索增益须同生成器 no-retrieval 与 oracle-retrieval 消融；检索/生成分开；LLM judge 不作真值。

## 2. 主要结果（全部为描述性/探索性，不可确认）
- 检索基线（multi39，BGE B50）：28/39=71.79%，recall 84.62%；mmarco 5.13%；BGE vs mmarco +66.67pp 描述性（doc reuse/共享依赖，非确认）。
- qcover：post-hoc 诊断；BGE 71.79→74.36（p=1）；mmarco 5.13→25.64（p=.0078 描述）仍远低 BGE baseline；非创新确认。
- Query decomposition（multi39 原）：primary RR 32/39=82.05% vs 28/39；+5/-1 p=.2188（descriptive），doc-cluster CI[-8.57,34.00]，**null/uncertain**；不允许“趋势/显著/确认”。
- C score_minmax（multi39 posthoc）：33/39=84.62%；vs baseline +5/-0 p=.0625 描述，doc-cluster CI[0,34.69]；vs primary +1 仅 R03；仅单例机制线索；不称优于/机制成立。
- 新 item P1（120 valid；DeepSeek service-level author；Hy4.1 flash decomp k{1:18,2:102}；GPU B50；primary A3 vs A2 同子查询/预算）：A0 70.83%、A2 83.33%、A3 **85.83%**（=union top5 oracle）；primary A3−A2 +2.50pp b3/c0 exact p=.25 描述、pigeonhole CI[0,8.33]、LODO 1.75–2.65、3簇<10 → **不显著/不确定**；secondary vs baseline +15pp 仅复合观察，不归因 C。语义审计仅 15/24（both_required false1 B029；9 missing），不能称充要/语义有效。
- No-retrieval/Gate D v3.2：16 queries×4 arms（oracle/retrieved/N1 parametric/N2 strict）；三 judge（DeepSeek 同 generator family、MiniMax-M4、Hy4.1 flash）一致方向 oracle 2.5–2.7、retrieved 2.0–2.2、N1 .25、N2 0；旧 vs v3.2 human-perspective rubric QWK .986–.990、rank 全一致无 flip；仍 limited panel（v3.2 仅1独立family；旧2），无 human κ；只能“LLM-panel-mediated conditional diagnostic evidence”。
- P2 资源/power 审计：FinAgent fresh 152 docs semantic 审计失败（Partial 38.5%>5%、阳性层48.3%>10%）；本地外部 148→全量480 docs：semantic 通过（Full0/65、Partial2=3.1%、阳性0%），但 family 阈值敏感性 .90–.99 仅 57–172 families、cap4 max 114–344 pairs、giant component 228–361 docs；**均低于 power 所需 n≥360**（无 loss；有loss需>480或更大MDE）；power sim n120 .086/n240 .559/n360 .884/n480 .983（p01=.005：.283/.499/.666）。**P2 confirmatory 最终 No-Go**（冻结协议+现有本地外部 corpus+cap4+power 不足；不是 confirmatory 阴性结果）。

## 3. P2 No-Go 的充要表述与负结果边界
- `No-Go ⇔ confirmatory test未完成 ∧ 在 eligible local external corpus 上按冻结 family 口径与 cap4 可达到的最大 pair 数 < n_req`；当前 `n_req≥360 pairs`（目标 power≥.80，p10=.025,p01=0 模拟；有 loss .005 需>480 或更大MDE）。No-Go = 冻结协议下无法完成有足够 power 的 confirmatory 检验，**不是** confirmatory 阴性/无效应/等价。
- 可写：P1 冻结 primary null/uncertain；P2 冻结协议+本地资源+power 下 No-Go；FinAgent fresh semantic Partial 38.5%>5% 为 partial/探索性信号；本地资源不足；外部 corpus semantic 通过但 family/power 不足；方法学/定义教训；Gate D 仅探索性。
- 不可写：RAG整体无效/失败；无效应/等价；FinAgent Partial证明confirmatory成功；480 docs够用；No-Go是科学阴性结论；结果外推到所有公开corpus/模型/检索器；partial信号补偿power不足；P1显著/趋势；C泛化/优于RR；n=240足够；126 pairs=n240；目录=family；降n仍confirmatory；LLM-LLM consensus=human κ。

## 4. 外部公开 corpus 到位后的最小 restart 闸门（全部满足才启动；属新外部 confirmatory 验证）
1. 可实际取得、许可合规、未参与既往调参/设计的独立外部公开 corpus；完成泄漏审计并冻结 family/cluster 映射（family=embedding>.95连通分量等可审计规则，不是目录）。
2. 不读结局的 dry-run 计数证明冻结 cap4 下 eligible pairs ≥ n_req 且独立 clusters 足够；外部 ICC/缺失/聚类不同须重新预注册 power（目标80% vs 90% 分别重算，不得拿 n360 冒充90%）。
3. 新预注册锁版：endpoint、alpha/多重性、排除/缺失、停止规则、模型/prompt/retriever版本、分析代码；不得复用本地数据调参。
4. held-out 前瞻锁定/盲法：结局锁仓后一次分析，禁止 adaptive n/peek/事后改口径。
5. 资源/独立性/pair/cluster/power 任一不达即不 restart；达标的 restart 不得写成原 P2 的继续或补数。

## 5. 产物索引
- 定义/统计：`definitions_spec.md`、`metric_registry.md`、`definitions_v3.py`、`canonical_units_v3.json`、`canonical_v3_manifest.json`、`cluster_aware_v3_1_results.json`、`claims_ledger_v3_1.md`
- Gate D/answer：`answer_eval_rubric_v3_2.md`、`gate_d_v3_2_report.md`、`noretrieval_ablation_report.md`、`answer_nr_judge_*`
- P1：`sealed_b_p1_prereg.md`、`sealed_b_p1_report.md`、`sealed_b_p1_closure.md`、`sealed_b_p1_results.json`
- P2：`p2_go_no_go.md`、`p2_fresh_corpus_audit.md`、`p2_ext_corpus_audit.md`、`p2_ext_all480_family_sensitivity.json`、`p2_final_no_go_report.md`
- 顾问：`advisor_reply_rag_synthesis.md` 及各轮 `advisor_reply_rag_*.md`
