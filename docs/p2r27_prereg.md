# P2R-27 预注册：新 doc 配对扩样（DeepSeek 作者；20 对→clean 检索检查点；2026-12-30）

> 依据 `advisor_reply_p2r27.md`、`worker_p2r27_design_audit.md`、`worker_p2r27_stats_audit.md`。**本 prereg + 各阶段 preflight/manifest_pre 先行。** 不改旧 bank/结果。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="new_doc_pair_expansion_deepseek_author_retrieval_checkpoint"`；`blind_to_trigger_evidence=false`；`p2r24_result_visible=true`；`design_origin="post_hoc_after_p2r24_p25_p26_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 文档池：ext DB 255 docs；pairs40 去重 70 docs（含 P2R-10 bank 43 docs，bank ⊂ pairs40）；P2R-24 pairs16 32 docs；余 **255−70−32=153 docs**（已核）。配对算法同 P2R-24：存储 `bge-small-zh-v1.5` chunk embedding 均值 L2 归一化 512 维余弦，153 docs 两两 cos 降序、不重叠贪心取 20 对（cos 0.854–0.874；40 docs 零重叠；零旧/pairs40/P2R-24 文档重叠）；`p2r27_pairs20.json`（sha `9f8b50e…`）锁定全文（`p2r9b_ext_docs.json`）。20 对是同一相似排序续段，与 P2R-24 不同质（cos 更低），仅并列不并池。
- 作者：**DeepSeek v4 flash API**（与 P2R-24 的 Hy4.1 作者不同；5 批×4 对，seed 20261258 交错；P2R-10 出题规则，pid P2R27Cxxx；7 键 `pid,usable,query,answer,quote1,quote2,note`）；解析/技术失败同 prompt 重试 1 次仍失败 → Stop。
- 确定性 gate（20 对全跑；同 P2R-24 规则）：JSON 20/20、usable=true、quote 逐字在 A/B 全文（N 后包含）、原文≤100 且去空白 20–80、单问句/无句号感叹号分号换行/≤120 字符/无来源标签/与 quote N-LCS≤15、answer 非空无来源标签；不合者记因排除。
- clean audit：**DeepSeek v4 flash API（同作者家族，非独立，披露）**；4 批×5 对；固定模板含 query/answer/quotes/两篇全文；输出 7 字段 `pid,verdict,both_required,no_leak,relation_real,quotes_support,reason`；仅 PASS 入选；技术失败重试 1 次仍失败 → Stop；audit FAIL 计 unclean。
- 资格：clean PASS 且每 unit quote 在其 doc 的 chunk body 中 N 匹配 ≥1 chunk（0 命中/跨 chunk 或跨 doc → ineligible 排除并报损耗；multi 允许并报）。**eligible <8 → Stop，不检索、不分析、不补题/不换对**；8–20 全部检索（不择优）。
- 翻译：clean queries DeepSeek v4 flash 译 EN（1 call，同 P2R-24 模板；输出 `[{"id","text_en"}]`）；QA=JSON/pid/非空/无 CJK/ASCII 实体 token 保留/无新数字；失败重试 1 次仍败 → Stop；无回译（限制）。
- 检索：冻结栈同 `eval_p2r16_heldout.py`（MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512 batch32 sigmoid；top100；query_en）；token>512/NaN/OOM/候选非 100 unique → Stop；preflight/manifest_pre 先行。
- 定义 v3：units=quote1(A)/quote2(B)；acceptable=对应 doc body 含 N(quote) chunks；all_required_units@5/10（分母 n）、micro unit recall@5（2n）、any@5、doc_represented@5、candidate_all@100（池上界）；m=2 时 micro≡macro。
- 角色限制：作者/审计/翻译均 DeepSeek（同族，非独立）；冻结检索栈本地模型；无 human/第三家族；同 corpus、非随机高相似配对、post-hoc；n=eligible clean queries。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary**：BASE/RERANK/FUSE 各自 all_required_units@5（分母 n）；逐 query 表。
- **Secondary**：all@10、micro unit recall@5（2n）、any@5、doc_represented@5、candidate_all@100；配对臂间转移（BASE→RERANK、BASE→FUSE、RERANK→FUSE 的 all@5 improved/same/worse；分母 n）；三臂 top5 id；损耗表（20→usable→det→audit PASS→eligible，逐因）。
- **敏感性（仅描述）**：cos≥0.86 子集（预先冻结；cos≥0.90 为空，不用）；剔除 multi-chunk acceptable query（若有）；逐 query 留一 all@5 范围；不事后改分母/不插补。
- 与 P2R-24（n=10，Hy4.1 作者，cos .875–.921）仅并列，注明 n/作者家族/cos 带/异质性/主视角不同；不 pool/合分母/比差值；不称复现/验证/泛化/趋势。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并两 judge 为真值。

## 2. Stop / 措辞
- 执行 Stop：hash/配对/文档/模型/prompt 漂移；文档重叠/泄漏；cos 越带；author/audit/翻译调用或解析失败重试后仍败；eligible <8（不补题/不换对）；quote 0 命中导致 eligible<8；token>512/NaN/候选非 100 unique；protected 改动；事后改题/指标/臂/primary/分母。
- 不能写：独立/外部/held-out/验证/确认/证明/复现/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/胜出/修复/排序；随机/代表 153 或 255；P2R-16/P2R-24 复现；reranker 有效；clean 真值；独立审计；无偏/金标准；`confirmatory_supported=0`。
