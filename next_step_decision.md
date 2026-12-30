# Round 2 决策：reranker 对照与下一步

日期：2026-12-23。对象：`rag_500_bge.db`（500 字 chunk、BGE-small-zh-v1.5、BM25+RRF top50、rerank depth 50），28 条原始 + 28 条改写（同事实）。

## 结果（pilot；只描述这 28×2 条）

| 查询集 | reranker | doc_hit@5 | evidence@5 * | chunk_hit@5 | MRR@10 | 单 query CPU rerank |
|---|---|---:|---:|---:|---:|---:|
| 原始 28 | mmarco | 96.43 | 89.29 | 85.71 | 0.8196 | ~1.59 s |
| 原始 28 | BGE-reranker-base | 96.43 | **96.43** | **89.29** | 0.8155 | ~4.52 s |
| 改写 28 | mmarco | 96.43 | 89.29 | 85.71 | 0.8408 | ~1.54 s |
| 改写 28 | BGE-reranker-base | 96.43 | **92.86** | 85.71 | **0.8512** | ~4.57 s |

\* 定义按 `definitions_audit.md`：`evidence@5` 实际是 `keyword_in_top5@5`，不是标准 evidence recall，也不是 answer accuracy。

逐条变化：
- 原始：BGE 修好 q02、q28；q16 两个 reranker 都没修好；q26 是 candidate miss（gold chunk 不在 top50）。
- 改写：BGE 修好 q28；q08/q16 仍 miss（mmarco 也 miss q08/q16/q28）。
- BGE 的 `evidence@5` 提高 1–2 条查询，但延迟约 2.8–3.0×；MRR 原始略降（0.8196→0.8155），改写略升（0.8408→0.8512）。

## 追加验证：22 条新事实查询（同语料）

详见 `results_new22.md`。mmarco vs BGE：doc_hit@5 100 vs 95.45、keyword_in_top5@5 95.45 vs 95.45、chunk_hit@5 86.36 vs 95.45、MRR 0.725 vs 0.817；BGE latency 约 3.3×。结论：BGE 有 mixed 信号，仍不能冻结；继续扩真正盲测再定。

## 追加对照：BM25+rerank / dense+rerank（原始 28，mmarco）

- BM25+rerank：doc_hit@5 92.86、keyword_in_top5@5 82.14、chunk_hit@5 78.57、MRR 0.768。
- dense+rerank：doc_hit@5 82.14、keyword_in_top5@5 75.0、chunk_hit@5 67.86、MRR 0.724。
- hybrid+rerank：doc_hit@5 96.43、keyword_in_top5@5 89.29、chunk_hit@5 85.71、MRR 0.820。

⇒ 在这 28 条上，hybrid 不只是“多此一举”；但仍是 28 条 pilot，不能外推。

## 决策

1. **不在 28 条上继续调 reranker，也不把 BGE 冻结为“已证明更好”**。
   - 提升幅度只有 1–2 条 query（28 条中 1 条=3.57pp）；CI 宽；
   - 延迟 2.8–3×；
   - q16 两个 reranker 都没修好；q26 是候选问题，不是 reranker 问题；
   - 28 条原始与 28 条改写共享事实，不是独立样本。
2. **当前检索配置冻结为 pilot 基线**：500 字 chunk + BGE-small(-zh) + BM25 + RRF(k=60) + mmarco reranker；BGE-reranker-base 作为下一轮候选，不在当前 pilot 上定生死。
3. **下一步不是继续在 28 条上调参，而是扩独立样本**：
   - 文档 300–500 篇（分层：类型/长度/表格/重复）；
   - 查询 100–300 条，含 20–30% 低词面/改写、10–20% 不可答，多 gold doc/chunk/span，双人标注或人工复核；锁定 dev/blind；
   - 在 blind 上比较两个最终候选（mmarco vs BGE-reranker-base）；
   - 加 LLM generator + 引用 + 拒答，单独评 answer/citation/faithfulness；
   - 任何指标按 `definitions_audit.md` 命名，避免 recall/accuracy 滥用。
4. **先修标签/评估问题再扩大**：
   - 以 `definitions_audit.md` 为准：`doc_hit` 是 dedup doc hit，`evidence` 是 keyword containment，`answer accuracy` 尚未测；
   - 试点集 `queries_v2.jsonl` 的 dev/test 字段未使用，不能当测试结论；扩样时重建真正 blind。
5. **q16/q26 留作后续诊断**：
   - q16：section-level table chunk，reranker 没选；可能加 section metadata/标题权重/中文 reranker 大模型，但需要独立样本验证；
   - q26：candidate miss，需改 chunking/检索，换 reranker 没用。

## 现在能说的

- 在 28 条 pilot 上，BGE reranker 把 `keyword_in_top5@5` 从 89.29% 提到 96.43%（原始）/92.86%（改写），但 CPU 延迟约 3×，且只有 1–2 条差异；**只能记为 pilot candidate，不能声称显著更优或冻结**。
- 500 字 chunk + BGE-small 的 dense + hybrid+rerank 是目前这批数据上较好的组合，但仍需 blind 扩样确认。

## 现在不能说的

- 不能说“BGE reranker 一定比 mmarco 好/差”；
- 不能说“标准 recall/accuracy 提升”；
- 不能把这个结果外推到 100+ 查询或全量 docs；
- 不能把 q02/q16/q28 的修复当成系统性结论（只有 1–2 条）。


## 追加：77 篇扩样 pilot

见 `results_expanded.md`：原 28 条在 77 篇上略降（hybrid+rerank doc_hit@5 96.43→92.86、chunk_hit 85.71→82.14、MRR 0.820→0.801），22 条新文档查询上 hybrid+rerank keyword_in_top5 86.36、chunk_hit 77.27。仍为小 pilot，不能外推；下一步继续扩到 100–300 条独立查询 + 300–500 篇 + LLM generator。


## 顾问对扩样的意见（advisor_reply_rag_expand.md）

- 77 篇扩样结果只能说明“加 distractors 后旧查询没崩、rerank 对代理指标有方向性帮助、chunk 定位是瓶颈”；不能说明扩样有效、不能说明新 22 条更优。
- 下一步排序：P0 修标签/切块/定义 → P1 独立盲测（100–150 base queries）→ P2 answer eval 校准 → P3 才扩到 300–500 篇。
- 当前标签/切块未稳，不建议直接扩到 300–500 篇 + LLM generator。详见 `annotation_protocol.md`。

## P0 执行更新（2026-12-23 晚）

已按 `advisor_reply_rag_expand.md` 先修标签/切块/定义，而不是扩到 300–500 篇：
- 修正 chunk id 0-based 对齐（`queries_annotated.jsonl` per-corpus `acceptable_chunks`；`eval_annotations.py` / `paired_comparisons.md`）。
- chunk 构建器 `MIN_CHARS=10` 且跳过纯标题 chunk：55 篇 `rag_500_bge_v2.db` 5813 chunks，77 篇 `rag_expanded_bge_v2.db` 7317 chunks；x21 短节恢复可评。
- `evidence_span_hit@5` 为主检索指标；旧 `evidence_hit` 改名 `keyword_in_topk`；`doc_hit` 说明为完整 top-50 chunk 去重文档排名，非标准 recall。
- v2 结果见 `p0_chunk_fix_report.md`；仍缺双人标注/κ、独立盲测、answer eval、overlap 消融（300/500/800 已跑但 800 截断混淆，见 `chunk_sensitivity.md`）。

## 顾问复核与下一步（advisor_reply_rag_next.md，2026-12-23 晚）

- 排序：P0 指标冻结（`metric_registry.md`）→ P1 overlap 0 vs 100 → P2 answer rubric/gold 设计 → P3 同作者新 query（非盲，仅标 author-authored nonblind）→ P4 LLM synthetic（仅压力测试）→ 需要独立盲测/人类 κ 的主张停止，不得伪造。
- 已执行 P0 命名冻结与 P1 overlap 消融（`overlap_ablation.md`）：rerank orig28 ov100=ov0=85.71%；para28 85.71→82.14（−3.57pp，CI 含 0）；BM25/RRF 的 orig28 在 ov0 降 7.14/10.71pp。overlap=0 无可测收益；top5 重复槽位约 42–49%，已同时报 unique docs/gold slots。停止继续扫 overlap 网格。
- 仍不可完成：双人 κ、独立盲测；下一步若继续，先做小规模 answer rubric/gold 设计（20–30 条可答/不可答/多证据子集），无 generator 就停在 rubric，不用 LLM 自动分当 ground truth。

## 顾问代写 synthetic 小集（12 条，2026-12-23 深夜）

- 已按用户“需要人工的交给顾问”让顾问从 12 段匿名源文本写 query/gold_answer/quote（`advisor_reply_rag_synth_queries.md`），校验 12/12 通过（11 exact + 1 空白折叠）。
- 结果：`gold_doc_quote_chunk_hit@5` dense 75.00%、BM25 100%、hybrid_rrf 91.67%、hybrid_rerank 100%；天花板效应，n=12、类型偏 rule、LLM 非人类盲测；不能区分 BM25/rerank，不能当 answer accuracy，也停止在这 12 条上调参。详见 `advisor_synth_queries_report.md`。

## Multi-evidence synthetic 小集（8 条，2026-12-23 深夜第二轮）

- 按查资料（Recall Is Not Completeness）与顾问意见，新增 `evidence_recall@5` / `all_evidence_completeness@5` / `any_evidence_hit@5` 三层定义；顾问从 8 对匿名源文本写并列双问 + 双 quote；第一版含 P01_A 段标签已退回重写。
- 结果：`all_completeness@5` dense 0%、BM25 50%、hybrid_rrf 0%、hybrid_rerank 0%；`evidence_recall@5` 12.5/68.75/37.5/31.25%；top-50 候选 completeness 为 dense 0/BM25 62.5/RRF 62.5/rerank 62.5%，hybrid/rerank 瓶颈在 top-5 排序保留。BM25 vs rerank all-completeness@5 −50pp（CI [−87.5,−12.5]，p=.125，BH q=.25），n=8 不显著。
- 关键限制：并列双问≠multi-hop；LLM 自出自标循环；n=8；无 generator/不可答集。停止在这 8 条上调参；下一步若继续应先固定 generator/rubric 与人工/独立校准，或改用受控负查询构造。

## E0 + 受控扩样第一批（2026-12-24）

- 按顾问排序 E0 > B > A：先冻结 `evidence_units.jsonl`（28 units；AND/单证据；human_certified=false），并订正 multi8 top50 与 top5 混读：top50 all-completeness BM25/RRF/rerank 各 62.5%，top5 分别 50/0/0%，dense 0/0（hybrid/rerank 瓶颈在 top-5 排序保留）。
- 扩第一批：paraphrase12（原 single12 改写）使所有方法下降（rerank 75%、RRF 66.67%、BM25 58.33%、dense 41.67%；相对原 single12 不显著），无新增命中；designed-negative12 中 3 条因 altered_detail 在语料出现剔除，9 条有效，altered_detail_in_top5=0% 仅诊断，无 abstention。
- 结论：synthetic 原单证据天花板被词面重合抬高；n=12/9 仍太小，不据此定优。下一步若要扩，按顾问先扩 AND 层（8→40）再考虑 distractor-only 77→154 corpus；不跨层 pool，不把 LLM 当 human。

