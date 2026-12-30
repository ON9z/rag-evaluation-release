# P2R-28 报告：新外部语料检索检查点（2026-12-30 UTC 快照；150 docs/760 chunks；20 对→13 clean；2026-12-30）

> 标签：`new_external_corpus_retrieval_checkpoint_dec2026`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r24/p2r27_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r28_prereg.md`；各阶段 preflight/manifest_pre 先行；顾问 `advisor_reply_p2r28.md`；运行前审计 `worker_p2r28_design_audit.md`、`worker_p2r28_stats_audit.md`。n=13 eligible；无 p/CI/bootstrap。

## 1. 设计
- 语料抓取：as-of 2026-12-30 UTC；categories cs.CL/cs.LG/cs.CV/cs.AI/cs.IR 各 1 次 arXiv API（sortBy=submittedDate desc, max_results=40；5 次 HTTP 200 原始 XML 冻结于 `p2r28_raw/`；sha 见 `p2r28_fetch_meta.json`）；published 2026-12-24T09:59Z–2026-12-28T18:59Z。
- 解析与去重：200 条原始→missing 0→fetch 内重复 33→去重后 167→旧池匹配 0（旧池 949 ids/951 titles/949 abstract 指纹：ext DB 255 ∪ p2r9_ext_docs 364 ∪ arxiv_public_docs 330）→按冻盐 `p2r28-20261230` 哈希截取 150 docs（各类目：cs.CL 32、cs.LG 32、cs.CV 29、cs.AI 23、cs.IR 34）。
- 新 DB：`rag_p2r28_corpus_bge.db`（只含新 docs；旧 DB 哈希未变）；P2R-9B 同代码切块（MAX500/MIN10/OV100），150 docs→**760 chunks**；bge-small-zh-v1.5 max512 normalize 嵌入；与旧池 id/title/摘要指纹零交；DB sha `1bebcb09…`。
- 配对：新 DB 内存储 bge 均值归一化余弦降序不重叠贪心 20 对（40 docs；cos 0.839–0.883）；`p2r28_pairs20.json`（sha `d01bebd2…`）。
- 作者：DeepSeek v4 flash API 5 批×4（seed 20261259；P2R-10 规则；pid P2R28Cxxx）；5/5 首次通过。
- 确定性 gate（含 title-only quote 检查）：usable 13/20（unusable 7：C002,C004,C005,C007,C012,C017,C018）；deterministic pass 13/13；excluded 0。
- clean audit：DeepSeek v4 flash（同作者家族，非独立，披露；模板不含“独立”）；3 批 13/13 PASS；技术失败 0。
- 资格：13 条 clean queries 的 26 units quote 在其 doc chunk body 中 N 匹配均 ≥1（0 命中 0；multi units 4：C006-B[157,158]、C009-A[344,345]、C013-A[629,630]、C020-B[274,275]）；eligible n=13（≥8）。
- 翻译：DeepSeek v4 flash 13/13；QA 无 CJK、实体子串核对无缺（C019 的 LLM 在 LLM-based 中，连字符切分误报已按子串复核）、无新增数字；无回译（限制）。
- 检索：冻结栈（MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512 batch32 sigmoid；top100；query_en）在**新 DB**运行；token 1300 对 max241（>512=0）；重复 max|Δ|=7.75e-7、top5 无差异；ties 6 组 sorted；候选 100 unique；B=100，N_chunks=760；preflight 先行。

## 2. 结果（exact counts；n=13，units=26；无 p/CI/bootstrap）
### 2.1 损耗表
- 抓取 200 → missing 0 → 重复 33 → 旧池 0 → 截 150（去重后 167，截 17）；20 对 → usable 13（unusable 7）→ deterministic pass 13 → audit PASS 13 → eligible 13（0 命中 0；multi units 4）。
### 2.2 各臂汇总（all/any/docrep/cand_all 分母 n=13；micro 26 units）
| 臂 | all@5 | all@10 | micro unit recall@5 | any@5 | doc_represented@5 | candidate_all@100 |
|---|---|---|---|---|---|---|
| BASE | 3/13 | 11/13 | 53.85% | 11/13 | 11/13 | 13/13 |
| RERANK | 2/13 | 6/13 | 50.00% | 11/13 | 13/13 | 13/13 |
| FUSE | 3/13 | 10/13 | 53.85% | 11/13 | 13/13 | 13/13 |
### 2.3 逐 query（all@5 / 覆盖 units @5）
- C001 0/0、0/1、0/1；C003 0/1、0/0、0/0；C006 1/2、0/1、0/1；C008 0/1、0/1、0/1；C009 1/2、1/2、1/2；C010 0/1、0/1、0/1；C011 0/0、0/1、0/0；C013 0/1、0/1、1/2；C014 0/1、0/1、0/1；C015 1/2、0/0、0/1；C016 0/1、1/2、1/2；C019 0/1、0/1、0/1；C020 0/1、0/1、0/1（顺序 BASE/RERANK/FUSE）。
### 2.4 配对臂间转移（all@5；n=13）
- BASE→RERANK：improved 1（C016）/ same 10 / worse 2（C006,C015）。
- BASE→FUSE：improved 2（C013,C016）/ same 9 / worse 2（C006,C015）。
- RERANK→FUSE：improved 1（C013）/ same 12 / worse 0。
### 2.5 敏感性（仅描述）
- cos≥0.86 子集 n=3：BASE all@5 1、RERANK 0、FUSE 0；all@10 3/1/1；micro 50.0/33.33/33.33%；docrep 3/3/3。
- 剔除 multi-acceptable queries（n=9）：BASE all@5 1、RERANK 1、FUSE 1；all@10 7/3/7；micro 均 44.44%。
- 逐 query 留一 all@5 范围：BASE 2–3、RERANK 1–2、FUSE 2–3；multi units 4；audit ISSUE 无；candidate_all 13/13。

## 3. 解释与边界
- 新快照语料（150 docs/760 chunks；40 新 docs 成 20 对）13 条 eligible clean queries 上：all@5 BASE 3/13、RERANK 2/13、FUSE 3/13；all@10 BASE 11/13、RERANK 6/13、FUSE 10/13；micro 53.85/50.00/53.85%；doc_rep 11/13/13（BASE/FUSE → RERANK 13）。配对 all@5：BASE→RERANK +1 改/2 差；BASE→FUSE 2 改/2 差；RERANK→FUSE 1 改/0 差。RERANK 在该新语料上 all@10 低于 BASE/FUSE，仅描述；与新 DB 池大小（B/N=100/760）、新语料分布、翻译、同族作者/审计等有关，不作归因。
- 新语料为单一 2026-12-30 快照、固定 5 类别 top-40、哈希截取 150 docs、非随机/非代表性；作者见两文全文；quote 逐字抄摘要；源 doc 在索引内；DeepSeek 兼作者/审计/翻译（同族，非独立）；无 human/第三家族；英文摘要用中文 bge 仅作配对（不参与检索）；无回译；n=13 单条 7.7pp；与旧 bank/P2R-24/P2R-27 数据库、n、作者、cos 带、池大小均不同，仅并列不 pool/比差值；不称独立/外部验证/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：独立/外部/held-out/验证/确认/证明/复现/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/胜出/修复/排序；随机/代表 arXiv 或 255；P2R-16/P2R-24/P2R-27 复现；reranker 有效；clean 真值；独立审计；无偏/金标准；`confirmatory_supported=0`。
