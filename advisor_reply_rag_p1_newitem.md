# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。按你上一轮 `advisor_reply_rag_human_weak.md` 的 P1 建议，拟执行一个**新 item 检索层预注册测试**，检验 post-hoc C（score_minmax_forced_top1 合并）相对预注册 primary RR 与 baseline 在新题上是否泛化；不做 answer judge/physics、不称确认性。请简短严格审查。
> 
> 设计：
> - 源数据：`sealed_sources_b.json`（seed=20261226；140 对 fresh chunks，来自 v2_77，排除旧 annotated acceptable/quotes 与旧 heldout 候选源；doc cap7, 60 docs；doc cluster 强，主推断用 v3.1 pigeonhole+node doc-cluster bootstrap 敏感性；未使用过该源文本生成任何 query）。
> - 作者：DeepSeek API deepseek-v4-flash（同 multi39 author family，非独立 author，服务级；修订中性 prompt v2，hash 0752b1... 已存；固定 batch/temperature 服务默认并记录；输出 quote1/quote2/query/answer；按冻结自动验证：N_v3 quote in source chunk、20–120 字符、无标签、query 不含完整 quote、LCS≤30、两 doc 不同、acceptable nonempty；valid 后固定 seed 抽 120；<120 用预生成 backup pairs 补；不按检索结果选）。
> - 分解：WorkBuddy **Hy4.1 flash**（用户指定；页面标签核验），冻结 `sealed_b_decomp_prompt_template.md`（k≤2）；每条只分解一次；k=1 回退 baseline；非法/空 ITT 回退 baseline 并报 invalid；输出冻结 hash 后才检索。
> - 四臂（检索 only，同 corpus/embed/index/BGE-reranker；GPU 单一 device，固定脚本）：A0 baseline B=50→top5；A1 matched B=100→top5；A2 decomp+RR（冻结 S1r1,S2r1,S1r2,S2r2,S1r3去重+baseline补）；A3 decomp+score_minmax_forced_top1（C rule）。不做 rewrite arm（P1 只比较合并规则与 baseline；C vs RR 同子查询/同预算）。
> - 主 endpoint：`all_required_units@5;B=50`（v3 canonical）；唯一 primary contrast A3 vs A2（同子查询/同预算，只差 merge）；secondary A3 vs A0、A2 vs A0、unit recall、distinct_acceptable、doc_represented、slot audit；report vs baseline；doc-cluster pigeonhole/node bootstrap + LODO + doc reuse；query bootstrap 仅未聚类展示；exact McNemar descriptive；n=120 固定不做中途看结果/不加样。另报 semantic both-required LLM audit sample (Hy4.1 flash 20%?) 与 limitation；无 human κ。
> - 能写/不能写：可写“新 item 集、同 author 服务级、LLM/检索-only 条件性测试下 C vs RR 有/无泛化方向”；不能写确认性、独立 author、人类、answer accuracy、显著/趋势、跨 corpus；不能把 P1 当 B P0 全满足。
> 
> 请回答：1) 该 P1 是否值得、是否违反你 P1/P0 条件；2) 最小必须修正（n=120/140? 作者/分解模型 family、semantic audit、doc cap7、A3 vs A2 primary vs baseline、是否需 matched B100 或 rewrite）；3) 停止/收尾条件；4) 若只允许一半工作量，优先做哪一半。简短。

---

## 顾问答复

1) **值得，且基本不违反 P1/P0。** 这是新 item、retrieval-only、同 author 服务级、A3 vs A2 同子查询/同预算只差 merge，且不做 answer judge/physics、不称确认性，符合 P1 的定位。**唯一要守住**：A3 vs A2 是唯一 primary；A0 baseline 只作关键 secondary/report；不能因结果把 A3 vs A0 事后升为 primary；不能把 LLM audit 当人类语义 gold；不能称独立 author/跨 corpus/显著。若出现补样、换模型、看结果后改 primary，则违反。

2) **最小必须修正**
- **n**：120 可接受（探索性、固定 seed、无中途看结果），但既已有 140 源，若追求方向稳定性，优先预注册 **N=140 valid，valid 不足按冻结 backup 顺序补**；或坚持 N=120。关键是**检索前冻结一个 N 和替补顺序**，不能“先 valid 再抽 120”又允许按结果补。小于 N 就报 underpowered，不加样。
- **作者/分解模型**：不要求独立，也无法补救；必须 pin 精确 model/API 版本、日期、temperature/batch、prompt hash，报“同 author family、服务级”。A2/A3 必须同一分解模型/版本。不要中途换 family。
- **semantic audit**：20% 固定随机（N=120 约 24，N=140 约 28），按 doc cluster 分层、seed 冻结、对 arm 盲；用**不同于 author/decomp family 的模型**最好；固定 rubric 查 both-required/answer-supported；只报 LLM-only、无 human κ，不作 primary。若只能用 Hy4.1 flash，明确“非独立审计”。
- **doc cap7**：保留；cap 应用于最终 valid/backup 集并报每 doc 计数/有效 cluster 数。主推断仍 doc-cluster pigeonhole/node bootstrap；query bootstrap 仅展示。
- **primary**：保持 **A3 vs A2 唯一 primary**；A3 vs A0 为关键 secondary，A2 vs A0 是“分解+RR”复合对比，不能混称 merge 效应。若 P1 文字明确要求 C 对 baseline 的泛化，预注册为**独立关键 secondary**，不要替代 primary。
- **A1 matched B100**：非 primary 必需；作为预算控制 secondary 可留，但预算不完全匹配多子查询，别过度解释。半工作量可删。
- **rewrite**：不需要，P1 不要求；删，避免 scope creep。
- 另加最小防泄漏：chunk/doc hash 与旧 acceptable/quotes/heldout/旧 query 不重叠；ITT 报 invalid 与 k=1 fallback，valid-only 只作描述；exact McNemar 只描述，不写显著/趋势。

3) **停止/收尾条件**：检索前冻结 source/prompt/model/script/seed/N/backup/分析计划并 hash；任何 model/index/reranker/hash 漂移、源泄漏、无法复现即停并报 pipeline failure。禁止 interim look；跑完四臂或跑满 N valid 即停；backup 耗尽仍不足 N 则报告并停，不补样。invalid 率超预注册阈值（如 20%）停并报无效，不按检索结果筛。primary 对比缺失则不分析 primary，只报缺失。收尾必须报全臂、invalid、doc cluster 有效 n、LODO/robustness。

4) **只允许一半工作量**：优先做 **A2 vs A3 主对比 + A0 baseline 报告**，固定 N、doc-cluster 推断、泄漏检查、ITT；**删 A1 B100 和 rewrite**；semantic audit 只留固定小样本或降为 limitation。不要先做 A1/rewrite 而牺牲主对比。
