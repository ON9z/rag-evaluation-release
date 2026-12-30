# Chunk-targeted distractor 臂（77 → 467 docs / 14669 chunks；非 doc-count 匹配）

日期：2026-12-24。依据 `advisor_reply_rag_chunkmatched.md` 的条件接受：这是 **seed 固定、约 1% 容差内 chunk-count-matched、仅追加 non-qrel chunks** 的 distractor 臂；不是严格“仅 chunk 数变化”的因果设计，也不是无偏全量语料。

## 1. 设计、抽样与不变量

- base：77 篇、7317 chunks（`rag_expanded_bge_v2.db`；500 名义字符、MIN_CHARS=10、跳过纯标题、overlap=100）。
- 抽取 distractor（`sample_distractors_chunkmatched.py`，seed 20261227）：
  - 顶层 `finagent/docs/*.md` 1024；排除当前顶层 60 篇（其余 17 篇为 thesis/lifecycle/factor/futures，不在顶层 glob 框内）、排除含 54 required quote（strip 空白子串）文档、排除 <200 字符；剩 962 文档 / 41,258 chunks；
  - 排除 >500 chunks/篇的超长文档 11 篇 / 22,253 chunks（**明确作者限制**，避免单篇独占；结论只适用此分布）；合格 951 篇 / 19,005 chunks；
  - 随机打乱后依次加入直至新增 chunks ≥7317（目标容差 ±1%）：选中 **390 篇 / 7,352 chunks**（overshoot +35，+0.48%）；选中单篇 max 220 chunks（占新增 3.0%），中位 11 chunks/篇。
- final：**467 docs / 14,669 chunks**（chunk 池 +100.5%，doc 数 +506%）。旧 77 篇平均 ~95 chunks/篇，新文档中位 11 chunks/篇 → 两臂在文档数/文档长度分布不等价；只能说“总 chunk 数近似匹配下追加 distractor”，不能说“仅改变 chunk 数”或“doc-count 匹配”。
- 不变量（`verify_corpus_chunkmatched.py` → `corpus_chunkmatched_verification.json`）：
  - 旧 7317 行 `id/doc_id/heading/text/embedding` **逐字节 7317/7317 一致**（旧向量直接从 base DB 复制，不重编码）；
  - new 7352 chunks 中 required quote 泄漏 **0**；ID 唯一 14669，无冲突，新 chunks 追加在旧 ID 之后；
  - query/qrels/指标代码未改；BM25/dense 基于完整 14669 库重算；candidate depth=50、RRF k=60、mmarco max/top5 与 base 臂相同；
  - 仍只做了 exact quote 过滤，未做语义/近重复 MinHash 审计；无新 qrels。

## 2. 配对结果（CM − 77；同 query/qrels；mmarco pipeline）

指标：single/paraphrase 为 `gold_doc_keyword_chunk_hit@5`/quote hit@5；multi21 为 `all_required_units@5`。`equiv ±10pp` 为保守判据：paired 95% CI 完全落在 ±10pp 内，且当 discordant=0（全为 0 差）时不能用退化的 bootstrap CI [0,0]，而用 exact 95% 上界 `1−0.05^(1/n)`（n=12 约 22.1pp、n=21 约 13.3pp、n=28 约 10.1pp，均 >10pp）判 False；仅作描述，非预注册正式结论。

| set | method | n | 77% | CM% | diff pp | 95% CI | CM_only/77_only | McNemar p | BH q | equiv ±10pp | top5 overlap | new slots@5 |
|---|---|---:|---:|---:|---|---|---|---:|---:|---|---:|---:|
| orig28 | dense | 28 | 53.57 | 46.43 | −7.14 | [−17.86,+0.00] | 0/2 | 0.5 | 1.0 | False | 0.566 | 1.68 |
| orig28 | BM25 | 28 | 71.43 | 64.29 | −7.14 | [−17.86,+0.00] | 0/2 | 0.5 | 1.0 | False | 0.553 | 1.61 |
| orig28 | hybrid_rrf | 28 | 60.71 | 46.43 | −14.29 | [−28.57,−3.57] | 0/4 | 0.125 | 1.0 | False | 0.513 | 1.68 |
| orig28 | hybrid_rerank | 28 | 82.14 | 71.43 | −10.71 | [−21.43,+0.00] | 0/3 | 0.25 | 1.0 | False | 0.612 | 1.32 |
| advisor12 | dense | 12 | 75.00 | 75.00 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.740 | 1.00 |
| advisor12 | BM25 | 12 | 100.0 | 91.67 | −8.33 | [−25.00,+0.00] | 0/1 | 1.0 | 1.0 | False | 0.688 | 1.00 |
| advisor12 | hybrid_rrf | 12 | 91.67 | 91.67 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.587 | 1.33 |
| advisor12 | hybrid_rerank | 12 | 100.0 | 100.0 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.713 | 1.00 |
| paraphrase12 | dense | 12 | 41.67 | 41.67 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.565 | 1.67 |
| paraphrase12 | BM25 | 12 | 58.33 | 50.00 | −8.33 | [−25.00,+0.00] | 0/1 | 1.0 | 1.0 | False | 0.354 | 2.67 |
| paraphrase12 | hybrid_rrf | 12 | 66.67 | 50.00 | −16.67 | [−41.67,+0.00] | 0/2 | 0.5 | 1.0 | False | 0.379 | 1.75 |
| paraphrase12 | hybrid_rerank | 12 | 75.00 | 75.00 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.392 | 2.17 |
| multi21 | dense | 21 | 0.00 | 0.00 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.446 | 2.24 |
| multi21 | BM25 | 21 | 66.67 | 52.38 | −14.29 | [−28.57,+0.00] | 0/3 | 0.25 | 1.0 | False | 0.517 | 1.76 |
| multi21 | hybrid_rrf | 21 | 19.05 | 9.52 | −9.52 | [−23.81,+0.00] | 0/2 | 0.5 | 1.0 | False | 0.400 | 1.62 |
| multi21 | hybrid_rerank | 21 | 0.00 | 0.00 | 0.00 | [0,+0] | 0/0 | 1.0 | 1.0 | False | 0.485 | 1.62 |