## AND 层扩到 21 + BGE vs mmarco（2026-12-24）

- 顾问从剩余 26 文档写 13 对双源 query（13/13 quote exact），合并 = 21 条 AND（42 units）；`all_required_units@5`（77篇）mmarco：dense 0、BM25 66.67、RRF 19.05、mmarco 0%；top50 候选除 dense 14.29% 外均为 80.95% ⇒ mmarco 失败在 top5 排序保留。
- 同候选池 BGE-reranker-base：all@5 71.43%、recall@5 83.33%；相对 mmarco all +71.43pp（CI [+52.38,+90.48]，p=.0001），相对 BM25 +4.76pp（p=1.0，不显著）。BGE 优势局限在此 synthetic 并列双源 AND 层；不能外推到真实 query/单证据；未扩 corpus。
- 下一步（若继续扩）：按顾问需扩 corpus 时做 paired 77 vs 154 distractor-only；或为 AND 层补多轮/更多单位与 generator/answer rubric 校准；不得跨层 pool。

## Distractor-only 77→154（2026-12-24）

- 顾问条件接受后完成：154 docs / 8509 chunks（+16.3% chunks；新 77 篇 ≤50KB quote-free，中位 15 chunks；不是 chunk-matched）。旧 7317 chunk 的 id/doc/heading/text/embedding 逐字节一致（修复初始 embedding FP 差并复核）；新 chunk quote 泄漏 0。
- Paired 77 vs154：orig28 rerank 82.14 持平；advisor12 全持平；paraphrase12 RRF −16.67pp/BM25 −8.33pp；multi21 BM25 66.67→57.14、RRF 19.05→9.52、rerank 0→0；multi21 rerank unit recall 40.48→38.10%。所有 p≥0.5、BH q=1.0、CI 含 0，判 inconclusive，不称稳健/等价；不继续扩 154→308，若继续需预注册 chunk-matched 臂与 equivalence margin。
- 同时保留上一轮 BGE vs mmarco 发现：multi21 AND 上 BGE all@5 71.43% vs mmarco 0%（p=.0001），但仍在 synthetic 层。

## Chunk-targeted distractor 臂（2026-12-24）

- 经顾问条件接受完成 77→467 docs / 14669 chunks（+100.5% chunks；seed 20261227，390 新文档/7352 chunks，≤500 chunks/doc cap 排 11 篇/22253 chunks；旧 7317 chunks+embedding 逐字节一致；新 quote 泄漏 0）。
- 结果：orig28 rerank 82.14→71.43（−10.71pp CI[−21.43,0]）、RRF −14.29 CI[−28.57,−3.57]（McNemar p=.125）；multi21 BM25 −14.29、RRF −9.52；multi21 rerank unit recall 40.48→35.71（−4.76 CI[−11.9,0]）；top5 overlap 0.35–0.74；新 distractor 占 top5 槽位 1–2.67。p≥.125、BH q=1.0；±10pp 等价判据未过 → inconclusive；禁止写“稳健/等价/显著下降”。停止继续堆 corpus；若继续按顾问需预注册 δ、多 seed、语义近重复审计与 candidate oracle recall。

## AND 扩到 39 + BGE/mmarco 复核；equiv bug 修复（2026-12-24）

- 修复 chunkmatched 等价旗标：discordant=0 时 bootstrap CI [0,0] 退化不能判等价；改用 exact 上界 1−0.05^(1/n)（12→22.1pp、21→13.3pp、28→10.1pp）全 False；报告已更新。
- AND 扩到 39（+18 对；36 doc slots 全复用不同 chunks；18/18 exact；quote A 41–149/B 26–122）；77篇结果 all@5：BM25 64.1、RRF 28.2、mmarco 5.1、BGE 71.8、dense 2.6；BGE vs mmarco +66.67pp CI[+51.28,+82.05] 26/0 p<1e-7；BGE vs BM25 +7.69pp p=.375；mmarco vs RRF −23.08 p=.0117。
- 限制：39=21 old+18 reused-doc fresh chunks，非独立重复；synthetic/非人类盲测/非 multi-hop；无 generator/answer accuracy；停止外推。下一步若继续：优先 answer rubric/gold + generator/judge 校准（需独立模型/人工），或对 multi39 做同 first-stage 的 reranker 诊断；不再堆 synthetic query/corpus。

## 受控 suite v2（single24/para24/neg19，2026-12-24）

- 顾问一次生成 12 组 single+para+neg（12/12 quote exact；T04/T10 negative 因 altered_detail 出现剔除），合并得 single24/para24/neg19；受控 suite 约 106 条（加 AND39），非独立样本池。
- 结果：Single24 hit@5 dense54.17/BM2591.67/RRF87.5/rerank100%；Paraphrase24 全线下降（rerank 100→79.17、BM2591.67→70.83、RRF87.5→70.83、dense54.17→33.33；diff −16.7~−20.8pp，n=24，p=.0625–.219）；Neg19 altered_in_top5=0%仅诊断，无 abstention。
- 停止扩同分布 synthetic。下一步按顾问：answer rubric/gold + generator/judge 校准（需独立 judge/人工）或诊断分析；不再堆 synthetic/corpus。

## Answer/citation pilot（2026-12-24）

- 8 条 multi M01–M08 ×2 arms（oracle required chunks vs BGE top5），固定 advisor generator prompt（未见 gold）；机械评估：oracle cites_all_units 100%、abstain 0；retrieved context_all_evidence 50%、abstain 25%（M04/M05）、cites_all_units 50%、unit_citation_recall 68.75%、gold citation precision 72.92%、invalid citations 0。
- M02/M03 在缺证据上下文下仍生成看似完整但与 gold 不符的答案（M02 计算面/N3 b=0 vs gold top-3/by_gate 空；M03 12/12 vs gold ≥11/12），证明 citation ∈ context ≠ answer correct。
- 定义限制：无独立 judge/人工校准 ⇒ answer accuracy/faithfulness/citation correctness 仍 not measured；abstain 不是拒答准确率；不再用同一 LLM 自评当 accuracy。下一步若继续需独立模型 judge + 30–50 条人工盲评 κ≥0.8；当前只能停在 citation/abstain diagnostic。

## 独立 judge 可用性复核（2026-12-24）

- Kimi/Qwen 网页均不可用（Kimi logged_out、Qwen 跳登录）；Qwen API 401、Kimi API key 未配置 → 无独立 judge，answer accuracy/faithfulness/citation correctness 仍 not measured；未生成 judge 分数。
- 更新 `evidence_unit_protocol.md`/`metric_registry.md` 到 multi39/90 units；`evidence_units_eval.md` 重算 canonical unit 指标并加入 BGE 对照（multi39：BM25 64.10、mmarco 5.13、BGE 71.79 all@5）。
- 下一步若继续 answer eval：需用户登录可用的独立模型（或提供可用其他 provider key）再做 30–50 条人工/独立校准；否则仅做检索/引用机械诊断，不宣称准确率。

## WorkBuddy 独立 LLM judge（2026-12-24）

- 按用户指定用 WorkBuddy Hy4 flash 完成 16 条盲评（`answer_judge_wb_results.md/json`）：oracle vs retrieved correctness 2.75 vs 2.38，faithfulness 2.00 vs1.88，citation 2.00 vs1.75；contexts insufficient 0% vs 50%。M02/M03 retrieved correctness=1；M04 retrieved 被给3但缺A侧，暴露 rubric 歧义。
- 仍为 uncalibrated LLM judge（非人类/无 human κ），n=8；不能称 answer accuracy；需修订 rubric（上下文不足时 correctness 以 gold 全量必需事实为准）并做人工/独立校准。

## MiniMax-M4 双 judge 对照（2026-12-24）

- WorkBuddy 切 MiniMax-M4 重跑 16 条盲评：correctness oracle 2.75/retrieved 2.12（Hy4 2.75/2.38），faithfulness 2/1.88（两 judge 同），citation retrieved 1.88（Hy4 1.75）；双 judge correctness QWK .752、faithfulness 16/16、citation 15/16、abstain 15/16。
- 主瓶颈是 rubric/评分基准未冻结 + 缺人类校准（J03 M04、J05 M03 等分歧），不是继续扩检索；修订版 rubric 已写入 answer_eval_rubric.md §6；在人工 30–50 条 κ≥0.8 前不称 answer accuracy，只叫 LLM-judge synthetic diagnostic。停止以调 judge/检索刷准确率。

## Judge v2 双 LLM judge（2026-12-24）

- 修订 human-perspective rubric 后，MiniMax-M4 与 DeepSeek advisor 在 16 条盲评上：correctness 13/16、QWK .895；faithfulness 16/16；citation 16/16；context_sufficiency 16/16；abstain_appropriate 16/16。oracle vs retrieved correctness：MiniMax 2.38/1.75、DeepSeek 2.75/1.75；context insufficient 0/50%。
- 旧口径歧义（M04 correctness 3 vs2、M03 abstain）已被 v2 消除；仅 3 条 oracle 次要限定严格度差异。
- 结论：可用修订版 rubric + MiniMax-M4 作主 judge、DeepSeek 作 sanity check 扩 answer eval；仍标 LLM-only、无 human κ；DeepSeek self-family 风险须注明；stop 调 judge，不再等人工。


## 三 judge v2 更正（2026-12-24）

- 用户订正：13 分钟前 WorkBuddy 实际为 Hy4 flash；已将原 v2 文件改名 `answer_judge_hy4_v2_*`，并核对 MiniMax-M4 后重跑 `answer_judge_minimax_v2_*`。三 judge：MiniMax vs DeepSeek correctness 15/16 QWK .967；Hy4 vs DeepSeek 13/16 .895；Hy4 vs MiniMax 12/16 .864；context/abstain 16/16 一致。
- 结论：修订 rubric + 三 judge 一致性可支持后续 LLM-only answer eval；仍无 human κ、DeepSeek self-family 风险、n=8/arm；不改写成 human-calibrated accuracy。

## Answer pilot 扩展 Q01–Q08（2026-12-24）

- 机械：oracle/retrieved context_all 100/87.5%、abstain 0/12.5%、cites_all 100/62.5%、unit recall 100/81.25%、precision 100/83.33%。
- Judge：MiniMax oracle2.75/ret2.50；DeepSeek oracle2.62/ret2.25；faithfulness/citation 2/2；context_insufficient 0/12.5%；abstain 100/100%；judge correctness QWK .755、其它 16/16 一致。
- 与 M 组对照：context 覆盖 50%→ret 1.88/1.75；87.5%→2.50/2.25；oracle ~2.6–2.75 ⇒ 主瓶颈仍是检索覆盖，不是生成器；保持 MiniMax-M4 主 judge + DeepSeek sanity；不写 human-calibrated accuracy。

