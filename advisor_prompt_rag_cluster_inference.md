你是 RAG 实验审稿人。请严格审查现有 RAG 统计定义的充要条件与最新 cluster 审计，给最小修正与下一步优先级。

背景（2026-12-24）：
- A 阶段 v3 定义审计完成：9 文件 520 records/588 units canonical vs legacy 0 mismatch；`definitions_spec.md` v3 明确了 normalizer/anchor/D_u/unit 原子性/分母/B 深度等；但统计部分仍主要写 query-level paired exact McNemar + query bootstrap。
- 你上一轮对 B 设计的审查指出 P0：文档聚类、exact McNemar 独立性假设、盲语义审计、模型锁定等；B 未启动（`advisor_reply_rag_b_replication.md`）。
- 在 C 单一 post-hoc 诊断（`decomp_c_prereg.md`）中：multi39 的 C score_minmax 合并 all@5=33/39=84.62% vs baseline 28/39=71.79%（b=5,c=0, exact McNemar p=.0625，query bootstrap 95% CI [2.56,23.08]pp）；primary RR vs baseline 32/39=82.05%（b=5,c=1,p=.2188，CI[0,23.08]）；C vs primary +1/-0（R03）p=1.0。
- 刚做 cluster 审计（`cluster_inference_v3.py`/`cluster_inference_v3_results.json`）：multi39 39 queries 使用 **52 unique docs，26 docs reused ≥2, max reuse=2**（两 endpoint docs 有重叠；另有作者同一 advisor/同一批，不可分离）。按 Owen/Davezies pigeonhole bootstrap（endpoint A 文档与 endpoint B 文档分别有放回抽样，权重 W_A*W_B）：
  - C vs baseline：mean +12.82pp，pigeonhole CI [0.00, 34.69]，frac_positive .931；leave-one-doc-out diff 10.53–13.51pp 始终正；exact McNemar p=.0625 描述性。
  - primary vs baseline：+10.26pp，pigeonhole CI [−8.57,34.00]，frac_positive .82；leave-one-doc 7.89–13.51pp 正。
  - C vs primary：+2.56pp（只有 R03），pigeonhole CI [0.00,15.15]，frac_positive .407（因 R03 两端文档未被抽中时权重为0，59% draws diff=0）；leave-one-doc 0–2.7pp。
  - 另：single24/para24 共享原 single 事实（改写与原件同簇），不能合并为独立 n；multi39 含旧21+新18复用文档；这些结果此前均标 exploratory，没有称确认性。
- 现有 v3 registry 的统计段仍写“报告 a_only/b_only、paired exact McNemar、query-cluster bootstrap CI；n=24 不显著不是非劣”等，但没规定共享文档/共享事实时的主推断必须 cluster-aware，也没规定 doc reuse 报告、leave-one-out、以及 query bootstrap 只能作未聚类展示。

请回答：
1) pigeonhole bootstrap 在这里作为 doc-cluster 敏感性/主推断是否恰当？是否还需 dyadic-robust 修正、cluster permutation、 wild cluster bootstrap、author batch 聚类或分层 help？multi39 doc reuse max2、39 query、52 docs 这种规模下 cluster CI 的可靠性/警告是什么？C vs baseline CI 下界 0、exact p=.0625，应如何写结论（不能称显著/趋势？）。
2) 需给 `definitions_spec.md`/`metric_registry.md` v3 增加哪些严格条款（必要/充分条件）：paired exact McNemar 的独立性前提、共享文档/事实如何降级为描述、query bootstrap 与 doc-cluster 主推断分工、leave-one-doc-out 报告、doc reuse 统计、multi-arm multiplicity、n=24 noninferiority 禁止等。是否要把已有数值重算/改名/加 tag（不覆盖历史）？
3) C 的 +5/-0 vs baseline 在 cluster CI 下下界=0、p=.0625、leave-one-doc 稳正；它能否支撑“score-aware merge 避免 R03 回退”的机制假设？能写到什么强度？是否应撤回 primary RR 探索性趋势之类旧表述？
4) 下一步优先级：B 仍有独立 author/盲审/模型锁 P0；D 是外部 gate；在现有定义层，是否还有必须先修的统计/标签条件（如 author batch clustering、multiplicity 预注册、C 的 post-hoc 声明、p-hacking 边界）？如果资源有限，下一步最小可做的是什么（先冻结统计定义与重算，还是等独立 author）？不要客套。

请输出：结论、统计定义逐条修正、重算/报告清单、C 可写强度、下一步与停止条件。
