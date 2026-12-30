# P2R-4 检索 pilot 预注册（2026-12-25；探索性，非 confirmatory；final24 post-filter feasibility bank）

> 依据 `advisor_reply_p2r4.md`：P2R-3 之后最小下一步是先做预注册锁定基线检索 pilot，不扩 corpus/不追 560；final24 是过滤后 feasibility bank，不代表总体分布，不验证 P2R-3 原始构念效度；只跑一次，不看结果调参。

## 1. 查询与语料（locked）
- 查询：`p2r3_final24.json` 的 24 条 clean query（P2R-3 预注册过滤管线 final set）；每条 2 个 required units：quote1→A_doc、quote2→B_doc；acceptable chunks = 在对应 doc 的 chunk 中 N(text) 完整包含 N(quote)（用定义 v3 canonical N；复核与 validation acc1/acc2 一致，若有差异报告并停）。
- 语料：`rag_p2_arxiv_bge.db`（330 docs / 1524 chunks；chunk 500/100；heading+text；嵌入由 `models/bge-small-zh-v1.5` 对 heading+"\n"+text 编码，无 query prefix；同 P2/P2R）。
- 数据局限必须披露：24 条是 P2R-3 clean 过滤后子集；48 docs 在 final24 内互异（来自 36 doc-disjoint），但与旧 P2R-2 pilot 有 doc 复用（19/72 在 attempt 层已披露）；n=24 小、非总体代表；结果只描述这 24 条。

## 2. 预注册锁定检索配置（同 P1）
- **Dense**：`models/bge-small-zh-v1.5`，query prefix `为这个句子生成表示以用于检索相关文章：`，max_seq_length=512，normalize embeddings；query 编码设备 cuda。
- **BM25**：jieba 分词，k1=1.5, b=0.75；中文 query vs 英文摘要——仅作 **locked legacy diagnostic**，不据此推断 BM25 弱/稠密优/RRF 有效。
- **RRF**：k=60；Dense + BM25 各 top50 融合得 top50。
- **Hybrid+Rerank**：RRF top50 候选 → `models/bge-reranker-base`（CrossEncoder，cuda，原 query 文本 + chunk 文本，不逐个调权重/不调阈值）→ 按分数排序 top50。
- 四臂同 B=50 候选深度、同候选文本、仅跑一次；不比较 mmarco、不调 alpha/权重/rerank 模型；GPU 与超参固定；记录 latency 仅诊断。

## 3. 指标（definitions_v3 canonical；描述性）
- **主描述性**：`all_required_units@5;B=50`（两 unit 的任一 acceptable chunk 都出现在 top5，m=2）。
- Secondary：`all_required_units@10;B=50`、`unit_recall_micro@5`、`unit_recall_macro@5`、`any_unit@5`、`doc_represented@5`、`distinct_acceptable_source_all@5`、`candidate_all_units@50`、`candidate_unit_recall@50`、`candidate_any_unit@50`、`candidate_doc_represented@50`。
- 定义说明：`all_required_units@k` 只是 quote-anchor chunk 覆盖代理，**不是 answer correctness / semantic sufficiency**；`doc_represented` 必要非充分；acceptable multi-chunk 命中任一即 unit hit；candidate@50 vs @5 差值用于定位候选覆盖 vs 排序损失，不作因果/机制归因。
- 只报 exact 24-query mean + 逐条细节；可附 Wilson 95%（标注描述性、非推断）；不跑显著性、不外推。

## 4. 执行与停止线
- 脚本 `eval_p2r3_retrieval.py` 一次运行；不重跑择优；不按结果改 query/样本/阈值/reranker/权重；不补样；不用 usable 重新筛选。
- 输出：`p2r3_retrieval_results.json`、`p2r3_retrieval_report.md`；报告逐条 24 条 top5/top50 覆盖与 miss 类型（候选缺失 vs 排序失败）。
- 停止：运行一次→描述性报告→停止；不改口径。若 gold mapping 复核不一致或缺失 → 不运行/停止报告。

## 5. 不做
- 本轮不做 decomp A3/子查询、不做 answer generation、不做 560 扩展、不做 corpus 扩池；若未来做 decomp，须新预注册。

## 6. 不能说的话
- 不能说 P2R-4 验证了 P2R-3 构念效度；不能说 final24 代表总体 query；不能说 BM25 弱证明 dense 好；不能说 all_required_units@5=1 等于答对/语义充分；不能说 doc_represented@5 足够；不能把 n=24 描述性当 confirmatory 或外推到 560；不能把 P2R-2 Stop 翻案。