## Coverage-aware rerank 诊断（2026-12-24）

- qcover0.5：BGE baseline71.79→74.36（+2.56，1/0，p=1）；mmarco5.13→25.64（+20.51，8/0）但 mmarco+qcover 仍远低于 BGE baseline71.79；oracle@50=82.05、random5=0.69；α=0/0.5/1 曲线 61.54/74.36/71.79（BGE），mmarco α 单调 61.54→5.13。
- 单证据/改写：qcover 对 BGE rerank 无伤害（single24 100=100、para24 79.17=79.17），对 dense/RRF 有小幅正向但不显著。
- 按顾问：post-hoc 诊断，不是创新方法；BGE 仍最强 baseline；不调 α、不接生成器；若继续需独立 multi-evidence held-out 集与预注册。

## Query decomposition（2026-12-24，探索性）

- 预注册 primary round-robin 在 multi39 上 32/39（82.05%）vs baseline 28/39（71.79%），+5/-1、exact p=0.2188、CI[0,23.08]；matched B=100 baseline 28/39；union top50 oracle 35/39（89.74%）。
- 预注册停止条件 #4 触发（净 discordant 4<6）：只能报探索性趋势，不能称显著/确认性突破；secondary「union→原 query rerank」仅 29/39（post-hoc），不采用。
- sanity single24/para24（decomp k=1/2）：hit@5 逐条无变化（100/100、79.17/79.17）；k=2 12 条未见明显伤害，但 n=24 不证非劣。
- 决策：不替换 BGE top50→top5 默认配置；停止在 multi39 上继续调 merge/prompt；若继续创新，先建独立 held-out multi-evidence 集 + 预注册 + same-k paraphrase/重复查询 placebo；详见 `decomp_report.md`。

## 定义审计 v3（2026-12-24，A 阶段）

- 按顾问 `advisor_reply_rag_def_audit.md` A>B>C>D：先完成定义/标签冻结与全量重算；不改历史 JSONL，v3 文档+sidecar+validator；588/588 unit sets 与 legacy 0 mismatch、schema 0 errors，故既有 key 数值不变（multi39 BGE 71.79/84.62；decomp 82.05/88.46；union 89.74；single 100；para 79.17）。
- 纠正：doc_first_occ 改 B-tagged docrank 定义（B50 92.31 vs B100 89.74 不可优劣比较）；旧 keyword 200/368 outside occurrence 仅诊断；x21 old77 ineligible；single24 12 条 lexical 矛盾 quarantine。
- 未启动 B/新实验；B 仍受独立 author/模型路由锁定 gate；当前不称确认性/answer accuracy。

## B 审查与 C 诊断（2026-12-24）

- B 草案经顾问审查未过 P0（`advisor_reply_rag_b_replication.md`）：不执行 n≈120 同 author 四臂；仅冻结候选源 140 对（`sealed_sources_b.json`），未生成 B query/分解/改写/检索，不称 B 完成/确认。
- 执行顾问预先许可的 C 单一 post-hoc 诊断：`decomp_c_prereg.md` → score_minmax_forced_top1 在 multi39 得 all@5=33/39=84.62%，vs baseline +5/-0 p=.0625、vs primary RR +1/-0 p=1.0；补回 R03，仍缺 Q11/R06 深位；非显著/非确认性，不替换 primary 或默认配置。
- 下一步：若资源允许，按 B P0 修正（文档聚类、独立/盲语义审计、模型锁定）或直接走 D（独立 author/human）；当前不据 C 宣称突破。

## 统计 v3.1 cluster-aware 审计（2026-12-24）

- 按顾问 `advisor_reply_rag_cluster_inference.md`：冻结 `definitions_spec.md` §8 / `metric_registry.md` §5 的 v3.1 统计条款；multi39 39q/52 docs/26 reused/max2，author batch unidentifiable；discordant 独立簇 5/6/1（均<10）。
- C vs baseline +5/-0：exact p=.0625 描述；pigeonhole CI [0.00,34.69]；node CI [0.00,33.33]；LODO 10.53–13.51pp；query CI 仅 unclustered display。primary vs baseline +5/-1 p=.2188 描述，pigeonhole CI [−8.57,34.00]。C vs primary 仅 R03 单例 p=1.0，CI [0,15.15]。
- 订正：撤回“探索性趋势/接近显著”；C 只写方向为正但不确认；机制仅单例线索；历史 JSON 不覆盖（`cluster_aware_v3_1_results.json`）；B/D gate 未变。

## Dependency registry & claims ledger v3.1 冻结（2026-12-24）

- 生成 `dependency_registry_v3_1.json`（全局 fact/doc overlap、multi39 派生父集、paired 非独立、410 字段逐项 tag）与修订 `claims_ledger_v3_1.md`；状态 `frozen_no_confirmatory`、`confirmatory_supported=0`。
- 明确 invalid/retract：BGE 优越性措辞、qcover 显著/创新、decomp 趋势、C 正向/机制、single24/para24 NI、distractor 无效应/稳健、LLM-LLM 质量推断、multi39/multi21 独立 n、orig/para 合并 n；provenance 缺失标 unrecoverable。
- 补 RAG 操作定义与 no-retrieval/oracle-retrieval 消融条件；当前不称完整 RAG 确认；下一新实验属 v4，不以同数据等待 D gate 升级。

## No-retrieval ablation（2026-12-24）
- 新增 N1 parametric / N2 strict-empty（16 multi queries）；结果 N1 16/16 abstain、correctness .25；N2 16/16 abstain、0；oracle 2.562、retrieved 2.125；N1 远低于 oracle/retrieved（描述性），支持 evidence sensitivity 的最低描述，但 n=16、同 family judge、非确认；`status=frozen_no_confirmatory` 不变。
- 更新 rubric §7（空 contexts 的 N/A 规则）与 claims ledger 5；不据此报 answer accuracy/显著/人类；下一步仍须 v4 独立 judge/预注册完整链。

## No-retrieval independent judge（2026-12-24）
- MiniMax-M4 independent-family judge on 64 items: oracle 2.688, retrieved 2.188, N1 .25, N2 0; agreement DeepSeek exact 61/64, QWK .986; direction一致；仍 LLM-LLM/no human/n=16/非显著/非确认，status stays frozen_no_confirmatory。

## Hy4.1 flash 第三 judge（2026-12-24）
- 按用户指定用 Hy4.1 flash（8/8 批标签核验）重评 64 条：oracle2.562、retrieved2.000、N1 .25、N2 0；vs DeepSeek QWK .9901、exact62/64、within1 64/64；vs MiniMax QWK .9762、exact59/64；三 judge 方向一致，无翻盘。
- 仅 LLM-LLM consensus（共享 rubric/输入、无 human κ、n=16），不报显著/accuracy/确认；`frozen_no_confirmatory` 不变；按顾问停止追加 judge，下一步优先人工校准或新建 v4 独立设计。

## Hy4.1 flash generator 四臂复核（2026-12-24）
- 用户指定 WorkBuddy Hy4.1 flash 生成 16 queries×4 arms；机械/DeepSeek盲评：oracle 2.625、retrieved 2.188、N1 .375、N2 0，N1−oracle −2.25（16 worse）、N1−retrieved −1.812（14 worse/2 tie）、retrieved−oracle −.438（2/6/8）；与 DeepSeek-generator 逐query差小；方向描述性保持。
- 仍 LLM-only n=16、无 human κ、跨generator judge 偏置风险；不报 accuracy/显著/确认；status 保持 frozen_no_confirmatory；下一步仍优先人工校准/新 v4 独立设计。

## Gate D v3.2 human-perspective rubric（2026-12-24）
- 按用户/顾问：人工不再唯一前置；写 `answer_eval_rubric_v3_2.md` 操作化 human-perspective，paired 复评 64 items：Hy4.1 flash (WorkBuddy, 用户指定) old vs v3.2 mean 1.203=1.203、QWK .9898、exact62/64、within1 64/64；DeepSeek secondary QWK .9860；五组 judge/rubric rank 全一致 oracle>retrieved>N1>N2，无 rank flip。
- Gate D 结论 limited（v3.2 独立 family 1；旧 rubric 2；均<3）；无 human κ；仍 `frozen_no_confirmatory`/`confirmatory_supported=0`；不报 human-calibrated/accuracy/显著/确认。下一步若继续需补至少第三独立 family judge 或新建 v4 预注册方法；不得靠再换 rubric 追更好看结果。

## P1 新 item 检索测试（2026-12-24）
- 140→120 valid 新题（DeepSeek service-level author；Hy4.1 flash decomp k{1:18,2:102}；GPU B50）；A0 70.83%、A2 RR 83.33%、A3 C score merge **85.83%=union top5 oracle**；primary A3 vs A2 +2.5pp b3/c0 p=.25 描述、cluster CI[0,8.33]、LODO 1.75–2.65；secondary A3/A2 vs A0 +15/+12.5pp cluster CI 不含0（但复合多查询效应）。
- Conclusion：C 方向为正且达 merge oracle，但 primary 不显著/不确定、同 author/无 human/语义 audit 15/24；不称确认/趋势/突破；`frozen_no_confirmatory` 不变；若继续需补独立 author/语义审核或扩新 item 复验，不能在本 120 上调参。

## P1 收尾与 P2 前置（2026-12-24）
- 按顾问冻结 P1：primary A3 vs A2 +2.5pp b3/c0 p=.25、doc-cluster CI[0,8.33]、3 簇<10 → 不显著/不确定；撤回 C 泛化/趋势/优于RR 措辞；secondary A3/A2 vs A0 仅观察；A3=union top5 oracle 仅 P1 内描述。
- 限制：author 120/140 valid（14.3% invalid），k1 fallback 18/120，semantic audit 15/24（false 1 B029、missing9），不得称充要/语义有效；P1 不再调参/top10 事后跑。
- 下一步待预注册 fresh P2（n≈240，新 sources/author/decomp，C_top10 vs RR_top10 或 C_top5 vs RR_top5 二选一）；当前不再用 P1 追显著。

## P2 Go/No-Go（2026-12-24）
- 剩余 v2_77 仅 38 docs、cap6 max90 pairs，P2 n≈240 不可行 → No-Go；P1 冻结不调参；不上同 corpus 高复用 pilot 作突破。
- 只读扫描发现 5398 个额外 md（76.86MB）可用作未来 document-level fresh corpus 来源（需过滤 _tmp/大文件/泄漏）；P2 前置清单见 `p2_go_no_go.md`；当前未构建/未执行。

