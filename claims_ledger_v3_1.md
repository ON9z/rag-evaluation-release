# Claims Ledger v3.1（冻结修订版；2026-12-24；`status: frozen_no_confirmatory`）

> 依顾问 `advisor_reply_rag_claims_ledger.md` 修正。历史 JSON/MD 原值保留不覆盖；本表追加分类/标签。**confirmatory_supported = 0**；所有 query 集为 synthetic/advisor-authored、human_blind=false、human_certified=false；author/batch/seed 元数据缺失；shared facts/docs；不能声称确认性/人类/跨 corpus/可复现精确复现。
> **缺失 provenance 全部标 `unrecoverable`**：旧 raw candidate ranking/score（除存储 top5 ids）、author/checkpoint/temperature/seed/batch_id、原始 fact_id（本表为事后 id 映射）→ 不可恢复；不据此声称可复算/可复现/确认。

## 1. 依赖与全局 overlap（`dependency_registry_v3_1.json`）
- orig28 (`queries.jsonl`)：28q/28facts/**22 docs, max doc reuse 3, 5 docs reused**；para28 共享 **28 facts + 22 docs** 配对非独立；**合并 n=56 禁用**。
- new22：22q/22facts/22docs；expanded22：22q/22facts/22docs；两者 **fact_overlap=0, doc_overlap=0**；计数闭合为 22/22/22（不是 24）。
- single24：24q/24facts/24docs；para24 共享 **24 facts + 24 docs** 配对非独立；**合并 n=48 禁用**；与 advisor_synth12 共享 12 facts。
- multi39：39q/52 docs/26 docs reused max2；**派生父集**：contains multi21=21、contains multi_synth8=8、remainder new=10；**禁与多子集同池/重复计数**，n=39 非独立；与 multi21 fact_overlap=21/doc_overlap=42、与 multi_synth fact_overlap=8/doc_overlap=16。
- multi21：21q/42docs 各 unique；multi_synth：8q/16docs；二者均 multi39 子集，不得当独立重复。
- Author/batch：`advisor_authored`/synthetic_llm 混合，缺 batch/model checkpoint → `author_batch_dependence_unidentifiable`。
- P 字段清单：17 JSON / **410 个统计字段已逐项列出**（`p_fields_flat`）并全部标 `inference_tag=descriptive_unclustered`、`confirmatory_supported=false`；按文件分类 pre_registered_exploratory_primary+secondary / posthoc_exploratory / llm_diagnostic_not_inferential；cluster_unit/n_clusters/paired_nonindependent/multiplicity_corrected/selected_posthoc 均记录；**没有任何 confirmatory 字段**。

## 2. 旧 claim 归类（invalid/retract 明确）
| claim | 原值/来源 | v3.1 解释 | invalid/retract |
|---|---|---|---|
| BGE vs mmarco multi39 | +66.67pp,26/0,p<1e-7 | 观察到的描述性差异（绝对差/CI/分母=26/0；shared docs）；p 不能作优越性证据 | 推定“BGE 显著优越/大效应证明” **invalid+retract 推断措辞**；保留描述差 |
| BGE vs BM25 multi39 | +7.69pp,p=.375 | 描述性不显著；不称等效 | 无 NI/等效断言 |
| qcover BGE/mmarco | BGE+2.56 p=1；mmarco+20.51 p=.0078 | posthoc diagnostic；p 未校正/依赖未建模，不作显著性支持；mmarco 仍远低 BGE baseline | “显著改善/创新” **retract** |
| qcover single24/para24 | 100=100、79.17=79.17 | 配对 non-independent；NI 未建立 | 任何 NI/等效/parity **invalid+retract** |
| decomp primary vs baseline | +5/-1 p=.2188；query CI[0,23.08]；cluster CI[-8.57,34.00] | pre-registered exploratory 但 exact p/query CI 仅 descriptive；inconclusive（非无效应/非等效） | “趋势/接近显著”已 **retract** |
| C score merge vs baseline | +5/-0 p=.0625；pigeonhole CI[0.00,34.69]；node[0,33.33]；LODO 10.53–13.51；簇5<10 | **方向不可判/不确定**（CI 含0，p 与 cluster CI 同口径）；posthoc | “正趋势/显著/稳健/机制” **retract** |
| C vs primary | +1/-0 仅 R03，p=1.0，cluster CI[0,15.15] | 单例机制线索，不能证明群体机制或 C 优于 primary | “机制成立” retract |
| single24 vs para24 降幅 | 100→79.17 p=.0625–.219 | 同24 facts/docs 配对非独立；descriptive | 任何 NI/等效/parity **invalid+retract** |
| distractor154 / chunkmatched | equiv flag 全 False；p≥.125/q=1 | inconclusive；不能写无影响/negligible/稳健/等价 | “稳健/等价/无效应” **retract**；保留 inconclusive |
| LLM judge consensus | QWK .864–.967；n=8;无 human κ | LLM-LLM consensus only；共享 rubric；不是 answer accuracy/human alignment/RAG 质量 | 任何“RAG 质量/效度/人类真值”推断 **invalid+retract** |
| multi39 独立 n=39 / multi21/multi_synth 独立重复 | — | 派生父集/子集，非独立；**禁同池** | **invalid+retract** |
| orig28+para28 n=56 / single24+para24 n=48 | — | shared facts/docs，配对非独立 | **invalid+retract** |

## 3. 必需的 RAG 操作定义与消融要求（补入 `definitions_spec.md` §9）
- RAG 操作层：外部非参数语料/索引 + 查询时检索 + 证据注入生成 + 生成对证据敏感；否则只能叫 LLM+context 或 retriever-only。
- 若要声称“检索增益”：同生成器下须做 **no-retrieval** 与 **oracle-retrieval** 消融；oracle 单列；检索指标与生成指标分开；LLM judge 不作真值。
- 统计：fact/doc 聚类或交叉随机效应；paired/paraphrase 不得独立合并；报告全局 fact/doc overlap 与跨 split 泄漏；multi39 与子集不得双计；410 posthoc 字段的 multiplicity/selection 必须披露；cluster 数/ICC/小簇 bootstrap；p 与 cluster CI 同口径；NI 须预注册 margin。
- 当前状态：retrieval-only + extractive pilot，无同生成器 no-retrieval/oracle ablation 完整链；answer pilot LLM-only n=8；**不能称“完整 RAG 已确认有效”**。

## 4. 最终状态
`confirmatory_supported = 0`；`status = frozen_no_confirmatory`；旧值描述保留，推断性优效/显著/趋势/等效/机制/人类质量措辞按上表 invalid/retract；不继续用同一数据等待作者/D gate 升级；若做新实验，必须新预注册、独立 author/盲审、聚类感知、raw ranking/seed/batch/fact_id 归档，属新 v4，不属 v3.1。

## 设计文档已查 · 记忆库已查
- 设计文档已查：`definitions_spec.md:90-98`（统计条款 v3.1 S0–S9）、`definitions_spec.md` §9（RAG 操作定义/no-retrieval+oracle 消融）、`metric_registry.md:49-52`（v3.1 硬性标签）；`dependency_registry_v3_1.json` 全局 overlap 矩阵与 410 字段清单；`advisor_reply_rag_cluster_inference.md`（S0–S9 原文）。
- 记忆库已查：`C:/Users/<USER>\.claude\projects\C--Users-<USER>\memory\finagent-acceptance-noninferiority-caliber.md:78`（McNemar b=5,c=1 p=0.109 / 非劣条件）；`work-style-definitions-first-operational.md`；`work-style-no-claim-without-a-ledger-entry.md`（无台账不入账）。据此确认性 supported=0，所有旧推断性措辞按 invalid/retract 处理。

## 5. 追记：No-retrieval ablation 诊断（2026-12-24，exploratory LLM-only）
- 设计：16 multi queries (M01–M08,Q01–Q08) ×4 臂：oracle/retrieved/N1 parametric no-context/N2 strict-empty；生成器 DeepSeek deepseek-v4-flash，统一 v2 rubric 盲评 64 条（self-family LLM judge，无 human κ；空 contexts faithfulness/citation=N/A）。
- 结果：N1 16/16 abstain、correctness mean 0.25；N2 16/16 abstain、correctness 0；oracle 2.562、retrieved 2.125；N1−oracle −2.312（16 worse/0 better，描述 bootstrap CI[−2.562,−2.0]），N1−retrieved −1.875（14 worse/2 tie）；retrieved−oracle −0.438（6 worse/2 better/8 tie）；16 条 32 unique docs、doc reuse0。
- 归类：`exploratory_llm_only_diagnostic`；描述性支持 evidence sensitivity 最低要求（无上下文时拒答/低分，有检索高），但 n=16、同 family judge、N1 允许 parametric（非纯 context 消融，N2 才是）、无显著性/确认/answer accuracy；`confirmatory_supported` 仍为 0，`status` 仍 `frozen_no_confirmatory`。

## 6. 追记：No-retrieval 独立-family judge 复核（2026-12-24）
- MiniMax-M4（WorkBuddy UI，非 DeepSeek 生成器 family）对同一 64 条盲化 JID 重评（同 rubric/同空 contexts N/A 规则；8/8 批均含 MiniMax-M4 标签）：oracle 2.688、retrieved 2.188、N1 parametric .250、N2 strict .0；N1−oracle −2.438（16 worse/0 better）、N1−retrieved −1.938（14 worse/2 tie）；与 DeepSeek judge 逐条 correctness exact 61/64、within1 64/64、QWK .986；context_suff 64/64、abstain_appropriate 62/64、faith 31/32。
- 归类：独立-family LLM-LLM 复核（共享 rubric/输入；非人类 κ），支持 no-retrieval 诊断方向一致；n=16、非显著、非确认性；`confirmatory_supported` 仍 0，`status` 仍 `frozen_no_confirmatory`。

## 7. 追记：Hy4.1 flash 第三 judge（用户指定，2026-12-24）
- WorkBuddy Hy4.1 flash（8/8 批 output 含 Hy4.1 flash 标签；64/64 JID）对同一 64 条盲化输入按同 rubric 重评：oracle 2.562、retrieved 2.000、N1 .250、N2 0；与 DeepSeek QWK .9901（exact 62/64, within1 64/64），与 MiniMax-M4 QWK .9762（exact 59/64, within1 64/64）；context 63/64、abstain 62/64、faith 31/32、citation 31/32。
- 归类：三 judge LLM-LLM consensus（同 rubric/同输入；无 human κ）；no-retrieval 方向一致、无翻盘；n=16、无显著/确认；`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变。顾问 `advisor_reply_rag_hy41_judge.md`：第三 judge 边际价值低、优先人工校准；本轮按用户指定作为预注册敏感性完成一次，不再追加 judge 追共识。

## 8. 追记：Hy4.1 flash 生成器四臂复核（2026-12-24，exploratory LLM-only）
- WorkBuddy Hy4.1 flash（8/8输出标签核验；用户指定）在 16 条同 query/4 臂上生成：机械 oracle 0% abstain/retrieved 18.75%/N1 100%/N2 100%、invalid0；DeepSeek judge（与 Hy4.1 不同 family，但曾作旧 generator）blind：oracle 2.625、retrieved 2.188、N1 .375、N2 0；N1−oracle −2.25（0/16/0）、N1−retrieved −1.812（0/14/2）、retrieved−oracle −.438（2/6/8）；与 DeepSeek-generator 同 judge 下逐 query 差异小（mean +.062/+0.062/+0.125/0，13–16 ties）。
- 归类：generator-family sensitivity（LLM-only，n=16，共享 rubric/无 human κ；judge/generator family 偏置对跨 generator 对比有风险），描述性保持 no-retrieval/evidence sensitivity 方向；非显著/非确认；`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变。

## 9. 追记：Gate D v3.2 human-perspective rubric paired 审计（2026-12-24）
- 用户指示人工比不过 LLM；顾问 `advisor_reply_rag_human_weak.md` 接受 Gate D 修订但要求 rubric 操作化（非persona/severity词）并 paired 报告。新 `answer_eval_rubric_v3_2.md`；同一 64 items/同 JID：
  - Hy4.1 flash v3.2：oracle 2.500、retrieved 2.062、N1 .250、N2 0；旧 vs 新 mean 1.203→1.203、QWK .9898、exact62/64、within1 64/64。
  - DeepSeek secondary v3.2：oracle2.688、retrieved2.188、N1 .25、N2 0；旧 vs 新 QWK .9860、exact61/64、within1 64/64。
  - 全部 judge/rubric arm 排序一致 oracle>retrieved>N1>N2，无 rank flip。
- Gate D 状态：**limited/not full pass**（v3.2 独立 family 1=Hy4.1，旧 rubric 独立 family 2=MiniMax/Hy4.1；DeepSeek 同 generator family 仅 secondary；无 human κ/锚点）；仍只能 `LLM-panel-mediated conditional diagnostic`，`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变；不写 human-calibrated/answer accuracy/显著/确认。

## 10. 追记：P1 新 item 检索测试（2026-12-24，探索性）
- 按顾问 P1 + `advisor_reply_rag_p1_newitem.md`：新源 140→120 valid（DeepSeek service-level author + 中性 prompt v2）、Hy4.1 flash 分解（120 完成，k {1:18,2:102}）、GPU 检索 B50；primary A3(C score merge) vs A2(RR) 同子查询/预算；A0 baseline 报告；无 A1/rewrite。
- 结果（n=120）：A0 70.83%、A2 83.33%、A3 **85.83%**（=union top5 oracle 85.83%；union50 90.83%）；A3 vs A2 +2.50pp b3/c0, exact p=.25 descriptive, doc-cluster CI[0,8.33], LODO 1.75–2.65pp, 3 独立不一致簇<10 → 方向正但不确定，不称显著/趋势/确认；A3 vs A0 +15pp b19/c1 p=4e-5 descriptive cluster CI[4.90,27.91]；A2 vs A0 +12.5pp b17/c2 p=.000729 cluster CI[3.01,24.55]（多查询复合效应，非 C 单独）。
- 依赖：55 unique docs/43 reused/max7；语义抽样 15/24（1/15 both_required false B029，9 未完成）未剔除，仅 limitation；同 author 服务级/非独立 author、无 human κ；`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变。

## 11. 追记：P1 收尾与定义审计（2026-12-24）
- 按 `advisor_reply_rag_after_p1.md`：冻结 P1 收尾；唯一 primary A3 vs A2 +2.50pp b3/c0 p=.25 descriptive、doc-cluster CI[0,8.33]、3 独立簇<10 → 不显著/不确定；撤回“C 泛化/确认/稳健/优于RR/趋势/接近显著”措辞。Secondary A3/A2 vs A0 仅探索性观察（复合多查询效应）。
- P1 数据质量/充要条件：author 120/140 valid（14.3% invalid 准入拒绝），decomp k{1:18,2:102}；k=2 子集 A3-A2 +2.95pp/3/102 仍不确定；semantic audit 仅 15/24（both_required true14/15、false B029 1/15，missing 9/24）→ 不能称 both_required 已证充要/语义有效；B029 仅敏感性（excl 后不变）；union top5 85.83/top10 90.00/top20-50 90.83 仅 hypothesis-generating，P1 上不跑 C_top10。
- 下一步 fresh P2 草案见 `sealed_b_p1_closure.md`；`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变。

## 12. 追记：P2 Go/No-Go 与 corpus 剩余池（2026-12-24）
- 剩余 v2_77 排除旧 annotated/heldout/sealed_b 源后仅 38 docs、5464 eligible chunks；doc cap4 max 63 pairs、cap6 max90 pairs，无法达到 P2 n≈240 valid → **P2-as-specified 在当前 77 docs = No-Go**；高复用 pilot 只能 feasibility，不可称 fresh/泛化/确认。
- 只读审计发现 finagent/docs+factor-falsification 还有 5398 个非 v2_77 非空 md（约76.86MB，含临时/归档/大文件需过滤）；未来 P2 需 document-disjoint 新 docs（建议≥120 新 docs 缓冲）、n≈240 valid、新 author/decomp、唯一 primary C_top10 vs RR_top10 或 C_top5 vs RR_top5、semantic audit gate、cluster-aware；当前未构建/未执行。

## 13. 追记：P2 fresh corpus 构建审计（2026-12-24）
- 按 `advisor_reply_rag_p2_corpus.md`：扫描 extra md → clean 4529/74 dirs；初始随机180 的 anchor/handoff 108 过度集中→改 parent dir cap3；再剔除 10 个 >0.95 近重 docs → **152 docs/69 dirs /3817 chunks**，doc_id∩v2_77=0，old quote leak0；embedding cross-old max .891，within-fresh cross-doc max .9395（>0.95=0；>0.90=18 chunks 仍 family sensitivity）。
- 审计：chunks/doc median15.5 max108，BGE token max496（>512=0），heading-only0；仍未做旧结论可答性审计/doc family-version 隔离/author pilot；模型配置 Hy4.1 author + DeepSeek decomp 仅 role-swapped（两 family 已在 P1 出现），非全新模型。
- 当前仅 corpus；未 author/未跑 P2；P1 frozen；`confirmatory_supported=0` 不变。

## 14. 追记：P2 fresh corpus 语义可答性审计失败（2026-12-24）
- 顾问 `advisor_reply_rag_fresh_audit2.md`：Full≤2% 且 Full+Partial≤5%；阳性层>10%停；P2 当前 No-Go。
- 旧 P1+multi39 159 queries 对 fresh corpus 检索 top10；65 sample（29 13gram+ +36 random -）DeepSeek same-family screening audit：Full 0/65，Partial 25/65=38.5%，阳性层 Partial 14/29=48.3%，阴性 11/36=30.6% → 远低阈值；按顾问 **P2 fresh corpus 当前 No-Go**；不能剔97 docs凑数（仅剩52 docs）；不得改阈值/换judge事后过关。需外部/新领域 corpus 重跑审计；P1/P2 均未执行新作者。

## 15. 追记：P2 external corpus 审计（2026-12-24）
- 非FinAgent docs 148/84 dirs → `rag_p2_ext_bge.db` 1897 chunks，doc disjoint v2_77/fresh，old quote leak0，旧答案13gram 1/159，cross-old max .8785；65 semantic audit Full0/Partial2(3.1%≤5%)、阳性层0%（通过语义阈值）。
- 但 doc family（embedding>.95 连通分量）仅63 families（最大30），代表 chunks 1022；family cap4 max≈126 pairs < n≈240，power/独立 family 不足 → **确认性 P2 当前 No-Go**；不降 n 称确认；下一步 C（停 P2/负结果/可行性）或 A（外部公开 corpus ≥120 families；重跑审计/power）；B n=120/80 仅 underpowered pilot。

## 16. 最终追记：P2 confirmatory No-Go 与 power 复核（2026-12-24）
- 按 `advisor_reply_rag_p2_power_final.md`：本地 FinAgent fresh corpus semantic 失败（Partial38.5%>5%）；本地非FinAgent external corpus semantic 通过（Full0/65, Partial2=3.1%）但 family 去重仅63/1022 chunks，cap4 max126 pairs。
- Power simulation（p10=.025, p01=0）：n120 .086/n240 .559/n360 .884/n480 .983；p01=.005：n240 .283/n360 .499/n480 .666；n=240 不满足 .80，无loss需n≥360，有loss需n>480或更大MDE。当前本地 corpus 远不足 → **confirmatory P2 最终 No-Go**；C 收尾 Go；Gate D/answer-level 仅探索性 Go；P1 frozen；`confirmatory_supported=0`。

## 17. 追记：全量480外部docs family敏感性 → 最终确认 No-Go（2026-12-24）
- 全量 480外部docs/5120 chunks；family阈值敏感性：.90 57 families/114 pairs, .93 79/158, .95 95/190, .97 128/256, .98 149/298, .99 172 families/**cap4 max344 pairs**（largest component 228 docs）；均低于无loss power n≥360，且 template/README 高度耦合。语义审计/author不能增加独立样本 → confirmatory P2 最终 No-Go 确认；不再调阈值/降 n/选代表。
- 外部公开 corpus prerequisite：≥180 independent families (cap≤4) 且重算 power≥.80、doc-family/旧结论语义审计全过才可重开 P2 预注册；`confirmatory_supported=0` 不变。

## 18. 最终综合报告与本地 confirmatory 关闭（2026-12-24）
- 按 `advisor_reply_rag_synthesis.md` 写 `rag_final_synthesis.md`：定义/统计/GateD/P1/P2 全部冻结汇总；P1 null/uncertain；P2 No-Go 充要表述=`confirmatory未完成 ∧ 本地eligible external corpus cap4 max pairs < n_req`（n_req≥360）；FinAgent Partial38.5%仅partial信号；不得写RAG无效/无效应/等价/confirmatory阴性。
- 本地 confirmatory 关闭；不得再用本地文档调参/凑数/合并/放宽cap4/改family/事后改endpoint/peek；外部公开 corpus restart 闸门 5 条（独立公开许可/泄漏/family冻结；dry-run pairs≥n_req+重算power；新预注册锁版；held-out锁定盲法；不达不restart）。

## 19. 追记：公开 arXiv corpus restart 审计（2026-12-24）
- 342 docs/1583 chunks; old quote leak0; old query13gram0/159; old answer13gram3/159; cross-old embedding max .8732; family .95 333 families/cap4 max666 pairs; unique-chunk dry-run cap3 512/cap4 676 pairs; semantic screening 64/65 Full0/Partial0/Not64, missing B088 worst-case1/65=1.54%≤thresholds.
- ICC power: n360 ICC0/.05/.10/.20 → .89/.857/.823/.738; ICC.20 fails .80. License/ToS 未逐篇审计; B088 missing; 3 ngram阳性/620 chunks >.8 cross-old待审; pair cross-family manifest未冻结; model config same P1 family仅能称新外部预注册复现（非新 family confirmatory）；advisor: Conditional Go/authoring No-Go，先完成 license/B088/cross-old/ICC/跨family pair manifest + P2 prereg。

## 20. 追记：arXiv corpus 去重订正与 P2 新外部预注册（2026-12-25）
- 修复 canonical arXiv ID 重复 bug：342→330 docs/1524 chunks；330 families(.95); cap4 dry-run 652 pairs；冻结560 candidate pairs hash 4a00c6；old answer13gram3/159/old query0/cross-old max.8732；dedup 后变更11+B088重审，最终65/65 Full0/Partial0/Not65（同family screening）；license arXiv API ToU metadata CC0（只 title+abstract metadata）；power n480 ICC.2 .868≥.80（n360 .738不足）。
- `p2_arxiv_prereg.md` 冻结：n=480 target/560 buffer；author DeepSeek prompt v2；decomp Hy4.1 flash；唯一 primary C_top10 vs RR_top10；secondary vs baseline/top5；semantic独立judge待补；同P1模型family仅新外部预注册复现；当前未 author；confirmatory claim仍待独立judge gate。

## 21. 追记：P2 arXiv 预注册 attrition No-Go（2026-12-25）
- 锁定560 pairs author全部完成；严格验收入库：valid470/560=83.93%、invalid90/560=16.07%（unusable77,label5,no_match4,len1,len2,lcs1）；pre-reg门槛valid≥480/invalid≤80（14.29%绝对）被违反（valid差10、invalid超10）→ P2 confirmatory No-Go（协议停止），不得补样/改pair/改阈值/静默用470替代480/称powered。
- 独立语义judge Hy4.1 flash（异于author）65/65 Not（含3阳性+B088）仅screening通过，不能抵消 attrition No-Go；旧答案泄漏screening通过。
- 定义订正：invalid分母560=16.07%（非90/470）；≤80绝对数（非15%=84）；n480是valid最低目标；n470 power .86仅事后近似非protocol-powered；pair chunk_id 1-based与pid示例错配已按quote重映射记录。
- 处置：停止confirmatory P2；不启动decomp/检索主实验；470只可post-No-Go exploratory/appendix（本报告不报主结果）；状态 confirmatory_supported=0。

## 22. 追记：P2R 24-pair pilot（2026-12-25）→ Pilot Stop
- 根因：旧P2跨主题随机配对+chunk残片+缺新query语义审计+pid示例bug+未做pilot。
- P2R pilot（同topic/full abstract/prompt v3）：valid23/24=95.8%（invalid PP22 quote_not_chunk），attrition从16.07%降至4.2%；natural23/23、one_question23/23；DeepSeek screening both_required true21/false2（PP18,PP24）=91.3%、leakage1（PP18）；Hy4.1 partial4/23（PP18 both_required false与DS一致；leakage分歧；其余19未完成超时）。
- 按顾问Gate：usable≥22/24通过、invalid≤2通过、natural通过、both_required≥22/24失败（21<22）、leakage=0失败（1）→ **Pilot Stop**；不扩560/不启动主实验/不改阈值/不补样；下一步改进pair关联筛选+反泄漏prompt再新pilot；不称成功/confirmatory。

## 23. 追记：P2R-2 新 pilot（prompt v4 + relation prefilter）→ Pilot Stop（2026-12-25）
- 新隔离 pilot（不 pool 旧 P2/P2R）：候选池 1028（同 query-batch；BGE mean-chunk top3+shared rare acronym；排除旧 pair）；relation judge DeepSeek v4（prompt head 12ed5e43）：初始240 seed20261226 yes70<96，**事后确定性扩审**240 seed20261229（deviation披露）总480 parsed yes137≥96；pilot 24 pairs/48 docs seed20261227 doc-disjoint；pair 与旧P2/旧P2R 重叠0，doc 与旧P2R pilot 重叠9/48。
- Author prompt v4（DeepSeek v4；3x8；head 8184eb90；7-key strict schema；single natural question + single-text ablation + anti-leakage + usable=false）：24/24 parsed；usable=false 3（PP02/PP06/PP17）；deterministic invalid 3（PP07/PP23 quote_not_in_any_chunk 因 quote raw 118/114 > chunk overlap100；PP20 LCS16=方法名 ThinkWhenYouNeed 被 raw LCS≤15 误伤）；**valid 18/24, valid=18<22, invalid=3>2 → Gate Stop**（即使修3伪影 valid21<22仍Stop）。
- 独立 Hy4.1 flash（WorkBuddy，18/18 complete，label verified）：natural18/18、one_question18/18、mechanical0、both_required17/18、leakage0/18；**PP03 hard veto**（text1_only_can_answer=true, text2 background, both_required=false）。同家族 DeepSeek triage：both_required17/18（PP03一致）、leakage3/18（PP08/PP22 compression、PP21 translation）→与Hy4.1 leakage分歧，未第三裁决，不能称 leakage=0。
- 结论：P2R-2 **Pilot Stop**；不扩560/不主实验/不补样。Prompt v4 在18 valid 上 natural/one_question 18/18、Hy4.1 leakage0/18、both_required17/18，但未解决作者弃题（3/24）与两处validator定义伪影/PP03；relation=yes≠authorable。`confirmatory_supported=0` 不变。

## 24. 追记：P2R-3 v4.1 两分母 pipeline pilot（2026-12-25）→ 预注册过滤管线 Go（非 confirmatory）
- 新 prereg `p2r3_prereg.md`（seed 20261231；pair-level held-out 113 = P2R-2 relation-yes 137 − 旧24；doc overlap 19/72 披露；不做同家族 authorability veto）；attempt N=36 doc-disjoint。
- 定义修正：quote N20–80 & raw≤100 + chunk binding（0 invalid）；entity-aware masking（title-head+identifier）+ masked LCS≤15 + token-run≥4 HARD；自测 PP20 masked_lcs0/tokrun0 pass，5-token copy mlcs28/tokrun5 fail，GODE copy mlcs84/tokrun10 fail；worker3 指出首版 mask_alnum 空转已改。
- Author v4.1（DeepSeek v4 flash；36 pairs）：parsed 36/36；unusable 7/36（RP01/10/11/12/15/21/30）；invalid 0/36；valid 29/36。
- 独立 Hy4.1 flash 审计 29/29 完整（8 batches，seed 20261232，LEAK-DEF-v1；标签8/8核验）：clean 24/29（82.8%）、clean 24/36 attempt（66.7%）；unclean 5：RP22 leakage_compression、RP23/RP24/RP36 mechanical、RP33 text2_only/role_background/both_false。
- 两分母 Gate：唯一非平凡门=审计100%且clean≥24/36；实测 clean=24、audit 29/29 → **pipeline Go**（final set 24 clean，按定义 hard clean；非独立效度证据）。未运行 DS triage 作 gate；未补样；未扩560。
- 不能声称：P2R-2 翻案、raw authoring 24/24、最终24 clean=总体零错误率/原始效度、confirmatory、人工金标、560 ready（yield 66.7% → 480 需 ~720 candidates且当前330-doc池不足）；113 非新独立 relation seed。`confirmatory_supported=0`。

## 25. 追记：P2R-4 检索 pilot（final24；探索性）→ 冻结 P1 基线覆盖很低（非 confirmatory）
- 预注册 `p2r4_prereg.md`；查询 `p2r3_final24.json`（24 clean query/48 units；48 unique docs；与旧 P2R-2 pilot doc 重叠 11/48、exact quote 3/48、substring 6/48；pair/query overlap 0）；语料 `rag_p2_arxiv_bge.db` 330 docs/1524 chunks；gold mapping 复核 0 mismatch（worker6 独立 24/24、48/48；2 multi-chunk units RP19/q2、RP27/q1；RP05 title-embedded chunk；5 非阻断异常）。
- 冻结配置（一次运行，未调参）：Dense BGE-small-zh-v1.5 + query prefix；BM25 jieba text-only legacy diagnostic；RRF k60；BGE-reranker-base；B=50；GPU。
- 结果（exact 24）：all_required_units@5 dense 1/24(4.17%)、BM25 1/24、RRF 2/24(8.33%)、hybrid_rerank 1/24(4.17%)；all@10 1/24、2/24、3/24、3/24；candidate_all@50 4/24、2/24、4/24、4/24；unit_missing_by_50 30/48、41/48、29/48、29/48；RRF/BM25 17/24 query BM25 空（纯中文无 ASCII token），RRF 在 17/24 与 dense 完全相同。
- 解释：all@5 是 quote-anchor 覆盖代理，不是 answer correctness/semantic sufficiency；低分与跨语言配置（中文 query/英文摘要+BGE-small-zh-v1.5）、BM25 text-only/jieba 失效、candidate miss 为主（29/48 units 未进 top50）有关；不能写 RAG 无效/模型无效/BM25 弱证明 dense 好；final24 是 post-filter bank、n=24、非总体代表；worker5 审计在运行后返回（仅报告口径补充，未重跑/调参；BM25 heading spec 不一致已记）。
- 下一步：若要检索线，先以新预注册明确跨语言 query/模型/BM25 配置（如 multilingual embedding 或固定 query 翻译，不能在 final24 上挑）；P2 confirmatory 仍需扩 corpus/新协议；`confirmatory_supported=0`。

## 26. 追记：P2R-5 跨语言检索配置诊断（final24；探索性）→ 候选覆盖改善，top5 排序仍瓶颈
- 预注册 `p2r5_prereg.md`；final24（24 query/48 units/48 docs）；gold 复核 48/48 一致。
- 固定翻译：DeepSeek v4 flash 中→英 24 条（prompt sha 54d7d11e；只传 pid+query；输出 24/24、实体/数字确定性检查 0 issues；Hy4.1 独立审计 24/24 fidelity/entities/no_added_answer/no_expansion 全 true），ITT 全 24。
- 四臂（B=50，CUDA，一次运行）：A xl_dense_minilm（multilingual MiniLM，max_seq=256 覆盖全 chunk 0 trunc，中文 query）、C en_bm25_heading（BM25 heading+text 按 definitions_spec §2，英文翻译 query；nonempty 24/24）、D xl_rrf（A+C RRF k60）、E xl_rerank（D→bge-reranker-base，英文 query）。不做 B/mmarco/decomp/answer/560。
- 结果：all_required_units@5 = A 0/24、C 2/24、D 4/24、E 3/24；all@10 = 4/24、8/24、9/24、10/24；candidate_all@50 = 14/24、18/24、19/24、19/24；candidate_unit_recall@50 = 79.17/87.50/89.58/89.58%。对比 P2R-4 candidate@50 2–4/24、unit_recall@50 14.58–39.58% → 候选覆盖大幅改善；但 candidate-covered 但 rank>5 的 units A27/C24/D21/E22 of 48 → top5 排序/截断为主瓶颈（描述性，不作因果）。
- 局限：翻译同 author family/单次/无人工；Worker7 赛后指出翻译 prompt 示例表误含 `Think-Bench`（不在输入 query、仅 RP19 gold answer 出现；输出 0/24 含该词、实体 11/11 保留、Hy4.1 24/24 no_added_answer/no_expansion；protocol caveat 已披露，不重跑/不择优）；MiniLM 128 会截 44.3% chunks，本轮用 256（0 trunc）；C vs P2R-4 同时改 heading+翻译；n=24 post-filter bank 只描述、无 pass 阈值、不能选 best/confirmatory/外推；`confirmatory_supported=0`。

## 27. 追记：P2R-6 新 held-out bank 尝试（2026-12-25）→ 22 clean <24 target（shortfall，不补样）
- 新预注册 `p2r6_prereg.md`：剩余 relation-yes 77（剔除旧 24+36；pair-level held-out）seed20261234、doc cap≤2、N=40 attempt（65 docs；与 final24 doc overlap 22/65 披露；pair overlap 0）；author prompt v4.1（RP37..RP76；5×8）→ valid 27、invalid 12、unusable 1；**12/12 invalid 全为 duplicate_final24_quote**（22/40 pairs 触及 final24 docs，doc reuse 使作者重复选同 quote）；1 unusable RP50。
- Hy4.1 独立审计 27/27 complete：clean **22**（RP37,38,39,40,44,46,47,49,52,61,62,63,65,66,67,70,71,72,73,74,75,76）；unclean 5：RP53/RP55/RP56/RP58 not_natural（“这两种”上下文指代不自包含）、RP60 mechanical（“分别”机械并列）。**clean22<24 target**；按 prereg 不得补样/替换；实际 N=22（≥20，可如实报为 actual bank，但不是 24、无强结论/非 confirmatory）；bank 缓存 `p2r6_clean22.json`；未触碰检索。
- 结论：query-level held-out 受限于剩余 relation-yes 与 final24 文档复用（duplicate quote 30% invalid）和 generic 指代 5 unclean；P2R-6 未达 24 bank 目标；不补样。下一步若继续需从剩余 548 未判 relation 候选（或扩 corpus）找**避开 final24 docs**的新 pairs 再新预注册 attempt；不得复用/补 P2R-6 40 或把 22 当 24；`confirmatory_supported=0`。

## 28. 追记：P2R-6B 新 held-out bank（2026-12-25）→ 24 clean 达标（非 confirmatory；未触碰检索）
- 候选=未判 relation 且双方 docs 不在 final24 48 docs 的 394 pairs（1028 池−480 judged；269 docs）；全判 394：DeepSeek v4 rel prompt head 12ed5e43；parsed394/394，yes93/no301（23.6%；vs 旧 both-outside 52/324=16.0% Fisher p=.015，judge-run/order 漂移已披露）；relation 预筛早于 prereg，属非前瞻披露。seed20261237 cap≤2→40 pairs/70 docs/max use2/final24 doc overlap0（`p2r6b_pairs40.json` hp01..hp40）；与旧 pilot/p3/p6 pair overlap0；doc overlap pilot15/p3 14/p6 21/any prior33 of70；32/40 共享 final24 topic batch；35/70 docs 近邻 cos≥.85 — 仅 final24 doc/pair-disjoint。
- Author v4.2：5×8 parsed40；valid33/invalid2（HP05/HP24 duplicate_bank_quote；intra-bank guard 后加入已披露）/unusable5（HP16/27/29/30/35）；验证前修 label regex 误伤 HP07 “A Survey”；generic deictic regex only surface（bare 两种 not blocked；不当 yield 杠杆）。
- Hy4.1 独立审计 33/33 complete（9 batches，seed20261238，label9/9）：clean **24/33 valid =24/40 attempt**；unclean9：HP01 leakage_translation；HP11/14/22/33/34/36/38/40 mechanical；clean bank `p2r6b_bank.json` = HP02,03,04,06,07,08,09,10,12,13,15,17,18,19,20,21,23,25,26,28,31,32,37,39；达成 target 24，不补样/替换；未触碰检索/decomp。
- 结论：P2R-6B held-out bank 可冻结供后续 P2R-7 检索/分解新预注册使用；非 confirmatory/非独立 relation seed；doc/topic 复用、generic 与 Hy4.1 口径敏感性已披露；P2R-2 Stop 不翻案；`confirmatory_supported=0`。

## 29. 追记：P2R-7 比较型分解诊断（P2R-6B bank；2026-12-26）→ 描述性 A2 vs D_B100 +1/24（非 confirmatory）
- 预注册 `p2r7_prereg.md`（按 advisor p2r7/Worker11 修：primary A2 all@5 vs D_B100 all@5;B=100 匹配预算；0-based/负控；bank digit token 保真；candidate@50 固定序列；audit added_entities/order/complementary_cover）；bank `p2r6b_bank.json` 24 clean/48 units/46 docs；gold 48/48 0-based，1-based neg 0/24；P2R-5 final24 D 复现 0 mismatch；D_dup sanity True；fallback 0。
- 翻译/分解审计（检索前）：bank trans Hy4.1 bad1/24(HP03)；subq trans bad0/48；decomp Hy4.1 24/24 parsed 2子查询，probes 0 issues；DeepSeek fidelity bad2/24（HP07/HP17 遗漏结合/互补维度），leakage 0/24；阈值内（<3/24、<3/48）；cross-family guardrail 非第三家族/human。
- 结果：D_B50 all@5 11/24；D_B100 11/24；A2_decomp 12/24；A2_swap_sens 14/24；A2 vs D_B100 primary +1/24（3 gain/2 loss/19 tie）；all@10 A2 17 vs D_B100 18；candidate@50 A2 21 vs 23；doc_rep@5 A2 21 vs 17；union@100 24/24 oracle。描述性无 p/不显著/不选 best/不外推；bank 与 final24 不可跨比；2/24 fidelity fail 与1/24 trans fail 保留 ITT；`confirmatory_supported=0`。
- 不能说：分解有效/显著/SOTA/确认；bank 代表总体；可外推 560；审计独立/人工；swap/D_B100 替代 primary；旧结果翻案。

## 30. 追记：P2R-8 关系保留分解机制探针（2026-12-26）→ 检索前审计 Stop
- 预注册 `p2r8_prereg.md`（顾问 p2r8）：same-bank exploratory probe；v2 prompt 加 relation_type/axis 且要求两子查询保留关系；主 merge symmetric RRF k60；条件面板 prompt/order/merge；先审计全部 24，relation omission/≥3/24 fail → Stop。
- 结果：v2 24/24 parsed、probes 0；但 DeepSeek fidelity audit **bad 11/24**（HP17/18/19/20/21/23/25/26/28/31/32；relation_preserved=false/faithful_split=false/complementary_cover=false：子查询保留“有何不同/互补/共同揭示”但缺另一侧对象或反向重复）；leakage 0/24；v2 subq translation Hy4.1 bad 2/48（HP09-S1/HP26-S1）。按 prereg ≥3/24 fail → **检索前 Stop**；未跑 v2 检索/RRF，未改 P2R-7 primary/结果，不再本 bank 调参。
- 结论：v2 prompt 过度修正（v1 fail 2/24 HP07/17 → v2 11/24）；停止 decomposition 推广；下一步扩 corpus/新 fresh bank 或新预注册；`confirmatory_supported=0`；P2R-2 Stop 不翻案。

### 29-订正 E1（2026-12-26）
- Worker12 发现 `eval_p2r7_decomp.py` A2 list 拼接 bug；用 frozen slot_audit 独立复算：A2 all@10 17→**20/24**、candidate_all@50 21→**24/24**、candidate_unit_recall@50 93.75→**100.0%**、doc_coverage 23→**24/24**；primary all@5 **12/24 不变**（vs D_B100 11/24 +1，3/2/19）；D_B50/B100 不变。A2_swap all@5 14/24 不变；swap all@10 Worker12 重建 20/24，原 details 损坏不可独立复算；swap candidate@50 不可复算。见 `p2r7_erratum.md` / `p2r7_retrieval_results_corrected.json`；后续引用须用订正值，不称新发现/不改 primary。

## 31. 追记：P2R-9 Phase A 新主题扩容（2026-12-26）→ 语料审计通过确定性项，但旧答案语义 screening 20.8% >5% → Audit Stop
- 预注册 `p2r9_prereg.md`（advisor p2r9）：20 新主题×count20；ext-only；不 author/不检索；非 confirmatory。
- 抓取：20 batches；过滤 2025/2026 + arxiv abs + abstract≥200；旧 ID 3/within ID19 去重；**364 docs/1724 chunks**；20 topics 各16–20；chunks/doc median5 max6；DB sha aefcc599；docs sha 759c92ed。
- 确定性审计：ID/title overlap old 0；旧 quotes 129 exact/8-token hits 0；旧 query/answer13 hits 0；dup 8gram≥.8 0；family95 363 comps largest2；cross-old cos max .9233。
- 语义 screening（48 old queries final24+P2R-6B；MiniLM top5 new chunks；DeepSeek judge）：Full 0/48、Partial 10/48=20.83%、Not38/48；按历史保守阈值 Full≤2% 且 Full+Partial≤5% → **fail** → Phase A Audit Stop；未 author/relation/检索；不称 fresh/confirmatory；`confirmatory_supported=0`。
- 下一步：换更远主题重做 Phase A 或剔除命中 docs 新预注册重筛；目标 Full+Partial≤5%；不把 13gram 零命中当全部泄漏证明；480 需分阶段扩 corpus。

### 31-订正（Worker13 审计，2026-12-26）
- 撤回 P2R-9 报告两项“0 hits”：8-token shingle（脚本对 N() 去空白文本按空格 tokenize，结构性恒真；正控 old330 0/129 而 exact 129/129）与旧 query/answer 13-token（186条中文/无 alnum；仅2/186 query、76/186 answer ≥13 tokens）；旧 quote 仅覆盖129/204，legacy102+sealed_b240 未检。
- 语义 screening Stop 程序上成立，但 20.8% 含4轴 rubric drift（query-only vs query+gold、MiniLM top5 vs BGE hybrid top10、loose Partial、48 vs 65），10条 Partial 均“未提/未比较旧目标”，7/10来自主题#4/#20；不可称旧答案泄漏率/与旧0/65比较；topic adjacency 基线：ext cross-old max .9233 < old internal .9492。
- 其他：category 过滤未实现 29/364(8%)；within-ext 1 pair cos .9561 待处置；9 cross-old ≥.90；4 first-author clusters 2。Stop 维持；下一步 P2R-9B 修正协议（gold_answer+strict rubric+BGE hybrid top10+full old universe+old330正控；drop/replace topics；count30 cap20；364仅够24 bank，480需Phase B 2500–3000 docs）。

## 32. 追记：P2R-9B Phase A' 修正语料审计（2026-12-26）→ Audit Pass with caveats（non-confirmatory fresh-for-P2R-9B）
- 主题=Worker13 20 替换版；count30；600 results→not2025/26 31、old_id 261(prev_ext260+old330 1)、within14、cap39→**255 docs/1241 chunks** ext-only；docs sha 1800925d；DB eb31ae65；15 topics≥10、5<10(#3,5,6,13,17)、12<12 underpowered caveat；category any-match skip0；chunks/doc 2/5/6。
- 确定性 full：old quotes 546 exact new0/old330正控204；8-token new1通用短语(MemGAS...)、old330正控183；old QA314 ascii13/CJK13 new0；ID/title overlap0；dup0；within-ext maxcos .9213（≥.9 9对、≥.95 0）；family95 255/largest1；cross-old max .9384（≥.9 12、≥.95 0）；chunks>500 1条(570)已披露。
- Semantic screening full old QA 314（BGE hybrid+rerank top10；DeepSeek strict gold-answer）：Full0、Partial1/314=0.32%(idx1032 judge行不一致待复核)、Not313 ≤5% Pass；old330正控48/48: Full6/Partial32/Not10（judge有效）；top10截断400/180 chars disclosure；同作者family judge；未独立。
- 结论：Audit Pass with caveats；可用作非确认 fresh-for-P2R-9B 语料做下一轮 relation/author fresh bank；不称 confirmatory/480 ready；P2R-7/P2R-8 不变；`confirmatory_supported=0`。

## 33. 追记：P2R-10 fresh bank 构建中途暂停（2026-12-26）— Hy4.1 额度超限
- ext-only p2r9b 255 docs；候选390（同topic BGE top2 union；旧/旧bank overlap0；topic/embedding邻接非独立披露）；relation judge 390/390 parsed，yes178(45.6%；同family预筛非真值)；seed20261239 cap2 40 pairs/70 docs HQ01-40；author v4.2 40/40 parsed，valid34/invalid5(HQ28 title_only; HQ05/08/30/37 duplicate_bank_quote)/unusable1(HQ31)；validator pre-audit修DB路径与mask(valid0→32→34)披露；Hy4.1 prompts 34 (9 batches，head e4f603c5)。
- WorkBuddy Hy4.1 free quota exceeded reset 2026-12-27 12:57:04；仅 batch3 4/34 items 返回（HQ18/24/06/07），其余30 missing → **无 clean/gate/bank**；暂停；未检索/decomp；不补样/不换judge。
- Worker15：P2R-9B Partial idx1032 实质（doc 2503.11127/2601.23149；HQ37已invalid、另一未进pairs40；bank需断言不交）；relation率/topic异质/embedding邻接披露；validator残留/quote boilerplate/cap≤2 shared docs/HQ10-HQ21 near-dup LCS30。
- 下一步：重置后重跑Hy4.1剩余30 valid，按pre-reg clean规则；不称成功/confirmatory；`confirmatory_supported=0`。

## 34. 追记：P2R-10 fresh-for-P2R-9B bank 完成（2026-12-27）→ clean 32/34，冻结 bank 24（探索性，非 confirmatory）
- Hy4.1 语义审计 34/34 complete（9 batch files；每个接受文件页脚均为 Hy4.1 flash / hy4.1-flash-paid；batch3/4 paid 0.8/0.86，其余 7 批 2026-12-27 限时免费 0）；clean **32/34 valid（32/40 attempt）**；unclean 2：**HQ23 leakage_compression**、**HQ29 mechanical**；missing 0；不补样/不换 seed/judge。
- 过程披露：13:33–13:46 WorkBuddy 首页菜单坐标错配产出 MiniMax-M4 4 批 + Hy4/均衡 2 次，全部隔离 `*_INVALID*.md` 未入 gate；`eval_p2r10_semantic_gate.py` 原 glob 误读 INVALID 文件致 clean 33（HQ23 误 clean），改为只认数字 reply + 页脚模型断言后重跑得 clean 32。预注册 §3 “batch4”为笔误，实际 9 batches；§6 补记披露。
- final bank 24 = HQ01,02,03,04,06,07,09,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27；`p2r10_bank.json` sha `310ee0b0…`；Partial docs ∩ = ∅（2503.11127/2601.23149 均不在）；旧 doc ID ∩ = ∅。
- Bank checks：43 unique docs/48 slots、5 docs 复用 2 次；13/20 topics；唯一 near-dup quote HQ10/HQ21（同 doc 2507.05248，N-LCS 30）；docs nearest-old cos min/med/max .756/.857/.938；≥.85 26/43；≥.90 2/43（2505.13252、2509.25241）；pairs 触 ≥.85 18/24、≥.90 2/24、双方≥.85 10/24。
- 结论：P2R-10 fresh bank 构建目标达成（exploratory fresh-for-P2R-9B），不是模型性能成功/confirmatory；未检索/decomp/QA；doc/topic 非独立、12/20 topics<12、relation 预筛非真值、validator 修订与 25% mask cap 未实现等 caveat 保留；`confirmatory_supported=0`；P2R-2 Stop/P2R-7/P2R-8 不变。

## 35. 追记：P2R-11 P2R-10 frozen bank 检索方向一致性检查 + doc-diverse greedy 合并（2026-12-27）→ exploratory_only；P1 +2/24；M1 all@5 0 差
- 预注册 `p2r11_prereg.md`（单 primary P1=A2_standard vs D_B100 all@5;B=100；M1=A2_div vs A2_interleave_P50 同 P/同 fill 仅排序规则；8.33pp 类无 p 值/McNemar）；顾问/Worker16/17 审计后写入；全部审计通过（full trans 24/24、subq 48/48、decomp fidelity 24/24、leak 0/24；8-char flags 17 均审计无 leak；fallback 0）。
- 预检：gold 48/48（Python3.14 Unicode16 body text；1-based 0/48）；MiniLM 256 assertion（ext tokens 10/127/189，>256=0）；旧 P2R-5 D 24/24、旧 P2R-7 D_B50/B100 24/24 一致；C5 slot 回放 top5/top10 24/24；分深度 all@10=20/24（拼接式 21/24，回归证明）；D_dup/合成 fixture/novelty-off 均过。
- 结果（all_required_units@5）：D_B50 5、D_B100 5、A2_standard 7、A2_interleave_P50 7、A2_div 7、A2_swap 7；A2 union candidate 23/24（HQ26 缺 B；D_B100 24/24）。P1：7 vs 5，Δ+2（b=3 HQ09/HQ13/HQ19；c=1 HQ17；tie=20），qCI [−8.33,25.00]，pigeonhole [−16.67,40.00]，node [−17.24,40.00]，topic [−7.69,26.32]，LODO +4.35..+13.64pp（无变号），effective clusters=4 → exploratory_only。all@10 P1 16 vs 15（+1）。
- M1（同 P/同 fill）：all@5 7 vs 7，b=c=0（24 tie）；all@10 13 vs 15（−2：HQ02/HQ18）；unit recall 56.25 vs 58.33（HQ26 A 被挤出）；top5_unique_docs 2.708 vs 2.417、doc_redundancy .458 vs .517、non_gold_slots .958 vs .667；负结果（未显示合并层收益）。A2_div vs A2_standard all@10 13 vs 16（−3）；A2_swap 全同；B1 D_B50 vs D_B100 all@5 5 vs5。
- 敏感性：P1 增益全在 touch≥.85 18 条（6vs4 +2）；非 touch≥.85 6 条 1vs1（HQ19 增/HQ17 减）；exclude touch≥.85 剩6 Δ0；shared-doc/shared-chunk 排除 6vs3（+3）；all LODO 正、CI 跨 0；fill-free all5 18条 5vs4（+1）；fill50 24/24（P_len 27–42）。逐 topic：15/17/18 +1、10 −1、其余 0。
- 结论：primary 方向与 P2R-7 同号（+1→+2）但仅 exploratory_only，不构成确认证据；doc-diverse greedy 无 all@5 收益且 all@10 更差；`confirmatory_supported=0`；P2R-7/P2R-8 不变。

## 36. 追记：P2R-12 same-bank follow-up（EN 翻译 query vs ZH query dense 表征；2026-12-27）→ exploratory_only；F1 +1/24（b=2/c=1）
- 预注册 `p2r12_prereg.md`（same_bank_exploratory_followup；design_origin post_hoc_after_p2r11_results_and_old_pilot；researcher_df unaccounted；确认性不支持）；顾问/Worker18/19 审计后写入；无 reranker/无分解/不换翻译；所有对比 mcnemar_p=null。
- 预检：gold 48/48；新算 ZH_RRF_B100 与 P2R-11 raw D_B100 全 100 位 24/24、ZH_RRF_B50 24/24、dense_zh 24/24、BM25 24/24；EN/ZH 共享 BM25；EN_dense≠ZH_dense 24/24、EN_RRF≠ZH_RRF 24/24；MiniLM 256（ext tokens 10/127/189，>128 597、>256 0）；negative BM25 zh diff 24、RRF k61 diff 14；B100[:50]≠B50 24/24；protected files unchanged。
- 结果 all@5：ZH_RRF_B100 5、EN_RRF_B100 6、ZH_RRF_B50 5、EN_RRF_B50 6、ZH_dense_B50 3、EN_dense_B50 2、BM25_only_B100 7（descriptive）。候选：RRF B100 两臂 24/24，dense B50 EN 22 vs ZH 18，B50 RRF EN 22 vs ZH 23。
- F1 primary：6 vs 5，Δ+1（b=HQ13/HQ25，c=HQ06，tie=21）；qCI [−8.33,16.67]，pigeonhole [−20.00,33.33]，node [−19.35,31.58]，topic [−8.33,20.00]，LODO doc [0.00..8.70] hit_zero、effective clusters=3 → exploratory_only；all@10 16 vs15（+1 HQ14）。分层：F1 增益在 not touch≥.85（6 条 2v1），touch≥.85（18 条 4v4 Δ0）；shared 排除仍 +1。
- F2a dense 组件：all@5 2 vs3（−1；b=HQ15，c=HQ03/HQ27），all@10 12 vs9（+3 HQ06/HQ11/HQ13）；LODO all@5 [−9.09..0]，effective 3。F2b operational：all@5 6 vs5（+1 同 F1），all@10 16 vs14（+2 HQ14/HQ19）。
- 边界：same-bank 复用、旧 pilot 仅假设生成、翻译质量/审计选择/语言-语料匹配混杂、researcher df；不得称独立验证/纯语言因果/可泛化/显著；`confirmatory_supported=0`。

### 36-订正（2026-12-27）
- P2R-12 报告表 F1 `+1/24` 误写为 `+8.33pp`；正确为 **+4.17pp**（JSON `delta_pp=4.17`）；报告已订正，其余数值不变。Worker21 静态审计发现。

## 37. 追记：P2R-13 固定 top100 候选池 cross-encoder reranking（P2R-10 bank；same-bank 第3次 exploratory；2026-12-27）
- 预注册 `p2r13_prereg.md`（唯一 primary `EN_RRF_rerank_B100 − EN_RRF_B100` on all_required_units@5;B=100；无 ZH rerank；fixed top100 pool；bge-reranker-base，英文 query_en+body text，max_length=512，batch32，tie (-score,chunk_id)；advisor/Worker20/21）；same-bank index=3，blind=false，mcnemar_p=null，confirmatory_supported=0。
- 预检：候选池 RRF 重算 24/24；24×100 unique；base 复现 P2R-12（all5 6、all10 16、candidate 24/24）；模型 hash/revision 一致；token stats 2400 pairs min/med/p95/max 32/144/166/206、n_gt512=0、unique chunks 935 (>512 0)；permutation/candidate 恒等；换序重复 max|Δ|=1.55e-6、top5 稳定 24/24；gold 48/48、1-based 0/48。
- 结果：base all@5 6/24 → rerank 11/24（Δ+5；b=HQ06/HQ09/HQ10/HQ14/HQ18/HQ19；c=HQ03；tie=17）；all@10 16→18（+2；b=HQ01/HQ10/HQ24/HQ26；c=HQ03/HQ15）；unit recall 54.17→68.75；doc_rep5 18→23；candidate_all 24/24 恒等。all5 CIs：query [0,41.67]、pigeonhole [−10,58.33]、node [−10,56.76]、topic [0,38.10]；LODO doc 17.39–26.09、topic 15.00–26.09（无变号/触0）；effective clusters=6（<10）→ exploratory_only。敏感性：shared/near-dup 子集 Δ+3..+5；高相似18条 +4、低相似6条 +1；全部非负。
- 偏离记录：Worker20 在运行启动后返回；raw 未记录 unique_chunks_gt512 → 运行后 `p2r13_token_check.py` 补测 0/935；metric label 事后规范化 ;B=100（原 prereg ;rerankB=100，无数据改动）；pass2 为换序输入非同序全量重复（Worker20 合成同序 max|Δ|=0）；raw 常数 tie 负控弱 → selfcheck 逆序+错 key 负控通过；受保护文件 sha 与 P2R-12 manifest 一致。
- 订正：P2R-12 报告 F1 +1/24 笔误 8.33pp → 正确 4.17pp（§36-订正）。P2R-13 结论仅 same-bank 描述性点估计；不得称 reranker 有效/提升/优于/显著/确认；`confirmatory_supported=0`。

## 38. 追记：P2R-14 旧 P2R-6B bank 外部 bank 探索性检验（fixed-pool rerank；2026-12-27）
- 预注册 `p2r14_prereg.md`（external_bank_exploratory_validation；唯一 primary EN_RRF_rerank_B100 − EN_RRF_B100 on all@5;B=100；旧 P2R-6B bank 24 queries/48 units/46 docs；old DB 330/1524 doc-ID与 P2R-10 overlap 0；blind=false；无 topic 映射；ZH_RRF 仅质控、BM25 负控；advisor/Worker22/23）；confirmatory_supported=0。
- 预检：gold 48/48 sets（HP13-A/HP31-B multi-acceptable 各 2）、1-based 0/48；old DB 1524 chunks tokens 12/124/191 >256=0；ZH_RRF_B100 top5/10/50 复现 P2R-7 corrected D_B100 24/24；BM25 同一性；EN_dense≠ZH 24/24；reranker 2400 pairs max196 n_gt512=0（unique 1037/0）；permutation/candidate 恒等；换序 max|Δ|1.51e-6 top5 稳定 24/24；负控 k61 17/24、BM25 zh 24/24；protected sha 一致。
- 结果：EN_RRF base all@5 6/24、all@10 18/24、micro 58.33、doc_rep5 16、candidate 23；rerank all@5 8/24、all@10 14/24、micro 56.25、doc_rep5 21、candidate 23；ZH_RRF 11/24（QC）、BM25-only 6/24（负控）。Primary all@5 8 vs6 Δ+2（b=HP03,HP09,HP10,HP15,HP23,HP32；c=HP06,HP12,HP26,HP28；tie=14）；qCI[−16.67,33.33]，pigeonhole[−36,52]，LODO doc +4.35..+13.04，effective clusters=9<10 → exploratory_only；all@10 14 vs18 Δ−4（b=3,c=7）。
- 敏感性：shared/near-dup/multi-acceptable/HP03 全部子集 primary Δ+1..+2（exclude HP03 仍 +1 未翻转）；与 P2R-13 P2R-10（+5 all@5、+2 all@10）并列描述：仅 primary 方向同向、量级更小且 all@10 不同向；不 pool/不合并检验；不得称 external validation/独立验证/确认/泛化/reranker 有效；`confirmatory_supported=0`。

### 38-订正/补记（运行后审计，2026-12-27）
- Worker22/23 在运行后返回（非审计先行）；修正仅元数据/自检/报告：`gold_1based_match_n=0/48`（原 metrics 字段误写 48）；checks 实算（permutation_n=24、candidate_identity_n=24、gold_bank_cross_match=48）；gold 与 bank 交叉断言；LODO 全 46 条 + n_rem 分布（44×23 + 2×22）落盘；敏感性补 all@10 与 unit-level（全 48 unit recall 58.33→56.25；46-unit 58.70→56.52；HP13-A 0→1、HP31-B 1→0）；报告实际扫描（`p2r14_report_check.json`，禁词 0 命中，注入必红）；protected hash fail-closed；历史暴露补全（P2R-7 D_B100 11/24、A2 12/24 已见；P2R-8 decomp audit Stop；blind=false）。数据/primary/臂/阈值未改；结论边界不变：仅 primary all@5 与 P2R-13 方向同向（+2 vs +5），all@10 −4 不同向，非 external validation/独立验证/确认/泛化；`confirmatory_supported=0`。

## 39. 追记：P2R-15 BASE+RERANK 顺序 RRF 融合（两 frozen bank；post-hoc exploratory repair；2026-12-27）
- 预注册 `p2r15_prereg.md`（post_hoc_two_bank_exploratory_repair；two_bank_reuse；blind=false；无模型调用/无新检索；FUSE=RRF k=60(BASE_top100,RERANK_top100) 固定；F1 primary=FUSE−BASE all@5;B=100 两 bank 分别；F2 FUSE−RERANK all@5/all@10；F3 FUSE−BASE all@10 回退护栏；无 p/null；不 pool；advisor/Worker24/25 静态审计在 FUSE 计算前返回）。
- 预检：两 raw 24×100/unique/set 相同/BASE≠RERANK 24/24；base 回归 P2R13/P2R14 数值；hand fixture、`(1,1)=2/61`、真实 tie groups 23/21 均按 chunk_id 排序、k61 差异 13/18（仅描述）、self-fusion sanity、permutation/candidate 恒等；protected hashes；报告扫描。
- 结果：P2R10 BASE 6/16、RERANK 11/18、FUSE 10/18；P2R6B BASE 6/18、RERANK 8/14、FUSE 11/20。F1 FUSE−BASE all5：P2R10 +4（b5/c1/tie18；b HQ06/09/11/14/19，c HQ03；qCI[0,37.5]，ph[−12.5,51.85]，topic[−4.55,34.78]，LODO+13.04..+21.74，eff5）；P2R6B +5（b7/c2/tie15；b HP03/08/13/15/17/20/31，c HP26/28；qCI[0,45.83]，ph[−20,60]，LODO+17.39..+26.09，eff9）。F1 all10 两 bank 均 +2。F2 FUSE−RERANK：P2R10 all5 −1（b HQ11,c HQ10/HQ18）、all10 0；P2R6B all5 +3（b7/c4）、all10 +6（b6/c0，qCI[8.33,41.67]，ph[0,57.69]，LODO+21.74..+27.27，eff6）。F3 all10 +2 两 bank。
- 诊断：BASE→FUSE rank improved/worsened：P2R10 29/9 vs BASE→RERANK 25/15；P2R6B 19/15 vs 20/25；rerank 移出 top10 的 units FUSE 留回 P2R10 2/4、P2R6B 7/10；candidate_all 恒等 24/24（P2R10）/23/24（P2R6B HP19-A miss）。
- 敏感性：P2R6B F1 all5 全 +3..+4、F2 all10 全 +4..+6；P2R10 F1 all5 全非空子集 +1..+4（touch90 n=2/both80 n=2 为 0；touch80 n=0 空式）；F2 P2R10 all10 部分 −1/0。
- 结论：仅描述性：FUSE 相对 BASE 两 bank all5/all10 均正；相对 RERANK 在 P2R6B 缓解 all10 回退（+6）并提高 all5（+3），在 P2R10 all10 持平、all5 −1。不得称修复成功/reranker有效/跨bank一致/泛化/确认；两 bank 不 pool；`confirmatory_supported=0`。

## 40. 追记：P2R-16 未入 bank 的 8 条 clean 查询 held-out 查询检查点（2026-12-28）
- 预注册 `p2r16_prereg.md`（heldout_query_checkpoint_n8；非独立/非盲；8 条=clean32−bank24；16 units/16 docs；multi HQ35-A/HQ40-A；1 doc/1 chunk overlap 2509.14297/632/HILL；5/8 topic 共享；7/8 author batch5；同一 corpus/author；blind=false；无 p/无 bootstrap/LODO/topic；F1 FUSE−BASE all@5 primary；F2 FUSE−RERANK all@5/all@10；F3 FUSE−BASE all@10；advisor + Worker26/27（审计返回于主流程启动后，披露））。
- 翻译：DeepSeek 8 条 QA 0 issue；Hy4.1 审计 8/8 PASS（页脚 Hy4.1 flash）；预检 gold 16/16、0 empty、1-based 0/16；rerank 800 pairs tokens 34/138/161/196 n>512=0 unique 532/0 syn 928；permutation/candidate 恒等；重复 max|Δ|2.0e-6 top5 稳定 8/8；ties 5 组按 chunk_id；protected hash 一致。
- 结果：BASE all5 3/8、all10 6/8、micro 50%、any5 5、docrep5 6；RERANK 5/8、7/8、micro81.25、any8、docrep8；FUSE 4/8、8/8、micro75、any8、docrep8；candidate 三臂 8/8。F1 FUSE−BASE all5 +1（a2,b2,c1,d3,tie5；b=HQ32,HQ39；c=HQ40）；all10 +2（b=HQ34,HQ38）。F2 FUSE−RERANK all5 −1（c=HQ34）；all10 +1（b=HQ40）。F3 all10 +2。
- 边界：n=8 极小、同 corpus/author/5 of 8 topic overlap/1 doc+1 chunk overlap/非盲；只报 exact counts/逐条，无 p/bootstrap/CI/LODO/topic 推断；不是独立验证/外部验证/泛化/确认/reranker有效/修复成功；`confirmatory_supported=0`。

## 41. 追记：P2R-17 answer-layer 诊断 → 预注册 Stop（judge batch2 重复/缺失；2026-12-28）
- 预注册 `p2r17_prereg.md`（answer_layer_exploratory_diagnostic；5 arms NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2；DeepSeek generator 同 bank author 家族；Hy4.1 单一盲 judge；120 answers/10 judge batches；Stop：任一缺失/parse fail/incomplete 不补判；confirmatory_supported=0）。
- 生成完成 5×24=120 answers（DeepSeek；QA 0 issue）；judge 只跑 batches 1–5（Hy4.1 页脚均正确）；**batch2 与 batch1 字节完全相同（sha 67e8dc02d750，J001–J012），J013–J024 缺失**；隔离 `p2r17_judge_reply_2_DUPLICATE_INVALID.md`；按预注册 **Stop，不补判、不继续 batch6–10、不分析部分结果**；无任何 answer-layer score/transition/coverage×answer 统计。
- Worker28/29 运行后审计：NO_CONTEXT 24/24 答案含“无材料”且 judge reason 提及无材料（文本盲化失效）；judge batch 含重复 pid/臂不均/同题多臂同批（跨臂暴露）；ORACLE2 2 chunks/1155 字符 vs top5 5 chunks/2293–2536 字符（不等量上界）；prereg 字面禁 quote 不可满足（ORACLE 及检索命中 acceptable chunk 合法含 quote）；提案 4 arms vs 预注册 5；生成 batch 跨条目共享 doc/quote；审计在运行后返回；无运行前 manifest/QA/selfcheck；HQ18 FUSE tie 10/11 敏感性已披露。
- 下一轮若继续 answer-layer 需新预注册 P2R-17B：judge batch 每 pid 至多一次/臂平衡/无同题多臂同批；生成去“无材料”措辞或规范化盲化；ORACLE 等 chunk 数对照/披露长度；冻结 manifest/QA/selfcheck 先于运行；`confirmatory_supported=0`。

## 42. 追记：P2R-17B Stop（协议违规）与 P2R-17C answer-layer 探索性诊断完成（2026-12-28）
- **P2R-17B Stop**：生成阶段违反预注册（manifest_pre/预检未先落盘即调用生成；生成 prompt 指令含 passages/材料/检索/系统提示/未提供；gen batches 只按 gold docs 判不相交，实际 RERANK5/BASE5 有跨条目共享 doc/chunk；Worker30/31 事后指出）；按 Stop 停止，已生成 replies 移至 `p2r17b_pre_protocol_invalid/`，不入 judge、不分析；无 answer 层结果。
- **P2R-17C 完成**：预注册 `p2r17c_prereg.md`；运行前 preflight+manifest_pre；生成 prompt 指令头无禁词、items 仅 pid/question/ref；按实际 passages 冲突图 per-arm 4×6 分批（RERANK5 不同）；20 个生成 prompt 生成 5×24=120 answers（DeepSeek v4 flash；答案暴露词扫描 5 臂均 0/24）；judge 10×12 平衡不完全设计（每 batch 12 unique pid、每臂2–3、每 pid 遍历5臂、120对覆盖；random jid seed 20261251、amendment 在 judge 前）全部 10 replies 页脚 Hy4.1、120 unique jids parse 完整，无缺失/重复。
- 结果（exact counts，n=24，无 p/CI/bootstrap）：score 2/1/0 = NO_CONTEXT 1/10/13（mean .500，halluc 13），BASE5 9/15/0（1.375，halluc 1），RERANK5 13/11/0（1.542，halluc 0），FUSE5 15/8/1（1.583，halluc 1），ORACLE2 19/4/1（1.750，halluc 1）；refusal/empty 0/2/2/2/0。
- Transitions (improved/same/worse, mean Δ): NO→BASE 18/6/0 +0.875；BASE→RERANK 6/16/2 +0.167；BASE→FUSE 8/13/3 +0.208；RERANK→FUSE 4/17/3 +0.042；BASE→ORACLE 12/10/2 +0.375；FUSE→ORACLE 7/13/4 +0.167。
- coverage all@5 × score=2（exact）：BASE cov1 5 pass/1 fail（HQ25）、cov0 4 pass/14 fail；RERANK cov1 9/2 fail（HQ06,HQ19）、cov0 4/9；FUSE cov1 8/2 fail（HQ14,HQ21）、cov0 7/7；ORACLE cov1 19/5 fail（HQ04,HQ06,HQ14,HQ20,HQ24；HQ20 score0）、cov0 0/0。仅本样本描述：all@5=1 非 score2 充分、all@5=0 可 score2；不得写一般必要/充分。
- 边界：generator 与 bank author 同模型（DeepSeek v4 flash）；gold_answer LLM 作者答案；judge 单一 Hy4.1（同为 clean gate 家族）、非 human/第三独立；仅 LLM-judge rubric score（arm-label blind，非真盲）；ORACLE2 2 chunks vs top5 5 chunks 非等量仅上界参照；n=24、无 p/CI/bootstrap；不得称 answer accuracy/RAG 端到端/reranker 提升 accuracy；`confirmatory_supported=0`；P2R-17/17B Stop 不翻案。

## 43. 追记：P2R-18 ORACLE_DOCS 补充诊断 → judge batch2 超时缺失、预注册 Stop（2026-12-28）
- 预注册 `p2r18_prereg.md`（ORACLE_DOCS=两 gold docs 全部 chunks 8–11/3383–5168 chars；同批盲评 ORACLE2 重评+ORACLE_DOCS 4 batches×12、每臂6、12 unique pid、无同题双臂同批、random jid seed20261252；preflight+manifest_pre 先落盘；生成 24 answers DeepSeek 暴露 flags0；Stop：任一 batch 缺失/parse fail 不补判）。
- WorkBuddy Hy4.1 judge：batch1/3/4 有效（页脚 Hy4.1、jids 正确），**batch2 超时仅 25 字符无 jids** → 按 prereg Stop；不重跑/不补判/不分析部分；无 ORACLE_DOCS 结果/配对/结论；P2R-17C 结果不变。
- 下一步（若继续）：P2R-18B 新预注册必须先声明技术性缺失重试策略或改用稳定 API judge/更小 batch；不得复用本轮部分 judge replies；仍禁称 answer accuracy/部署/因果/必要充分；`confirmatory_supported=0`。

## 44. 追记：P2R-18B ORACLE_DOCS vs ORACLE2 同 run 盲评完成（2026-12-28）
- 预注册 `p2r18b_prereg.md`（取代 P2R-18 judge 运行；复用冻结 ORACLE_DOCS/ORACLE2 answers；8 batches×6 平衡设计：每批6 unique pid/3 each arm/每pid两批各一次两臂/48对；random jid seed20261253；预注册技术缺失同 prompt 一次重试；preflight+manifest_pre 先行；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：8/8 batches 第一次尝试即有效（页脚 Hy4.1、6 unique jids、8字段 parse；retries_used=0）；protected hashes 一致。
- 结果（exact counts，n=24）：ORACLE2 新评 score 2/1/0 =16/5/3（mean1.542，both23，diff22，halluc3，refusal1）；ORACLE_DOCS 19/3/2（mean1.708，both24，diff24，halluc4，refusal0）。Primary 配对：score2 19 vs16（+3）；3×3：0→1:2,0→2:1,1→0:1,1→1:1,1→2:3,2→0:1,2→1:0,2→2:15；improved 6（HQ04,06,13,18,20,24），same16，worse2（HQ15,19），mean Δ+0.167。
- 重测一致性：同 rubric/同 Hy4.1 不同调用，旧 P2R-17C ORACLE2 19 score2 vs 新16 score2；exact 一致 20/24（83.3%），方向一致21/24；matrix old→new 2→2 16,2→1 2,2→0 1,1→1 3,1→0 1,0→0 1；不一致 HQ13/18/19/24。judge 重测不稳定量级（4/24）与 DOCS 效应（+3）同量级；不能称 ORACLE_DOCS 更好/长上下文更好/因果/部署/必要充分；ORACLE_DOCS 8–11 chunks/3383–5168 chars vs ORACLE2 2/~1155 chars 不等量；n=24 单 judge/LLM gold/同 author generator；`confirmatory_supported=0`。


## 45. 追记：P2R-19 第二 judge 家族（DeepSeek v4 flash API）重评同一 48 items（2026-12-28）
- 预注册 `p2r19_prereg.md`（second_judge_family_reliability_diagnostic；同一 P2R-18B 48 items = ORACLE2+ORACLE_DOCS×24；同 8×6 批/jid K001–K048/同 8 字段 rubric/同 D3；盲于臂标签但 `blind_to_trigger_evidence=false`；primary=Hy4.1 vs DeepSeek 一致率（exact/adjacent/direction/QWK 描述性）；secondary=DeepSeek 臂汇总与配对转移；无 p/CI/bootstrap；confirmatory_supported=0；DeepSeek 与 generator/bank author 同模型，非独立）。
- 执行：8/8 DeepSeek API judge replies（`model=deepseek-v4-flash` 头）parse 完整 48 unique jids；protected hashes 一致；report scan 通过（注入必红）。
- 结果（exact counts，n=48）：inter-judge exact 34/48=70.83%，adjacent 39/48=81.25%，direction 38/48=79.17%，QWK(quadratic, descriptive) 0.4079；3×3 Hy4.1 行→DeepSeek 列：0→0 4,0→1 1;1→0 3,1→1 4,1→2 1;2→0 9,2→2 26；marginals Hy4.1 5/8/35 vs DeepSeek 16/5/27；14 disagreements 中 9 条为 Hy4.1=2→DeepSeek=0（DeepSeek 把 gold 未支持的额外细节按 hallucination 判 0）；其余 0→1:1,1→0:3,1→2:1。
- DeepSeek 臂汇总：ORACLE2 14/4/6 mean1.333（both24,diff23,halluc6,refusal0）；ORACLE_DOCS 13/1/10 mean1.125（both24,diff24,halluc10,refusal0）。配对 DOCS−ORACLE2 score2 13 vs14 = −1（improved HQ13,HQ22,HQ25；worse HQ04,HQ06,HQ12,HQ14,HQ15,HQ16,HQ24；same14；mean Δ−0.208）；与 Hy4.1 +3 方向相反（`same_sign_descriptive=false`）。
- 边界：n=48 非独立（24 题×2 臂）；DeepSeek 与 generator/author 同模型 ≠ 独立 judge；LLM gold/LLM judge 非 human；QWK 仅描述；judge 家族/严格性差异（额外细节是否算 hallucination）主导分歧；ORACLE_DOCS 与 ORACLE2 长度不等量；不得称 answer accuracy/reranker 提升/因果/必要充分/泛化；`confirmatory_supported=0`；P2R-18B 原 Hy4.1 结果保留但仅描述性。


## 46. 追记：P2R-20 context-aware judge rubric 校准诊断（2026-12-28）
- 预注册 `p2r20_prereg.md`（context_aware_judge_rubric_calibration_diagnostic；同 P2R-18B 48 items/同 8×6 批/JID K001–K048/同 8 字段；条件：D0=P2R-19 DeepSeek ref-only 旧 rubric；C1=DeepSeek ref-only 旧 rubric 重测；C2=DeepSeek context+旧 rubric 字面；C3=DeepSeek context+明确化 rubric；H0=P2R-18B Hy4.1 ref-only；H3=Hy4.1 context+明确化 rubric（prompt 与 C3 同文本）；context=生成时真实 passages（ORACLE2 2 chunks/1104–1190 chars；ORACLE_DOCS 8–11 chunks/3390–5178 chars），逐项核对 48/48；不截断、无臂/旧分标签；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：DeepSeek 24 calls（C1/C2/C3×8）+ Hy4.1 8 calls（H3），全部 attempt1 valid、retries=0；48 unique jids；8 字段/页脚/model 头校验；protected hashes 一致；selfcheck 独立复算通过；report scan 通过（注入必红）。
- Primary P1：H3_vs_C3 exact 43/48=89.58%（C0 34/48=70.83%，仅并列）、adjacent 47/48=97.92%、direction 43/48=89.58%；3×3 H3 行→C3 列 1→1:2,1→2:4,2→0:1,2→2:41；marginals H3 0/6/42 vs C3 1/2/45；QWK 二次描述性 0.2727（C0 0.4079）、线性 0.3514、无权 kappa 0.4030（exact 上升而 QWK 下降=边际向 2 压缩/kappa 悖论，两者并列不得单引其一）。剩余 5 分歧：HQ14 ORACLE2、HQ14 DOCS、HQ13 ORACLE2、HQ20 ORACLE2、HQ06 ORACLE2。
- Primary P2：**C2_vs_C3 48/48 score 完全相同**（0 上调/0 下调；reasons 文本 48/48 不同）；D0→C2 与 D0→C3 同：18 升/30 同/0 降，mean +0.6875；D0→C1 重测：8 升/31 同/9 降，mean +0.0208（17/48 改变；exact 31/48、QWK 0.4088）；C1→C2：19 升/29 同/0 降，mean +0.6667；H0→H3：8 升/40 同/0 降，mean +0.25（exact 40/48、QWK .322）；原 9 条 Hy4.1=2→DeepSeek=0 项在 C2/C3 下 9/9 回 2、H0→H3 9/9 保持 2、C1 下 4/9 回 2。
- 臂汇总（score 2/1/0，mean）：D0 ORACLE2 14/4/6(1.333) vs DOCS 13/1/10(1.125) 差 −1；C1 12/6/6 vs 15/0/9 差 +3；C2、C3 均 21/2/1(1.833) vs 24/0/0(2.000) 差 +3；H0 16/5/3(1.542) vs 19/3/2(1.708) 差 +3；H3 19/5/0(1.792) vs 23/1/0(1.958) 差 +4。
- 事后关键词检查：12 条 DeepSeek=0 分歧项在各自 context 的固定关键词 literal 命中 12/12（非语义证明）。
- 边界：仅描述性；两 judge 均 LLM；gold 为 LLM 作者答案；DeepSeek 与 generator/author 同模型；Hy4.1 WorkBuddy 通道/家族混淆；ORACLE2⊂DOCS 不等量且 context 长度暴露臂（非真盲）；无 human anchor；n=48 非独立；不称 answer accuracy/因果/修复/更准/更公平/确认/泛化；`confirmatory_supported=0`。


## 47. 追记：P2R-21 context-aware rubric 重评 P2R-17C 五臂（2026-12-28/29）
- 预注册 `p2r21_prereg.md`（context_aware_answer_layer_arm_reevaluation；P2R-17C 五臂×24=120 冻结答案；复用 10×12 批/JID J001–J120；H0=P2R-17C Hy4.1 ref-only；H1=Hy4.1 context+明确化；D0=DeepSeek ref-only 旧 rubric；D2=DeepSeek context+旧 rubric 字面；D1=DeepSeek context+明确化；context=各臂生成时真实 passages，NO_CONTEXT=[]；120/120 与 gen prompts ref 一致；空 context 句；8 字段；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：DeepSeek D0/D2/D1 各 10 calls（30）+ Hy4.1 H1 10 calls；全部 attempt1 valid、retries=0；120 unique jids；protected hashes 一致；selfcheck 通过。
- 臂 score2（2/1/0 见 results）：H0 1/9/13/15/19；H1 0/13/16/18/21；D0 5/7/12/14/20；D2 4/15/18/18/22；D1 3/14/17/18/20（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）。
- 迁移：H0→H1 15 升/101 同/4 降（NO_CONTEXT 2/19/3 mean −0.042；BASE 4/20/0；RERANK 4/19/1；FUSE 3/21/0；ORACLE 2/22/0）；D0→D2 26/92/2（NO_CONTEXT 0/22/2 −0.125；BASE 10/14/0 +0.667；RERANK 7/17/0 +0.458；FUSE 7/17/0 +0.333；ORACLE 2/22/0 +0.167）；D2→D1 4/111/5（NO_CONTEXT 4/19/1 +0.125；BASE 0/23/1 −0.042；RERANK 0/23/1 −0.042；FUSE 0/24/0；ORACLE 0/22/2 −0.083）；D0→D1 26/91/3。D2 vs D1 score 相同 111/120（非 120/120）。
- 一致性：H1_vs_D1 exact 109/120=90.83%、adj 119/120=99.17%、direction 112/120=93.33%、QWK 0.875（线性 .8529，无权 .8343；marginals H1 14/38/68 vs D1 12/36/72）；H0_vs_D0 exact 91/120=75.83%、QWK 0.6357。H1/D1 11 分歧（含 HQ20 ORACLE2 H1=2/D1=0 gold-context 冲突）。
- 配对臂间（H1）：BASE→RERANK 13→16（4/19/1）；BASE→FUSE 13→18（5/18/1）；RERANK→FUSE 16→18（2/21/1）；BASE→ORACLE2 13→21（10/12/2）；FUSE→ORACLE2 18→21（6/15/3）。D1 同向：14→17、14→18、17→18、14→20、18→20。
- coverage×score2：H1 cov1 score<2 仅 ORACLE2 3/24；cov0 score2 BASE 7/RERANK 5/FUSE 8；D1 ORACLE2 4/24、cov0 score2 BASE 8/RERANK 6/FUSE 8 ⇒ 仅本样本描述 all@5 非 score2 必要/充分。
- 边界：旧 ref-only 条件下 D0 非 oracle 臂多 0（BASE 8/RERANK 5/FUSE 4）；给 context 后 D2 这些 0 消失、score2 上调；NO_CONTEXT 无上调（H1 0/11/13；D1 3/10/11）；但 D2→D1 在 context 臂 0 升/4 降、NO_CONTEXT 4 升/1 降 ⇒ rubric 明确化有小效应；不能称 context 效应因果/更准/原判错；同 prompt 抖动参照 P2R-20 C1；DeepSeek=generator 家族、Hy4.1=clean gate 家族、LLM gold、无 human、n=120 非独立；`confirmatory_supported=0`。


## 48. 追记：P2R-22 context-aware judge 同 prompt 三次重复（重测变异审计；2026-12-29）
- 预注册 `p2r22_prereg.md`（context_aware_judge_test_retest_variability_audit；同 P2R-21 的 120 items/10×12 批/J001–J120/prompts；D1、D2、H1 各 3 次独立调用：run1 为 P2R-21 冻结，新 D1b/D1c/D2b/D2c（DeepSeek 40 calls）+ H1b/H1c（Hy4.1 20 calls）；技术失败重试 1 次；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：60 new calls；D1c batch5 首次 jid_mismatch:11 → 重试 1 次有效（retries=1）；其余 59 次首次有效；prompt sha 与 P2R-21 一致；protected hashes 一致；selfcheck 通过。
- 同条件重测（3 对，exact/QWK 二次）：D1 115,114,119（.9545,.9455,.9911）；D2 115,114,117（.9603,.9524,.9765）；H1 106,108,107（.8553,.8974,.8909）。D1/D2 114–119/120；H1 106–108/120。
- 跨条件 9 对 exact：D2_vs_D1 = 111,114,115,112,113,112,113,112,111（中位 112；7/9 <114，2/9 重叠）；H1_vs_D1 = 109,108,107,107,112,111,102,105,104（中位 107；与 H1 重测 106–108 同量级）；H1_vs_D2 = 104,105,106,110,109,108,103,104,103。预写规则三组均 `mixed`（非不可区分/非超出）。
- 逐臂 score2 每次 run（NO/BASE/RERANK/FUSE/ORACLE）：D1 [3,14,17,18,20],[3,14,17,18,22],[3,14,18,18,22]（range 0/0/1/0/2）；D2 [4,15,18,18,22],[4,14,17,17,21],[4,14,17,18,19]（range 0/1/1/1/3）；H1 [0,13,16,18,21],[3,15,15,16,21],[1,12,14,17,21]（range 3/3/2/2/0）。
- 臂差每次 run（n=24）：D1 FUSE−RERANK +1,+1,0；RERANK−BASE +3,+3,+4；BASE−NO +11,+11,+11；ORACLE−FUSE +2,+4,+4。D2 0,0,+1；+3,+3,+3；+11,+10,+10；+4,+4,+1。H1 +2,+1,+3；+3,0,+2；+13,+12,+11；+3,+5,+4（无负值；0 出现）。
- 探索性词法锚（gold ASCII token 召回，非效度）：臂均值 NO .688/BASE .818/RERANK .847/FUSE .797/ORACLE .832；按 score run1：score0 .640–.651、score1 .848–.889、score2 .789–.798；**score1>score2 三 judge 一致** ⇒ 词法锚非单调，不能当正确性/效度代理。
- 解释边界：同 prompt/items，DeepSeek 三次彼此 114–119/120、QWK .945–.991；Hy4.1 三次彼此 106–108/120、QWK .855–.897 ⇒ Hy4.1 单次 run 变动 12–14/120，与 P2R-21 H1_vs_D1 109/120 同量级；D2/D1 跨条件 7/9 低于重测下界但 2/9 重叠 → mixed；不能作因果/家族/可靠/稳定/accuracy；无 human/第三家族；n=120 非独立；`confirmatory_supported=0`。


## 49. 追记：P2R-23 Stop / P2R-23B Stop / P2R-23C P2R-16 未入 bank 8 查询 answer-layer 操作检查点（2026-12-29）
- **P2R-23 Stop**：预注册要求生成答案暴露词 0/8/臂；实际 3/40（BASE5 HQ38/HQ39、RERANK5 HQ38 含“未提供”）→ Stop，未 judge、未分析；`p2r23_stop_report.md`。
- **P2R-23B Stop**：首生成调用两次 rc=1 无输出；后核实为 runner 路径拼接 bug（目录 `p2r23b_gen_prompts/`、文件名仍 `p2r23_gen_*`，FileNotFoundError），非 API 故障；按 prereg Stop、无答案；`p2r23b_stop_report.md` 含追记。
- **P2R-23C 完成**：预注册 `p2r23c_prereg.md`（p2r16_excluded_answer_layer_checkpoint_n8；8 查询 HQ32–40、5 臂×8=40；context-aware 明确化 rubric 同 P2R-21 ctx_new；10×4 批 L001–L040 seed 20261254；DeepSeek D1a/D1b/D1c 3 runs + Hy4.1 H1a/H1b 2 runs；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：生成 10/10 attempt1 有效、暴露词 0/40；judge DeepSeek 30 calls + Hy4.1 20 calls；D1c batch8 parse 重试 1 次有效、H1a batch1 jid_mismatch:12 重试 1 次有效；其余首次；无 Stop；protected hashes 一致；selfcheck 通过。
- 各臂 score2（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）：D1a 0/5/6/6/7；D1b 0/5/6/6/8；D1c 0/4/6/6/7；H1a 0/4/5/5/7；H1b 0/4/5/5/7。score2/1/0 与 mean 见 `p2r23c_results.json`。
- 配对（n=8）：D1a NO→BASE 0→5（5/3/0，+1.000）；BASE→RERANK 5→6（3/4/1，+0.250）；BASE→FUSE 5→6（3/4/1，+0.250）；RERANK→FUSE 6→6（0/8/0，0）；BASE→ORACLE2 5→7（3/5/0，+0.375）；FUSE→ORACLE2 6→7（1/7/0，+0.125）。H1a 同向：NO→BASE 0→4（6/2/0）；BASE→RERANK/FUSE 4→5（3/4/1）；RERANK→FUSE 5→5（0/8/0）；BASE→ORACLE2 4→7（4/4/0）；FUSE→ORACLE2 5→7（2/6/0）。
- 一致性：D1 三次 exact 37/38/37 of 40（92.5/95.0/92.5%，QWK .9317/.9522/.9344）；H1a vs H1b 36/40=90.0%（QWK .9064）；H1 vs D1 34–36/40（85–90%，QWK .8613–.9042）；D1a vs H1a 36/40=90.0%，4 条分歧（HQ36 BASE/RERANK/FUSE D1a=2/H1a=1；HQ39 NO_CONTEXT D1a=1/H1a=0）。
- coverage×score2：D1a BASE5 cov1 3/3、cov0 2/5 score2；RERANK 5/5、1/3；FUSE 4/4、2/4；ORACLE2 cov1 7/8（HQ38 score<2）。H1a BASE5 cov1 2/3（HQ36<2）、cov0 2/5；RERANK 4/5（HQ36）、1/3；FUSE 3/4（HQ36）、2/4；ORACLE2 7/8（HQ38）。仅本样本：all@5 非 score2 必要/充分。
- 敏感性：剔 HQ34：D1a 0/4/5/5/6、H1a 0/3/4/4/6；仅新 topic HQ33/36/40：D1a 0/3/2/2/3、H1a 0/2/1/1/3；余见 results。
- 边界：n=40=8pid×5臂非独立；同 corpus/author、1 doc/2 chunk 重叠、5/8 topic 共享、7/8 同 author 批；非盲（context 长度暴露臂）；D1=generator/gold 同模型自评；Hy4.1=clean gate 同家族；LLM gold；无 human/第三家族；ORACLE2(first) 2 chunks vs top5 5 chunks 不等量；生成方差未测（每臂 1 次生成）；不称 held-out/验证/独立/accuracy/因果/泛化；`confirmatory_supported=0`。


## 50. 追记：P2R-24 新 doc 配对 + Hy4.1 出题的检索检查点（2026-12-29）
- 预注册 `p2r24_prereg.md`（new_doc_pair_mini_bank_retrieval_checkpoint；ext DB 255 docs 排除 P2R-10 bank 43 docs 与 p2r10_pairs40 docs → 185 docs；存储 bge-small-zh-v1.5 512 维均值归一化余弦降序不重叠贪心取 16 对（cos .875–.921，32 docs 零重叠；pairs16 sha 440d336f…；A/B_text 用 p2r9b_ext_docs 原始全文）；Hy4.1 WorkBuddy 4 批×4 出题；确定性 gate + DeepSeek clean audit PASS；DeepSeek 译 EN；冻结检索栈 BASE/RERANK/FUSE；units=2 quotes/query；all@5 primary；无 p/CI/bootstrap；confirmatory_supported=0）。
- 损耗：16 pairs → author usable 10（unusable 6：C001/C002/C005/C006/C007/C008）→ deterministic pass 10（0 excluded）→ DeepSeek audit PASS 10 → eligible 10（每 unit quote 在 doc chunk body N 匹配恰 1 chunk，20/20；无 multi/0 命中）。author batch1 首次解析失败重试 1 次通过，batch2–4 首次通过；audit 2 批首次通过；translation 10/10，QA 无 CJK/无缺 token/无新数字。检索 maxdiff 1.97e-6、top5 无差异、ties 11 sorted、token>512=0、candidate 100 unique。
- 结果（n=10，units=20）：BASE all@5 1/10、all@10 5、micro 45%、any 8、docrep 5、cand_all 9；RERANK 3/10、5、60%、9、8、9；FUSE 4/10、6、60%、8、9、9。配对 all@5：BASE→RERANK improved 2（C010,C016）/same 8/worse 0；BASE→FUSE improved 3（C010,C014,C016）/same 7/worse 0；RERANK→FUSE improved 1（C014）/same 9/worse 0。
- 敏感性：cos≥.90 子集 n=2（C003,C004）：三臂 all@5=1、micro BASE 75/RERANK 50/FUSE 50；LOO all@5 范围 BASE 0–1、RERANK 2–3、FUSE 3–4；multi 无。
- 边界：配对非随机高相似、同 corpus、作者 Hy4.1 见文本、audit/翻译 DeepSeek（不同家族）、无 human、翻译无回译、每 unit 单 chunk、candidate_all 9/10（池上界非 recall）；n=10 单条=10pp；与旧 bank 仅数值并列不 pool；不称独立/外部/验证/复现/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。


## 51. 追记：P2R-25 P2R-24 新 doc bank answer-layer 操作检查点（2026-12-30）
- 预注册 `p2r25_prereg.md`（p2r24_newdoc_answer_layer_checkpoint_n10；10 clean 查询 P2R24C003..016 ×5 臂=50 答案；DeepSeek 安全生成；contexts=top5（每 pid seed 20261257 洗牌同序）与 ORACLE2 每 unit 唯一 acceptable chunk 2 块；暴露词 0/40；judge=P2R-21 ctx_new context-aware rubric；10×5 完全平衡拉丁方 M001–M050 seed 20261256；DeepSeek D1a/D1b/D1c + Hy4.1 H1a/H1b；无 p/CI/bootstrap；confirmatory_supported=0）。
- 事故：P2R-25 runner 未替换 run-log 文件名，覆盖 `p2r23c_{deepseek_run_log_D1a/D1b/D1c,hy41_run_log}.json`；现改名 `p2r25_*`；P2R-23C reply/answers/results/selfcheck/report 未动，4 个 run log 原字节不可恢复、`p2r23c_manifest.json` 对应 sha 不匹配；`p2r23c_run_log_corruption_incident.md` 记录，不静默重写旧 manifest。
- 生成：11 个生成 call 全首次通过；最终化断言 bug 后由 reply 重建 50 答案（10/10/臂）并复核；暴露词 0/40。Judge：DeepSeek 30 calls 全首次通过；Hy4.1 20 calls，H1a batch1/8、H1b batch6 footer 失败重试 1 次通过，其余首次通过。
- 各臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：D1a 0/2/7/9/8；D1b 1/2/7/9/8；D1c 1/2/7/9/8；H1a 1/2/5/7/8；H1b 0/2/6/7/7。score2/1/0 与 mean 见 results。
- 配对（n=10，D1a）：NO→BASE 0→2（5/5/0，+0.70）；BASE→RERANK 2→7（5/4/1，+0.40）；BASE→FUSE 2→9（7/2/1，+0.60）；RERANK→FUSE 7→9（2/8/0，+0.20）；BASE→ORACLE2 2→8（6/4/0，+0.60）；FUSE→ORACLE2 9→8（1/7/2，0）。H1a：NO→BASE 1→2（5/4/1）；BASE→RERANK 2→5（3/6/1）；BASE→FUSE 2→7（5/4/1）；RERANK→FUSE 5→7（2/8/0）；BASE→ORACLE 2→8（6/4/0）；FUSE→ORACLE 7→8（2/7/1）。
- 一致性：D1 exact 49/47/48 of 50（98/94/96%，QWK .9807/.9421/.9615）；H1a vs H1b 41/50=82.0%（QWK .8289）；H1 vs D1 42–45/50（84–90%，QWK .8485–.9057）；D1a vs H1a 44/50=88.0%。
- coverage×score2：D1a BASE cov1 1/1、cov0 1/9 score2；RERANK 3/3、4/7；FUSE 4/4、5/6；ORACLE2 cov1 8/10（C010,C011 <2）。H1a BASE 1/1、1/9；RERANK 3/3、2/7；FUSE 4/4、3/6；ORACLE2 8/10（C010,C011）。仅本样本 all@5 非必要/充分；C009 gold 不在 top100（cand_all 9/10）。
- 敏感性：剔 NO_CONTEXT n=40 D1a 2/7/9/8、H1a 2/5/7/8（exact 35/40）；剔 ORACLE2 n=40 D1a 0/2/7/9、H1a 1/2/5/7（34/40）；仅异 top5 集合 pid n=35 D1a 0/1/5/7/5、H1a 1/1/4/6/5（31/35）；cos≥.90 n=2 三臂 all@5 等值（10/10）。
- 边界：gold=Hy4.1 author；generator/D1=DeepSeek；H1=Hy4.1；三方不可分离；无 human/第三 judge；非盲（空/2/5 块）；每臂单次生成（生成方差未测）；ORACLE2 2 chunks vs top5 5 不等量；n=10（单条 10pp）、同 corpus、非随机配对；不称验证/确认/独立/泛化/accuracy/因果/排序/稳定；`confirmatory_supported=0`。


## 52. 追记：P2R-26 冻结重复判分规则聚合重分析（无新调用；post-hoc；2026-12-30）
- 预注册 `p2r26_prereg.md`（frozen_judge_repeat_aggregation_reanalysis；DS1=P2R-22 D1 3×120；DS2=P2R-22 H1 3×120；DS3=P2R-23C D1 3×40；DS4=P2R-23C H1 2×40；DS5=P2R-25 D1 3×50；DS6=P2R-25 H1 2×50；规则 run1/2/3、median-of-3、majority-of-3（全异→NA）；无新调用/无 p/CI/bootstrap；confirmatory_supported=0）。
- 全异项：DS1 0、DS2 1（J001/HQ20/ORACLE2 [2,0,1]，median=1/majority=NA）、DS3 0、DS5 0。
- 各规则 score2（NO/BASE/RERANK/FUSE/ORACLE）：DS1 run1 3/14/17/18/20，run2 3/14/17/18/22，run3 3/14/18/18/22，median=majority 3/14/17/18/22；DS2 run1 0/13/16/18/21，run2 3/15/15/16/21，run3 1/12/14/17/21，median=majority 1/14/16/17/21（majority NA1）；DS3 run1 0/5/6/6/7，run2 0/5/6/6/8，run3 0/4/6/6/7，median=majority 0/5/6/6/7；DS5 run1 0/2/7/9/8，run2/3 1/2/7/9/8，median=majority 1/2/7/9/8；DS4 两 run 均 0/4/5/5/7；DS6 run1 1/2/5/7/8 vs run2 0/2/6/7/7。
- 改变项数 vs run1：DS1 r2 5/r3 6/median 5/majority 5；DS2 14/12/7/6；DS3 3/2/1/1；DS5 1/3/1/1。median vs run1 exact/QWK：DS1 115/120（.9545）；DS2 113/120（.9394，majority 113/119 .9478）；DS3 39/40（.9761）；DS5 49/50（.9807）。run 间 exact/QWK 见 results（D1 高、H1 低）。
- median vs majority：三值非全异恒等；仅 DS2 全异项差 1（median=1，majority NA）。median 配对差：DS1 +11/+3/+4/+1/+8/+4；DS2 +13/+2/+3/+1/+7/+4（majority ORACLE 两对 n=23）；DS3 +5/+1/+1/0/+2/+1；DS5 +1/+5/+7/+2/+6/−1（FUSE→ORACLE 负）。
- 边界：post-hoc、无新调用、n=40/50/120 非独立、无 p/CI/bootstrap；不称规则更优/可靠/稳定/准确率/确认/因果；2-run 集不聚合；不跨 DS 合并；`confirmatory_supported=0`。


## 53. 追记：P2R-27 新 doc 配对扩样（DeepSeek 作者；20 对→12 clean；2026-12-30）
- 预注册 `p2r27_prereg.md`（new_doc_pair_expansion_deepseek_author_retrieval_checkpoint；ext DB 255−pairs40 70（含 bank 43）−P2R-24 32=153 docs；同存储 bge-small-zh-v1.5 均值归一化余弦降序不重叠贪心 20 对，cos .854–.874，40 docs 零重叠；pairs20 sha 9f8b50e…；DeepSeek 作者 5 批×4 全首次通过；确定性 gate；DeepSeek clean audit（同族披露）3 批×4 全 PASS；<8 Stop；译 EN DeepSeek 12/12 QA；冻结检索栈 BASE/RERANK/FUSE；v3 units=24；无 p/CI/bootstrap；confirmatory_supported=0）。
- 损耗：20 pairs → usable 16（unusable 4：C006,C008,C013,C017）→ deterministic pass 12（excl 4：C002 answer_label、C010 quote1_len、C011 quote2_len、C015 query_quote_lcs）→ audit PASS 12 → eligible 12（0 命中 0；multi units 4：C003-A[497,498]、C007-A[290,291]、C014-A[64,65]、C014-B[60,61]）。检索 maxdiff 9.24e-7、top5 无差异、ties 8 sorted、token>512=0。
- 结果（n=12，units=24）：BASE all@5 3/12、all@10 7/12、micro 58.33%、any 11、docrep 9、cand_all 11；RERANK 4/12、8/12、58.33%、10、11、11；FUSE 3/12、7/12、58.33%、11、11、11。配对 all@5：BASE→RERANK improved 1（C004）/same 11/worse 0；BASE→FUSE 0/12/0；RERANK→FUSE 0/11/1（C004 变差）。
- 敏感性：cos≥.86 n=8：BASE all@5 2、RERANK 3、FUSE 2；all@10 5/5/4；micro 56.25/68.75/62.5；剔除 multi（n=9）：BASE 1、RERANK 2、FUSE 1；LOO all@5 BASE 2–3、RERANK 3–4、FUSE 2–3。
- 边界：cos 更低/标题异质、20 对是同一相似排序续段；DeepSeek 兼作者/审计/翻译（非独立，clean 率可能偏高）；无 human/第三家族；翻译无回译；n=12 单条 8.3pp；与 P2R-24（n=10，Hy4.1 作者，cos .875–.921）仅并列不 pool；不称复现/验证/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。


## 54. 追记：P2R-28 新外部语料检索检查点（2026-12-30 UTC 快照；150 docs/760 chunks；20 对→13 clean；2026-12-30）
- 预注册 `p2r28_prereg.md`（new_external_corpus_retrieval_checkpoint_dec2026；arXiv API 2026-12-30 UTC 快照 cs.CL/cs.LG/cs.CV/cs.AI/cs.IR 各 top40=200 条；原始 XML 冻结；canonical id/标题/摘要指纹去重 vs 949 旧池；fetch 内重复 33→167→冻盐哈希截 150（各类目 32/32/29/23/34）；新 DB rag_p2r28_corpus_bge.db 760 chunks（P2R-9B 500/100 同代码，bge-small-zh-v1.5 嵌入）；新 DB 余弦贪心 20 对（cos .839–.883，40 docs）；DeepSeek 作者 5 批×4；确定性 gate（含 title-only quote 检查）；DeepSeek clean audit（同族披露）；<8 Stop；译 EN；冻结检索栈 BASE/RERANK/FUSE；all@5 primary；无 p/CI/bootstrap；confirmatory_supported=0）。
- 损耗：抓取 200→missing 0→dup_within 33→旧池匹配 0→截 150（去重后 167，截 17）；20 对→usable 13（unusable C002,C004,C005,C007,C012,C017,C018）→det pass 13→audit PASS 13→eligible 13（0 命中 0；multi units 4：C006-B,C009-A,C013-A,C020-B）。author 5/5 首次通过；audit 3 批首次通过；翻译 13/13 QA 过（C019 LLM 在 LLM-based 中，连字符切分误报经子串复核）；检索 maxdiff 7.75e-7、ties 6、token>512=0、候选 100 unique、B/N=100/760。
- 结果（n=13，units=26）：BASE all@5 3/13、all@10 11/13、micro 53.85%、any 11、docrep 11、cand_all 13；RERANK 2/13、6/13、50.00%、11、13、13；FUSE 3/13、10/13、53.85%、11、13、13。配对 all@5：BASE→RERANK improved 1（C016）/same 10/worse 2（C006,C015）；BASE→FUSE improved 2（C013,C016）/same 9/worse 2（C006,C015）；RERANK→FUSE improved 1（C013）/same 12/worse 0。
- 敏感性：cos≥.86 n=3：BASE all@5 1、RERANK 0、FUSE 0；all@10 3/1/1；剔 multi n=9：all@5 1/1/1、all@10 7/3/7；LOO all@5 BASE 2–3、RERANK 1–2、FUSE 2–3。
- 边界：单快照 5 类 top-40、非随机/非代表；DeepSeek 兼作者/审计/翻译（同族）；无 human/第三家族；无回译；新 DB 池大小不同（760 vs 1241）；与旧 bank/P2R-24/P2R-27 仅并列不 pool；n=13 单条 7.7pp；不称独立/外部验证/复现/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。


## 55. 追记：P2R-29 reranker 输入 heading+body vs body-only 的冻结候选配对消融（post-hoc；2026-12-30）
- 预注册 `p2r29_prereg.md`（reranker_input_format_paired_ablation；P2R-24 n=10/旧DB、P2R-27 n=12/旧DB、P2R-28 n=13/新DB；固定 BASE top100 候选；臂 BASE/RERANK(冻结 body-only)/RERANK_H(heading+'
'+text)/FUSE(冻结)/FUSE_H=RRF k60(BASE,RERANK_H)；同 bge-reranker-base max512 batch32 sigmoid；body 重打分 top5 正控全一致；乱序复测 maxdiff ≤1.97e-6且 top5 无差异；token max body 181/194/241、H 206/216/253、>512=0；无 p/CI/bootstrap；confirmatory_supported=0）。
- 臂汇总（all@5/all@10；micro/any/docrep/cand_all 见 results）：P2R24 BASE 1/5、RERANK 3/5、RERANK_H 3/7、FUSE 4/6、FUSE_H 3/6；P2R27 BASE 3/7、RERANK 4/8、RERANK_H 8/10、FUSE 3/7、FUSE_H 3/9；P2R28 BASE 3/11、RERANK 2/6、RERANK_H 4/9、FUSE 3/10、FUSE_H 2/10。
- 配对 all@5：P2R24 RERANK→RERANK_H 1升/8同/1降（C014升 C010降）、BASE→RERANK_H 2/8/0；P2R27 BASE→RERANK_H 5/7/0（C001,C004,C005,C009,C016）、RERANK→RERANK_H 4/8/0（C001,C005,C009,C016）、RERANK_H→FUSE_H 0/7/5；P2R28 BASE→RERANK_H 3/8/2（升 C011,C013,C016；降 C006,C015）、RERANK→RERANK_H 2/11/0（C011,C013）、RERANK_H→FUSE_H 0/11/2（C011,C016）。
- 候选级（每 bank n×100）：Δscore(H−body) 中位 ~0，p95 +0.022/+0.050/+0.036；正/负/零 297/703/0、414/786/0、360/940/0；Δrank 中位 +1、p95 +29/+33/+39；top5 进出 15/15、18/18、23/23；top10 进出 24/24、40/40、41/41。title-only chunk top5/10 数：RERANK_H 2/7、3/15、6/16（RERANK 5/9、7/15、11/17）。
- 敏感性（剔 title-only 后 all@5/all@10）：P2R24 RERANK_H 4/7；P2R27 9/11；P2R28 5/9。
- 边界：post-hoc 诊断；输入改为 heading+body 同时改变标题语义/长度/重复，不能归为修复/因果/泛化；P2R28 RERANK_H all@10 9 仍低于 BASE 11/FUSE 10；FUSE_H 未在 all@5 覆盖 FUSE；三 bank 不可并池；n=10/12/13；无 p/CI/bootstrap；不称验证/accuracy/提升/修复；`confirmatory_supported=0`。


## 56. 追记：P2R-30 reranker 输入格式消融扩至 P2R-13(n=24) 与 P2R-16(n=8)（post-hoc；2026-12-30）
- 预注册 `p2r30_prereg.md`（reranker_input_format_ablation_extension_n32；P2R-13 n=24 旧DB raw base_top100/rerank_top100/gold p2r11_gold_units（冻结 acceptable；无冻结 FUSE，重建 RRF60(BASE,RERANK)）；P2R-16 n=8 旧DB raw BASE/RERANK/FUSE/gold p2r16_gold_units；臂 BASE/RERANK/RERANK_H/FUSE/FUSE_H；正控 body 重打分 100 候选与冻结 scores maxdiff=0.0 且序==冻结；乱序复测 maxdiff body 1.55e-6/2.68e-6、H 6.71e-7/7.45e-9；token max body 206/196、H 225/215 >512=0；P2R-16 RRF 重建 8/8 一致；无 p/CI/bootstrap；confirmatory_supported=0）。
- 臂汇总（all@5/all@10）：P2R13 BASE 6/16、RERANK 11/18、RERANK_H 11/21、FUSE 10/18、FUSE_H 11/20（micro 54.17/68.75/72.92/68.75/70.83；any 20/22/24/23/23；docrep 18/23/22/22/22）；P2R16 BASE 3/6、RERANK 5/7、RERANK_H 6/7、FUSE 4/8、FUSE_H 5/7（micro 50/81.25/87.5/75/81.25；any 5/8/8/8/8；docrep 6/8/8/8/8）。
- 配对 all@5：P2R13 BASE→RERANK 6/17/1；BASE→RERANK_H 7/15/2（升 HQ01,06,10,15,16,18,19；降 HQ03,21）；RERANK→RERANK_H 3/18/3（升 HQ01,15,16；降 HQ09,14,21）；BASE→FUSE 5/18/1；RERANK→FUSE 1/21/2。P2R16 BASE→RERANK 3/4/1；BASE→RERANK_H 3/5/0；RERANK→RERANK_H 1/7/0（HQ40）；BASE→FUSE 2/5/1；RERANK→FUSE 0/7/1。
- 候选级：P2R13 2400 对 Δscore 中位 −1.48e-5、p95 +0.0495、正/负/零 768/1632/0；Δrank 中位 +1、p95 +30、top5 进出 45/45、top10 64/64。P2R16 800 对 Δscore 中位 −1.22e-6、p95 +0.0070、正/负/零 273/527/0；Δrank 中位 +1、p95 +32、top5 进出 10/10、top10 23/23。
- 五 bank 并列（RERANK→RERANK_H all@5/all@10）：P2R13 11→11 / 18→21；P2R16 5→6 / 7→7；P2R24 3→3 / 5→7；P2R27 4→8 / 8→10；P2R28 2→4 / 6→9。不 pool。
- 敏感性（剔 title-only 后 all@5/all@10）：P2R13 BASE 8/17、RERANK 12/18、RERANK_H 14/21、FUSE 11/19、FUSE_H 11/22；P2R16 3/6、5/7、6/7、4/8、5/8。
- 边界：post-hoc；两 bank 同旧 DB 候选交 445/同 chunk 632 不独立不双计；五 bank 不可并池；n=8/24/10/12/13；不称验证/复现/泛化/accuracy/提升/因果/修复；`confirmatory_supported=0`。


## 57. 追记：P2R-31 新快照前瞻检验 heading+body reranker（primary all@10；2026-12-30）
- 预注册 `p2r31_prereg.md`（new_snapshot_heading_reranker_prospective_check；5类 cs.CL/LG/CV/AI/IR 各 start=40/80 两页 max40=400 raw，XML 冻结；旧池 1099 ids（ext255∪p2r9_ext364∪arxiv_public330∪P2R-28 150）；400→dup 49→old_id 29→322→盐哈希截 150（截172；类目 38/38/33/21/20；published 12-21…28）；新 DB 744 chunks；20 对（cos .834–.883）；DeepSeek 作者 5/5；gate usable 9/20（unusable 11）；audit 2 批 9/9 PASS；eligible 9（0 命中 0；multi 1：C002-A[537,538]）；译 9/9；冻结栈 BASE/RERANK(body)/RERANK_H(heading+body)/FUSE/FUSE_H；primary all@10 RERANK_H vs RERANK；无 p/CI/bootstrap；confirmatory_supported=0）。
- 结果（n=9，units=18）：BASE all@5 5、all@10 7；RERANK 5/9；RERANK_H 6/9；FUSE 5/8；FUSE_H 6/7；micro 77.78/66.67/83.33/77.78/83.33%；any 9/7/9/9/9；docrep 6/9/8/8/8；cand_all 9/9/9/9/9；title@5/10 3/11、9/13、3/10、6/12、2/12。
- Primary all@10 RERANK→RERANK_H：**0 升/9 同/0 降**（9→9）。Secondary all@5：2 升（C002,C006）/6 同/1 降（C005）（5→6）；BASE→RERANK all@5 3/3/3；BASE→RERANK_H 2/6/1；BASE→FUSE 2/5/2；RERANK_H→FUSE_H 0/9/0；all@10 BASE→RERANK 2/7/0、BASE→RERANK_H 2/7/0、BASE→FUSE 1/8/0、RERANK_H→FUSE_H 0/7/2。
- 候选级 900 对：Δscore 中位 −2.83e-6、p95 +0.000383、正/负/零 230/669/1；Δrank 中位 0、p95 +38、top5 进出 16/16、top10 27/27；token max body 237/H 248；乱序 maxdiff 9.54e-7/6.40e-10；P2R-28 正控通过。剔 title-only 后 all@5/10：BASE 5/7、RERANK 5/9、RERANK_H 6/9、FUSE 6/8、FUSE_H 6/8。
- 六 bank 并列（RERANK→RERANK_H all@10 差）：P2R-13 +3、P2R-16 0、P2R-24 +2、P2R-27 +2、P2R-28 +3、P2R-31 0（n=24/8/10/12/13/9；不 pool）。
- 边界：新快照非随机/非代表、单批；DeepSeek 同族作者/审计/译；无 human/回译；n=9 单条 11.1pp；新 DB 不同；不称确认/验证/复现/泛化/accuracy/因果/提升/修复；`confirmatory_supported=0`。


## 58. 追记：P2R-32 跨研究定义充要条件审计与六 bank 证据综述（无新调用；post-hoc；2026-12-30）
- 预注册 `p2r32_prereg.md`（cross_study_definition_necessity_sufficiency_audit；六检索 bank 冻结 BASE/RERANK/FUSE：P2R-13 n24、P2R-16 n8、P2R-24 n10、P2R-27 n12、P2R-28 n13、P2R-31 n9，不 pool；三答案层数据集映射：P2R-21↔P2R-13 n120、P2R-23C↔P2R-16 n40、P2R-25↔P2R-24 n50；42 pid；主 judge H1 run1，D1 敏感性；NO_CONTEXT N/A，ORACLE2 构造 cov=1 单列；无 p/CI/bootstrap；confirmatory_supported=0）。
- 蕴含（228 行=3 臂×76 query-bank）：all@5⇒docrep@5 支持 80/反例 0；all@5⇒cand_all@100 支持 80/反例 0；any@5=0⇒all@5=0 支持 27/反例 0（定义/结构恒真，仅码检；含 _H 臂 stats 审计为 0/380）。
- all@5×score2（H1 run1，BASE/RERANK/FUSE 合并）：P2R-21 cov1 27/0、cov0 20/25；P2R-23C cov1 9/3（HQ36 三臂）、cov0 5/7；P2R-25 cov1 8/0、cov0 6/16；H1 合计 cov1 44/3、cov0 31/48（126 行）；D1 合计 cov1 47/0、cov0 37/42。ORACLE2（cov=1 构造）H1 score2/<2：21/3（HQ04,HQ14,HQ24）、7/1（HQ38）、8/2（C010,C011）合计 36/6；D1 35/7。NO_CONTEXT score2 H1 0/0/1、D1 3/0/0。
- title-only docrep（六 bank）：docrep/notitle/仅 title-only 满足：P2R13 BASE18/18/0 R23/21/2 F22/20/2；P2R16 6/6/0,8/7/1,8/8/0；P2R24 5/4/1,8/8/0,9/9/0；P2R27 9/8/1,11/11/0,11/10/1；P2R28 11/11/0,13/12/1,13/13/0；P2R31 6/6/0,9/8/1,8/8/0（BASE 2/76、RERANK 5/76、FUSE 3/76 仅靠标题满足）。
- 六 bank 方向（n=6 bank，不推断）：RERANK−BASE all@5 4升/1平/1降（+5,+2,+2,+1,−1,0），all@10 4/1/1；FUSE−BASE all@5 3/3/0（+4,+1,+3,0,0,0），all@10 4/1/1；FUSE−RERANK all@5 2/1/3，all@10 3/1/2。
- 结论边界：all@5 非 judge score2 必要/充分（本样本反例）；docrep 可被 title-only 满足；六 bank 非随机/顺序探索/重叠/小 n，不可称稳健/一致/复现/确认；所有结论探索性；`confirmatory_supported=0`。


## 59. 追记：P2R-33 本地 Qwen2.5-3B-Instruct 第三家族粗判探针（post-hoc；2026-12-30）
- 预注册 `p2r33_prereg.md`（local_qwen3b_third_family_coarse_judge_probe；本地 Qwen2.5-3B-Instruct snapshot aa8e7253… fp16 非量化/贪心/max_new=4/单数字 prompt；三数据集 P2R-21 120、P2R-23C 40、P2R-25 50 共 210 项；prompt 取各 judge prompt 原 item/context 顺序；token min297/median770/max1016；解析 ^[012]$；可解析率分集及总≥90%；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：210/210 可解析（100%；raw 0/1/2：P2R21 16/84/20、P2R23C 7/26/7、P2R25 10/32/8）；单次 fp16 67.3s；源码 hash 校验。
- 一致性（exact/QWK 二次）：Qwen vs D1 P2R21 61/120=50.83%（.4138）、P2R23C 22/40=55.0%（.5116）、P2R25 25/50=50.0%（.5240）；Qwen vs H1 62/120=51.67%（.4406）、24/40=60.0%（.5366）、30/50=60.0%（.5418）；D1 vs H1 109/120=90.83%（.875）、36/40=90.0%（.9042）、44/50=88.0%（.8859）；Qwen marg 16/84/20、7/26/7、10/32/8 高度集中于 1。
- Qwen 臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：P2R21 0/6/5/6/3；P2R23C 0/2/2/1/2；P2R25 0/1/3/2/2（ORACLE2 在 P2R21 仅 3/24，与 D1/H1 21/24、20/24 方向相反）；配对转移见 results。
- 边界：Qwen 3B 弱、单数字粗分与 8 字段强 judge 格式/粒度不同、单次贪心无重测、非 human；与 P2R-32 同 42 pid/210 项不 pool；不能作为两强 judge 的替代/人类锚；不称验证/确认/复现/泛化/accuracy/因果/一致；`confirmatory_supported=0`。


## 60. 追记：P2R-34 剔除 title-only chunks 重建 body-only 检索索引的配对消融（post-hoc；2026-12-30）
- 预注册 `p2r34_prereg.md`（title_only_chunk_exclusion_retrieval_ablation；五 bank P2R-13 n24/P2R-16 n8/P2R-24 n10/P2R-27 n12（旧 DB 1241：title 253/body 988）/P2R-28 n13（新 DB 760：title 141/body 619），共 67 query-bank；金标 acceptable∩title=0；冻结臂 BASE/RERANK/FUSE vs body-only 重建臂 BASE_nf(dense+BM25_body重算IDF RRF)/RERANK_nf(body输入)/FUSE_nf(RRF60)；正控全 chunks：BASE ID 全等、RERANK 排序全等+全100分数 maxdiff=0.0、FUSE 全等（P2R13 FUSE 比 top5/10）；乱序 maxdiff≤2.68e-6；token max 255；无 p/CI/bootstrap；confirmatory_supported=0）。
- 结果（五 bank all@5/all@10，frozen→nf）：P2R13 BASE 6/16→8/17、RERANK 11/18→12/18、FUSE 10/18→11/19；P2R16 3/6→4/6、5/7→5/7、4/8→4/8；P2R24 1/5→2/5、3/5→4/5、4/6→3/6；P2R27 3/7→3/8、4/8→6/8、3/7→3/7；P2R28 3/11→4/12、2/6→2/6、3/10→4/10。
- 配对（frozen→nf all@5；improved/same/worse）：P2R13 BASE 2/22/0（HQ06,HQ09）、RERANK 1/23/0（HQ02）、FUSE 1/23/0（HQ18）；P2R16 BASE 1/7/0（HQ39）、RERANK 0/8/0、FUSE 0/8/0；P2R24 BASE 1/9/0（C014）、RERANK 1/9/0（C015）、FUSE 0/9/1（C004 降）；P2R27 BASE 0/12/0、RERANK 2/10/0（C009,C016）、FUSE 0/12/0；P2R28 BASE 1/12/0（C020）、RERANK 0/13/0、FUSE 1/12/0（C020）。all@10 见 results。
- bank 级（n=5 bank，不推断）：BASE→BASE_nf all@5 4升/1平/0降（+2,+1,+1,0,+1）、all@10 3/2/0；RERANK→RERANK_nf all@5 3/2/0（+1,0,+1,+2,0）、all@10 0/5/0；FUSE→FUSE_nf all@5 2/2/1（+1,0,−1,0,+1）、all@10 1/4/0。nf 臂 title_top5 恒 0；docrep 自动 non-title（如 P2R13 RERANK 23→21、P2R28 RERANK 13→12）。
- 订正：P2R-32 报告中 RERANK 仅靠 title-only 满足 docrep 的行数由 3/76 订正为 **5/76**（BASE 2/76、FUSE 3/76 不变；P2R32 报告/账本/审计已改）。
- 边界：post-hoc；五 bank 旧 DB 4 同库重叠、新 DB 1 库；不独立/不 pool；n=8–24；BM25 body 重算 IDF；dense/reranker 文本约定不变；只描述差异；不称修复/提升/验证/确认/泛化/准确率/因果/稳健；`confirmatory_supported=0`。


## 61. 追记：P2R-35 新快照 body-only 索引检验 → authoring 阶段 Stop（2026-12-30）
- 预注册 `p2r35_prereg.md`（new_snapshot_bodyonly_index_check；5类 start=120/160 两页 max40=400 raw；每页 40、同类页间无重复；旧池 1436 ids/1438 titles/1441 fps（含 P2R-28/31 全部 raw）；400→dup 28→old_id 39→333→盐 `p2r35-20261230` 截 150（类目 39/34/32/30/15；published 12-15…28）；新 DB 767 chunks；20 对 cos .840–.896；DeepSeek 作者 5/5 首过；确定性 gate 含 title-only quote 检查；<8 eligible → Stop；无 p/CI/bootstrap；confirmatory_supported=0）。
- 结果：确定性 gate usable **3/20**（P2R35C007,C008,C016；其余 17 对作者判无共同评价维度/可验证关系）；deterministic excluded 0；eligible 不足 8 → 按预注册 **Stop**，不运行 audit/翻译/检索，不产出 two-index 结果；保留 `p2r35_author_answers.json`、`p2r35_deterministic_gate.json`、`rag_p2r35_corpus_bge.db`、`p2r35_stop_report.md`。
- 诊断：更深分页（12-15…28）的候选对按存储 bge-small-zh-v1.5 余弦仍 0.840–0.896，但 LLM 作者判 17/20 无真实可比关系 ⇒ 该余弦配对算法在深层页的精确率低；P2R-34 的 body-only 索引方向在本新快照未获检验。
- 边界：Stop 不翻案；不能称 body-only 方向在新快照成立或失败；不补题/不重挑配对；后续若继续须先改进配对构建并新预注册。


## 62. 追记：P2R-36 全新快照 + 关系预筛配对 → 检索前不变量失败 Stop（2026-12-30）
- 预注册 `p2r36_prereg.md`（new_snapshot_bodyonly_index_check；采用审计意见，**不复用 P2R-35 同快照重挑**；fresh pages 200/240 5 类 400 raw；每页40/同类页间无重；旧池 1769 ids/1771 titles/1774 fps（含 P2R-28/31/35 全部 raw）；400→dup21→old_id42→337→盐截150（类目 39/33/32/32/14；published 12-10…27）；新 DB rag_p2r36_corpus_bge.db 765 chunks；40 候选对 cos .815–.880；DeepSeek 关系预筛 6 批×7（含 CTRL_POS/CTRL_NEG）→ related=yes 9/40，controls True/False 符合；全部 9 对作者 DeepSeek 3 批 4/4/1；gate pass 8（C008 answer_label excluded）、unusable0；clean audit 2 批 8/8 PASS；quote 0 命中 0、multi 3 units（C003-B,C007-A,C009-A）→ eligible 8；翻译 8/8 QA 过；检索前不变量 MiniLM≤256 等）。
- **Stop**：检索前 MiniLM token 检查 765 chunks 中 2 个 >256（DB 1-based id 757=262、758=260，max 262）→ 按预注册不变量 Stop；不运行检索、无 full vs body-only 结果、不截断/不改阈值/不补样。
- 诊断：本快照/配对构建（关系预筛）在 authoring/audit/翻译阶段全过（9 related→8 eligible），但 P2R-9B 切块（500 字符）与 MiniLM 256 token 上限在英文长词/标题下会偶发越界（2/765）；此前 P2R-28/31 未越界是运气/文本分布；未来若用 MiniLM 256 需把 token 上限写进语料构建/切块 gate 或显式约定截断。
- 边界：Stop 不翻案；P2R-34 body-only 方向未在新快照检验；不称确认/验证/前瞻/泛化；`confirmatory_supported=0`。


## 63. 追记：P2R-37 body-only 索引检验扩至 P2R-31 新快照 bank（n=9；post-hoc；2026-12-30）
- 预注册 `p2r37_prereg.md`（bodyonly_index_extension_p2r31；P2R-31 bank n=9/18 units，DB rag_p2r31_corpus_bge.db 744 chunks：title139/body605，MiniLM token max230≤256，gold acceptable∩title=0；从零重建 full（BASE/RERANK/FUSE）与 body-only（BASE_nf/RERANK_nf/FUSE_nf，BM25 body IDF）；正控仅比冻结 p2r31_results rows top5/top10 IDs（逐 query 三臂全同，未存 full-100 raw/分数，称“仅 top5/10 逐条相同、非等价/复现”）；reranker token max237、乱序 maxdiff 1.61e-6、候选100；无 p/CI/bootstrap；confirmatory_supported=0）。（preflight/manifest_pre 于运行后补录，源哈希未变；prereg 先行。）
- 结果（n=9）：BASE all@5/10 5/7、BASE_nf 6/7；RERANK 5/9、RERANK_nf 4/9；FUSE 5/8、FUSE_nf 6/8；micro 77.78/83.33/66.67/66.67/77.78/83.33；any 9/9/7/8/9/9；docrep 6/7/9/8/8/9；cand_all 9；title@5 nf 全 0（top10 亦 0）。
- 配对 all@5（full→nf）：BASE 1/8/0（C013 升）；RERANK 0/8/1（C005 降）；FUSE 1/8/0（C002 升）；all@10 三对均 0/9/0。
- 六 bank 并列（P2R-34 五 + P2R-37；不 pool）：BASE_nf−BASE all@5 +2,+1,+1,0,+1,+1（5升/1平/0降）；RERANK_nf−RERANK +1,0,+1,+2,0,−1（3/2/1）；FUSE_nf−FUSE +1,0,−1,0,+1,+1（3/2/1）；all@10 BASE 3/3/0、RERANK 0/6/0、FUSE 1/5/0。
- 边界：P2R-31 为第六 bank 首次使 RERANK_nf all@5 出现 −1 → “body-only 对 RERANK 不降”在六 bank 不成立；六 bank post-hoc/旧4同库+新2/不独立/n8–24；不称修复/提升/验证/确认/泛化/复现/等价；`confirmatory_supported=0`。


## 64. 追记：P2R-38 claims/definitions closure audit（无新调用；post-hoc；2026-12-30）
- 无新模型/检索调用；`p2r38_claims_audit.py` 对 P2R-17C/18B/19/20/21/22/23C/24/25/26/27/28/29/30/31/32/33/34/35/36/37 的 **96 条**关键数字从结果 JSON summary 字段逐项比对期望值：**mismatch 0**（独立审计指出仅内部自洽、未从 rows 重算全部/未比报告正文，已在报告披露；P2R-24 3 条为审计后补入）。
- 定义闭合：N/units/all@5/micro/any/docrep/candidate_all 定义；三条逻辑蕴含 0 反例（80/80/27 支持）；all@5 对 LLM-judge score2 双侧有反例（H1 cov1<2 3/94、cov0 score2 31/79；ORACLE2 cov1 36/42、6/42<2）；docrep 可仅由 title-only 满足（BASE 2/76、RERANK 5/76、FUSE 3/76；已订正）；score2 为 context-aware rubric 分数非 accuracy。
- 六 bank 证据并列不 pool：RERANK−BASE all@5 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3；body-only 六 bank（P2R-34/37）BASE_nf all@5 5/1/0、RERANK_nf 3/2/1、FUSE_nf 3/2/1；RERANK_H all@10 差 +3,0,+2,+2,+3,0；Qwen3B 第三探针 exact 50–60%/QWK 0.41–0.54。
- 停止/下一步硬条件：停止在 ≤24 题/同 corpus/同 author-gate-judge 家族追加小 bank、换快照、重挑配对或换指标；若要继续需新预注册多快照大规模 + 独立 author/gate/judge 或 human 锚 + 盲评 + 冻结数据/指标/分母/token gate；本文件仅探索性限制总结，不称可交付收束/负结果；`confirmatory_supported=0`。
