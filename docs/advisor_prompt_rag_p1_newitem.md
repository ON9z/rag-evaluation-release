你是 RAG 实验审稿人。按你上一轮 `advisor_reply_rag_human_weak.md` 的 P1 建议，拟执行一个**新 item 检索层预注册测试**，检验 post-hoc C（score_minmax_forced_top1 合并）相对预注册 primary RR 与 baseline 在新题上是否泛化；不做 answer judge/physics、不称确认性。请简短严格审查。

设计：
- 源数据：`sealed_sources_b.json`（seed=20261226；140 对 fresh chunks，来自 v2_77，排除旧 annotated acceptable/quotes 与旧 heldout 候选源；doc cap7, 60 docs；doc cluster 强，主推断用 v3.1 pigeonhole+node doc-cluster bootstrap 敏感性；未使用过该源文本生成任何 query）。
- 作者：DeepSeek API deepseek-v4-flash（同 multi39 author family，非独立 author，服务级；修订中性 prompt v2，hash 0752b1... 已存；固定 batch/temperature 服务默认并记录；输出 quote1/quote2/query/answer；按冻结自动验证：N_v3 quote in source chunk、20–120 字符、无标签、query 不含完整 quote、LCS≤30、两 doc 不同、acceptable nonempty；valid 后固定 seed 抽 120；<120 用预生成 backup pairs 补；不按检索结果选）。
- 分解：WorkBuddy **Hy4.1 flash**（用户指定；页面标签核验），冻结 `sealed_b_decomp_prompt_template.md`（k≤2）；每条只分解一次；k=1 回退 baseline；非法/空 ITT 回退 baseline 并报 invalid；输出冻结 hash 后才检索。
- 四臂（检索 only，同 corpus/embed/index/BGE-reranker；GPU 单一 device，固定脚本）：A0 baseline B=50→top5；A1 matched B=100→top5；A2 decomp+RR（冻结 S1r1,S2r1,S1r2,S2r2,S1r3去重+baseline补）；A3 decomp+score_minmax_forced_top1（C rule）。不做 rewrite arm（P1 只比较合并规则与 baseline；C vs RR 同子查询/同预算）。
- 主 endpoint：`all_required_units@5;B=50`（v3 canonical）；唯一 primary contrast A3 vs A2（同子查询/同预算，只差 merge）；secondary A3 vs A0、A2 vs A0、unit recall、distinct_acceptable、doc_represented、slot audit；report vs baseline；doc-cluster pigeonhole/node bootstrap + LODO + doc reuse；query bootstrap 仅未聚类展示；exact McNemar descriptive；n=120 固定不做中途看结果/不加样。另报 semantic both-required LLM audit sample (Hy4.1 flash 20%?) 与 limitation；无 human κ。
- 能写/不能写：可写“新 item 集、同 author 服务级、LLM/检索-only 条件性测试下 C vs RR 有/无泛化方向”；不能写确认性、独立 author、人类、answer accuracy、显著/趋势、跨 corpus；不能把 P1 当 B P0 全满足。

请回答：1) 该 P1 是否值得、是否违反你 P1/P0 条件；2) 最小必须修正（n=120/140? 作者/分解模型 family、semantic audit、doc cap7、A3 vs A2 primary vs baseline、是否需 matched B100 或 rewrite）；3) 停止/收尾条件；4) 若只允许一半工作量，优先做哪一半。简短。
