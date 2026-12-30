# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-21/22：bank24 context-aware judge 测量显示 DeepSeek三次重复114–119/120、Hy4.1 106–108/120；P2R-23拟做 held-out answer-layer 检查点：用P2R-16的8条未入bank clean查询（HQ32,33,34,35,36,38,39,40；同corpus/author，1 doc bank overlap，5/8 topic共享，16 units/16 docs；非独立非盲），五臂NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2各8答案（DeepSeek生成，同P2R-17C安全prompt，按实际docs/chunks冲突分批）；contexts=BASE/RERANK/FUSE的P2R-16 top5 chunks（1560–2936 chars），ORACLE2=每unit首个acceptable chunk（2 chunks 1028–1195 chars）；judge用P2R-21 context-aware明确化rubric，10批×4项平衡不完全设计（J→L001–L040，每批4 unique pid，每pid跨5批遍历5臂）；DeepSeek D1 3次重复（30 calls）+Hy4.1 H1 1次（10 calls，单次噪声披露）。Primary=各臂score2/1/0/mean、配对臂间转移（BASE→RERANK/FUSE/ORACLE2等）、DeepSeek三次run范围；Secondary=H1单次臂汇总、与P2R-21 bank24描述性并列、coverage all@5×score2、run间一致性。n=8极小、同author/corpus/重叠、非独立；无p/CI/bootstrap；不称accuracy/验证/泛化/确认。问：设计是否成立？8条太少/批次4怎么排、ORACLE2多可接受chunk只取首个、DeepSeek=generator、Hy4.1一次、禁语与Stop？

---

## 顾问答复

成立，但仅作n=8描述性可行性检查，非验证/确认。8条过少，且同author/corpus、1文档重叠、5/8话题共享、非盲非独立；只能称“未入bank的held-out操作样本”，不可称独立held-out。  
批次可行：10批×4项=40；每批4个不同query，每query跨5批、五臂各一次；另平衡各臂总8次、批内臂组合及项序/批序轮换，禁同query同批。  
ORACLE2仅取首个acceptable应称oracle-first，不等于oracle上界；预先固定取法，报告可接受chunk数，并对替代acceptable做敏感性。  
DeepSeek既生成五臂答案又作D1评判，存在自评/同族偏差，不能当独立answer-layer judge；优先换独立judge，否则仅描述性并披露。D1三次只测judge重复，不测生成重复。Hy4.1一次只可描述，不能估计稳定性。  
禁语：accuracy、验证、确认、泛化、独立held-out、显著、可信结论等；改用描述/探索/一致性/run范围/与bank24并列。Stop预注册：批次均衡、调用/解析、context截断、rubric漂移、ORACLE规则、自评披露任一失败即停/重跑；若被写成验证结论即停。不做p/CI/bootstrap。
