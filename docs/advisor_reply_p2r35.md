# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-34发现：五bank上把title-only chunks（每篇标题重复chunk）从索引剔除重建body-only检索后，BASE all@5 4升1平0降、RERANK 3/2/0、FUSE 2/2/1（P2R24 C004降）；正控全过。拟P2R-35新快照前瞻检验：5类cs.CL/LG/CV/AI/IR各抓start=120与160两页max40=400 raw（XML冻结；去重vs旧949+P2R28 150+P2R31 150；盐哈希截150；新DB P2R-9B同款；20对）；DeepSeek作者5×4；确定性gate+DeepSeek audit；<8 Stop；译EN；同DB同时算full-index BASE/RERANK/FUSE与body-only BASE_nf/RERANK_nf/FUSE_nf（同P2R-34实现）；primary=all@5 BASE_nf vs BASE、RERANK_nf vs RERANK；secondary FUSE、all@10、micro/any/docrep/cand；n≈8–15 exact counts；无p/CI/bootstrap；post-hoc hypothesis但新快照；不称确认/验证/泛化/accuracy。问：设计成立？新快照隔离/冻结/去重/pages/两索引/正控/Stop/禁语缺什么？

---

## 顾问答复

有条件成立，须补：①隔离冻结：先时间戳预注册方案、代码、阈值；固定查询URL、类别、start/max、排序、抓取时点、arXiv版本及撤回状态，XML+manifest哈希，只写新库。②去重抽样：旧949及两150按canonical ID+版本+题/DOI去重，跨类亦去；盐哈希先定全局/分层、种子及不足150处理。start=120/160核页界、重叠漏项、排序变动和留存数。③两索引仅差title-only chunk；docs/chunk、embedding/BM25、候选预算、qrels、翻译全同，验残留与泄漏，报cand/missing及全部分母、并列、缺失。④新快照上预置阳性及阴性/身份对照，两索引盲跑，阈值先定；旧正控不替代。DeepSeek版本/提示/温度/种子、5×4、盲审和分歧裁定先冻结。⑤<8须界定为去重后可评配对单位；另定留存不足、类别缺、哈希/冻结、对照、索引不变量或审计失败即Stop，不补抓。⑥禁语加复现/确认/显著/提升/因果/可靠/优效；仅报预设探索性精确计数，次终点描述，不作总体推断；未预注册不称前瞻。
