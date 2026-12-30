你是 RAG 实验审稿人。请快速审查 v3.1 依赖登记与 claims ledger（`dependency_registry_v3_1.json` / `claims_ledger_v3_1.md`）是否符合你上一轮 S0–S9 条款，尤其：
- 依赖摘要：orig28/para28 共享28 facts、docs22(max reuse3); single24/para24 共享24 facts、同docs; multi39 39q/52docs/26 reused max2，且包含 multi21 21条与multi_synth8条；new22/expanded22独立24? 22 docs; P值清单17 JSON 410统计字段全部标 descriptive_unclustered/posthoc。
- 历史 claim 归类：BGE vs mmarco +66.67 p<1e-7 标描述大效应非确认；qcover/mmarco p=.0078 标 posthoc 诊断；decomp p=.2188 撤回趋势；C p=.0625 cluster CI[0,34.69] 方向正不确定；single24/para24 NI 禁止；distractor inconclusive；LLM judge 仅 LLM-LLM diagnostic；确认性 supported=0。
- 未存 raw ranking/author checkpoint/batch/fact_id 标不可恢复。
请指出：1) 哪些标签过度/不足（尤其 multi39 含 multi21 子集、orig28/para28、single24/para24）；2) 是否还应把旧 claim 归类为 invalid/retract（除了“趋势”外）；3) 是否存在我们漏掉的 RAG 定义充要条件/统计假设 문제；4) 下一步若资源只够做一件事，是继续等待独立 author/D gate，还是先冻结 v3.1 ledger 并停止？请简短严格列出必须修改项。
