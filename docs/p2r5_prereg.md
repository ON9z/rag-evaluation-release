# P2R-5 跨语言检索配置诊断预注册（2026-12-25；探索性，非 confirmatory；final24 固定面板）

> 顾问 `advisor_reply_p2r5.md` + Worker7 `worker_p2r5_metric_audit.md`：P2R-5 只能作 exploratory / non-confirmatory 固定面板 config diagnostic；不能据此选 best、不能 confirmatory、不能外推。核心四臂 A/C/D/E（B 不作模型臂、drop）；BM25 按 definitions_spec §2 用 heading+text；MiniLM max_seq=256 覆盖全 chunk；翻译是 query-side confound，需独立审计。

## 1. 数据与查询（locked）
- 查询：`p2r3_final24.json`（24 clean query/48 required units；48 unique docs；与旧 P2R-2 pilot doc 重叠 11/48、exact quote 3/48、pair/query overlap 0；post-filter feasibility bank，不代表总体分布）。
- 语料：`rag_p2_arxiv_bge.db`（330 docs/1524 chunks；chunk 500/100；`build_arxiv_public_corpus.py` 以 `heading + "\n" + text` 无 prefix 编码 BGE-small-zh-v1.5）。
- Gold 复核：definitions_v3.N 重算 A_u 与 validation acc1/acc2 必须 48/48 一致、无空集、m=2；任一不一致 → Stop，不运行检索。

## 2. 固定 query 翻译（检索前完成并审计）
- 模型 DeepSeek API `deepseek-v4-flash`（与 P2R-3 author 同 family，披露）；prompt `p2r5_translation_prompt.md` sha256 `54d7d11e36770047…`；只传 24 条 pid+中文 query，不传语料/quotes/gold/检索结果；固定翻译规则（忠实、保留实体/数字/否定/比较、不回答不引入外部知识、JSON 24 对象）；一次运行，不按检索结果改写。
- **翻译审计**（检索前）：
  1) 确定性：pid 集合/顺序 24/24、query_en 非空、原 query 中所有 Latin/数字实体 token 在 query_en 中出现（不区分大小写；允许标点差异）；无新增答案性 numbers/entities（记录）。
  2) 独立异家族审计：Hy4.1 flash（WorkBuddy，不传检索结果）审 24 条翻译 fidelity/实体保留/无答案泄漏/无 query expansion；输出逐条 pass/fail + reason；任一泄漏/严重改写 → 停止检索解释并报告。主分析按 ITT 全 24 条，审计通过子集仅作敏感性；不修改翻译。
- 输出 `p2r5_queries_en.json` + prompt/reply hashes。

## 3. 冻结配置面板（一次运行；全部 B=50；CUDA；不选 best）
- **A `xl_dense_minilm`**：`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`（本地 cache snapshot `e8f8c211…`；离线加载，失败则 Stop）；`max_seq_length=256` 且 `tokenizer.model_max_length=256`（实测 max chunk 191 tokens、>256=0；128 会截断 44.3% chunks，故不用128）；输入 `heading + "\n" + text` 重编码全 1524 chunks；原中文 query 编码（无 BGE prefix）；L2 normalize；cosine；tie-break `(-score, chunk_id)`。
- **C `en_bm25_heading`**：jieba（0.42.1，冻结 run_eval tokenizer 原样：lowercase、无英文 stopword 移除、ASCII 正则、默认 STOP 中文集），BM25 k1=1.5,b=0.75，**索引 `heading + "\n" + text`（follow definitions_spec §2）**；query=翻译后英文 query；只返回 score>0（不补零）；记录 bm25_nonempty/n_candidates；tie-break `(-score, chunk_id)`。P1/P2R-4 的 text-only 记为历史 deviation，不追溯改写；C vs P2R-4 同时改 heading 与翻译，不能声称任一单因素效应。
- **D `xl_rrf`**：A 的 top50（中文 query dense）+ C 的 top50（英文 query BM25）→ RRF k=60 top50；记录 rrf_eq_a_top5/top50（BM25 空/short 时退化）。
- **E `xl_rerank`**：D top50 → `models/bge-reranker-base`（CrossEncoder，CUDA，max_length=512，输入翻译后英文 query + chunk text，tie-break `(-score, chunk_id)`）→ top50。E 的 candidate@50 与 D 相同（按构造），不把 E 的 candidate 当独立候选覆盖。
- 不做：Arm B、mmarco、decomp A3、answer generation、query expansion/同义改写、扩 corpus/560、调阈值/权重/模型/max_seq/tokenizer；P2R-4 只作 reference 引用（不重跑）。

## 4. 指标（definitions_v3 `rag-def-v3-20261224`；描述性）
- 主描述：`all_required_units@5;B=50`（两 unit 任一 acceptable chunk 进入 top5，m=2；x/24 与百分比）。
- Secondary：`all_required_units@10;B=50`、unit_recall micro/macro@5、any_unit@5、doc_represented@5、candidate_all_units@50;B=50、candidate_unit_recall micro/macro@50、candidate_any_unit@50;B=50、`doc_coverage@B=50`；逐条 unit 首次排名与 candidate miss（rank=None）vs rank>5 分类；记录 actual top50 length、bm25_nonempty、MiniLM token length/truncation。
- 语义边界：all_required_units@5 仅 quote-anchor 覆盖代理，不是 answer correctness/semantic sufficiency；doc_represented 必要非充分；m=2 时 micro=macro；candidate@50 非 oracle/Recall@50；n=24 只报 exact 24-query 均值+逐条，可附描述性 Wilson/CP（非推断），不跑显著性/p 值/单位级 CI/外推。

## 5. 停止线与定性
- 停止：gold 复核不一致/缺失；翻译审计泄漏或严重改写；MiniLM 离线加载失败或 256 下仍截断；CUDA 不可用；任一实现偏离未记录。一次运行→描述性报告→停止；不改口径/不补样/不重跑择优。
- 定性：本 pilot 仅描述该 24 条固定 bank 上的四种跨语言配置表现；不能称 confirmatory、显著、可外推、RAG 有效/无效、跨语言已解决；不能从面板选 best 当验证；必须新数据/新 query/新 prereg 才能下一步。P2R-2 Stop 不翻案；`confirmatory_supported=0`。

## 6. 资产哈希
`p2r3_final24.json` 950302e8…；`rag_p2_arxiv_bge.db` 96d6a115…；`definitions_spec.md` 14b0d773…；`definitions_v3.py` 65d30ab1…；`p2r5_translation_prompt.md` 54d7d11e…；`eval_p2r5_crosslingual.py` 29b30cce…；MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`。
