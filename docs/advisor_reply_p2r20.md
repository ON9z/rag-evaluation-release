# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-19：同一48 items（ORACLE2+ORACLE_DOCS×24），Hy4.1 vs DeepSeek judge exact 34/48、QWK 0.41；14分歧中9条 Hy4.1=2→DeepSeek=0，DeepSeek理由均为“gold不支持的额外细节/hallucination”；原judge prompt只给 question+gold_answer+candidate_answer，不给上下文。抽查发现多条被罚细节其实出现在生成器实际上下文中（如QLoRA=Quantized Low-Rank Adaptation、冻结检索键/正交惩罚、multimodal/cross-modal）。拟P2R-20 context-aware rubric校准诊断：同48冻结items/同批/jid K001–K048/同8字段；给每个item其臂真实上下文（ORACLE2=2 chunks；ORACLE_DOCS=gold docs全chunks），明文规则：gold外的细节若被上下文支持且不矛盾不算幻觉；hallucinated_or_unsupported仅当gold与上下文均不支持或矛盾；两个judge家族都重评（DeepSeek API 8calls + Hy4.1 WorkBuddy 8calls，技术失败同prompt重试1次否则Stop）；primary=context-aware下两家exact/adjacent/direction/QWK并与原34/48、0.4079比较；secondary=各judge orig→context score迁移/臂汇总/配对方向；无p/CI/bootstrap；非独立/n=48；不称accuracy/因果/确认。问：设计是否成立？还漏什么（如上下文长度差、泄题/臂标签、rubric明文化、顺序/位置偏置）？禁语？

---

## 顾问答复

成立，但仅作冻结48条的context-aware rubric校准诊断，不能作确认/因果/总体推断。需补：①明定gold–context冲突判法，建议单列冲突，不硬判幻觉；②固定上下文截断、分块及证据顺序，报告ORACLE2/DOCS长度与结构差；③除jid外去除臂/模型标签，judge不见旧分与旧理由，统一中立包裹；④rubric给0–4锚点、supported/unsupported定义、示例及边界，先冻结；⑤记录API/模型版本、重试与原始输出；⑥预注册exact/adjacent/direction/QWK及迁移指标、并列和QWK权重；⑦承认顺序/位置、家族及非独立偏置仍在；⑧仅描述性比较。禁语：accuracy/准确率/正确率、因果、确认/验证/证明、独立、随机代表性、显著、gold标准、无偏、泛化、judge偏见已消除、context-aware更准/更公平；不用p/CI/bootstrap。