## P2 fresh corpus 构建（2026-12-24）
- 完成 document-level fresh 选样/去近重/建库：152 docs / 69 dirs / 3817 chunks / old quote leak0 / cross-old embedding max .891；token >512=0；仅 corpus，未 author/未跑 P2。
- 待办 Go 前置：旧结论可答性审计、doc family/version 隔离（18 chunks >.90）、role-swapped 模型配置（Hy4.1 author + DeepSeek decomp 非全新）与 20-30 docs author pilot；P1 frozen，不调参。

## P2 fresh corpus 语义审计失败（2026-12-24）
- 65-item screening audit：Full 0/65、Partial 25/65=38.5%（阈值Full+Partial≤5%）；阳性层 Partial 48.3%（阈值10%）；按顾问 P2 当前 No-Go；P1 frozen；不启动 P2 author。
- 现有 FinAgent 新文档仍可部分回答旧结论；需换外部/新领域 corpus 再做审计；不得削阈值/挑 judge。

## P2 external corpus 审计（2026-12-24）
- 外部本地 docs 语义可答性通过（Full0/65，Partial2=3.1%≤5%，阳性0%），但 family 去重仅63 families/1022 chunks、cap4 max126 pairs <240 → 确认性 P2 No-Go。
- 下一步 C：停 confirmatory P2、写负结果/可行性报告；或 A 公开网页/新领域≥120独立 families 重审；B 降 n 仅 underpowered pilot 不救确认；P1 frozen。

## P2 最终 No-Go（2026-12-24）
- 外部本地 corpus semantic 通过但63 families/1022 chunks/cap4 max126 pairs；power n240 .559<.80，需n≥360无loss或>480 with loss；当前 corpus 不足 → confirmatory P2 最终 No-Go。
- C 收尾 Go：冻结负结果/可行性报告；Gate D/answer-level 仅探索性 Go；未来外部公开 corpus ≥120 independent families + 重算power/语义审计再预注册；不降n/改阈值/选代表。

## 全量外部480 family敏感性→最终 No-Go（2026-12-24）
- .90–.99 thresholds: families57–172, cap4 max pairs114–344 <360; giant comps228–361 docs → 即使全量本地外部docs也无法满足P2 power/family；final No-Go确认，停止author/P2。
- 未来仅外部公开/新领域corpus ≥180 independent families (cap≤4) + power/family/语义审计全过才重开预注册；当前不调阈值/不降n/不论文确认。

## 最终综合与关闭（2026-12-24）
- `rag_final_synthesis.md` 冻结：P1 null/uncertain；P2 No-Go（资源+power，不是阴性结果）；GateD limited exploratory；`confirmatory_supported=0`。
- 本地 confirmatory 停止；外部公开 corpus 到位按5闸门（独立公开许可/泄漏family/pairs≥n_req重算power/新预注册锁版/held-out盲法）重启为新外部验证；不得本地凑数或改写原P2。

## 公开 arXiv corpus restart 审计（2026-12-24）
- 342 docs/1583 chunks/333 families/cap4 676 pairs≥360；语义screening通过（Full0/Partial0, missing B088 worst-case1.54%）；cross-old max.8732；旧query13gram0；old answer13gram3/159待审。
- 未闭合：license/ToS、B088、3阳性/620高相似背景审、ICC.20 power .738<.80、pair跨family manifest未冻结、P2预注册；当前 author No-Go；下一步先冻结corpus/audits+P2 prereg（primary C_top10 vs RR_top10 或 mirror P1 top5 二选一，n≥360按ICC重算）。

## arXiv P2 预注册冻结（2026-12-25）
- 修正 arXiv ID dedup bug→330 docs/1524 chunks/330 families/cap4 652 pairs；冻结560 candidate pairs hash4a00c6；semantic dedup 65/65 Full0/Partial0/Not65（same-family screening）；license ToU metadata CC0；power n480 ICC.2 .868。
- `p2_arxiv_prereg.md` 冻结（n480/560 buffer；unique primary C_top10 vs RR_top10；models same P1 family仅新外部预注册复现）；Conditional Go authoring；confirmatory 待独立 semantic judge/人工；当前未 author。

## P2 arXiv 协议 attrition No-Go（2026-12-25）
- 560 pairs author：valid470/invalid90（16.07% >80绝对门槛；valid<480）→ confirmatory P2 No-Go（协议停止）；不可补样/改pair/改阈值/470替代480/称powered。
- 独立语义judge Hy4.1 flash 65/65 Not仅screening；停止P2主实验/不启动decomp检索；470仅可post-No-Go exploratory appendix；confirmatory_supported=0。

## P2R pilot Stop（2026-12-25）
- 同topic/full abstract/prompt v3 pilot：valid23/24（4.2% invalid），natural/one_question23/23，但both_required 21/23（fail>=22）且leakage 1/23（fail=0）→ Pilot Stop；不扩560/不主实验。
- 根因改进有效：attrition 16.07%→4.2%；下一步加强pair关联筛选与反泄漏prompt后新seed pilot；不补样/改阈值/称成功。

## P2R-2 新 pilot → Pilot Stop（2026-12-25）
- 结果：valid18/24、invalid3/24（3个均为定义伪影：PP07/PP23 quote raw 118/114 跨 500/100 chunk；PP20 LCS16=方法名 ThinkWhenYouNeed）、unusable3/24（PP02/PP06/PP17）；Hy4.1 18/18：natural/one_question18/18、both_required17/18（PP03 text1-only sufficient/background）、leakage0/18；DeepSeek triage leakage3/18（PP08/PP22/PP21 口径分歧）。Gate：usable<22、invalid>2、PP03 hard veto、leakage 分歧 → **Pilot Stop**；不扩560/不主实验/不补样。
- 不是“RAG无效”；主因：relation=yes≠authorable（3/24 弃题）；validator 两处定义伪影（quote>chunk overlap、LCS 未遮蔽专名）；prompt v4 在 valid 上 leakage Hy4.1=0/18、both_required17/18，但 PP03 仍需独立 Compare veto。
- 下一步（若继续，须新预注册 P2R-3）：quote raw≤100（或 N≤80）保证单 chunk；LCS 先遮蔽标题/方法名实体；对 relation-yes 池加 authorability prefilter（≥96 yes 才抽24 doc-disjoint）；明确 leakage 口径/第三独立裁决；同 Gate；通过才谈 560。旧 P2R-2 不 pool/不补样；`confirmatory_supported=0`。

## P2R-3 pipeline pilot Go（2026-12-25，非 confirmatory）
- 结果：36 attempt → unusable7/invalid0/valid29；独立 Hy4.1 29/29 complete→clean24（final 24 clean，固定RP顺序）；pipeline Go；P2R-2 Stop 不翻案；confirmatory_supported=0。
- 下一步：① 冻结 `p2r3_final24.json` 作探索性 query bank（可做检索/answer feasibility，非确认）；② 若走 P2 confirmatory：当前 330-doc/1028 候选池不足，按 yield 24/36=66.7% 目标480 clean 需 ~720 candidates；需外部公开 corpus 扩容 + 新预注册 + power 重算，不得从 final24 外推 560；③ 保持 LEAK-DEF-v1、两分母 Gate、独立异家族审计与 Compare 硬 veto；不补样/不改阈值。

## P2R-4 检索 pilot 结果（2026-12-25；探索性，非 confirmatory）
- final24（24 clean query/48 units；48 unique docs；旧 P2R-2 pilot doc overlap 11/48、exact quote 3/48）冻结 P1 基线一次运行：all_required_units@5 dense 1/24、BM25 1/24、RRF 2/24、hybrid_rerank 1/24；candidate_all@50 4/24/2/24/4/24/4/24；BM25 17/24 空（纯中文 query vs 英文 corpus），RRF 17/24=dense；candidate miss 29-48/48 units 主导，ranking loss 少量（rerank 6 units）。
- 结论：pilot 仅描述（quote-anchor 覆盖，不是答案正确率）；低分主要指向冻结配置的跨语言/词法失效与 candidate 覆盖，不支持“RAG 无效/模型无效”；final24 是 post-filter bank、n=24 不外推。worker5 审计赛后返回未重跑；BM25 heading spec 不一致已披露。
- 下一步：新预注册先解决语言/检索配置（multilingual embedding 或固定 query 翻译）并扩 corpus/协议，再谈 confirmatory；不在 final24 上调参、不补样、不改阈值；`confirmatory_supported=0`。

## P2R-5 跨语言配置诊断（2026-12-25；探索性）
- 固定翻译（Hy4.1 24/24 pass）+ 四臂 A/C/D/E：all_required_units@5 A0/C2/D4/E3 of24；all@10 4/8/9/10；candidate_all@50 14/18/19/19；unit_recall@50 79–90%（P2R-4 2–4/24、15–40%）→ 候选覆盖大幅改善；top5 rank>5 units 21–27/48 为主瓶颈；E rerank mixed（all5 4→3, all10 9→10, doc_rep5 54→75）。
- 结论：仅 final24 固定 bank 描述性配置诊断，非 confirmatory/无 pass 阈值/不能选 best/不外推；P2R-2 Stop 不翻案；`confirmatory_supported=0`。
- 下一步：top5 排序/截断与跨语言配置需新 held-out/新数据预注册验证（可在新 query/扩 corpus 后比较固定方法），不在 final24 调参；扩 corpus/480 需新协议+power。

## P2R-6 held-out bank shortfall（2026-12-25）
- 40 attempt → valid27 / invalid12（全 duplicate_final24_quote）/ unusable1 → Hy4.1 27/27 → clean22（<24 target；4 not_natural 指代 +1 mechanical）；不补样；实际 bank 22 条 `p2r6_clean22.json`，未触碰检索；非 confirmatory、不称 24/强结论。
- 根因：剩余 relation-yes 77 中 22/40 sampled pairs 触及 final24 docs，doc reuse 使作者重复选 final24 quote；且 generic “这两种” 指代表达被审计判 not_natural。剩余 77 中双方 docs 均在 final24 外仅 26 pairs，无法 N=40 fresh-quote held-out。
- 下一步：新预注册从剩余 548 未判 relation 候选/扩 corpus 取避开 final24 docs 的新 pairs，再 attempt cap 40 target 24 clean；不得补 P2R-6 40/把22当24；P2R-7 retrieval/decomp 暂缓，等 held-out bank 冻结。

## P2R-6B held-out bank 达标（2026-12-25，非 confirmatory）
- 394 unjudged outside-final24 pairs → relation yes93 → seed20261237 cap≤2 40 pairs/70docs/final24 doc overlap0；author v4.2 → valid33/invalid2/unusable5 → Hy4.1 33/33 → clean24（target met）；bank `p2r6b_bank.json`；未触碰检索。
- 披露：relation 预筛非前瞻；旧 doc overlap pilot15/p3 14/p6 21 of70；32/40 share topic batch final24；relation rate drift p=.015；generic regex 仅 deictic；Hy4.1 “分别”口径敏感；clean 24 不可称 24/24 原始效度或 confirmatory。
- 下一步：按 Worker9/顾问冻结 P2R-7（D baseline、comparison-side decomposition prompt、零实体示例翻译、k=2、A2 primary、D_B100匹配预算、双盲审计）在 bank 上一次性验证；不选 best/不外推560；`confirmatory_supported=0`。

