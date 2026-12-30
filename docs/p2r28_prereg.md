# P2R-28 预注册：新外部语料检索检查点（2026-12-30 UTC 快照；≤150 docs；20 对→clean）

> 依据 `advisor_reply_p2r28.md`、`worker_p2r28_design_audit.md`、`worker_p2r28_stats_audit.md`。**本 prereg + 各阶段 preflight/manifest_pre 先行。** 不写旧 DB/旧 docs。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="new_external_corpus_retrieval_checkpoint_dec2026"`；`blind_to_trigger_evidence=false`；`p2r24_result_visible=true`；`p2r27_result_visible=true`；`design_origin="post_hoc_after_p2r27_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 语料抓取：**as-of 2026-12-30 UTC**；categories cs.CL, cs.LG, cs.CV, cs.AI, cs.IR；每类 1 次请求 `https://export.arxiv.org/api/query?search_query=cat:<cat>&sortBy=submittedDate&sortOrder=descending&start=0&max_results=40`；User-Agent 固定；请求间隔 3s；失败同 URL 重试 1 次仍失败 → Stop；保存原始 XML `p2r28_raw_{cat}.xml`、URL、UTC 时间、HTTP 状态、sha256；只用冻结 XML（不再请求）。解析字段：canonical id（去 `vN`）、title（空白折叠）、abstract（空白折叠）、published、categories；缺 title/abstract 剔除并报数。
- 去重（全部在抓取后冻结）：旧池 = ext DB 255 docs ∪ `p2r9_ext_docs.json` 364 ∪ `arxiv_public_docs.json` 330（按 canonical id 并集）；归一标题 `NFKC→casefold→仅保留 a-z0-9`；摘要指纹 `sha256(N(abstract))`（N=NFKC→casefold→去空白；旧 docs 摘要取 `text` 去 `title+'\n\n'` 前缀）；排除 id / 归一标题 / 摘要指纹任一与旧池匹配者；跨类目、跨版本、fetch 内重复按 canonical id/标题/指纹去重。若去重后 docs >150，用冻盐 `sha256('p2r28-20261230|'+id)` 升序取前 150；若 docs <40 → Stop。保存 `p2r28_corpus_docs.json`（docs 列表+抓取/去重/损耗统计）与 `p2r28_corpus_meta.json`。
- 新 DB：`rag_p2r28_corpus_bge.db`（只含新 docs；旧 DB 哈希不变）；按 P2R-9B 同代码：text=title+'\n\n'+abstract；`split_sections`/`chunk_section`（MAX=500, MIN=10, OV=100）；rows=(doc_id, heading=第一行[:120], text chunk)；嵌入 `models/bge-small-zh-v1.5`（max_seq_length=512，`encode(..., batch_size=64, normalize_embeddings=True, device='cuda')`，输入 `heading+'\n'+chunk`）；chunk id 连续 1..N；断言与旧池 id/title/摘要指纹零交；N_chunks≥100，否则 Stop；保存 bge 文件哈希。
- 配对：新 DB 内按存储 bge chunk embedding 均值 L2 归一化余弦（512 维 float32），docs 两两余弦降序、不重叠贪心取 20 对（40 docs；cos 带报出）；若不足 20 对 → Stop；`p2r28_pairs20.json` 锁全文+hash。
- 作者：DeepSeek v4 flash API 5 批×4（seed 20261259；P2R-10 规则，pid P2R28Cxxx；7 键）；技术失败同 prompt 重试 1 次仍失败 → Stop。
- 确定性 gate：同 P2R-24 规则 + **quote 不得仅来自标题**（要求 N(quote) 在 N(abstract) 且在 A/B 正文内；检查 quote 出现在 title 的情况并排除/报因）；quote 原文≤100 且去空白 20–80；单问句/长度/标签/LCS≤15；answer 非空无来源标签。
- clean audit：DeepSeek v4 flash（同作者家族，非独立，披露；模板不含“独立”字样）；4 批×5 对（若 deterministic pass <20 则 ceil(n/5) 批）；7 字段 `pid,verdict,both_required,no_leak,relation_real,quotes_support,reason`；仅 PASS 入选；技术失败重试 1 次仍败 → Stop；audit FAIL 计 unclean。
- 资格：clean PASS 且每 unit quote 在新 DB 其 doc 的 chunk body 中 N 匹配 ≥1（0 命中/跨 chunk/跨 doc → ineligible 计入损耗；multi 允许并报）。**eligible <8 → Stop，不检索、不分析、不补题/不换对**；8–20 全部检索（不择优）。
- 翻译：DeepSeek v4 flash（1 call；同 P2R-24 模板；输出 `[{"id","text_en"}]`）；QA=JSON/pid/非空/无 CJK/ASCII 实体 token 保留/无新数字；失败重试 1 次仍败 → Stop；无回译（限制）。
- 检索：冻结栈（MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512 batch32 sigmoid；top100；query_en）在**新 DB**上运行；候选池 B=min(100,N_chunks) 须 100 unique；token>512/NaN/OOM → Stop；preflight/manifest_pre 先行。
- 定义 v3：units=quote1/2；acceptable=对应 doc body 含 N(quote) chunks；all@5/10（n）、micro（2n）、any@5、doc_represented@5、candidate_all@B（池内上界；报 B/N_chunks）；m=2 时 micro≡macro。
- 角色限制：新语料单快照（非随机、非代表性、非独立）；作者/审计/翻译 DeepSeek 同族（非独立）；冻结检索栈本地模型；无 human/第三家族；不跨库与旧 bank 比差值。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary**：新 DB 上 BASE/RERANK/FUSE 各自 all_required_units@5（分母 n）；逐 query 表。
- **Secondary**：all@10、micro unit recall@5（2n）、any@5、doc_represented@5、candidate_all@100（报 B/N_chunks）、配对臂间转移（BASE→RERANK、BASE→FUSE、RERANK→FUSE 的 improved/same/worse，分母 n）、top5 id、损耗表（200→去重→旧池→短摘要→截 150→20 对→usable→det→audit PASS→eligible，逐因）。
- **敏感性（仅描述）**：cos≥0.86 子集（空则写空，不换阈值）；剔 multi-acceptable queries；逐 query 留一 all@5 范围；逐类目（若有 n≥? 只列计数，不做推断）。不事后改分母/不插补。
- 与 P2R-24/P2R-27 仅并列（注明 DB、n、作者家族、cos 带、类目时窗、目标 chunk 占比不同），不合池/合分母/比差值/称复现验证。
- 不报 p/CI/bootstrap/显著性；不选 best。

## 2. Stop / 措辞
- 执行 Stop：抓取/解析/重试仍败；旧池重叠 >0；new docs <40；chunks<100；hash/模型/prompt 漂移；quote 仅来自标题导致不合格；eligible <8；token>512/NaN/候选非 100 unique；protected 改动；事后改题/指标/臂/primary/分母。
- 不能写：独立/外部/held-out/验证/确认/证明/复现/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/胜出/修复/排序；随机/代表 arXiv 或 255；P2R-16/P2R-24/P2R-27 复现；reranker 有效；clean 真值；独立审计；无偏/金标准；`confirmatory_supported=0`。