- multi21 hybrid_rerank `required_unit_recall@5`：77=40.48% → CM=35.71%（diff −4.76pp，CI [−11.90,+0.00]，equiv ±10pp=False）；`all_required_units@50` 77=80.95% → CM=71.43%（−9.52pp）。
- 候选池变化明显：paraphrase12/multi21 top50 overlap 0.32–0.36，orig28/advisor12 旧基线无 top50_ids 故 n/a；top5 overlap 0.35–0.74；**新增 distractor chunks 占 top5 槽位均值 1.0–2.67**（说明新 chunks 真实进入排序而非惰性）。
- 统计：exact McNemar p 均 ≥0.125，BH q=1.0；点估计多方向向下（orig28 RRF −14.29、rerank −10.71；multi21 BM25 −14.29；paraphrase12 RRF −16.67），但 n=12/21/28 功效低，且只有 orig28 RRF 的 bootstrap CI 不含 0，与 McNemar 离散结果不一致；不能据此称“显著退化/显著下降”。
- 等价判据：两个 co-primary 指标（multi21 `all_required_units@5` 与 `required_unit_recall@5`）的 CI 都未落在 ±10pp 内（all@5 CI [−28.57,0]；recall CI [−11.90,0]），故 **不能宣称等价/稳健**；按预注册保守判据为 **inconclusive**。

## 3. 结论、禁止说法与停止条件

- 允许说法：在 seed 固定、quote-free、≤500 chunks/doc、约 1% 容差内 chunk-count-targeted 的单条 distractor 实现下，chunk 池翻倍使 top-5 候选重叠明显下降、约 1–2.7 个 top-5 槽位被新 distractor chunks 占据；多数集合点估计下降（单集合最高 −16.67pp），但 exact 检验不显著，且未达到 ±10pp 等价判据（inconclusive）。这比 77→154 doc-count 臂更强地显示 distractor 对排名/候选池的实际影响，但仍条件于该 seed 语料实现。
- 禁止说法：“chunk 翻倍后稳健/无影响/等价”；“显著退化/显著优于”；“仅改变 chunk 数”（文档长度/文档数/单篇长度分布同时变化）；“无偏全量语料”；“same qrels 所以索引不变”（BM25 IDF/候选池已变）；“top50 overlap 低是 rerank 的错”无 candidate oracle 证据（本轮已报 all_required_units@50 下降，但未算每个 unit 的 candidate oracle@50 单独表）。
- 停止条件（按顾问）：本臂 CI 宽、n 小、单 seed；停止继续堆 corpus（不再扩到 2×以上）；若继续，应（a）预注册正式 δ 与 co-primary 判据；（b）多 seed/多 distractor 实现报告语料抽样方差；（c）补 semantic near-duplicate/shingle 审计与 candidate oracle recall@50 逐 unit 表；（d）固定 generator/answer rubric 后才谈 answer accuracy。

## 4. 产物

- `advisor_prompt_rag_chunkmatched.md` / `advisor_reply_rag_chunkmatched.md`
- `sample_distractors_chunkmatched.py` / `distractor_chunkmatched_docs.txt` / `distractor_chunkmatched_meta.json` / `candidate_doc_chunks.json`
- `build_chunkmatched.py` / `rag_chunkmatched_bge_v2.db` / `corpus_stats_chunkmatched_bge_v2.json`
- `verify_corpus_chunkmatched.py` / `corpus_chunkmatched_verification.json`
- `results_cm_orig28_mmarco.json` / `results_cm_advisor12_mmarco.json` / `results_cm_paraphrase12_mmarco.json` / `results_cm_multi21_mmarco.json`
- `eval_distractor_chunkmatched.py` / `distractor_chunkmatched_results.md/json`
