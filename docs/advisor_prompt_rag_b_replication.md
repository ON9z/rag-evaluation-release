你是 RAG 实验审稿人。A 阶段定义/标签冻结已完成（见 `definitions_v3_audit_report.md`、`canonical_v3_manifest.json`：9 文件 520 records/588 units，v3 canonical vs legacy 0 mismatch；schema validator 0 errors；`canonical_recompute_v3.json` 重算 B50/B100/decomp/oracle/single/para 与旧数一致；doc_first 改 B-tagged docrank；旧 keyword outside occurrence 200/368 仅诊断；single24 12 条 lexical contradiction quarantine；x21 old77 defect/ineligible）。现在按你 A>B>C>D 的顺序拟执行 B：**同 author、新 item、n=120 的四臂探索性复现**，不是独立确认。请严格审查以下预注册草案，指出必须修改项/停止条件；不要客套。

拟议 B 设计：
1) 数据与采样：从 v2_77 (77 docs/7317 chunks) 重新取**未出现在任何旧 annotated acceptable/quotes、也未出现在任何此前 heldout 候选/尝试源文本中**的 eligible chunks；固定 seed=20261226，eligibility: chunk 文本长度 120–600、alnum>=80、pipe<=0.12、braces<=0.08、对旧 quote 无去空白子串重合、两段来自不同 doc；生成 140 对候选（`sealed_sources_b.json`，60 docs 参与，doc 最多 7 对；已冻结 hash `1a1028...`）。候选源文本不进入任何检索/分解结果之前即冻结。
2) 作者：用 DeepSeek advisor API (`deepseek-v4-flash`, domain=other; 与 multi39 author 同家族、相同 provider，**不是独立 author**)，使用中性修正版 prompt v2（`sealed_b_author_prompt_template.md` hash `0752b1...`；不含 RAG/评测/分解字样；不强制双子问；quote1/quote2 逐字/忽略空白、去空白 20–120 Unicode 字符；只输出 JSON 数组；每批 10–15 对；API temperature/seed 由服务默认并记录 metadata）。每批输出按冻结规则验证：usable=true、pid 对齐、quote1/2 在各自源 chunk 中 N_v3 匹配、N_v3 长度 20–120、无 H/Q/文本1/2/A/B 指代、query 不整段包含 quote、query 与源文本最长公共子串报告并在 >30 字符时剔除、两 unit 各自 acceptable nonempty、不同源 doc、重复 pid 剔除。计划保留前 120 个有效 item（若有效>120，固定 seed 随机抽 120；若<120，按同一采样规则补新鲜 source pairs，不按结果择优）。生成 query/quote/acceptable 后冻结 `sealed_b_queries.jsonl` 与 hash，之后才允许任何检索/分解。
3) 分解臂（冻结原方法）：WorkBuddy UI 模型 MiniMax-M4，使用冻结 prompt `sealed_b_decomp_prompt_template.md` hash `65732e...`（同 multi39 decomp prompt），每条 query 只分解一次；每次任务输出必须页面显示 MiniMax-M4；若路由不可锁/显示不同，则停止并标 service-level unknown，不冒充固定模型。k∈{1,2}；k=1 按定义回退原 query baseline top5；k=0/空/非法/API失败按 ITT 回退 baseline top5 并报告 invalid/fallback，不人为记 0。
4) same-k 完整 query 改写安慰剂：对每条 decomp k=2 的 query，用同一 MiniMax-M4、冻结 `sealed_b_rewrite_prompt_template.md` hash `0932b8...` 生成恰好 2 条**完整问题改写**（保留两方面、实体/数字/约束；不拆成原子子问）；k=1 的 query 按同规则回退 baseline；改写输出在**任何检索之前**生成并冻结 `sealed_b_rewrites.jsonl` 与 hash。Rewrites 合法性：长度>0、不出现子问数组结构/数=2、保留原实体数字（自动审计+报告）。
5) 四臂（同一批 120 item，同一 corpus/embedding/BM25/RRF/reranker BGE-reranker-base；GPU 或均 CPU 同一脚本，将记录 device/versions；均为 top5）：
   - A0 baseline：原 query B=50 → rerank top5。
   - A1 matched budget：原 query B=100 → rerank top5。
   - A2 decomp：k_i 个子查询各自 B=50 → rerank top5，冻结 round-robin merge（S1r1,S2r1,S1r2,S2r2,S1r3，去重，不足用原 baseline top5 补；k=1 回退 baseline）。
   - A3 rewrite placebo：k_i=2 时两条完整改写各自 B=50 → 同 round-robin merge（不足用 baseline补）；k=1 回退 baseline。
6) 主 endpoint/统计（唯一 primary）：A2 vs A0 的 held-out `all_required_units@5;B=50`（v3 canonical N；paired exact McNemar two-sided α=.05）；按 query cluster bootstrap 95% CI（5000）；同时报 query 级/文档对 cluster bootstrap 敏感性、b 与 c、unit recall micro/macro、any_unit、distinct_acceptable_source_all、doc_represented、k 分布、fallback/invalid、slot 来源审计。Secondary：A1 vs A0、A2 vs A1、A3 vs A0、A2 vs A3，全部标 exploratory 并 Holm/BH 校正（不作为确认）；不做中途看结果/加样本；不按结果选 merge/prompt/k。n=120 固定：按 multi39 观测 discordance (5/39,1/39) 模拟 exact McNemar power≈0.806（n=90 0.652、n=140 0.868）。
7) 限制与不能说的话：同 author 分布、非独立 author/human blind；仅 item-level 新题，非新文档/跨 corpus 泛化；prompt 修正后分布可能不同于 multi39；WorkBuddy 是 UI 服务、模型版本若不可锁定只能 service-level 探索；retrieval coverage 非 answer accuracy；n=120 若不显著不能叫 non-inferior/无差异；不声称 SOTA/生产提升。

请回答：
1) 这个 B 是否已满足你 A 通过后的最低门槛？哪些必须修改（采样/doc cap7、n=120 vs 140、primary/power、same-k rewrite 定义、ITT、分母、GPU device、作者/重写 prompt）？
2) 同 author 的 n≈120 四臂，能写到什么强度？是否值得做，还是直接等独立 author gate D？
3) 多选题/二选一：same-k rewrite 应与 decomp k 相同并在 k=1 回退 baseline，对吗？改写 prompt 会不会反过来把完整问题拆成两个子问？如何自动/盲审防偏？
4) 请列出必须冻结的 hash/manifest、门控停止条件、以及若主结果 p≥.05 或 A3 胜 A2 时如何收尾（防止事后追调）。
5) 我们还有什么定义/充要条件或优先级盲点？

请给严格结论与最小修正清单。
