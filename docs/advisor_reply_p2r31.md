# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-29/30五bank post-hoc：reranker heading+body (RERANK_H) 相对 body-only RERANK 的 all@10 差 +3,0,+2,+2,+3（五bank全非负），all@5 差 0,+1,0,+4,+2（混合）。拟P2R-31新快照前瞻检验（2026-12-30 UTC；同5类 cs.CL/LG/CV/AI/IR 各抓 start=40 与80 两页 max40=400 raw；原始XML冻结；去重 vs 旧949 + P2R-28 150 docs；冻盐哈希截150 docs；新DB P2R-9B同款；20对；DeepSeek作者5×4；确定性gate+DeepSeek audit；<8 clean Stop；译EN；检索冻结栈+同时算 BASE/RERANK(body)/RERANK_H(heading+body)/FUSE(body)/FUSE_H；primary=all@10 RERANK_H vs RERANK；secondary=all@5及五臂汇总/转移；n≈8–20 exact counts；post-hoc hypothesis from P2R-29/30 but prospective snapshot；无p/CI/bootstrap；不称确认/验证/独立/泛化/accuracy）。问：设计成立？新快照隔离/去重/pages/臂/token/正控/Stop/禁语缺什么？

---

## 顾问答复

可成立，但仅作预注册的描述性新快照复核；时间前瞻不等于确认。缺口：
①隔离：锁API端点、抓取时刻/排序/版本；存响应头与XML哈希；证明与949及P2R-28无ID/版本/近题重复；start=40/80防翻页漂移与跨类重复，按arXiv ID+版本去重定归属；盐事前承诺，150截取规则固定。
②页面/字段：固定分页与失败重抓；明确heading/body全文来源、抽取、清洗、截断及翻译模型/失败规则。
③臂/token：冻结FUSE权重/融合、标题拼接、tie、指标分母；各臂等token、同截断及超长规则；加heading-only或乱序heading对照，排除长度混杂。
④正控/审计：设已知阳/阴对或heading扰动；明确gate规则、审核盲法与一致性阈值；冻结DeepSeek版本/温度/种子。
⑤Stop：定义clean及20→n流失，不得看结果补样；污染、正控失败、哈希/翻译/token失衡即Stop；预冻配对差、五臂汇总/转移，仅报exact counts。
⑥禁语扩至significant/support/replicate/robust/true effect/causal/confirmatory；用exploratory/descriptive。n小，不作总体推断。
