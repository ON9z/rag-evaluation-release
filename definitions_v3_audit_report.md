# Definitions v3 audit report（2026-12-24）

## 结论
定义层审计与修订（A 阶段）完成：发现并修正规范与实现不一致、归一化未冻结、unit 原子性/分母/深度标签含糊、历史字段矛盾；未改历史 JSONL，未启动任何新模型实验。全量 canonical 重算证明 588/588 unit acceptable sets 与 legacy 逐项相同（0 mismatch），所以既有核心数字在 v3 下不变；新过 `schema_validator_v3_report.json` 9 文件 0 errors。

## 10 个关键发现
1. `definitions_spec` 把 legacy keyword / single-quote / multi-unit-quote 三套 acceptable 规则写成一套 → v3 分 anchor_type + D_u 定义。
2. normalizer 未定义；实现并存 raw `.lower()` 与去空白子串 → v3 唯一 N = remove_ws(NFKC(casefold(s)))；旧实现标 legacy。
3. `single24/para24` 全部 `gold_keywords.occurrences=[]`，single24 12 条 `lexical_support_presence=present` 矛盾 → quarantine + 派生 sidecar，不冒充原标注。
4. `doc_first_occ_hit@5` 依赖候选深度 B：multi39 B50 92.31 vs B100 89.74（mrr10 .6186 vs .6007）→ 改名 doc_first_occ_docrank@k;B，不比较优劣。
5. `all_required_units` 同 chunk 语义含糊 → 明确 unit 是判定原子，可同 chunk 覆盖多 unit；当前 multi39 0 题同 chunk 覆盖两 unit。
6. 旧 keyword 200/368 contexts 存在 gold_doc 外相同关键词出现（最多 163 chunks）→ outside occurrence 仅诊断，不并入 acceptable，`keyword_in_topk` 不可当证据指标。
7. `m=0`/`A_u=∅` 分母未定义 → m=0 NA；A_u=∅ 为 label/index defect，eligible 分母排除并报 excluded；当前 old77 x21 1/368 defect。
8. `distinct_source_all` 与 unit 覆盖被混称 → 拆 distinct_acceptable_source_all（同源不同时等价 all）与 doc_represented（必要非充分）；decomp primary 82.05→doc_represented 89.74 证明不可换。
9. evidence units stale 27/28 → 实际 90 units=89 exact+1 whitespace_stripped；annotation_protocol duplicate answerability/缺 required_quotes → v3 schema 修正。
10. 源码 `run_eval.py` doc_hit_definition 写死 top-50 → 改为动态 B 并输出 B-tagged metric_id；历史结果加 legacy alias 读取。

## 重算核对（`canonical_recompute_v3.json`）
| item | all@5/quote-hit@5 | unit recall | distinct_acceptable | doc_represented |
|---|---:|---:|---:|---:|
| multi39 BGE B50 | 71.79 | 84.62 | 71.79 | 71.79 |
| multi39 BGE B100 | 71.79 | 84.62 | 71.79 | 71.79 |
| decomp primary | 82.05 | 88.46 | 82.05 | 89.74 |
| union top50 oracle | 89.74 | 94.87 | 89.74 | 94.87 |
| secondary union→orig rerank | 74.36 | 85.90 | 74.36 | 76.92 |
| single24 BGE | 100.00 | 100.00 | 100.00 | 100.00 |
| para24 BGE | 79.17 | 79.17 | 79.17 | 83.33 |

## 不能说
- 不能说定义修订证明“所有旧数字永远不变”：只在当前 588/588 映射相同的审计下成立。
- 不能说 keyword 与 quote 规则等价：本轮只是 chunk 集相同。
- 不能说 doc_first_occ B50 92.31 > B100 89.74 表示 B50 更优（不同 B 配置，未配对检验）。
- 不能说 all_required_units 是 answer accuracy、multi-hop、或人类必要证据；unit required 仅模板声明，human_certified=false。
- 不能说 single24 12 条 lexical-support 已修正；它们被 quarantine。
- 不能说 v3 修复外部效度；独立 author/人类盲测/answer-level 校准仍未满足。

## 设计文档与记忆库已查
- 设计文档已查：`definitions_spec.md` v2/v3、`metric_registry.md` v2/v3、`annotation_protocol.md` v2/v3、`evidence_unit_protocol.md` v2/v3、`run_eval.py:1-2,21-25,85-126`、`annotate_queries.py:1-12,75-95`、`eval_annotations.py:1-20,35-60`、`parse_single2_expand.py:1-90`、`parse_multi3.py:1-70`、`eval_evidence_units.py:1-55`；外部顾问 `advisor_reply_rag_def_audit.md`；历史 `definitions_audit.md` §0–26。
- 记忆库已查：`C:/Users/<USER>\.claude\projects\C--Users-<USER>\memory` grep `归一化|normalizer|定义|充要|acceptable_chunks|doc_first`（排除备份），相关教训 `work-style-definitions-first-operational.md`、`work-style-ratio-needs-same-unit-both-sides.md`、`work-style-recount-needs-the-ledger-criterion-verbatim.md`；本报告沿用“先定义后测量、口径逐字复刻、不转述未核数字”。
