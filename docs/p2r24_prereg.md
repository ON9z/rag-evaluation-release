# P2R-24 预注册：新 doc 配对 + Hy4.1 出题的检索检查点（2026-12-29）

> 依据 `advisor_reply_p2r24.md`、`worker_p2r24_design_audit.md`、`worker_p2r24_stats_audit.md`。**本 prereg + 各阶段 preflight/manifest_pre 落盘后才调用对应模型。** 不改旧 bank/结果。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="new_doc_pair_mini_bank_retrieval_checkpoint"`；`blind_to_trigger_evidence=false`；`p2r16_result_visible=true`；`design_origin="post_hoc_after_p2r23c_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 文档池：ext DB（`rag_p2_arxiv_ext_bge_b.db`，255 docs/1241 chunks）中排除 P2R-10 bank 用过的 43 docs 与 `p2r10_pairs40.json` 出现的全部 docs → **185 docs**（已复核；与 P2R-6B 旧 bank 无交，因旧 bank 不在 ext DB）。同 corpus、post-hoc、非随机、非独立。
- 配对：用存储的 `bge-small-zh-v1.5` chunk embedding（每 doc 对 chunk 向量取均值、L2 归一化，512 维 float32）计算 185 docs 两两余弦；按 cos 降序、文档不重叠贪心取 16 对（cos 0.875–0.921；32 docs 零重叠）；排除任何已出现于 `p2r10_pairs40.json` 的文档/配对。配对与全文锁定于 `p2r24_pairs16.json`（sha `440d336f…`；A_text/B_text 来自 `p2r9b_ext_docs.json` 原始全文，标题+摘要，已修正旧版 body-chunks 拼接错误）。
- 作者：**Hy4.1 flash via WorkBuddy**（与 DeepSeek 不同家族；4 批×4 对，批序由 seed 20261255 交错；prompt 头部复用 P2R-10 出题规则，pid 占位改为 P2R24Cxxx；7 键 `pid,usable,query,answer,quote1,quote2,note`）；记录页脚/model；解析/技术失败同 prompt 重试 1 次，仍失败 → Stop；不补样。
- 确定性 gate（16 对全部跑，不挑对）：(a) JSON 16/16 解析，pid 精确；(b) usable=true；(c) quote1 逐字在 A_text、quote2 逐字在 B_text（N=NFKC→casefold→去空白后包含）；原文长度≤100 字符且去空白 20–80 字符；(d) query 恰一个问号且在句末、无句号/感叹号/分号/换行、长度≤120 字符、无来源标签（文本1/文本2/上述/该摘要/本文/文中/PP/P2R24C 等）、与 quote 的 N 最长公共子串≤15；(e) answer 非空、无来源标签；不合格记原因并排除（不补）。
- clean audit：**DeepSeek v4 flash API**（不同家族于作者；4 批×4 对；固定模板，含 query/answer/quotes/两篇全文；7 字段输出 `pid,verdict(PASS/ISSUE),both_required,no_leak,relation_real,quotes_support,reason`；仅 PASS 入选；技术失败重试 1 次仍失败 → Stop；audit FAIL 计 unclean 不补）；盲于作者？audit 不见 author 标签，但见文档文本；披露。
- 入选/资格：clean PASS 且每 unit quote 在其 doc 的 chunk body 中用 N 匹配到 ≥1 chunk（multi 允许；0 命中/跨 chunk 或跨 doc 该 query 判 ineligible 并排除，报告损耗）。**若 eligible clean queries <8 → Stop，不检索、不分析**；8–16 全部检索（不择优）。
- 翻译：clean queries 用 DeepSeek v4 flash API 译 EN（1 call，模板含 pid/query；输出 `[{"pid","query_en"}]`，实体/数字尽量保留；技术失败重试 1 次仍失败 → Stop；无回译（限制披露））。
- 检索：冻结栈 `eval_p2r16_heldout.py` 同配置——MiniLM snapshot `e8f8c2…`（max_seq_length/tokenizer 256）、BM25 jieba k1=1.5 b=0.75（query_en）、RRF k=60、候选 top100、`models/bge-reranker-base`（max_length512,batch32,sigmoid；输入 `(query_en, chunk body text)`）；arms BASE（dense+BM25 RRF top100）、RERANK（同候选 bge rerank）、FUSE（RRF k60(BASE,RERANK) top100）；candidate top100 必须 100 unique；token>512/NaN/OOM → Stop；preflight/manifest_pre 先行。
- 定义（v3）：每 query 两 units（A=quote1，B=quote2）；acceptable_chunks = 对应 doc 中 body 含 N(quote) 的 chunk ids（0-based internal）；unit 原子；all_required_units@5/10 = 两 units 均在 topk 的 query 数（分母 n）；micro unit recall@5 = 覆盖 units/(2n)；any@5 = 至少一个 unit 覆盖（必要非充分）；doc_represented@5 = 两 gold docs 各自在 top5 出现至少一 chunk（与 all 不同）；candidate_all@100 = 两 units 均在 top100（上界，池同）；m=2 时 micro≡macro。
- 角色限制：作者 Hy4.1 WorkBuddy；clean audit/翻译 DeepSeek；检索栈本地模型；无 human；n=eligible clean queries（8–16）；同 corpus；非随机配对；context 无；无 p/CI/bootstrap。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary**：BASE/RERANK/FUSE 各自 all_required_units@5 计数（分母 n）；逐 query 表。
- **Secondary**：all@10、micro unit recall@5（分母 2n）、any@5、doc_represented@5、candidate_all@100；同 query 配对臂间转移（BASE→RERANK、BASE→FUSE、RERANK→FUSE 的 all@5 improved/same/worse，分母 n）；三臂 top5 id 表；损耗表（16 对→usable→deterministic pass→audit PASS→eligible，逐项原因）。
- **敏感性（仅描述）**：仅 cos≥0.90 配对子集；剔除含 multi-chunk acceptable 的 query；逐 query 留一 all@5 计数（只列范围）；不事后改分母/不插补。
- 不报 p/CI/bootstrap/显著性；不选 best；不 pool 到 P2R-13/15/16 或其他 bank；不称验证/独立/外部/泛化/accuracy/reranker 有效/趋势。

## 2. Stop / 措辞
- 执行 Stop：hash/配对/文档/模型/prompt 漂移；author/audit/翻译调用或解析失败重试后仍败；<8 clean eligible；quote 0 命中导致 eligible<8；token>512/NaN/候选非 100 unique；protected 改动；事后改题/指标/臂/primary/分母。
- 不能写：独立/外部/held-out/验证/确认/证明/复现/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/非劣/等效/稳定/可靠/可复现；代表 185/255/随机；P2R-16 复现；reranker 有效；新语料；clean 真值；`confirmatory_supported=0`。
