# E0 Evidence Unit 协议 v3（`rag-def-v3-20261224`）

> 生效 2026-12-24；`supersedes` `evidence_unit_protocol.md` v2（备份 `evidence_unit_protocol_v2.md`）。所有 unit synthetic LLM，`human_certified=false`。

## 1. `evidence_units.jsonl` 字段（当前 90 units = 12 single + 78 multi39）
| 字段 | 含义 |
|---|---|
| query_id / stratum / unit_id | A01–A12（advisor12_single）或 multi39 unit A/B |
| doc_id / D_u | 源文档；允许来源文档集 `D_u={doc_id}` |
| char_start / char_end | quote 在源文档原始文本中的 0-based half-open 偏移（历史 record 保留；当前 90 units=89 exact +1 whitespace_stripped，旧 27/28 是早期子集） |
| quote / anchor_type | 逐字（或去空白等价）anchor；`required_quote`（multi/single quote 层）或 `gold_keyword`（旧 keyword 层） |
| required / logic | 全部 currently required=true；logic=single 或 AND（当前无 OR） |
| author / human_certified | synthetic_llm / false |
| match_mode | exact 或 whitespace_stripped |

## 2. 覆盖与指标（v3；不带 B 的 @k 不得输出）
- 唯一 normalizer `N(s)=remove_unicode_ws(NFKC(s).casefold())`；`A_u(C)={c∈C: doc(c)∈D_u ∧ N(anchor(u)) in N(text(c))}`；只在该 unit 的 `D_u` 内搜索；`outside_occurrence` 仅诊断，不入 A_u。
- 覆盖规则冻结：unit 被 top-k 覆盖 ⇔ `R_{B,k}(q)∩A_u(C)≠∅`；不跨 chunk 拼合 quote（跨 chunk 为 chunk-boundary 假阴性，须先查是否 `A_u=∅` label defect）；unit 是判定原子，同 chunk 可覆盖多 unit（multi39 当前 0 题同 chunk 同时覆盖两 unit；72 units 1 chunk、6 units 2 chunks）。
- `all_required_units@k;B = 1[∀u cov_u=1]`（m>0，否则 NA）；`unit_recall_micro/macro@k;B`；`any_unit@k;B` 是 OR 必要非充分；`distinct_acceptable_source_all@k;B` 与 `doc_represented@k;B` 只做诊断（后者必要非充分；decomp 82.05→doc_represented 89.74 为例）。
- `m=0` NA 不入分母；`A_u(C)=∅` 是 label/index defect，primary 只含 eligible，报 excluded；current old77 x21 1/368 defect，其余 eligible；不得静默删。
- 查询按层分报（single12/single24/para24/multi39 等），不 pool；unit 嵌套在 query，不把 78 units 当独立 n；CI 按 query 聚类。
- `required=true` 只是出题模板声明；没有 answer rubric remove-one 人工复核，不能叫严格充要条件/人类必要证据；exact quote 覆盖不是 answer correctness/semantic entailment。

## 3. 负例（未变）
- `designed_corpus_absent_negative` 相对固定 corpus snapshot ≠ 绝对不可答；`altered_detail` 必须全库 absent；污染则丢弃并报失败率；负例不进 hit@5 分母；`negative_lexical_hit@5`（若全库 absent 恒 0 仅污染诊断）、`negative_origin_doc_hit@5`（诊断）；拒答需 generator+人工/独立校准，当前 unavailable。

## 4. v3 审计摘要（`canonical_v3_manifest.json` / `canonical_recompute_v3.json`）
- 588 units（9 files）v3 canonical sets vs legacy 0 mismatch；schema 0 errors；multi39 39/39 eligible；evidence_units 90=89 exact+1 whitespace_stripped。
- multi39 BGE baseline B50：all@5=71.79、recall micro/macro=84.62、distinct_acceptable=71.79、doc_represented=71.79；decomp primary：82.05 / 88.46 / 82.05 / 89.74（doc_represented 不可替代 all）；union top50 oracle：89.74 / 94.87；B100 baseline all@5=71.79、doc_first_occ_docrank hit@5=89.74（B50 92.31，仅不同 B 配置，不比较优劣）。
- single24 quote hit@5=100、para24=79.17（doc_represented=83.33）；single24 12 条 lexical-support 矛盾 quarantine，occurrences 派生 sidecar。
- 停止/升级条件：quote 不能 100% 定位 canonical doc/chunk ⇒ 停扩量；AND remove-one 必要性未复核 ⇒ 不称充要；某方法 ≥95%/≤5% ⇒ 改难度/负例而不扩量；负例污染 ⇒ 重做。
