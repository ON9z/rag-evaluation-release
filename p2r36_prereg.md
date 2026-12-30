# P2R-36 预注册：全新快照 + 关系预筛配对 + body-only 索引检验（post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r36.md`、`worker_p2r36_design_audit.md`、`worker_p2r36_stats_audit.md`。**抓取与关系预筛属语料/配对构建阶段，先于本 prereg 的 authoring/retrieval 冻结；其 counts 如实记录。** **`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 数据/披露
- 采纳审计意见：**不使用 P2R-35 同一快照重挑配对**；改用全新页面 2026-12-30 UTC：5 类 cs.CL/LG/CV/AI/IR × start=200,240 两页 max40=400 raw（`p2r36_raw/`，每页 40、同类两页无重；已抓 HTTP 200）。
- 去重/截取：旧池 1769 ids/1771 titles/1774 fps（ext 255 ∪ p2r9_ext 364 ∪ public 330 ∪ P2R-28 150 ∪ P2R-31 150 ∪ P2R-35 150 及其全部 raw XML）；400→dup 21→old_id 42→337→盐 `p2r36-20261230` 截 150（cs.CL 39/cs.LG 33/cs.IR 32/cs.CV 32/cs.AI 14；published 2026-12-10…27）；新 DB `rag_p2r36_corpus_bge.db` 765 chunks（title-only 计入；bge-small-zh-v1.5 同代码）；`p2r36_corpus_docs.json` / `p2r36_corpus_db_meta.json`。
- 候选配对：新 DB 余弦降序不重叠贪心 40 对（cos 0.815–0.880；`p2r36_candidate_pairs40.json`）。
- 关系预筛（已执行，探索性构建步骤）：DeepSeek v4 flash API 6 批×7（40 对 + CTRL_POS=P2R35C007 已知可用、CTRL_NEG=P2R35C001 已知不可用；固定 prompt `p2r36_relation_prompts/`）；结果：40 对中 related=yes **9**（P2R36P006,007,009,014,016,020,026,036,040）；controls：CTRL_POS=True、CTRL_NEG=False（符合）。全部 9 个 related=yes 进入作者（不再挑选/不按 cos 排序）；映射 P2R36C001..C009 按 source pair_id 升序（`p2r36_selected9.json`）；作者提示不含“预筛/cos”信息（仅两篇文本与 P2R-10 规则）。
- 作者：DeepSeek v4 flash API 3 批（4/4/1；seed 20261266；P2R-10 规则；7 键）；技术失败重试 1 次仍败 → Stop。
- 确定性 gate：同 P2R-28（quote 逐字在 A/B 正文、非仅标题；长度/单问句/标签/LCS≤15；answer 非空无来源标签）；clean audit：DeepSeek v4 flash（同族，非独立；模板无“独立”；2 批 5/4）；仅 PASS 入选；**eligible <8 → Stop，不检索/不翻译/不分析，不补样**（related=yes=9，若 clean <8 即 Stop）。
- 翻译：DeepSeek v4 flash（1 call；同模板；QA 无 CJK/实体子串保留/无新数字；无回译）。
- 检索（P2R-35 同一新建思路的两索引；本 DB 为 P2R-36 DB）：MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512/batch32/sigmoid、body 输入。**full 索引**：全部 chunks；BASE/RERANK/FUSE。**body-only nf 索引**：剔 title-only chunks（N(text)==N(heading)），BM25 在 body 语料重算 IDF/avgdl，其余同；BASE_nf/RERANK_nf/FUSE_nf。正控/不变量：title-only>0；nf title_top5=0；token MiniLM≤256、reranker≤512；乱序 rerank max|Δ|≤1e-4；候选 100 unique；无 title-only 的合成副本上 nf≡full（至少 1 query）。不满足 → Stop。

## 1. 分析（exact counts；无 p/CI/bootstrap）
- **Primary**：all@5 `BASE_nf vs BASE`、`RERANK_nf vs RERANK`（n=eligible；逐 query 2×2 转移 improved/same/worse + pids）。
- **Secondary**：`FUSE_nf vs FUSE`；all@10、micro（2n）、any、docrep、candidate_all@100、title_top5；逐 query 表；损耗表（400→dup→old→截150→40对→related9→usable→det→audit→eligible）；与 P2R-34 五 bank 仅并列（不 pool/不合并 n）。
- 不报 p/CI/bootstrap；不跨库合并；不称确认/验证/泛化/前瞻。

## 2. Stop / 措辞
- Stop：抓/解析/页≠40/页间重/旧池残余>0/docs<40/chunks<100/title-only=0/pairs<20/related_yes<8/eligible<8/hash/模型/prompt漂/token>512/NaN/候选非100/不变量/正控/翻译QA 失败/事后改口径；不补题/不换对/不重配。
- 不能写：确认/验证/证明/复现/独立/外部/泛化/显著/p/CI/bootstrap/因果/机制/趋势/提升/优于/有效/可靠/稳定/胜出/修复/准确率/accuracy/支持/一致；不称前瞻确认；`confirmatory_supported=0`。