## P2R-7 分解诊断（2026-12-26；探索性）
- P2R-6B bank 24 clean：D_B50/D_B100 all@5 11/24；A2_decomp 12/24；primary A2 vs D_B100 +1/24（3 gain/2 loss/19 tie）；A2_swap 14/24 仅敏感性；all@10 A2 17 vs D_B100 18；candidate@50 A2 21 vs 23；union@100 24/24；fidelity fail2/24（HP07/17 互补维度遗漏）、trans fail1/24（HP03），保留 ITT；泄漏0；thresholds未触发 Stop。
- 结论：仅 P2R-6B bank 上的描述性诊断；不称分解增益/显著/确认/可外推；不选 best；`confirmatory_supported=0`；P2R-2 Stop 不翻案。
- 下一步：扩 held-out bank（更多 clean/new data）与更强独立审计；新预注册修 HP07/HP17 互补维度遗漏、检查 A2 3/2槽顺序敏感性；不在24上调参/择优；confirmatory 仍需扩 corpus/power。

## P2R-8 关系保留分解机制探针 → 审计 Stop（2026-12-26）
- v2 prompt 在 P2R-6B bank 上 fidelity bad 11/24（HP17/18/19/20/21/23/25/26/28/31/32）>阈值；leakage0；subq trans bad2/48；按 prereg 检索前 Stop；未跑 v2 检索/RRF；P2R-7 v1 结果不变。
- 停止 decomposition 推广；下一步按顾问转扩 corpus/新建更大 fresh query bank（不在本24调参）；confirmatory 仍需扩 corpus+power；`confirmatory_supported=0`；P2R-2 Stop 不翻案。

## P2R-9 Phase A 扩容 → Audit Stop（2026-12-26）
- 20 新主题 → 364 docs/1724 chunks ext-only；ID/title/quote/13gram/dup 0 泄漏；family95 363 comps largest2；cross-old .9233；旧答案语义 screening 48 queries：Full0、Partial10=20.8% >5% 保守阈值 → Stop；未 author/未 relation/未检索；非 confirmatory。
- 下一步：新预注册换更远旧主题（避开 long context/RAG/幻觉/LLM judge/低资源/eval 重叠）或剔除命中 docs 后重筛，目标 Full≤2% 且 Full+Partial≤5%；不称 fresh/480 ready；`confirmatory_supported=0`。

## P2R-9B Phase A' Audit Pass with caveats（2026-12-26）
- 255 docs/1241 chunks ext-only；full 546 quotes exact0（1 generic 8-token）；full314 QA ascii/CJK13 0；full314 semantic screening Full0、Partial1=0.32%≤5%；old330正控48 Full6/Partial32/Not10 有效；ID/title/dup/family 通过。
- Caveats：255 docs borderline、12/20 topics<12 underpowered、category any-match、top10截断、同family judge、1 Partial行异常；不称 confirmatory/480 ready；P2R-7/P2R-8 unchanged；`confirmatory_supported=0`。
- 下一步：新预注册在 ext-only p2r9b 上做 relation judge→author v4.1/v4.2→Hy4.1 audit→fresh bank（target 24 clean；证明非确认 fresh-for-P2R-9B）；不触碰旧 bank/不补样。

## P2R-10 中途暂停（2026-12-26）
- 390 relation yes178；40 attempt author valid34/invalid5/unusable1；Hy4.1审计仅4/34（WorkBuddy Hy4.1额度超限，reset 2026-12-27 12:57:04）→ 无 clean/gate/bank；未检索/decomp；非成功/confirmatory。
- 重置后补审余30 valid（已冻结prompts/seed20261240），按clean规则（≥24取前24；20-23 actual；<20 feasibility）；bank排2503.11127/2601.23149并做doc-cluster/近重复敏感性；不补样/不换judge；`confirmatory_supported=0`。

## P2R-10 fresh bank 完成（2026-12-27；探索性）
- 34/34 Hy4.1 审计完成（页脚模型核验；错模型输出隔离）；clean 32（unclean HQ23 leakage_compression、HQ29 mechanical）；final bank 24 冻结 `p2r10_bank.json`（sha 310ee0b0…）。
- Bank 检查：43 unique docs/48 slots、13/20 topics、5 docs 复用；Partial docs 2503.11127/2601.23149 交集空；旧 doc ID 交集空；near-dup HQ10/HQ21 同 doc LCS30；nearest-old cos median .857、26/43 docs ≥.85、18/24 pairs 触 ≥.85。仅 doc/pair-ID disjoint；不称独立语料/独立 topic。
- 下一步：新预注册在冻结 bank 上做检索/decomp 验证（须含 doc/topic-cluster 敏感性、shared-doc/近重复披露、n=24 描述性、不做确证推断）；不在本 bank 调参/择优；confirmatory 仍需扩 corpus/power 另立预注册；`confirmatory_supported=0`。

## P2R-11 结果与下一步（2026-12-27；exploratory_only）
- P1（唯一 primary）A2_standard 7/24 vs D_B100 5/24，Δ+2（b=3/c=1）；方向与 P2R-7 同号但 effective clusters=4、CI 跨 0、全部 LODO 正仅描述；增益全在 nearest-old≥.85 的 18 条（6v4），低相似 6 条 0 差。M1 doc-diverse greedy vs 同 P interleave：all@5 24/24 同分（0 差），all@10 −2，unit recall −2.08pp，负结果。A2 union candidate 23/24（HQ26 miss），D_B100 24/24。
- 不能做：把 P1 说成确认证据/旧结果验证；把 M1 负结果改规则/换阈值重跑；把高相似层结果外推；把 24 当独立/r=多；`confirmatory_supported=0`。
- 下一步建议（新预注册）：(a) 若要提高检索覆盖，诊断 HQ26 候选 miss（子查询缺一侧/翻译/BM25）与 HQ17 损失；(b) 若继续 doc-diversity 线，需先找到能提升 top5 覆盖的排序/候选扩展机制，不能再在同一 bank 调参；(c) 若要确认性结论，需扩充更独立语料与 query bank、做 power/cluster 设计；本轮不改旧结果、不补样、不重跑择优。

## P2R-12 结果与下一步（2026-12-27；same-bank exploratory follow-up）
- F1（唯一 primary）：EN_RRF_B100 6/24 vs ZH_RRF_B100 5/24，Δ+1（b=2 HQ13/HQ25；c=1 HQ06；tie=21）；all@10 16 vs15（+1 HQ14）；qCI[−8.33,16.67]，pigeonhole[−20.00,33.33]，LODO doc[0..8.70] hit_zero，effective clusters=3 → exploratory_only。F2a dense B50：all@5 2 vs3（−1），all@10 12 vs9（+3），candidate EN 22 vs ZH 18。F2b operational +1/all@10 +2。BM25-only descriptive all@5 7/24。
- 不能做：把 F1 说成独立验证/纯语言因果/可泛化；把 BM25-only 或高 all@10 臂当 best；把 same-bank/pilot 复用当新证据；`confirmatory_supported=0`。
- 下一步建议（新预注册）：(a) 用新独立 bank/扩 corpus 复验 dense query language 效应；(b) 若继续优化 top5，需诊断为何 BM25-only 7/24 高于 RRF 5-6/24、RRF 融合对 top5 的伤害与 candidate 覆盖/top5 覆盖落差；(c) 若要确认性结论需扩 docs/topics+power，不在本 24 上调参。

## P2R-13 结果与下一步（2026-12-27；same-bank 第3次 exploratory）
- 固定 EN_RRF_B100 top100 候选池 + bge-reranker-base 重排（英文 query+body）：all@5 6/24 → 11/24（Δ+5，b=6/c=1/tie=17），all@10 16→18（+2），unit recall 54.17→68.75、doc_rep5 18→23，candidate 恒等 24/24；LODO doc/topic 全正，shared/nearest-old 分层敏感性全非负；但 effective clusters=6<10、CI 跨 0/触 0、same-bank/无 p/researcher df 未受控 → exploratory_only 描述性结果；不得称 reranker 有效/提升/优于/确认。
- 下一步建议（新预注册，优先）：(a) 在**新的/更独立的 query bank 或 corpus** 上验证 fixed-pool rerank 的同一配置（避免同一 24 条第三轮复用；需新 author/audit/审核）；(b) 在不看结果前提下预注册与 P2R-5 E 旧配置/P2R-12 其他池的对照；(c) 暂不在本 24 条上调 reranker/阈值/候选深度；若要确认性结论需扩 docs/topics+power；(d) 记录/披露 P2R-12 报告 +1/24=+4.17pp 订正。

## P2R-14 结果与下一步（2026-12-27；external-bank exploratory validation）
- 旧 P2R-6B bank/old 330 docs：固定 EN_RRF_B100 top100 池 rerank（bge-reranker-base）all@5 6→8（Δ+2；b=6/c=4/tie=14），all@10 18→14（Δ−4），doc_rep5 16→21，candidate 恒等 23/24；LODO +4.35..+13.04，effective clusters=9<10 → exploratory_only；全部敏感性 primary Δ+1..+2（exclude HP03 +1）；ZH_RRF 11/24（QC）、BM25 6/24（负控）。
- 与 P2R-13（P2R-10 +5 all@5、+2 all@10）仅 primary 方向同向，量级更小且 all@10 不同向；不 pool/不合并；不得称 external validation/独立验证/确认/泛化/reranker 有效；`confirmatory_supported=0`。
- 下一步建议（新预注册）：(a) 若要确认性结论，必须构建更大且真正独立的 query bank/corpus（新 docs/topics/author + power）并预注册；(b) 诊断 all@5 与 all@10 反向的原因（rerank 把候选从 top10 提升进 top5 却把另一些挤出 top10；记录逐 query）(c) 不在现有两 24 条 bank 上继续调 reranker/阈值/候选深度。

