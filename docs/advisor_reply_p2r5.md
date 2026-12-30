# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-4 已跑：final24（24 clean query/48 units）上预注册锁定 P1 配置 all_required_units@5 = dense 1/24、BM25 1/24、RRF 2/24、hybrid_rerank 1/24；candidate_all_units@50 最多 4/24；BM25 17/24 query 空（纯中文 query vs 英文语料 0 CJK），RRF 17/24=dense。解释为跨语言配置/quote-anchor 候选覆盖问题，不是 RAG 无效；P2R-4 描述性非 confirmatory。
> 
> 下一步拟 P2R-5 **跨语言检索配置诊断**（新预注册，仍 exploratory / non-confirmatory；不在 final24 上选模型/调参；一次固定面板全报）：
> - 冻结 final24（24 query/48 units；48 docs；与旧 P2R-2 pilot 有复用，继续披露）；语料仍 330 docs/1524 chunks。
> - 先做一次固定 **DeepSeek v4 flash 中文→英文 query 翻译**（24 条一批；prompt 固定：忠实翻译、保留方法/模型/数据集实体名、不回答、不引入外部知识；输出 JSON {pid,query_en}；不按检索结果筛选）。翻译只作 query-side 固定变换。
> - 固定配置面板（全部同 B=50，一次运行；不选 best 当 confirmatory）：
>   A. `XL-Dense-MiniLM`: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`（本地 cache；heading+"\n"+chunk 重编码；原中文 query；max_seq=128）top50。
>   B. `EN-Dense-BGEsmall`: 现有 `rag_p2_arxiv_bge.db` BGE-small-zh-v1.5 embeddings + 翻译后英文 query（看清 query 翻译对现有 dense 的影响）。
>   C. `EN-BM25-heading`: jieba BM25(k1=1.5,b=0.75) **索引含 heading+text（follow definitions_spec §2）** + 翻译后英文 query top50（修 P2R-4 text-only 与 spec 不一致）。
>   D. `XL-Hybrid-RRF`: A 的 multilingual dense top50 + C 的 BM25 top50 → RRF k=60 top50。
>   E. `XL-Hybrid-Rerank`: D top50 → `bge-reranker-base`（cross-encoder；翻译后英文 query + chunk text；CUDA；max_length=512）top50。
>   （P2R-4 原配置作描述性 reference，不重跑调参；不比较 mmarco；不做 decomp/answer。）
> - 指标同 P2R-4 definitions_v3：主描述 all_required_units@5;B=50，secondary candidate_all@50/unit recall micro-macro/any/doc_represented/doc_coverage@B=50；exact 24 描述性，不外推/不显著性；逐条 miss candidate vs ranking 分类。
> - 问题：
> 1) 这个固定面板是否合理？是否应缩减/调整 arms（比如 B 翻译+BGE小模型 意义小、A MiniLM max_seq=128 截断；是否应只用 XL-Dense + BM25 heading + hybrid + rerank 四臂？）
> 2) 翻译应该是独立一步还是把翻译质量也审计（实体是否保留、是否引入答案/外部知识）；怎么防止“翻译泄漏/改写 query”混淆？
> 3) BM25 heading+text vs text-only 在本新预注册中应选哪个？P1 历史用 text-only 与本轮 spec 冲突，怎么记才诚实？
> 4) 是否还应该先扩 corpus 而不是继续在 24 条上试配置？还是本轮只作 config diagnostic，通过后再新 data/新 prereg 验证？
> 5) 停止线/不能说的话；尤其是不能按这些结果选 best config 然后称成功。问短答。

---

## 顾问答复

审稿结论：**P2R-5 可作为 exploratory / non-confirmatory 的固定面板配置诊断，但冻结前需修订几处；不能当 confirmatory，也不能据此选 best。**

1) **面板**：建议核心四臂 **A XL-Dense、C BM25-heading、D RRF、E rerank**；B 意义有限，最多保留为“负向/语言交换控制”，不参与“跨语言模型优劣”解释。A 的 `max_seq=128` 是重大混杂：先报告 chunk token 长度与截断率；若模型支持且可在运行前冻结，宜用更高上限或至少 256；若坚持 128，只能解释为“截断配置诊断”，不能否定 multilingual dense。B 若用现有 DB，需披露其文档表示是否与 A 的 heading+chunk 一致，否则是表示差异混杂。另需明确 D 融合的是 **A 中文 query dense + C 英文 query BM25**；E 用英文翻译 query 对混合候选 rerank。C 相对 P2R-4 同时改了 heading 与翻译，不能作单因素因果比较。英文 BM25 的 tokenizer/lowercase/标点/停用词规则须预注册。

2) **翻译**：是独立、冻结的预处理步骤，必须在检索前完成并审计。固定模型完整版本、prompt、温度/seed、日期；只传 24 条 query，不传语料、gold、检索结果；输出 JSON 哈希冻结。审计全部 24 条：实体/模型/数据集/数字/否定/比较约束是否保留；是否新增答案、证据、外部知识、检索关键词或 query expansion。独立审计；主分析按 ITT 全 24 条，另报“翻译审计合格子集”敏感性；不得看检索后改写翻译。若出现系统性改写/泄漏，停止检索解释，先报翻译审计。

3) **BM25**：新预注册应选 **heading+text**，并让 P2R-5 的 BM25/hybrid 全按同一规则。P2R-4 的 text-only 如实记为历史实现与 spec §2 不一致的 deviation/reference，不追溯改写、不重跑调参；因 C 还叠加翻译，不能拿 C vs P2R-4 声称“heading 修复效应”。若必须隔离，只能在运行前预注册一个 text-only+翻译对照臂，否则不做。

4) **corpus**：P2R-5 保持冻结的 330 docs/1524 chunks，不混入扩 corpus。先做强制 coverage audit：required units/quote anchors 是否在语料与 chunk 中可定位。若多数 unit 根本不在 corpus，配置诊断不能解决，应报告并转入下一阶段扩 corpus。24 条只够描述性 config diagnostic；即使结果看起来好，也不得在 final24 上 confirmatory 或选模型，须新数据/新 query/必要时扩 corpus 后新 prereg 验证。

5) **停止线/不能说的话**：不能按结果选 best config 后称成功；不能称 confirmatory、显著、可外推、RAG 有效/无效或“跨语言已解决”；不能把 P2R-4 reference 当正式对照；不能静默丢臂、改 prompt/max_seq/tokenizer；不能比较 mmarco、decomp、answer。若翻译审计失败、gold unit 覆盖审计显示缺失、截断严重或实现偏离未记录，应停止并报告。P2R-5 只能产出描述性模式与下一轮假设。
