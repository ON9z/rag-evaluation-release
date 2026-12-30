# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-24/27扩样均在ext DB 255旧池（cos下降、收益递减）。拟P2R-28新语料检索检查点：从export.arxiv.org API抓最近提交（sortBy=submittedDate desc）cs.CL/cs.LG/cs.CV/cs.AI/cs.IR 各类40条摘要；按arXiv canonical id（去vN）与old 255 doc ids/title去重；取≤150 docs；按P2R-9B同法切块（title chunk + abstract 500字符/stride400）并用本地bge-small-zh-v1.5(max512,normalize)建新DB；新DB内余弦降序不重叠贪心取20对（40docs）；DeepSeek作者5批×4(P2R-10规则)；确定性gate+DeepSeek clean audit（同族披露）；<8 clean Stop；译EN DeepSeek；冻结检索栈BASE/RERANK/FUSE（MiniLM/BM25/RRF k60/BGE reranker；top100；新DB）；all@5 primary；n≈8–20 exact counts；无p/CI/bootstrap；不称验证/独立/泛化/accuracy。问：设计成立？新语料抓取/去重/时间窗/类目/旧语料隔离/新DB chunk一致性/审计同族/与旧bank关系/Stop/禁语缺什么？

---

## 顾问答复

基本成立，可作探索性all@5描述；但须补冻结点：①抓取：固定UTC快照日/提交时间窗（“最近”改明确区间）、各类目40是去重前/后、跨类目与跨版本重复、API限速重试、保存原始XML及哈希。②去重：canonical id去vN＋标题规范化（大小写/Unicode/标点/空白），旧255的id+标题须可匹配；补摘要指纹查近重复。③旧隔离：新DB只含新docs，旧255/旧bank不合并、不重采样；声明与旧bank并列探索关系。④新DB：P2R-9B代码/版本、title格式、500/400切块、bge revision、normalize、索引schema冻结；定义chunk到doc的top5聚合。⑤审计：固定gate/clean定义、排除理由、盲化作者批号、模型版本/温度/提示；同族仅披露，不作独立审计。⑥Stop：以clean对数计，<8即停且只报流程计数；n=8–20精确计数，无p/CI/bootstrap。⑦禁语：固定词表（验证/独立/泛化/accuracy等）并查正文、图表、代码；避免暗示性断言。缺这些则设计不完整。
