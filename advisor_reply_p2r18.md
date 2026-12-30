# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤500字）。P2R-17C（P2R-10 bank 24q，5 arms，Hy4.1 LLM judge）发现 ORACLE2（仅2个 quote chunks）19/24 score2、5/24 score<2（HQ04/06/14/20/24 多为遗漏 gold answer 细节/限定，HQ20 相反）；说明 quote-anchor coverage 不保证 gold_answer 全部事实在上下文。拟 P2R-18 只加 1 臂 ORACLE_DOCS：两篇 gold docs 的全部 chunks（~10 chunks，长度远大于 5）的上下文，同生成器 DeepSeek、同安全 prompt、按实际 doc 冲突分批生成 24 答案、Hy4.1 同 rubric judge 2 batches×12（seed20261252，仅此臂，judge 不知臂）；与 P2R-17C 冻结五臂只并列比较（不重跑），配对 ORACLE2→ORACLE_DOCS 用已有分数（不同 judge 调用披露）；n=24 无 p/CI/bootstrap；禁称 answer accuracy/部署/等预算/必要充分/因果。问：能否冻结？还缺什么/不能说什么？

---

## 顾问答复

可有条件冻结为描述性单臂补充，不能冻结为效应/因果检验。须补齐并固化：doc IDs、分块哈希、顺序、拼接/截断及token数；DeepSeek快照、温度/seed/重试/失败处置；冲突分批与24题映射；17C旧评分哈希；Hy4.1快照、rubric锚点、12题批次组成/顺序/seed/解析重试/盲法；预注册主指标（score2计数或比例，余仅探索）及不剔样。固定seed并非可复现。DOCS同时改变块数、长度、文档覆盖与冲突；且judge调用/批次与旧ORACLE2不同，故只能按题号跨批描述，不能称严格配对或归因于anchor/长度。若需配对推断，应同批盲评两臂（可只重评不重生成）或重复judge报一致性。不可称：准确率、显著/提升、p/CI/bootstrap、泛化、部署、等预算、必要/充分、因果、真实错误或gold遗漏已核实、DOCS解决覆盖、长上下文更好；也不能把score<2当answer accuracy失败。只能限定该24题及指定judge下的rubric分数分布/方向，并披露跨调用、批次依赖与人工例证。
