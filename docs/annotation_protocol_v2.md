# RAG 扩样前的标注/定义协议（P0）

依据 `advisor_reply_rag_expand.md`：先修标签、切块、定义，再做独立盲测和 answer eval 校准；不先扩到 300–500 文档/LLM generator。

## 主指标与辅助指标

- 主指标（本轮冻结口径）：`gold_doc_keyword_chunk_hit@5`（旧称 `evidence_span_hit@5`）：top-5 chunk 是否命中 gold_doc 内含 gold_keyword 的 acceptable chunk（per-corpus 计算；0-based id）。它是 keyword-anchored 操作性命中，不是 semantic span hit、标准 recall 或 answer accuracy。
- 辅助：`doc_first_occ_hit@k`（完整 top-50 chunk 去重后的 doc-first 排名，不是 top-k chunk doc hit）、`doc_first_occ_mrr@10`（doc 级）、`keyword_in_top5`（词面诊断，不能当 accuracy/recall）；`top5_unique_docs`/`top5_repeat_slot_rate` 作去重诊断。
- `answer_correctness` 单独定义：需要 gold answer + 证据约束 + 引用可定位；当前未测，不能与检索指标混写。

## 每条查询必须有的字段

```json
{
  "id": "q001",
  "query": "……",
  "query_type": "single_evidence | multi_evidence | multi_hop | unanswerable | paraphrase",
  "answerability": "answerable | unanswerable | ambiguous",
  "gold_docs": ["..."],
  "gold_keywords": [{"doc": "...", "keyword": "...", "occurrences": [{"start": 0, "end": 0, "text": "..."}]}],
  "acceptable_chunks": [0, 1],
  "lexical_support_presence": "present | absent",
  "answerability": "not_assessed",
  "author": "A/B",
  "blind": true,
  "notes": "歧义/边界说明"
}
```

- 单 gold_doc / 单 keyword 不足以定义相关集；`gold_docs` 可为多个；当前 `gold_keywords` 只是 keyword occurrence，不是 answer evidence span。
- 语义 `answerability` 尚未评估（字段固定 `not_assessed`）；不可答/拒答负查询尚未构建；不能把 keyword 缺失当不可答。
- 改写查询按 base query 聚类，不能当独立样本。

## 标注协议

- 双人标注 + 第三人仲裁；报告 Cohen κ（至少对 answerable、gold doc、gold span 三项）。
- 停止：≥95% 查询有明确 evidence span/acceptable chunks；κ≥0.8；否则继续修标注。
- 盲测：写 query 的人不看目标系统输出、不围绕系统词表写；查询与旧 28/22 不同作者或至少先冻结再跑；冻结后不改标签。
- 切块敏感性：chunk 300/500/800 字/字符与 0/10–20% overlap 下，主指标变化 <5pp 才认为切块不是主因；表格/标题/跨 chunk 证据单独标记。

## 扩样停止条件

- 先到 100–150 条独立 base query（分层各至少 50）；关键层配对 CI 不含 0 / 稳定后，再考虑 200–300。
- 最后新增 20 篇文档对 held-out 主指标影响 <2–3pp 且没有新错误模式，才扩文档。
- LLM judge 必须与人工盲评校准（30–50 条，κ≥0.8）后才用；LLM answer eval 与检索 recall 分开报。

## 当前状态（执行记录）

