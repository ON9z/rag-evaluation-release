# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-34五bank发现剔title-only chunks重建body-only索引后 BASE all@5 4升1平0降、RERANK 3/2/0、FUSE 2/2/1（P2R24 C004降）；但P2R-31 bank（新快照n=9；DB rag_p2r31_corpus_bge.db 744 chunks，title139/body605；MiniLM token max230≤256）因未存full-100 raw被P2R-34排除。拟P2R-37把该检验扩到P2R-31（无新作者/judge）：在同DB/同frozen queries_en/gold上从零重建 full索引（BASE/RERANK/FUSE）与 body-only索引（BASE_nf/RERANK_nf/FUSE_nf，BM25 body IDF重算）；正控=full三臂top5/top10 IDs须与冻结p2r31_results.rows逐query一致（不存full分数）；primary=all@5 BASE_nf vs BASE、RERANK_nf vs RERANK；次FUSE、all@10、micro/any/docrep/cand_all/title_top5=0；token/乱序/候选100；n=9；post-hoc；无p/CI；不称修复/提升/确认/泛化。问：设计成立？正控（仅top5/10）/索引/B/C/Stop/禁语缺什么？

---

## 顾问答复

可成立为post-hoc敏感性检验，但正控仅top5/10不足：不能证明full索引、候选池、BM25/embedding等价；若无冻结top100/候选ID，只能称“有限一致性”，不得称重建等价/复现。应补逐query top100或全候选ID/rank及并列规则一致；否则降级，任何不一致即停。索引须锁定744/605 IDs、文本及title/body剥离规则、tokenizer/模型/归一化、BM25 k1/b与body IDF重算、query预处理、候选100、并列/乱序不变性；title_top5=0仅审计。B/C预注册配对比较（BASE_nf–BASE、RERANK_nf–RERANK；次FUSE/all@10），保留逐query方向计数与ID；n=9、无p/CI，micro/any/docrep/cand_all仅描述。Stop：正控、计数/ID、token>256、候选不足、query/gold变动或非确定性任一失败即停报不可判定。禁语：禁修复/提升/确认/泛化，慎用复现/等价；仅述post-hoc描述性差异。
