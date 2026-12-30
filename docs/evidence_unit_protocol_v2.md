# E0：Evidence unit / negative / 分母协议（冻结草案）

依据 `advisor_reply_rag_expand_next.md`：在扩 corpus 前先冻结证据单元、分母、负例协议；当前已扩到 multi39（39 条 / 78 必需 unit）。全部 synthetic LLM 产出标 `human_certified=false`。

## 1. `evidence_units.jsonl` 字段（当前 90 units = 12 single + 78 multi）

| 字段 | 含义 |
|---|---|
| `query_id` | A01–A12（single12）或 M01–M08 / Q01–Q13 / R01–R18（multi39） |
| `stratum` | `advisor12_single` 或 `multi39_AND` |
| `unit_id` | `A01_U1`… / `M01_A`、`M01_B`… |
| `doc_id` | 源文档路径 |
| `char_start` / `char_end` | quote 在源文档原始文本中的字符偏移（0-based, half-open）；27/28 exact、1/28 whitespace_stripped（S05/A05） |
| `quote` | 逐字（或去空白等价）证据片段 |
| `required` | 当前全部为 true（single12 是唯一必需 unit；multi39 是 AND 必需） |
| `logic` | `single` 或 `AND`（未来 OR/备选需存布尔公式） |
| `author` | 全部 `synthetic_llm` |
| `human_certified` | 全部 false（没有人类标注/仲裁） |
| `match_mode` | `exact` 或 `whitespace_stripped` |

**覆盖规则冻结**：unit 被 top-k 覆盖 ⇔ top-k 中某 chunk 的 text（去空白归一后）包含该 unit 的完整 `quote`（等价于 chunk ∈ acceptable_chunks）。不采用跨 chunk 拼合 quote；跨 chunk 切割会记 chunk-boundary 假阴性。

**必需性限制**：`required=true` 只表示出题模板声明该 unit 必需；没有 answer rubric 下不能叫严格“充要条件”；真正 remove-one 必要性需人工/独立复核，当前标 `not_certified`。

## 2. 指标（canonical）

- `required_unit_recall@5 = mean_q(covered_units(q)/m_q)`（旧称 evidence_recall@5）
- `all_required_units@5 = 1[covered_units(q)=m_q]` 的比例（旧称 all_evidence_completeness@5）
- `any_unit@5 = 1[covered_units(q)≥1]` 的比例
- `candidate_any_unit@50` / `candidate_all_units@50` / `doc_coverage@50`：first-stage top-50 候选诊断；与 top5 指标的差度量排序/截断损失，不能混口径。
- 查询按层分报（single12 / single2 / multi39 / paraphrase / designed negatives），**不 pool 成总平均**；多 unit 嵌套在 query 内，不能把 unit 当独立 n。

## 3. Designed negatives（受控语料缺失负例）协议

- 定义：`designed_corpus_absent_negative`（相对固定 corpus snapshot，**不等于**绝对不可答）。
- 构造条件：与 answerable twin 同模板，只改一个必需 slot；新 slot 的实体/数字 `altered_detail` 必须在该 corpus 的**全部 chunk** 中 lexical absent（程序全量检查）；semantic absent 只能由 LLM 复核并标 synthetic；`human_certified=false`。
- 负例不进 hit@5 分母；单报：
  - `negative_lexical_hit@5`（若 altered_detail 全库 absent，则恒 0，只作污染诊断）；
  - `negative_origin_doc_hit@5`（双胞胎原 gold_doc 是否在 top5，仅诊断）；
  - abstention/拒答正确率：无 generator 时 unavailable，不得用关键词缺失冒充拒答。
- 若 altered_detail 在 corpus 任意 chunk 出现 ⇒ 该负例污染，丢弃并报失败率。

## 4. 当前的 E0 重算（multi39，top5 vs top50；详见 `evidence_units_eval.md`）

见 `evidence_units_eval.md`（n=39）：`all_required_units@5` mmarco：dense 2.56 / BM25 64.10 / RRF 28.21 / mmarco 5.13 / BGE 71.79%；`all_required_units@50` BM25 84.62 / RRF/mmarco/BGE 82.05 / dense 17.95%。mmarco 与 BGE 同候选池，差异在 top-5 排序保留；n=39 synthetic，仅探索性。

## 5. 停止/升级条件

- quote 不能 100% 定位到 canonical doc/char span ⇒ 停止扩量。
- AND 层的 remove-one 必要性不能按模板说明（≥8/8 或标 not_certified）⇒ 停止称充要。
- 若主层某方法 ≥95% 或所有方法 ≤5% ⇒ 改难度/负例，不扩量。
- 负例 `altered_detail` 在 corpus 全量出现 ⇒ 重做，不进分母。
