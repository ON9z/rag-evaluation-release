# P2R-27 报告：新 doc 配对扩样（DeepSeek 作者；20 对→12 clean 检索检查点；2026-12-30）

> 标签：`new_doc_pair_expansion_deepseek_author_retrieval_checkpoint`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r24_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r27_prereg.md`；各阶段 preflight/manifest_pre 先行；顾问 `advisor_reply_p2r27.md`；运行前审计 `worker_p2r27_design_audit.md`、`worker_p2r27_stats_audit.md`。n=12 eligible queries；无 p/CI/bootstrap。

## 1. 设计
- 文档池：ext DB 255 docs；排除 `p2r10_pairs40` 去重 70 docs（含 P2R-10 bank 43 docs，bank ⊂ pairs40）与 P2R-24 pairs16 32 docs → **153 docs**（已复核 255−70−32）；按存储 `bge-small-zh-v1.5` chunk embedding 均值 L2 归一化余弦降序不重叠贪心取 20 对（cos 0.854–0.874；40 docs 零重叠、零旧/pairs40/P2R-24 重叠）；`p2r27_pairs20.json`（sha `9f8b50e…`）锁定；全文来自 `p2r9b_ext_docs.json`。
- 作者：DeepSeek v4 flash API 5 批×4（seed 20261258；P2R-10 规则；pid P2R27Cxxx）；5/5 首次通过。
- 确定性 gate：20 对全跑；usable 16/20（unusable 4：C006,C008,C013,C017）；deterministic pass 12/20（excluded 4：C002 answer_label、C010 quote1_len、C011 quote2_len、C015 query_quote_lcs）。
- clean audit：DeepSeek v4 flash（同作者家族，非独立，披露）3 批×4；12/12 verdict PASS；技术失败 0。
- 资格：12 条 clean queries 的 24 units quote 在其 doc chunk body 中 N 匹配均 ≥1（0 命中 0；multi 4 units：C003-A[497,498]、C007-A[290,291]、C014-A[64,65]、C014-B[60,61]）；eligible n=12（≥8）。
- 翻译：DeepSeek v4 flash 12/12；QA 无 CJK、无缺失 ASCII 实体 token、无新增数字；无回译（限制）。
- 检索：冻结栈（MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512 batch32 sigmoid；top100；query_en）；token 1200 对 max194（>512=0）；重复 max|Δ|=9.24e-7、top5 无差异；ties 8 组按 chunk_id；BASE 100 unique；preflight 先行。n=12，units=24。

## 2. 结果（exact counts；n=12，units=24；无 p/CI/bootstrap）
### 2.1 损耗表
- 20 pairs → usable 16 → deterministic pass 12（excl 4）→ audit PASS 12 → eligible 12（0 命中排除 0；multi units 4）。
### 2.2 各臂汇总（all/any/docrep/cand_all 分母 n=12；micro 24 units）
| 臂 | all@5 | all@10 | micro unit recall@5 | any@5 | doc_represented@5 | candidate_all@100 |
|---|---|---|---|---|---|---|
| BASE | 3/12 | 7/12 | 58.33% | 11/12 | 9/12 | 11/12 |
| RERANK | 4/12 | 8/12 | 58.33% | 10/12 | 11/12 | 11/12 |
| FUSE | 3/12 | 7/12 | 58.33% | 11/12 | 11/12 | 11/12 |
### 2.3 逐 query（all@5 / 覆盖 units @5）
- C001 0/1、0/1、0/1；C003 1/2、1/2、1/2；C004 0/0、1/2、0/1；C005 0/1、0/1、0/1；C007 0/1、0/1、0/1；C009 0/1、0/1、0/1；C012 0/1、0/1、0/1；C014 1/2、1/2、1/2；C016 0/1、0/1、0/1；C018 1/2、1/2、1/2；C019 0/1、0/0、0/1；C020 0/1、0/0、0/0（顺序 BASE/RERANK/FUSE）。
### 2.4 配对臂间转移（all@5；n=12）
- BASE→RERANK：improved 1（C004）/ same 11 / worse 0。
- BASE→FUSE：improved 0 / same 12 / worse 0。
- RERANK→FUSE：improved 0 / same 11 / worse 1（C004）。
### 2.5 敏感性（仅描述）
- cos≥0.86 子集 n=8：BASE all@5 2、RERANK 3、FUSE 2；all@10 5/5/4；micro 56.25/68.75/62.5%；docrep 6/7/7。
- 剔除 multi-acceptable queries（n=9；剔 C003,C007,C014）：BASE 1、RERANK 2、FUSE 1；all@10 5/6/5；micro 均 50%。
- 逐 query 留一 all@5 范围：BASE 2–3、RERANK 3–4、FUSE 2–3；multi units 见上；audit ISSUE 无；candidate_all 11/12。

## 3. 解释与边界
- 本扩样 20 新配对（40 新 docs，未入旧 bank/pairs40/P2R-24）中 12 条 eligible clean queries 上：all@5 BASE 3/12、RERANK 4/12、FUSE 3/12；all@10 7/8/7；micro 58.33% 三臂相同；doc_rep 9/11/11。配对：BASE→RERANK 仅 C004 改善（+1），BASE→FUSE 全同，RERANK→FUSE C004 变差（−1）。
- 与 P2R-24（n=10，Hy4.1 作者，cos .875–.921，all@5 BASE 1/RERANK 3/FUSE 4）仅并列：本扩样 cosm 更低、作者家族不同（DeepSeek vs Hy4.1）、n 不同、异质性不同；不 pool/合分母/比差值，不称复现/验证/泛化/趋势。
- 20 对是同一相似排序续段；cos 更低不等于跨域（无类目标签，只称标题异质）；作者/审计/翻译同 DeepSeek 家族（非独立；clean 率可能偏高）；无 human/第三家族；翻译无回译；4 units multi-chunk；n=12 单条 8.3pp；不称 accuracy/确认/因果/reranker 有效；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：独立/外部/held-out/验证/确认/证明/复现/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/胜出/修复/排序；随机/代表 153 或 255；P2R-16/P2R-24 复现；reranker 有效；clean 真值；独立审计；无偏/金标准；`confirmatory_supported=0`。