## P2R-15 结果与下一步（2026-12-27；post-hoc two-bank exploratory repair）
- F1 primary FUSE−BASE all5：P2R10 +4（10 vs6；b5/c1/tie18；LODO+13.04..+21.74，eff5）；P2R6B +5（11 vs6；b7/c2/tie15；LODO+17.39..+26.09，eff9）；F1 all10 两 bank 均 +2。F2 FUSE−RERANK：P2R10 all5 −1（HQ11 增/HQ10、HQ18 减）、all10 0；P2R6B all5 +3、all10 +6（20 vs14，b6/c0）。F3 all10 +2。两 bank candidate 恒等 24/24 与 23/24（HP19-A miss）。
- 诊断：FUSE 相对 RERANK 保留更多 base top10 单元（P2R6B rerank 移出 top10 的 10 units 留回 7；P2R10 4 留回 2），同时保留多数 rerank top5 提升；P2R10 FUSE all5 比 RERANK 少 1（HQ10/HQ18 被 RERANK 覆盖而 FUSE 未覆盖）。
- 边界：post-hoc、两 bank 复用、无 p、CI 跨 0、eff<10、单 k/单 reranker/单翻译；仅描述性，不称修复成功/reranker有效/跨bank一致/泛化/确认；`confirmatory_supported=0`。
- 下一步建议（新预注册）：(a) 真正新/独立 bank+corpus 上预注册 FUSE vs BASE/RERANK（含 power/簇设计）；(b) 分析 P2R10 上 HQ10/HQ18 被 FUSE 丢失的原因（base/rerank rank 具体值）并验证 k=60 是否为约定可行点，勿在本两 bank 上扫 k/权重择优；(c) 考虑把融合作为固定 pipeline 组件写下并冻结，再检验 end-to-end answer 层（未做）。

## P2R-16 结果与下一步（2026-12-28；held-out 8-query checkpoint）
- 8 条未入 bank clean 查询（同 corpus/author，1 doc/1 chunk overlap，5/8 topic 共享，7/8 author batch 5，非盲）：BASE all5 3/8、all10 6/8；RERANK 5/8、7/8；FUSE 4/8、8/8；F1 FUSE−BASE all5 +1（HQ32,HQ39 增，HQ40 减）、all10 +2（HQ34,HQ38 增）；F2 FUSE−RERANK all5 −1（HQ34 失）、all10 +1（HQ40）；仅描述性 exact counts，n=8 无 p/无 bootstrap/无 topic 推断。
- 与 P2R-15 两 bank 只并列不合并；n=8 单条翻转即改计数、非独立/非盲/重叠，不能作为验证或确认；`confirmatory_supported=0`。
- 下一步：P2R-16 再次显示 n 小/非盲/重叠限制，若要突破必须建立真正独立的新 bank/corpus（新 author/docs/topics + power），或在冻结流程上做 answer-layer 评估；不在 8 条/两 bank 上调参或选 best。

## P2R-17 answer-layer 诊断 → Stop（2026-12-28）
- 5 arms×24 生成完成；judge 仅完成 batches1–5，batch2 复制 batch1（J001–J012），J013–J024 缺失 → 预注册 Stop，不补判/不继续/不分析；无 answer 层结果。
- 缺陷：NO_CONTEXT 文本含“无材料”致盲化失效；judge 批次混合同题多臂/重复 pid/臂不均；ORACLE2 2 vs 5 chunks 长度不匹配；prereg 字面 quote 扫描不可满足；提案 4 vs 5 arms；生成 batch 跨条目共享 doc/quote；审计后到。
- 下一步（P2R-17B 新预注册）：judge 每 batch 每 pid 至多一次且臂平衡/中立 jid；生成去材料措辞或规范化盲化；ORACLE 等 chunk 数对照+长度披露；冻结 manifest/QA/selfcheck 先于运行；不重开 P2R-17、不补判、不把部分 judge 当结果；`confirmatory_supported=0`。

## P2R-17B Stop → P2R-17C answer-layer 诊断完成（2026-12-28）
- P2R-17B 因协议违规 Stop（生成前未落 manifest_pre；prompt 含禁词；gen batches 实际 passages 共享 doc/chunk；审计后到）；隔离 `p2r17b_pre_protocol_invalid/`，不分析。
- P2R-17C 修正后完成：5 arms×24=120 answers；10/10 Hy4.1 judge batches valid（120 unique jids）；exact counts score2/1/0：NO_CONTEXT 1/10/13，BASE5 9/15/0，RERANK5 13/11/0，FUSE5 15/8/1，ORACLE2 19/4/1；transitions NO→BASE mean +0.875，BASE→FUSE +0.208，RERANK→FUSE +0.042，BASE→ORACLE +0.375；coverage×score 2×2：cov1 仍有 score<2（BASE HQ25；RERANK HQ06/HQ19；FUSE HQ14/HQ21；ORACLE 5/24），cov0 仍可 score2（BASE 4/RERANK 4/FUSE 7）→ all@5 非 score2 必要/充分（仅本样本描述）。
- 边界：单一 Hy4.1 judge、generator 与 author 同模型、gold LLM 作者答案、ORACLE2 不等量上界、n=24、无 p/CI/bootstrap；不得称 answer accuracy/RAG 端到端/reranker 提升 accuracy/必要充分；`confirmatory_supported=0`。
- 下一步：若要确认性 answer 层需多家族 judge/human 校准、更大独立 bank/corpus、等预算 oracle（同 chunk 数/长度）与预注册；不在本 24 条上调参/择优。

## P2R-18 ORACLE_DOCS 补充诊断 → Stop（2026-12-28）
- 生成 ORACLE_DOCS 24 answers 完成，预检/manifest_pre 通过；Hy4.1 judge 4 batches 中 batch2 超时/空回复（25 字符无 jids），按预注册 Stop，不补判/不分析部分；无 ORACLE_DOCS 结果或配对结论。
- 下一步：若要回答 ORACLE2 不足的原因，需 P2R-18B 新预注册先写死技术缺失重试（同 prompt 一次）或改用稳定 API judge/更小 batch；不得复用本轮部分 judge；仍只作 exploratory LLM-judge 诊断。

## P2R-18B 完成（2026-12-28）
- ORACLE2 新 16/5/3（mean1.542）vs ORACLE_DOCS 19/3/2（1.708）；配对 +3 score2（improved6/worse2/same16）；old P2R-17C ORACLE2 19 vs new 16：exact 20/24、方向21/24（4题变化）→ judge 重测不一致与 DOCS 差值同量级；不能称 DOCS 提升/更长上下文更好/因果/部署；ORACLE_DOCS 8–11 chunks vs 2 chunks 不等量；n=24、单 judge、confirmatory 0。
- 下一步：answer-layer 的主要瓶颈已是测量（judge 重测不一致 4/24、单家族 judge、LLM gold、ORACLE 不等量）；若要突破需多家族 judge/human 校准+等预算 oracle+更大独立 bank/corpus；否则停止 answer-layer 探索并保留 P2R-17C/18B 描述性结果。


## P2R-19 第二 judge 家族重评完成（2026-12-28）
- 同一 48 items（ORACLE2+ORACLE_DOCS×24）由 DeepSeek v4 flash API 按同 8 字段 rubric 重评（8×6 批、K001–K048、盲臂标签）。
- Inter-judge（48）：exact 34/48=70.83%、adjacent 39/48=81.25%、direction 38/48=79.17%、QWK 0.4079；marginals Hy4.1 5/8/35 vs DeepSeek 16/5/27；14 分歧中 9 条 Hy4.1=2→DeepSeek=0（额外细节/hallucination 判法不同）。
- DeepSeek 臂：ORACLE2 14/4/6 mean1.333（halluc6）；ORACLE_DOCS 13/1/10 mean1.125（halluc10）；配对 DOCS−ORACLE2 −1（improved3/worse7/same14；meanΔ−0.208）与 Hy4.1 +3 方向相反。
- 判断：answer-layer 当前主瓶颈是 judge 可靠性/严格性定义（同 run 重测不一致 4/24、跨家族 QWK 0.41、严格性反转方向），不是继续在该 24 题上调 pipeline；ORACLE 不等量、DeepSeek 同 generator 家族、LLM gold、n=24/48 非独立。
- 下一步（若继续 answer-layer）：先做 judge 校准研究（≥3 家族 + human anchor + gold-extra-detail 规则明文 + 等预算 oracle + 新独立 bank/corpus + 预注册），在此之前停止在同一 24 题/两 oracle 上再判；保留 P2R-17C/18B/19 全部为描述性，不把任一家 judge 当答案 accuracy；`confirmatory_supported=0`。


## P2R-20 完成：context-aware judge rubric 校准诊断（2026-12-28）
- 同 48 items 四条件（D0/C1/C2/C3）+ H0/H3：全部首次有效；C2（context+旧 rubric 字面）与 C3（context+明确化 rubric）score 48/48 完全相同；D0→C2/C3 18 升/0 降、D0→C1 重测 17/48 变动（8 升/9 降）；C1→C2 19 升/0 降；H0→H3 8 升/0 降；9/9 原 2→0 项在 C2/C3 回到 2。
- H3_vs_C3 exact 43/48=89.58%、adjacent 47/48、direction 43/48；QWK 0.2727（原 0.4079；marginals 向 2 压缩的 kappa 悖论）；剩余 5 分歧 HQ14×2/HQ13/HQ20/HQ06。
- 12 条 DeepSeek=0 分歧项关键词在各自 context 12/12 命中（事后，非语义证明）。
- 判断：P2R-19 的低一致至少部分来自 judge 模板未给 context，而非仅家族严格性；context-aware 应成为后续 answer-layer judge 默认；但单次 API judge 抖动 17/48、LLM gold、DeepSeek 同 generator、无 human anchor，仍无确认性。
- 下一步（新预注册 P2R-21）：把 context-aware rubric 用于 P2R-17C 五臂/关键臂重评（BASE5/RERANK5/FUSE5/ORACLE2±NO_CONTEXT），给每个 item 生成时真实 passages，明确 gold-context 冲突规则；预注册多家族 + human anchor 校准子集、等预算 oracle（同 chunks/chars）或明确不等量限制；在此之前不称 answer accuracy/提升/因果；`confirmatory_supported=0`。


## P2R-21 完成：context-aware 重评 P2R-17C 五臂（2026-12-28/29）
- 120 items（5 臂×24）经 H1（Hy4.1 ctx+明确化）、D0（DS ref-only）、D2（DS ctx+旧 rubric）、D1（DS ctx+明确化）重评；50 calls 全 attempt1 valid。
- 各臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：H0 1/9/13/15/19；H1 0/13/16/18/21；D0 5/7/12/14/20；D2 4/15/18/18/22；D1 3/14/17/18/20。
- 迁移：H0→H1 15 升/101 同/4 降；D0→D2 26/92/2（非 oracle 臂 score2 上调、0 消失）；D2→D1 4/111/5（111/120 相同；NO_CONTEXT 4 升/1 降，context 臂 0 升/4 降）；D0→D1 26/91/3。
- 一致性：H1_vs_D1 exact 109/120=90.83%、adj 119/120、dir 112/120、QWK .875；H0_vs_D0 91/120=75.83%、QWK .6357。11 条分歧含 HQ20 ORACLE2 gold-context 冲突。
- 配对臂间 H1：BASE→RERANK 13→16（4/19/1）、BASE→FUSE 13→18（5/18/1）、RERANK→FUSE 16→18（2/21/1）、BASE→ORACLE2 13→21（10/12/2）、FUSE→ORACLE2 18→21（6/15/3）；D1 同向但幅度略小。
- coverage：H1/D1 下 ORACLE2 cov1 仍 3/24、4/24 score<2；BASE/RERANK/FUSE cov0 仍可 score2（H1 7/5/8；D1 8/6/8）⇒ all@5 非 score2 必要/充分（仅本样本）。
- 判断：context-aware judge 使两 families 更一致（109/120）、旧 ref-only 下非 oracle 臂的低分部分来自模板未给 context；但 rubric 明确化在空 context 臂/少数漏点项仍有 9/120 变动；无 accuracy/因果/确认；confirmatory_supported=0。
- 下一步（新预注册 P2R-22）：先量 context-aware 同 prompt 重测抖动（重复 D1/H1 或子集；参照 C1 17/48）再判 D2→D1/臂间小差异是否可分辨；加 human anchor 校准子集（rubric 干预、非 persona）与第三 judge 家族；新独立 bank/corpus 前不做确认性推断。


