你是 RAG 实验审稿人。P2R-4 已跑：final24（24 clean query/48 units）上预注册锁定 P1 配置 all_required_units@5 = dense 1/24、BM25 1/24、RRF 2/24、hybrid_rerank 1/24；candidate_all_units@50 最多 4/24；BM25 17/24 query 空（纯中文 query vs 英文语料 0 CJK），RRF 17/24=dense。解释为跨语言配置/quote-anchor 候选覆盖问题，不是 RAG 无效；P2R-4 描述性非 confirmatory。

下一步拟 P2R-5 **跨语言检索配置诊断**（新预注册，仍 exploratory / non-confirmatory；不在 final24 上选模型/调参；一次固定面板全报）：
- 冻结 final24（24 query/48 units；48 docs；与旧 P2R-2 pilot 有复用，继续披露）；语料仍 330 docs/1524 chunks。
- 先做一次固定 **DeepSeek v4 flash 中文→英文 query 翻译**（24 条一批；prompt 固定：忠实翻译、保留方法/模型/数据集实体名、不回答、不引入外部知识；输出 JSON {pid,query_en}；不按检索结果筛选）。翻译只作 query-side 固定变换。
- 固定配置面板（全部同 B=50，一次运行；不选 best 当 confirmatory）：
  A. `XL-Dense-MiniLM`: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`（本地 cache；heading+"\n"+chunk 重编码；原中文 query；max_seq=128）top50。
  B. `EN-Dense-BGEsmall`: 现有 `rag_p2_arxiv_bge.db` BGE-small-zh-v1.5 embeddings + 翻译后英文 query（看清 query 翻译对现有 dense 的影响）。
  C. `EN-BM25-heading`: jieba BM25(k1=1.5,b=0.75) **索引含 heading+text（follow definitions_spec §2）** + 翻译后英文 query top50（修 P2R-4 text-only 与 spec 不一致）。
  D. `XL-Hybrid-RRF`: A 的 multilingual dense top50 + C 的 BM25 top50 → RRF k=60 top50。
  E. `XL-Hybrid-Rerank`: D top50 → `bge-reranker-base`（cross-encoder；翻译后英文 query + chunk text；CUDA；max_length=512）top50。
  （P2R-4 原配置作描述性 reference，不重跑调参；不比较 mmarco；不做 decomp/answer。）
- 指标同 P2R-4 definitions_v3：主描述 all_required_units@5;B=50，secondary candidate_all@50/unit recall micro-macro/any/doc_represented/doc_coverage@B=50；exact 24 描述性，不外推/不显著性；逐条 miss candidate vs ranking 分类。
- 问题：
1) 这个固定面板是否合理？是否应缩减/调整 arms（比如 B 翻译+BGE小模型 意义小、A MiniLM max_seq=128 截断；是否应只用 XL-Dense + BM25 heading + hybrid + rerank 四臂？）
2) 翻译应该是独立一步还是把翻译质量也审计（实体是否保留、是否引入答案/外部知识）；怎么防止“翻译泄漏/改写 query”混淆？
3) BM25 heading+text vs text-only 在本新预注册中应选哪个？P1 历史用 text-only 与本轮 spec 冲突，怎么记才诚实？
4) 是否还应该先扩 corpus 而不是继续在 24 条上试配置？还是本轮只作 config diagnostic，通过后再新 data/新 prereg 验证？
5) 停止线/不能说的话；尤其是不能按这些结果选 best config 然后称成功。问短答。