# RAG 实验指标定义规格（v2；canonical 名见 `metric_registry.md`）

日期：2026-12-23。范围：本目录所有 `results*.json`、`diagnostics.json` 的指标与标签。  
原则：先写“输入集合、打分函数、比较规则”，再写指标；一个指标只有一个定义。

## 1. 数据集合

- 语料有两个版本（2026-12-23）：
  - 旧 55 篇：`rag_500_bge.db`，5775 chunks（`MIN_CHARS=80`，短于 80 字符的节被丢弃）。
  - 新 55 篇：`rag_500_bge_v2.db`，5813 chunks（`MIN_CHARS=10` 补回短节，并跳过 440 个纯标题 chunk）。
  - 旧 77 篇：`rag_expanded_bge.db`，7251 chunks；新 77 篇：`rag_expanded_bge_v2.db`，7317 chunks（跳过 549 个纯标题 chunk；已构建复核）。
  - 名义 500 字符 chunk、段落打包/硬切时保留 100 字符重叠；由于重叠前缀，实际 chunk 长度 10–600 字符（v2 55 篇均值 362，77 篇均值 365）。BGE-small token max=512，mmarco/BGE-reranker max=512。以下“`C`”默认 v2（若结果文件标注 old55/old77 则以对应 DB 为准）。
- 对查询 `q`：
  - `gold_doc(q)`：作者指定的参考文档（单个；不是唯一相关文档的证明）。
  - `keyword(q)`：作者指定的参考字符串（仅作关键词包含代理）。
  - `gold_chunks(q; C) = {c ∈ C : doc(c)=gold_doc(q) ∧ norm(text(c)) 包含 norm(keyword(q))}`（per-corpus；换 DB 后重算）。
  - `acceptable_chunks(q; C)`：本实验中等同 `gold_chunks(q; C)`，是 keyword-anchored 的“可接受证据 chunk”，不是语义充分性标注，也不是全部相关 chunk 的 qrels。

## 2. 检索方法与输出

- `dense(q)`：embedding 向量 cosine 相似度 top-50 chunk ID（BGE-small-zh-v1.5 加 query 指令）。
- `bm25(q)`：jieba 分词、BM25(k1=1.5,b=0.75) top-50 chunk ID；索引文本包含 chunk heading。
- `hybrid(q)`：`RRF(k=60)` 融合 dense 与 BM25 top-50 后的 top-50：
  `score(c)=Σ_{r∈{dense,bm25}} 1/(60+rank_r(c))`。
- `hybrid+rerank(q)`：hybrid 的 top-50 为候选，cross-encoder 打分后取 top-5；changed only reranker.
- 所有方法输出**有序 chunk ID 列表** `L(q)`。

## 3. 指标（精确定义）

### doc_first_occ_hit@k（旧 JSON 字段名 `doc_hit@k`；文档级排名命中）
对方法返回的**完整候选列表**（当前实现 depth=50 个 chunk）按 `doc_id` 首次出现去重得 `docs(q)`；`doc_first_occ_hit@k = 1[gold_doc(q) ∈ docs(q)[:k]]`（旧 `results*.json` 中字段名仍为 `doc_hit@k`，按此口径读）。
- 注意：`docs(q)` 是从完整 top-50 chunk 列表去重得到，不是只看 top-k chunk；因此 `doc_hit@5` 是“gold_doc 在去重文档排名中进入前 5”，通常比“top-5 chunk 中出现 gold_doc”宽松。
- 不是标准 Recall@k；单 gold_doc 时数值上等于 `doc_hit`（0/1），多 gold/不可答时不适用；不得写成 recall。
- `doc_first_occ_mrr@10 = 1/rank`（旧字段 `mrr@10`），rank 是 `gold_doc` 在 `docs(q)` 中的 1-based 位置（只取 `docs(q)[:10]` 判是否进入前10）；不在为 0。

### gold_doc_keyword_chunk_hit@k（主检索指标；旧称 evidence_span_hit@k）
`gold_doc_keyword_chunk_hit@k = 1[L(q)[:k] ∩ acceptable_chunks(q; C) ≠ ∅]`，其中 `acceptable_chunks(q;C) = {c∈C: doc(c)=gold_doc(q) ∧ norm(text(c)) 包含 norm(gold_keyword(q))}`（子串、大小写不敏感、单关键字 any-hit）。旧称 `evidence_span_hit@k` 已弃用，避免被误读为 semantic span hit。
- 以 0-based chunk id 计算（`top5_ids` 与 `acceptable_chunks` 必须同为 0-based）；只有 top-5 列表时只能算 k=1、5。
- 与旧 `chunk_hit@5` 的差别：旧版比较 `evidence_hit` 字段在结果 JSON 内，新版直接用标注的 acceptable chunk id，按 corpus 重算。
- 仍不是标准 recall：`acceptable_chunks` 只是单个 gold_doc 内关键词锚定的 chunk 集；它可能漏掉同义表达/其他相关文档，也不能证明“足够回答问题”。因此报告为 hit rate（any-hit），不是 recall 比例，更不是 answer accuracy。