## P2R-22 完成：context-aware judge 三次重复（2026-12-29）
- 120 items，D1/D2/H1 各 3 次；60 new calls（DeepSeek 40 + Hy4.1 20）；D1c batch5 重试 1 次后有效，其余首次有效。
- 同条件 exact（3 对）：D1 115/114/119，D2 115/114/117，H1 106/108/107；QWK 分别 .9545/.9455/.9911、.9603/.9524/.9765、.8553/.8974/.8909。
- 跨条件 9 对 exact：D2_vs_D1 111–115（中位 112；7/9 低于重测下界 114，2/9 重叠）；H1_vs_D1 102–112（中位 107，与 H1 重测 106–108 同量级）；预写规则三组均 mixed。
- 逐臂 score2 range：D1 0/0/1/0/2；D2 0/1/1/1/3；H1 3/3/2/2/0。臂差多次 run 值见 ledger；无负值，D1/D2 FUSE−RERANK 与 H1 RERANK−BASE 出现 0。
- 词法锚（gold ASCII token 召回）臂均值 .688/.818/.847/.797/.832（NO/BASE/RERANK/FUSE/ORACLE）；score1>score2 三 judge 一致 ⇒ 非单调，不能当效度。
- 判断：Hy4.1 单次 run 变异（12–14/120）> DeepSeek（1–6/120）；P2R-21 的单次 H1 vs D1 与 H1 自身重测同量级；D2/D1 差异落在重测范围/边界混合；所有结论仍描述性，无 human/第三家族，n=120 非独立；confirmatory_supported=0。
- 下一步（新预注册）：冻结 answer-layer 测量协议（context-aware rubric + DeepSeek API 多次重复报 run 分布；Hy4.1 只作次要且需≥3 次）；停止在既有 24 题上做小差比较；建立新独立 bank/corpus（新 author/docs/topics，预注册 power/簇设计），或做方法学研究（judge 重复次数/聚合规则预注册比较，但不称真值）。


## P2R-23C 完成：P2R-16 未入 bank 8 查询 answer-layer 操作检查点（2026-12-29）
- P2R-23 Stop（暴露词 3/40 含“未提供”，未 judge）；P2R-23B Stop（runner 路径 bug，非 API；未生成）；P2R-23C 完成（生成 10/10、暴露词 0/40；judge 50 calls；D1c/H1a 各重试 1 次）。
- 臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：D1a 0/5/6/6/7；D1b 0/5/6/6/8；D1c 0/4/6/6/7；H1a/H1b 0/4/5/5/7。
- 配对：D1a BASE→RERANK/FUSE 各 3 升/4 同/1 降；RERANK→FUSE 0/8/0；BASE→ORACLE2 3/5/0；H1a 同向（BASE→ORACLE 4/4/0）。
- 一致性：D1 37/38/37 of 40（QWK .9317/.9522/.9344）；H1 36/40（.9064）；H1 vs D1 34–36/40（.8613–.9042）。
- coverage：H1a cov1 score<2：BASE/RERANK/FUSE HQ36、ORACLE2 HQ38；cov0 score2：BASE/RERANK/FUSE 2/1/2；all@5 非必要/充分（仅本 8 条）。
- 边界：n=8 极小、同 author/corpus/重叠、非盲、D1 同 generator、LLM gold、无 human、生成方差未测；不称 held-out/验证/accuracy/因果/确认；confirmatory_supported=0。
- 下一步：clean32 已全用（24 bank + 8 检查点）；停止在本 corpus/author 上再补小样本。真正推进需新独立 bank/corpus（新 docs/author/topics、预注册 power/簇设计，且生成/评判家族分离）或做重复次数/聚合规则方法学研究；在此之前只保留描述性结果。


## P2R-24 完成：新 doc 配对 + Hy4.1 出题检索检查点（2026-12-29）
- 185 未入旧 bank/pairs40 docs 中取 16 个高相似不重叠新配对（32 docs，cos .875–.921）；Hy4.1 出题；损耗 16→usable 10→det 10→audit PASS 10→eligible 10（20 units 全单 chunk）。
- 检索 n=10：BASE all@5 1、RERANK 3、FUSE 4；all@10 5/5/6；micro 45/60/60%；docrep 5/8/9；cand_all 9/9/9；配对 BASE→RERANK +2（C010,C016）、BASE→FUSE +3（C010,C014,C016）、RERANK→FUSE +1（C014），均无 worse；cos≥.90 n=2 三臂 all@5=1。
- 边界：非随机高相似配对、同 corpus、Hy4.1 作者、DeepSeek audit/译（无回译）、无 human、n=10、单条 10pp；与旧 bank 只并列不 pool；不称验证/复现/泛化/accuracy/因果/reranker 有效；confirmatory_supported=0。
- 下一步（新预注册 P2R-25）：在 P2R-24 新 bank 上做 answer-layer 检查点（Hy4.1 作者 gold 与 DeepSeek generator 跨家族；DeepSeek D1×3 + Hy4.1 H1×2；n=10）；或先扩新配对到 ~20+ queries 再评估；仍非独立/非盲/无 human；不称验证/确认/泛化。


## P2R-25 完成：P2R-24 新 doc bank answer-layer 操作检查点（2026-12-30）
- 10 条 P2R-24 clean 查询×5 臂=50 答案（DeepSeek 生成，暴露词 0/40）；context-aware judge（DeepSeek D1×3 + Hy4.1 H1×2，10×5 拉丁方）。
- 臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：D1a 0/2/7/9/8；D1b/D1c 1/2/7/9/8；H1a 1/2/5/7/8；H1b 0/2/6/7/7。
- D1 三次 exact 49/47/48 of 50（QWK .9807/.9421/.9615）；H1 两次 41/50（.8289）；H1 vs D1 42–45/50（.8485–.9057）。
- 配对 D1a：BASE→RERANK +5（5/4/1）、BASE→FUSE +7（7/2/1）、RERANK→FUSE +2（2/8/0）、BASE→ORACLE +6（6/4/0）、FUSE→ORACLE −1（1/7/2 mean 0）。
- coverage：ORACLE2 cov1 8/10（C010,C011<2）；cov0 score2 BASE 1/RERANK 4/FUSE 5（D1a）⇒ all@5 非必要/充分（本 10 条）。
- 边界：gold=Hy4.1、generator/D=DeepSeek、H1=Hy4.1 交叉；无 human/第三 judge；非盲；单次生成（生成方差未测）；ORACLE2 不等量；n=10；事故：P2R-25 覆盖 P2R-23C 4 个 run-log 文件（已记录，数据未动）；不称验证/确认/独立/泛化/accuracy/因果/排序；confirmatory_supported=0。
- 下一步（新预注册）：停止在 n≈10 小样本上追加结论；先把新配对扩到 ≥20–24 clean 查询（剩余 ~153 未用 docs 可继续按冻结余弦算法取配对、混用多 author/独立 audit/gate），或做 judge 重复次数/聚合规则方法学研究；任何确认性推断需更大独立 bank/corpus 与 human/第三家族锚。


## P2R-26 完成：冻结重复判分规则聚合重分析（2026-12-30）
- 无新调用；6 个冻结数据集（P2R-22 D1/H1 120、P2R-23C D1/H1 40、P2R-25 D1/H1 50）；规则 run1/2/3、median-of-3、majority-of-3（全异→NA，仅 DS2 J001/HQ20/ORACLE2 1 项）。
- median/majority 在各 3-run 集 score2 计数相同；相对 run1 改项 DS1 5（D1）、DS2 7/6（H1）、DS3 1、DS5 1；median vs run1 exact 115/120（.9545）、113/120（.9394）、39/40（.9761）、49/50（.9807）；D1 run 间一致高、H1 低（DS2 106–108/120；DS6 41/50）。
- 配对差 median 与单 run 方向一致；DS5 FUSE→ORACLE −1；DS2 majority ORACLE 两对 n=23（NA 排除）。
- 边界：post-hoc、无新调用、非独立、无 p/CI/bootstrap；不称更优/稳定/可靠/准确率/确认/因果；3 次 DeepSeek 重复可报 median/majority 并同时报 run1 与改变项数；Hy4.1 需 ≥3 次且只作次要；下一步优先扩新配对至 ≥20–24 clean 查询（剩余 ~153 docs），停止在小样本上追加结论。


## P2R-27 完成：新 doc 配对扩样（DeepSeek 作者，20 对→12 clean；2026-12-30）
- 20 新配对（cos .854–.874，40 新 docs）；DeepSeek 作者/审计/翻译（同族披露）；损耗 20→usable 16→det 12→audit PASS 12→eligible 12；多 chunk units 4。
- 检索 n=12：BASE all@5 3、RERANK 4、FUSE 3；all@10 7/8/7；micro 均 58.33%；docrep 9/11/11；配对 BASE→RERANK +1（C004）、BASE→FUSE 0、RERANK→FUSE −1（C004）。
- 敏感性：cos≥.86 n=8：2/3/2；剔 multi n=9：1/2/1；LOO BASE 2–3、RERANK 3–4、FUSE 2–3。
- 边界：同 corpus、cos 更低异质、续段配对；DeepSeek 同族审计；无 human/回译；n=12；与 P2R-24 只并列不 pool；不称复现/验证/泛化/accuracy/因果/reranker 有效；confirmatory_supported=0。
- 下一步：池内剩余 docs 余弦继续下降，继续在 255 池扩样收益递减；若要真正突破需新语料（新 arXiv 文档/主题）+ 预注册规模与独立 author/gate/judge 锚；或在 P2R-27 n=12 做 answer-layer 但仅描述；停止将小样本方向差异当结论。


