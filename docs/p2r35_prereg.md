# P2R-35 预注册：新快照 body-only 索引检验（post-hoc 新快照；2026-12-30）

> 依据 `advisor_reply_p2r35.md`、`worker_p2r35_design_audit.md`、`worker_p2r35_stats_audit.md`。**本 prereg + 各阶段 preflight/manifest_pre 先行。** 不写旧 DB/旧 docs。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="new_snapshot_bodyonly_index_check"`；`blind_to_trigger_evidence=false`；`p2r34_result_visible=true`；`design_origin="post_hoc_hypothesis_on_new_snapshot"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`；不称前瞻确认。
- 假设来源：P2R-34 五 bank 上剔除 title-only chunks 重建 body-only 索引后 BASE all@5 4升/1平/0降、RERANK 3/2/0、FUSE 2/2/1。本试验在新快照新 docs 上做同样两索引对照（post-hoc 方向、新快照）。
- 抓取：5 类 cs.CL,cs.LG,cs.CV,cs.AI,cs.IR × 2 页（start=120,160；max_results=40；sortBy=submittedDate desc；间隔 3s；固定 UA；失败重试 1 次仍败 → Stop）；原始 XML 冻结于 `p2r35_raw/`（URL/UTC/状态/sha）；断言每页 40 条、同类两页 canonical ID 无重复、page160 published 不晚于 page120（单调性允许相等）。
- 旧池：旧 949 ids（ext DB 255 ∪ p2r9_ext_docs 364 ∪ arxiv_public_docs 330）∪ P2R-28 已选 150 ∪ P2R-31 已选 150 ∪ `p2r28_raw`/`p2r31_raw` 所有原始 XML 条目（防止未选 raw 回灌）；canonical id（去 vN）+标题归一（NFKC/casefold/a-z0-9）+摘要指纹 sha256(N(abstract))（旧摘要取 text 去 title 前缀；新 raw 摘要直接）。排除任一匹配；fetch 内按 id/标题/指纹去重；若 >150 用冻盐 `p2r35-20261230` sha256 升序截 150；docs<40 → Stop；五类在选中文档中各须≥1，否则 Stop。
- 新 DB `rag_p2r35_corpus_bge.db`（只新 docs）：P2R-9B 同代码（MAX500/MIN10/OV100；text=title+'\n\n'+abstract；heading=第一行[:120]；bge-small-zh-v1.5 max512 batch64 normalize）；chunks≥100；title-only chunks（N(text)==N(heading)）>0；与旧池 id/title/fp 零交；旧 DB 不动。
- 配对/作者/审计/翻译：新 DB 余弦降序不重叠贪心 20 对（cos 带；不足 20 → Stop）；DeepSeek v4 flash 作者 5 批×4（seed 20261265；P2R-10 规则；pid P2R35Cxxx）；决定性 gate（同 P2R-28，quote 非仅标题；answer 无来源标签；LCS≤15）；DeepSeek clean audit（同族披露；模板无“独立”；ceil(n/5) 批）；<8 eligible → Stop；翻译 DeepSeek（QA 无 CJK/实体子串保留/无新数字；无回译）。
- 检索（同 DB 两索引，一次脚本）：MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512/batch32/sigmoid、body 输入。
  - **full 索引**：全部 chunks；BASE（dense top100 + BM25_full top100 → RRF）；RERANK（BASE 候选 body 输入）；FUSE=RRF60(BASE,RERANK)。
  - **body-only 索引 (nf)**：仅 body chunks（title-only 剔除）；dense top100 over body；BM25 在 body 语料重算 IDF/avgdl；BASE_nf=RRF；RERANK_nf（body 输入）；FUSE_nf=RRF60(BASE_nf,RERANK_nf)。
  - body chunk 文本/embedding 约定与 full 相同（heading+'\n'+text；reranker body）；仅候选池成员/BM25 统计与 title-only 有无不同。
- 正控/稳定性（新快照无冻结 raw，用不变量/合成）：① title-only 注入测试：全 chunks 某 query 的 full 检索 top-k 与去掉 title-only 后 nf 不同或 title 入选可检出；② 若人工构造无 title-only 的 DB 副本，则 nf 臂输出与 full 逐位相同（对至少 1 query 验证）；③ 乱序候选复测 rerank 分数 max|Δ|≤1e-4 且 top5 同；④ token（MiniLM≤256；reranker 不截断 token≤512；>512 → Stop）；⑤ NaN/候选非100 unique → Stop。

## 1. 分析（exact counts；无 p/CI/bootstrap）
- **Primary**：all_required_units@5：`BASE_nf vs BASE`、`RERANK_nf vs RERANK`（每 query 2×2 转移 improved/same/worse + pids；分母 n=eligible）。
- **Secondary**：`FUSE_nf vs FUSE`；all@10、micro（2n）、any@5、docrep@5、candidate_all@100、title_top5 计数（nf 须 0）；逐 query 表；五类分布与 per-category 计数（仅描述，类别样本小）。
- 与 P2R-34 五 bank 结果仅并列（不 pool/不合并 n/不拼分母）；post-hoc；无 p/CI/bootstrap。

## 2. Stop / 措辞
- Stop：抓取/解析/重试仍败；页≠40；同类页间重复；published 非单调；旧池/raw 残余>0；docs<40；chunks<100；title-only=0；pairs<20；eligible<8；五类任一缺失；hash/模型/prompt 漂移；token>512/NaN/候选非100；不变量/正控/翻译 QA 失败；事后改口径/指标/分母。
- 不能写：确认/验证/证明/复现/独立/外部/泛化/显著/p/CI/bootstrap/因果/机制/趋势/提升/优于/有效/可靠/稳定/胜出/修复/准确率/accuracy/支持/一致；不称前瞻确认；`confirmatory_supported=0`。
