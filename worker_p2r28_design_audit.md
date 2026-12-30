# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-30）
① 能/不能：能——新快照语料（≤150 docs；贪心 20 对）上按冻结栈报 BASE/RERANK/FUSE 的 all@5 等 exact counts 与逐级损耗，属探索性 case-series。不能——独立/held-out/验证/泛化（作者见两文全文、quote 逐字抄摘要、源 doc 在索引内）；不代表 arXiv（5 类 top-40+哈希截断+类别均衡）；非跨语言（先译 EN）；同族作者/审计/翻译；单快照；不可与旧 bank/P2R-24/27 合池或比差值：新库目标 chunk 占比≈40/≤150≈27% vs 旧 40/255≈16%，all@5 机械偏易。
② 陷阱→修正：
- 抓取：“最近”随快照漂移；API 索引滞后+年末公告，12-30 单日窗口可能空 → 冻结 2026-12-30 UTC 快照：cat:X + sortBy=submittedDate desc、max_results=40，存 URL/状态/头/XML+sha 及各条 published 跨度；https+UA（默认 urllib UA 406）、间隔 3s、重试 1 次即 Stop；只用冻结 XML。
- 去重：旧 255 无摘要，指纹从 text 去 title+'\n\n' 计算（已核 255/255 前缀）；旧标题须用同一归一重算（NFKC+casefold+去非 a-z0-9），不能只归一新侧；另排除 arxiv_public_docs(330)+p2r9_ext_docs(364)（新窗口与 12/21–24 旧 doc 有交）；指纹=sha256(N(abstract))；≤150 用冻盐 sha256 截断。
- 隔离/DB：只装新 docs；旧 DB sha 不变、不写 p2r9b_ext_docs；断言与 949 旧池 id/title/fp 零交；DB 必须含全部 ≤150 docs；逐字复刻 P2R-9B：500/100、abstract>500 时 title 自成 chunk、heading=title[:120]、嵌入=heading+'\n'+chunk、id 连续；先折叠 API 换行并记录；N_chunks≥100；冻 bge/MiniLM/reranker 哈希；注意 DB 内 bge 向量不参与检索（BASE 稠密是 MiniLM），仅配对；英文摘要用 zh-bge 是构造，只报 cos 带。
- 检索：复制 eval_p2r27_retrieval.py，改 DB、assert len(chunks)==N、PROTECTED；manifest_pre 先行；BM25 停用表是中文、IDF 库内变；candidate_all@100 在小库占比更高，禁跨库比。
- 审计：同族；删 audit prompt 的“独立”措辞；冻模型/温度/seed、pid 盲化、禁重抽提 clean 率；gate labels 改 P2R28C；补“quote 不来自标题”（gate 只查 N(q)∈N(A_text) 含 title 的漏洞）。
③ prereg：冻结查询串/盐/代码与模型 hash/提示/种子/primary=all_required_units@5/三臂/损耗定义。Stop：hash/模型/prompt 漂移；类目抓取或解析失败；旧池重叠>0；new<40；chunks<100；NaN/OOM/reranker token>512；BASE≠100 unique；eligible<8；调用重试仍败；protected 变；事后改指标/分母/对。损耗逐级：200→跨类去重→旧池→短摘要→截 150→20 对→usable→det→audit PASS→quote≥1 chunk→译 EN。敏感性仅描述：cos≥0.86 子集（空则写空，不换阈）、剔 multi-acceptable、留一范围、逐类目、cos 带。措辞：“探索性检查点/单快照/exact counts, n=…, units=2n/同族非独立/与 P2R-24·27 并列不合并”。
④ 必禁：独立/外部/held-out/验证/确认/证明/复现/泛化/“新语料=外部验证”/accuracy/准确率/正确率/显著/p/CI/bootstrap/因果/机制/趋势/提升/优于/有效/胜出/修复/排序/随机/代表 arXiv 或 255/无偏/金标准/clean 真值/独立审计/reranker 有效/P2R-16·24 复现/跨语言检索；不出三臂差值或跨库对比；confirmatory_supported=0。