## P2R-28 完成：新外部语料检索检查点（2026-12-30 UTC；150 docs/760 chunks；n=13；2026-12-30）
- 新快照 200→去重 33→旧池 0→截 150 docs；新 DB 760 chunks；20 对（cos .839–.883）→usable 13→audit PASS 13→eligible 13（multi 4 units）。
- 检索 n=13：BASE all@5 3、RERANK 2、FUSE 3；all@10 11/6/10；micro 53.85/50/53.85%；docrep 11/13/13；cand_all 13/13/13；配对 BASE→RERANK +1/2、BASE→FUSE 2/2、RERANK→FUSE 1/0。
- 敏感性：cos≥.86 n=3 1/0/0；剔 multi n=9 1/1/1（all@10 7/3/7）；LOO BASE 2–3、RERANK 1–2、FUSE 2–3。
- 边界：单快照、非随机/非代表；DeepSeek 同族作者/审计/译；无 human/回译；新 DB 池大小不同；与旧 bank 仅并列不 pool；n=13；不称独立/外部验证/复现/泛化/accuracy/因果/reranker 有效；confirmatory_supported=0。
- 下一步：停止再抓快照小样本；若要确认性结论需预注册多快照/更大规模 + 独立 author/gate/judge + human 锚；当前所有 retrieval/answer 结论均为探索性描述，维持 confirmatory_supported=0。


## P2R-29 完成：reranker 输入格式配对消融（post-hoc；2026-12-30）
- 发现 reranker body-only 输入与 dense/BM25 heading+body 不一致；固定 BASE top100，三 bank 比较 BASE/RERANK(冻结)/RERANK_H/FUSE/FUSE_H。
- RERANK_H all@5：P2R24 3→3、P2R27 4→8、P2R28 2→4；all@10 5→7、8→10、6→9；P2R28 all@10 仍 9<BASE 11；FUSE_H all@5 3/3/2 未覆盖 FUSE 4/3/3。
- 候选级 Δrank 中位 +1、top5 进出 15/18/23；title-only top5/10 下降；token>512=0；稳定性 maxdiff≤1.97e-6。
- 边界：post-hoc 诊断不可归因/修改历史结论；不称修复/验证/泛化/accuracy/因果；confirmatory_supported=0。
- 下一步：若采用 heading+body reranker 输入，需新预注册在新语料/多快照上固定管线并与当前 body-only 对比，同时报告 FUSE 交互；不据本诊断直接改主结果；维持所有结论探索性。


## P2R-30 完成：reranker 输入消融扩至 P2R-13/P2R-16（post-hoc；2026-12-30）
- P2R13 n=24：BASE 6/16、RERANK 11/18、RERANK_H 11/21、FUSE 10/18、FUSE_H 11/20；RERANK→RERANK_H all@5 3升/18同/3降；all@10 +3。
- P2R16 n=8：BASE 3/6、RERANK 5/7、RERANK_H 6/7、FUSE 4/8、FUSE_H 5/7；RERANK→RERANK_H all@5 1升/7同/0降；all@10 持平。
- 五 bank 并列 RERANK→RERANK_H all@5 差 0,+1,0,+4,+2；all@10 +3,0,+2,+2,+3（不 pool）；正控 maxdiff=0.0；token>512=0；title-only 敏感性见 results。
- 边界：post-hoc；两 bank 同旧 DB；五 bank 不可并池；n 8–24；不称验证/复现/泛化/accuracy/因果/修复；confirmatory_supported=0。
- 下一步：所有五 bank 证据仍为 post-hoc；若要固定 heading+body reranker 管线，须新预注册在新快照上同时冻结输入格式/模型/候选并报告 FUSE 交互；不据本结果直接改主结论；维持探索性。


## P2R-31 完成：新快照前瞻检验 heading+body reranker（2026-12-30）
- 新快照 400 raw→去重 322→截 150 docs；新 DB 744 chunks；20 对→usable 9→audit PASS 9→eligible 9。
- n=9：BASE all@5 5/all@10 7；RERANK 5/9；RERANK_H 6/9；FUSE 5/8；FUSE_H 6/7；primary all@10 RERANK_H vs RERANK 0 升/9 同/0 降；secondary all@5 2 升/6 同/1 降。
- 六 bank 并列 all@10 差 +3,0,+2,+2,+3,0（不 pool）；新快照未观察到前五 bank 方向。
- 边界：n=9、单快照、非随机、DeepSeek 同族；不称确认/验证/复现/泛化/accuracy/因果/修复；confirmatory_supported=0。
- 下一步：停止 post-hoc 调 reranker 输入；若采用 heading+body 管线需多快照预注册 + 独立 author/audit/judge；当前所有 retrieval/answer 结论维持探索性描述。


## P2R-32 完成：跨研究定义充要条件审计（无新调用；2026-12-30）
- 六检索 bank（n 24/8/10/12/13/9）与三答案层数据集（n 120/40/50；42 pid）冻结表；无新调用。
- 定义蕴含 228 行：all@5⇒docrep、all@5⇒cand_all、any0⇒all0 反例均 0（支持 80/80/27）；定义恒真。
- all@5 vs H1 score2：cov1<2 3/94（HQ36 三臂），cov0 score2 31/79 → 本样本非必要/非充分；ORACLE2 cov1 36/42 score2、6/42<2；D1 反例同向。
- docrep 可仅由 title-only chunk 满足（BASE 2/76、RERANK 5/76、FUSE 3/76）；剔 title-only 后 docrep 下降。
- 六 bank 方向：RERANK−BASE 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3（all@5）；all@10 4/1/1、4/1/1、3/1/2；顺序 post-hoc 非独立，不称稳健/确认/复现/泛化。
- 下一步：停止小 bank 追加/挑指标；要么预注册多快照大规模 + 独立 author/gate/judge + human 锚，要么以本审计作为探索性限制总结收束；confirmatory_supported=0。


## P2R-33 完成：Qwen2.5-3B 第三家族粗判探针（post-hoc；2026-12-30）
- 210 项（P2R-21 120/P2R-23C 40/P2R-25 50）本地 Qwen2.5-3B-Instruct fp16 单数字 prompt；210/210 可解析；token max 1016；单次贪心。
- Qwen vs D1/H1 exact 50–60%、QWK 0.41–0.54；D1 vs H1 88–91%、QWK .875–.904；Qwen 边际压缩至 1（16/84/20 等）；Qwen ORACLE2 score2 P2R21 3/24 vs D1/H1 21/24、20/24。
- 结论：3B 第三家族探针不能替代两强 judge 或 human 锚；跨家族/规模评分口径差异大；不称验证/确认/复现/泛化/accuracy/因果/一致；confirmatory_supported=0。
- 下一步：若继续 answer-layer 只有更强独立 judge + human 锚 + 多快照预注册才有意义；否则以 P2R-32/33 作为测量层限制总结，停止小样本追加。


## P2R-34 完成：剔除 title-only chunks 重建 body-only 索引（post-hoc；2026-12-30）
- 五 bank（67 query-bank；旧DB title253/body988；P2R28 title141/body619）；冻结 vs body-only 重建；正控全过（RERANK 分数 maxdiff 0.0、乱序≤2.68e-6、token≤255）。
- BASE all@5 4升/1平/0降（+2,+1,+1,0,+1）；RERANK all@5 3/2/0（+1,0,+1,+2,0）；FUSE all@5 2/2/1（P2R24C004 降）；all@10 BASE 3/2/0、RERANK 0/5/0、FUSE 1/4/0；nf title_top5=0。
- 订正 P2R-32 RERANK title-only docrep 3/76→5/76。
- 边界：post-hoc、五 bank 不独立不 pool、无 p/CI/bootstrap；不称修复/提升/验证/确认/泛化/accuracy/因果/稳健；confirmatory_supported=0。
- 下一步：body-only 索引方向（BASE/RERANK all@5 无降、4升/3升）仍 post-hoc；若采用需新快照预注册（固定索引定义/BM25 body IDF/正控/多快照）；否则维持描述性并收束。


## P2R-35 Stop：新快照配对 usable 3/20（<8；2026-12-30）
- 抓取/去重/DB/20 对/作者均完成；gate usable 3/20，17/20 被判无真实可比关系 → 按预注册 Stop，未 audit/翻译/检索，无 body-only vs full 新结果。
- 诊断：余弦配对在深层页精确率低；P2R-34 方向未在新快照检验；不补题/不换对；不称确认/验证/泛化；confirmatory_supported=0。
- 下一步：若继续，先改进配对构建（关系预筛/多模型/主题约束+人工/独立审计）并新预注册；否则停在 P2R-34 的 post-hoc 描述与 P2R-32/33 的限制总结。


## P2R-36 Stop：全新快照关系预筛后检索前 MiniLM token 2/765 超 256（2026-12-30）
- fresh pages 200/240；400→去重337→截150；DB765；40 对预筛→9 related yes；9 作者→gate8→audit8 PASS→eligible8→译8/8；检索前不变量 MiniLM≤256 失败（id 757=262, 758=260）→ Stop；无 full/body-only 结果。
- 诊断：关系预筛使 authoring/audit 通过率远高于 P2R-35（9→8 eligible vs 3/20），但 MiniLM 256 token 与 500 字符切块偶发冲突；未来需把 token 上限写入语料构建 gate。
- 边界：Stop 不翻案；不复用本轮数据补跑；不称确认/验证/前瞻/泛化；confirmatory_supported=0。


## P2R-37 完成：body-only 索引检验扩至 P2R-31（n=9；post-hoc；2026-12-30）
- P2R-31 n=9：BASE 5/7→BASE_nf 6/7；RERANK 5/9→RERANK_nf 4/9（C005 降）；FUSE 5/8→FUSE_nf 6/8（C002 升）；all@10 全平。
- 六 bank 并列（不 pool）：BASE_nf all@5 5升/1平/0降；RERANK_nf 3/2/1；FUSE_nf 3/2/1；all@10 BASE 3/3/0、RERANK 0/6/0、FUSE 1/5/0。
- 结论：body-only 索引（剔 title-only + BM25 body IDF）对 BASE 在六 bank 无降、5 升；对 RERANK/FUSE 出现降例（P2R-31 C005；P2R-24 C004），不能称修复/提升；未来若采用应作为语料构建修复（不生成 title-only chunk）而非检索算法结论；仍需新预注册多快照。
- 边界：post-hoc；不独立不 pool；无 p/CI/bootstrap；不称验证/确认/泛化/复现/等价；confirmatory_supported=0。


## P2R-38 完成：claims/definitions closure audit（无新调用；2026-12-30）
- 96 条关键 claims 从结果 JSON summary 字段比对，0 mismatch；仅内部自洽，不称负结果/确认。
- 定义闭合与六 bank 汇总见 p2r38_closure_report.md；P2R-32 RERANK title-only 3→5/76 订正保留。
- 停止小样本追加；若继续需新预注册多快照大规模 + 独立 author/gate/judge 或 human 锚 + 盲评 + 冻结指标/分母/token gate；`confirmatory_supported=0`。