### keyword_in_topk@k（旧称 evidence_hit@k；关键词包含代理）
`keyword_in_topk@k = 1[∃ c ∈ L(q)[:k] : norm(text(c)) 包含 norm(keyword(q))]`。
- 不是 evidence recall / answer accuracy；包含关键词不是充分条件，也不必要（同义表达）。
- `text(c)` 含 heading；因此旧表 `evidence_hit` 可能是 heading 命中，需同时看 body-only（尚未纳入旧表，扩样时补）。

### random keyword-hit baseline（仅辅助）
对 `N=|C|`、`M=#{c∈C: norm(text(c)) 含 norm(keyword(q))}`，随机无放回取 5 个 chunk 至少一个含关键词的概率：
`p = 1 − C(N−M,5)/C(N,5)`（若 N−M<5 则分母截断为 0）。
- 这是 random chunk keyword-hit 基线，不是随机检索器/随机文档基线。

### 截断（truncation）
对模型 tokenizer 计算 `len(tok(query + chunk + specials))`；超过模型 `max_length` 记为截断。
- MiniLM embedding 的 `max_seq_length=128`（来自 `sentence_bert_config.json`）。
- BGE-small embedding `max_seq_length=512`；mmarco/BGE reranker `max_length=512`。
- 500 字符 chunk（v2 55 篇 5813 chunks 实测）：BGE-small token max 504，mmarco/BGE reranker chunk token max 423、p90 321；query max 29；pair ≤455（含 special），截断 0。
- 1000 字旧 chunk 在 MiniLM 下 3095/3504 超 128；在 reranker 下 706/3504 超 512；旧结果不能直接当无偏比较。

### 延迟（latency）
当前数值 = 单查询 CPU 上方法调用耗时（不含模型加载、索引构建、并发、批处理）；仅用于同机同版相对比较，不是生产延迟。
- rerank 的 latency 包含候选生成时间（dense+BM25+RRF）和 cross-encoder predict 时间。
- 未记录 p50/p95/内存；扩样时应补。

## 4. 非定义/未测项（避免误读）

- **answer accuracy**：未测。需要 LLM generator + gold answer / judge；当前 `extractive_keyword_hit` 只是贪心选句的关键词命中。
- **标准 Recall@k**：未测。需要每个 query 的完整相关集合 qrels（多文档、多 chunk、span）。
- **citation accuracy / faithfulness / refusal**：未测。
- **RAG 广义定义**：检索 + 生成使用检索结果；本实验只有检索层 + toy extractive reader，不据此声称“完整 RAG”。
- **严格全栈 RAG**：本实验自定义清单（文档→chunk→embedding→向量库→混合→rerank→LLM→引用→召回/准确率）不是 RAG 的普遍必要定义。

## 5. 可实现的自检

`metric_selftest.py` 用合成小例子验证：
- 正确 top1 → doc_first_occ_hit@1=1、doc_first_occ_mrr@10=1、keyword_in_top1=1；
- gold 在 rank 2 → doc_first_occ_hit@1=0、doc_first_occ_hit@5=1、doc_first_occ_mrr@10=0.5、keyword_in_top5=1；
- 空结果 → 全 0；
- 重复文档 → doc 去重语义；
- 关键词只出现在错误文档 → 不判 gold chunk hit。


## 6. 定义分层（避免把架构选择当定义）

- **RAG 系统**：检索器 + 生成器/读者使用检索结果；向量库、BM25、hybrid、rerank、引用都不是逻辑必要条件。
- **全栈工程清单**：本实验选择的“文档→chunk→embedding→SQLite 向量存储→BM25+dense→RRF→cross-encoder→LLM/reader”组合；用于对比工程方案，不是 RAG 的普遍定义。
- **评测要求**：qrels/gold span、recall/hit、answer judge 等；评测指标不是系统组件，不能把“没有评测”说成“系统不是 RAG”。
- **本次实际做到的**：检索层 + extractive baseline；没有 LLM generator、引用和 answer accuracy，因此不能说“完整 RAG 已验证”。
