# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-25/22/32后最大缺口：无第三judge家族/human。发现本地缓存有Qwen2.5-3B-Instruct（非DeepSeek/Hy4.1家族）；探针fp16+贪心+单数字prompt可输出单数字0/1/2（~0.3–1s/项，GPU 6.17GB显存可载）。拟P2R-33第三家族粗判：对已冻结三answer-level数据集（P2R-21 120项、P2R-23C 40项、P2R-25 50项，共210项；同上下文/候选答案/gold，来自各judge prompts）用Qwen单数字prompt（同context-aware 0/1/2定义；不要求8字段）逐项贪心打分一次；解析strip后单digit 0/1/2否则NA；若有效<90% Stop；与DeepSeek D1 run1/Hy4.1 H1 run1 逐项 exact/adjacent/direction/QWK；Qwen下臂score2/配对转移；三数据集分开不pool；无p/CI/bootstrap；post-hoc；Qwen 3B弱、非human、单次、只看score。问：设计成立？prompt/上下文长度/量化或fp16/解析/NA/顺序/Stop/禁语缺什么？

---

## 顾问答复

基本成立，但仅限post-hoc描述性第三家族粗探针；不能称填补human/强judge缺口。需补齐：
①冻结prompt：模型commit/tokenizer/chat template/system、0/1/2完整语境定义、仅单数字、greedy参数/seed/max_new_tokens/stop；gold仅评估用，除非原prompt含；context与候选顺序同原run并记录。
②上下文：报每项token数(min/median/max)与窗口；禁静默截断，溢出预定义NA/停。
③精度：先测bf16/fp16峰值显存+KV；6.17GB很紧，量化须报方法/位宽并作敏感性，不得称fp16；batch=1。
④解析：strip后仅完整匹配^[012]$，不抽文本数字；存raw；NA按各数据集及总分别报，任一<90%停；失败/重试规则先定。
⑤指标：NA不插补；exact/adjacent/direction(含tie)/quadratic QWK及3×3配对转移只在双方有效完整配对计算；score2单列；分数据集报N/NA，不pool、无检验可行。
禁语：验证/证明/替代human/共识/一致性高/泛化/稳健/显著/无偏/填补缺口；改称“描述性跨家族粗判探针”。
