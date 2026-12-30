# RAG 标注/定义协议 v3（`rag-def-v3-20261224`）

> 生效 2026-12-24；`supersedes` `annotation_protocol_v2.md`（保留可读）。依据 `advisor_reply_rag_def_audit.md`：历史 annotation JSONL 原样冻结不原地改；v3 派生 sidecar + schema validator。定义细节见 `definitions_spec.md` v3。

## 1. Schema（v3 规范；允许按层省略可选字段，但不得 duplicate key）
每条记录必须含：
```json
{
  "id": "q001", "query": "……", "corpus": "v2_77", "set": "multi39",
  "schema_version": "rag-ann-v3",
  "definition_version": "rag-def-v3-20261224",
  "query_type": "single_evidence | multi_evidence | multi_hop | unanswerable | paraphrase",
  "retrieval_answerability": "not_assessed",
  "annotation_status": "synthetic_llm | advisor_authored | legacy",
  "gold_doc": "finagent/docs/...",
  "gold_docs": ["finagent/docs/..."],
  "anchor_type": "required_quote | gold_keyword",
  "required_quotes": [
    {"label": "A", "doc_id": "finagent/docs/...", "quote": "……", "anchor_type": "required_quote", "D_u": ["finagent/docs/..."], "acceptable_chunks": [0, 1]}
  ],
  "gold_keyword": "……",
  "gold_keywords": [{"doc": "...", "keyword": "...", "occurrences": [{"start": 0, "end": 0, "text": "..."}], "occurrences_status": "annotator_or_legacy | derived_v3 | missing"}],
  "gold_quote": "……",
  "acceptable_chunks": [0, 1],
  "acceptable_chunks_rule": "v3_canonical_N_in_Du | legacy_keyword_raw_lower | legacy_quote_strip_ws",
  "chunk_id_scheme": "zero_based_matching_run_eval",
  "human_certified": false,
  "human_blind": false,
  "author": "synthetic_llm | advisor",
  "notes": "歧义/边界"
}
```
- `answerability` 旧字段语义重复（query 可答性 vs 标注状态）已拆为 `retrieval_answerability`（本数据一律 `not_assessed`）与 `annotation_status`；不得两个键都用 `answerability`。
- 对 single/para 单 anchor 层可用顶层 `gold_quote`/`gold_keyword`+`acceptable_chunks` 简式，但必须显式 `anchor_type`、`D_u`；对 multi 必须用 `required_quotes`。
- `required_quotes` 的每个 unit 必须有 `label/doc_id/quote/acceptable_chunks`；一个 unit 的 `D_u={doc_id}`；quote 必须完整落单 chunk（v3 N() 匹配），跨 chunk 则不得静默删：标 `A_u=∅` defect/ineligible 并报原因。
- `gold_keywords.occurrences` 是原作者/机器可追溯 occurrence；单24/para24 历史 `occurrences=[]` 与 `lexical_support_presence=present` 矛盾字段 **quarantine**，不得用于支持率；机器派生只写 `occurrences_status="derived_v3"`，不冒充原标注。

## 2. 标注质量与盲测协议（未满足即不得声称）
- 目标：双人独立标注 + 第三人仲裁，报告 answerable / gold doc / gold span 三项 Cohen κ；≥95% query 有明确 anchor、κ≥0.8 才称 human-certified（当前未达到：单作者/LLM，human_certified=false）。
- 盲测：写 query 者不看目标系统输出/不围绕系统词表；独立 author 与系统 builder 不同模型/人或至少独立上下文；不得知道方法/分解/评测假设（见 `heldout_prompt_audit.md`）；冻结后不改标签。
- 改写/负例：paraphrase 与 base query 按事实簇聚类，不合并独立 n；负例需 `altered_detail` 全 corpus lexical/semantic absent，且拒答需独立 judge/人工，不可用 keyword 缺失冒充。
- 停止/升级：若某层所有方法 ≥95% 或 ≤5% 需改难度/负例而非扩量；quote 无法 100% 定位 canonical doc/chunk 则停止扩量；`A_u=∅` 先查 label/chunk 边界再谈 miss。

## 3. 当前状态与 v3 审计（2026-12-24）
- 9 个 annotated 文件共 520 records/588 units：v3 canonical mapping vs legacy acceptable sets **0 mismatch**（`canonical_v3_manifest.json`）；schema/duplicate-key 校验 0 errors（`schema_validator_v3_report.json`）。
- evidence_units.jsonl：90 units=89 exact +1 whitespace_stripped（旧“27/28”只是早期子集）；全部 required=true、human_certified=false、author=synthetic_llm。
- `queries_annotated.jsonl` 368 contexts：old77 x21 无 acceptable chunk（旧 MIN_CHARS=80 滤掉 45 字短节）→ ineligible/excluded（1/368）；其余 367 eligible。旧 keyword 中 200/368 contexts 在 gold_doc 外出现同 keyword（outside occurrence 诊断），不并入 acceptable；`keyword_in_topk` 不可当证据指标。
- `queries_single24_annotated` 24/24、`para24` 24/24 `gold_keywords.occurrences=[]`；single24 12 条 `lexical_support_presence=present` 矛盾 → quarantine；派生 `single24_para24_lexical` sidecar（不原改 JSONL）。
- single24/para24/multi39 目前 0 outside occurrence；multi39 72 units 1 acceptable chunk、6 units 2 个（overlap）；0 题同 chunk 同时覆盖两 unit。
- 尚未做：双人标注/κ、人类盲测、独立 author（gate）、answer-level 人工校准、真 multi-hop/多轮。