- 已生成 `queries_annotated.jsonl`：每个 (query set, corpus) 上下文一行；chunk id **0-based**，与 `run_eval.py` 的 `top5_ids` 同口径（SQLite 主键是 1-based，不能直接比较）。
- 标注是单作者（非双人独立标注），因此 **没有 Cohen κ**；不能声称达到“双标注 κ≥0.8”。
- `lexical_support_presence` 只表示“gold_keyword 是否在 gold_doc 原文出现”；`answerability` 固定 `not_assessed`，不是语义可答性/不可答性标注，也没有负查询。
- `acceptable_chunks` 是 **keyword-anchored**：gold_doc 中包含 gold_keyword 的 chunk；不是“语义上足以回答”的完整集合，也不是多证据池。
- 旧 77 篇 DB（MIN_CHARS=80）中 x21 没有 acceptable chunk；这是短节被过滤造成的覆盖缺口，不是检索 miss。v2 重建：`MIN_CHARS=10` 但跳过纯标题 chunk（避免 440/549 个只有标题的噪声项）；55 篇 5775→5813 chunks、77 篇 7251→7317 chunks，x21 的 45 字符短节恢复可评。
- v2 77 篇复查：`v2_77/expanded22` 的 `no_acceptable_chunk=[]`（x21 恢复可评）；old77 vs v2_77 只有 x21 的 acceptable chunk 数从 0→1，其余 21 条不变。
- 尚未做：真正独立作者/盲测查询、LLM answer eval 与 judge 校准、多证据/不可答标注。
- 切块敏感性：300/500/800 已跑（`chunk_sensitivity.md`）；相对 500 的差异 ≤3.57pp，但 300 vs 800 rerank 差 7.15pp、chunk 数/候选池/token 预算不等价，且 800 有截断（reranker 168/3959、BGE 373/3959）。overlap 0 vs 100 已跑（`overlap_ablation.md`）：rerank orig28 持平、para28 −3.57pp；BM25/RRF 的 orig28 在 ov0 下降（−7.14/−10.71pp）；均不显著，且非严格单变量。
- Advisor-authored synthetic 小集（12 条，`queries_advisor_synth.jsonl`）：顾问 LLM 写 query/gold_answer/quote，blind-to-retrieval 但**非人类盲测**；12/12 quote 校验通过；`gold_doc_quote_chunk_hit@5` dense 75、BM25 100、RRF 91.67、rerank 100（天花板效应）；只能作 stress test，不能当 human blind/κ，也不据此调参。
- Advisor-authored multi-evidence 小集（8 条，`queries_multi_synth.jsonl`）：并列双源（非 multi-hop）、synthetic、非人类盲测；8/8 quote 校验通过，已退回重写去掉 Pxx_A/B 标签；`all_evidence_completeness@5` dense 0/BM25 50/RRF 0/rerank 0%；top-50 候选 completeness 为 dense 0/BM25 62.5/RRF 62.5/rerank 62.5%，hybrid/rerank 瓶颈在 top-5 排序保留。n=8，不能据此定优/调参，详见 `multi_synth_report.md`。
- E0 受控扩样第一批：`evidence_units.jsonl` 28 units（12 single +16 multi AND；27 exact +1 whitespace）；`paraphrase12` 与 `designed-negative9`（3 条负例因 altered_detail 在语料出现剔除）；paraphrase 相对原 single12 全线下降（rerank 100→75%，BM25 100→58.33%，RRF 91.67→66.67%，dense 75→41.67%），无新增命中；n=12，不显著；负例 `altered_detail_in_top5=0%` 仅构造结果，无 abstention。mult8 top50 completeness 订正为 BM25/RRF/rerank 各 62.5%（top5 50/0/0）、dense 0/0。详见 `expansion_batch_report.md`。
- Multi-evidence AND 扩到 21 条（12 new pairs，13/13 exact quote；`queries_multi21.jsonl`；`evidence_units.jsonl` 54 units）：77篇 mmarco all_required_units@5 dense 0/BM25 66.67/RRF 19.05/mmarco 0%，all@50 分别 14.29/80.95/80.95/80.95%；同候选池 BGE rerank all@5 71.43%、recall@5 83.33%（vs mmarco all +71.43pp CI[+52.38,+90.48] p=.0001；vs BM25 不显著 p=1.0）。synthetic/非人类盲测/非 multi-hop；详见 `multi21_expansion_report.md`。
- Distractor-only 77→154 文档臂（`distractor154_report.md`）：154 docs / 8509 chunks（+16.3% chunks；quote-free ≤50KB）；旧 7317 chunk id/text/embedding 逐字节一致（已从 77 库复制回旧 embedding）；paired Δ 全部不显著（p≥0.5，BH q=1.0）；multi21 rerank unit recall 40.48→38.10%（−2.38pp CI[−7.14,0]），BM25/RRF all@5 −9.52pp；只能作短文档 distractor 负控制，不能称“语料翻倍稳健”。
- Chunk-targeted distractor 臂（`chunkmatched_report.md`）：77→467 docs / 14669 chunks（+100.5% chunks；seed 20261227，390 篇/7352 新 chunks，≤500 chunks/doc cap 排 11 篇/22253 chunks）；旧 7317 行含 embedding 逐字节一致；新 chunk quote 泄漏 0；paired 77 vs CM：orig28 rerank 82.14→71.43、RRF −14.29、multi21 BM25 −14.29；p≥.125、BH q=1.0；top50 overlap 0.32–0.36（multi/para），新 distractor 占 top5 槽位 1–2.7 个；±10pp 等价判据全 False（co-primary）→ inconclusive，不停留在扩 corpus。
- AND 扩到 39（`multi39_expansion_report.md`）：18 对新增（36 doc slots 全为复用文档不同 chunk；18/18 exact；A quote 41–149/B 26–122），total 39 queries/78 units；`evidence_units.jsonl` 90 units。77篇 all_required_units@5：dense 2.56、BM25 64.10、RRF 28.21、mmarco 5.13、BGE 71.79%；BGE vs mmarco +66.67pp CI[+51.28,+82.05] (26/0, p<1e-7)；BGE vs BM25 +7.69pp p=.375；mmarco vs RRF −23.08pp p=.0117。39 含旧 21，不能当独立重复；同步修复 chunkmatched `equiv` 零 discordant 退化 CI 误判（全 False）。
- 受控 suite v2（`synthetic_suite_v2_report.md`）：顾问一次生成 12 组 single+paraphrase+negative（12/12 quote exact；2 条 negative 污染剔除）；合并 old 得 single24/para24/neg19，加 AND39。77篇 mmarco：Single24 hit@5 dense54.17/BM2591.67/RRF87.5/rerank100%；Para24 vs Single24 全线下降 16.7–20.8pp（rerank 100→79.17、BM2591.67→70.83、RRF87.5→70.83、dense54.17→33.33；CI/McNemar 见报告）；Neg19 altered_in_top5=0% 仅构造诊断，abstention unavailable。不 pool 不分层合并。
- Answer/citation pilot（`answer_pilot_report.md`）：8 multi（M01–M08）×2 arms（oracle required chunks vs BGE top5），固定 advisor generator、无 gold 泄漏；oracle cites_all_units 100%/abstain 0；retrieved context_all_evidence 50%、abstain 25%、cites_all_units 50%、unit_citation_recall 68.75%、gold citation precision 72.92%、invalid 0。M02/M03 零证据/缺证据下仍生成与 gold 不符答案（citation ∈ context 仍错）⇒ 不报 answer accuracy（无独立 judge/人工校准）；synthetic diagnostic only。
