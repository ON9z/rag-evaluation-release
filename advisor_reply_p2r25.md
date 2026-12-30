# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-24新建16新配对→10 clean eligible查询（32新docs未入旧bank；Hy4.1 author gold/quote；DeepSeek audit/译；检索all@5 BASE1/RERANK3/FUSE4）。拟P2R-25在该新bank做answer-layer操作检查点：10查询×5臂(NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2)=50答案；DeepSeek v4 flash安全生成prompt（P2R-23C v2）；contexts=各臂实际top5 chunks（从p2r24_retrieval_raw）与ORACLE2=每unit唯一acceptable chunk（2 chunks）；judge用P2R-21 ctx_new同款context-aware rubric；10批×5项完全平衡设计（2组×5轮；每批5 unique pid、5 distinct arms；每pid跨5批遍历5臂；每臂10；JID M001–M050 seed 20261256）；DeepSeek D1 3次重复(30 calls)+Hy4.1 H1 2次(20 calls)；Primary=D1各臂score2/1/0/mean、配对臂间转移、run间一致；H1两次同表；Secondary=H1 vs D1一致、coverage all@5×score2、与P2R-21/23C仅并列；n=10非独立；无p/CI/bootstrap；gold=Hy4.1 author；D1=DeepSeek同generator（独立gold作者）；H1=Hy4.1同gold作者（独立generator）；无human；不称验证/确认/泛化/accuracy。问：设计成立？跨家族gold/生成/判分混淆、ORACLE2、10条/批次、生成暴露词、Stop/禁语缺什么？

---

## 顾问答复

不成立为验证/确认；仅可作描述性answer-layer检查点。1) 混淆：D1判分与DeepSeek生成同家族，H1与Hy4.1 gold同家族，生成-gold又跨家族，三方不可分离；D1 primary与H1一致性均不能解混淆，需独立第三方/交叉盲判或只报告混淆。2) ORACLE2须固定每unit唯一acceptable及chunk数/长度/顺序；与5-chunk臂预算不等，只作上限/manipulation check，不作同尺度比较。3) 10 pid×5臂平衡拉丁方可描述，但n=10、同pid/批/重复判分聚类非独立；无p/CI不能推断。4) 生成prompt须盲化：不出现arm/条件/ORACLE/gold/rubric/score/judge/acceptable/正确答案；噪声ID、随机chunk序、等长截断，NO_CONTEXT真为空；补prompt hash、温度/seed/top_p/max_tokens、重试/解析失败规则。5) Stop：泄漏、条件错配、缺raw、ORACLE含非acceptable、预算/顺序失衡、判分解析失败即停；禁语除验证/确认/泛化/accuracy外，加显著/证明/优于/因果/胜出/提升。缺独立盲judge、human校准、预注册阈值与失败样本处理。
