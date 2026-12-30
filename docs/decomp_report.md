# Query decomposition 研究实验报告（2026-12-24；探索性机制诊断）

> 状态：**描述性方向（v3.1 撤回“趋势”措辞），非确认性结论**。冻结预注册见 `decomp_preregistration.md`；冻结在子查询检索运行之前。预注册停止条件 #4 触发（净 discordant 4 < 6），因此本报告不声称「分解显著优于 baseline」，也不声称泛化、SOTA 或已解决 multi-evidence。

## 1. 问题与动机
multi39 现有最强 baseline（BGE-small-zh-v1.5 query instruction + BM25 + RRF top-50 → `BAAI/bge-reranker-base` 取 top5）的 `all_required_units@5` = 71.79%（28/39），而同 top50 候选的 oracle = 82.05%（32/39）；说明有 4 条 query 的必需证据已在候选池但 rerank top5 未同时保留两个 unit。假设：单条复合 query 的稠密/rerank 表示被两个并列子问混合；将其拆为原子子问题、分别检索并固定合并，可能改善 multi-evidence 完整性。

## 2. 材料、冻结变量与分解审计
- 分解器：WorkBuddy UI，模型 **MiniMax-M4**（`decomp_part1.md`–`decomp_part5.md` 均显示 MiniMax-M4）；prompt 见 `decomp_prompts/decomp_prompt_1..5.md`（只给 query，要求最多 2 个原子子问题，不给 corpus/gold/数据集名，不看检索结果）。每批 ≤8 条，每条只分解一次。
- 输出：`multi39_decomp_validation.json`：**39/39** 返回、缺失 0、非法 0、**k 分布 {2:39}**；`queries_multi39_subq.jsonl` 共 78 个子查询。
- 人工通读 39 条分解（`multi39_decomp_validation.json`）：多数为原 query 两个并列子问的逐字/近逐字切分，未发现明显新增实体或外部知识；但这是非盲单人次阅读，不是 human-certified 忠实度标注，也未计算 kappa。
- 检索管线与 baseline 完全相同（同一 `rag_expanded_bge_v2.db`、BGE-small-zh-v1.5 + query instruction `为这个句子生成表示以用于检索相关文章：`、jieba BM25(k1=1.5,b=0.75)、RRF k=60、BGE-reranker-base 512）；仅将输入端换为子查询。每个子查询独立 top50 → rerank → top5。

## 3. 定义与充要条件（先于数字）
沿用 `queries_multi39_annotated.jsonl` 与 `definitions_spec.md:25`：
- `all_required_units@5(q) = 1[∀u∈U(q), ∃c∈final_top5(q): c covers u]`，其中 unit 是 pre-specified exact quote span（空白归一化）且**必须完整落在单个 chunk 内**，不跨 chunk 拼合；`required_unit_recall@5` 是同式的单位比例。它是 **evidence-unit 覆盖率**，不是 answer accuracy，也不是语义等价判定；`human_blind=false`、`advisor_authored=true`、`author=synthetic_llm`。
- 补充 `distinct_source_all@5`：两个 unit 分别由**不同 doc** 的 chunk 覆盖才判 1；否则同一文档可同时覆盖两 unit 仍按 simple coverage 成功。本次 baseline 与 primary 的 distinct_source 数值与 simple coverage 完全相同（都是 28/39、32/39），即成功件恰好都由不同文档覆盖；但定义上两者不同，必须分列。
- **必要候选条件**：并集候选池 `∪ C_i^(50)` 内存在 ≤5 chunk 覆盖集。union top50 oracle 度量此上界；它**不是**任何方法结果。
- **合并充分条件**：并集 rerank top5 `∪ R_i^(5)` 含覆盖集，且 primary merge 把某个覆盖集选进 final top5。union top5 oracle 是该上界。
- 「每个子查询对应一个 gold unit」既非必要也不充分：一个子查询可召回两个 unit，一个 unit 可由多个子查询召回；本次未用 gold 做子查询映射或合并权重选择。
- token coverage 既非必要也非充分（qcover 已证仅 +1/39），本次未用 token 覆盖判成功。

## 4. 主结果（预注册 primary = round-robin 合并）
合并规则（运行前冻结）：子查询按 S1、S2 顺序，round-robin 取 S1 第1、S2 第1、S1 第2、S2 第2……跳过已出现 chunk id（每 chunk 占 1 slot），取满 5；不足才用原 query baseline top5 补位。本次 39 条均无 fallback。

| 方法 | all@5 | unit_recall@5 | distinct_source_all@5 | 候选/rerank 预算 |
|---|---:|---:|---:|---|
| baseline BGE top50→top5 | 28/39 = **71.79%** | 66/78 = 84.62% | 28/39 = 71.79% | 39 queries × 50 = 1950 pairs |
| matched budget B=100（原 query，同 RRF+BGE rerank） | 28/39 = **71.79%** | 66/78 = 84.62% | 28/39 = 71.79% | 39 × 100 = 3900 pairs |
| **分解 + primary round-robin（预注册）** | 32/39 = **82.05%** | 69/78 = 88.46% | 32/39 = 82.05% | 78 × 50 = 3900 pairs |
| union top50 oracle（非方法结果） | 35/39 = 89.74% | 74/78 = 94.87% | — | — |
| union rerank top5 oracle（非方法结果） | 35/39 = 89.74% | 73/78 = 93.59% | — | — |

逐题差异（all@5）：primary 相对 baseline **+5/-1**，净 +4 题（+10.26pp）：
- 仅 primary 成功（baseline 失败）：**M02、M04、R05、R08、R09**
- 仅 baseline 成功（primary 失败）：**R03**
- 配对 exact McNemar：双侧 **p = 0.2188**；query bootstrap 95% CI（5000 次）：**[0.0, 23.08]pp**。
- recall：+3.85pp（88.46 vs 84.62），bootstrap CI **[-2.56, 10.26]pp**；逐 query 5 改善 / 2 恶化（恶化含 R06：baseline 命中 1 unit，primary 0 unit），符号精确检验 p=0.4531。
- 同候选池对照：matched B=100 baseline 仍 28/39、84.62%，与 B=50 baseline 同总值（尽管 top5 列表仅 19/39 相同），说明在相同总候选/rerank 预算下「多查 2 倍候选」本身不足以解释 +4 题；但仍不能排除多查询/改写语义带来的预算外效应（见 §7）。

**Merge loss**：union oracle 35/39 与 primary 32/39 相差 3 题，均为「两个 unit 都在子查询 top5 并集中，但 5-slot 合并未同时选入」：
- Q11：S1 命中 unit1 的 acceptable chunk 310 排第 5；S2 命中 unit2 的 4691/4692 排第 1/2；round-robin 5 slot 选成 [308,4691,5067,4692,2392]，unit1 被挤出。
- R03：S1 top1=4256(unit1)；S2 的 4910(unit2) 排第 3；round-robin 只给 S2 2 个 slot（3531,4921），4910 未进 final。
- R06：S1 命中 unit1 的 4880 排第 4、S2 命中 unit2 的 4406 排第 4；round-robin 只取每表前 3，两个都未进 final（且 recall 从 0.5 跌到 0）。
slot 审计：primary 195 个 final slot 中 S1 来源 116、S2 来源 78、同时出现在两表 1（M01 1 个 chunk），fallback 0；与 baseline top5 平均重叠 3.08 个 chunk；仅 1 条 query 的 S1/S2 top5 有重复。说明合并确实引入了不同证据，不只是换来换去。

## 5. 二级探索性合并（post-hoc，非确认性）
在看到 primary 后写了 `decomp_secondary_plan.md`，测试「子查询候选并集 → 用原 query 做 BGE rerank 取 top5」两种候选池（不调参、不再改 prompt）：
| 方法 | all@5 | unit_recall@5 | vs baseline |
|---|---:|---:|---|
| union 子查询 top5 并集 → 原 query rerank top5 | 29/39 = 74.36% | 85.90% | +1/0，p=1.0（只赢 M02） |
| union 子查询 top50 并集 → 原 query rerank top5（均值 99.46 候选） | 29/39 = 74.36% | 85.90% | +1/0，p=1.0（只赢 M02） |

相对 primary（32/39）：均 −3 题（丢 M04、R05、R08、R09，只补回 R03）。两种候选池结果聚合相同，说明瓶颈不在候选池大小，而在「用原 query 做 cross-encoder 重排会把 slot 拉回单方面证据」；per-subquery query-conditioned rerank 才是 primary 收益的来源（机制假设，未做因果分离）。以上为 post-hoc 分析，有选择偏差，**不可当确认性结果**。

## 6. Single24 / para24 sanity（探索性）
用同一冻结 prompt 让 WorkBuddy MiniMax-M4 分解 `queries_single24.jsonl`（24）与 `queries_para24.jsonl`（24）：48/48 返回、缺失 0、非法 0，**k 分布 {1:36, 2:12}**（single24 18/6、para24 18/6；12 条拆两条的 id：A02,A03,A05,A09,A10,T03,PL02,PL03,PL05,PL09,PL10,PT09）。规则：k=1 时按定义回退原 query（逐条与 baseline 等价，是构造性的，不是实测改写鲁棒性）；k=2 时运行 24 个子查询的 BGE 检索并按同一 round-robin 合并。指标为 annotation 的 `acceptable_chunks` 命中@5（每 query 单个 unit；`sanity_eval_results.json`）：
| 集合 | baseline hit@5 | decomp hit@5 | k=2 子集 baseline | k=2 子集 decomp | 逐条 hit 变化 |
|---|---:|---:|---:|---:|---|
| single24 | 100.00%（24/24） | 100.00% | 100.00%（6/6） | 100.00% | 无 |
| para24 | 79.17%（19/24） | 79.17% | 66.67%（4/6） | 66.67% | 无 |
| 合计 | 89.58%（43/48） | 89.58% | 83.33%（10/12） | 83.33% | 无 |

解释限制：单证据集只有一个 required unit，指标天花板高、对「额外占用 slot」不如 multi39 敏感；48 条同样不是独立盲测；12/48 仍被拆成 2 个子问题（有些只是因果/处置分述），说明分解器会把单证据问题拆开，但本次未见 hit 伤害；n=24 不能证明非劣，只能说未观察到明显伤害。

## 7. 预注册停止条件与不能说的话
- 分解审计通过（39/39、k=2、0 缺失/非法）；union top50 oracle = 35/39 ≥ 34，未触发「无 headroom 停止」；matched B=100 = 28/39 < 32/39，未触发「预算归因死亡」。
- 但 pre-registered 条件 #4 触发：净 discordant = 4（5 vs 1）< 6，**不能声称显著优于 baseline**，只能报描述性方向（v3.1 撤回“趋势”措辞；p=0.2188）。
- 未做同 k 的同义改写/重复查询 placebo（`advisor_reply_rag_decomp.md` 建议），因此不能完全分离「分解语义」与「多查一次 + LLM 改写」效应；matched B=100 只匹配候选/rerank 预算，不匹配改写语义。
- 不能说「MiniMax-M4 与 DeepSeek 不同厂商所以分解器无偏」；不能说 union oracle/per-subquery oracle 是方法结果；不能用它宣称 SOTA/泛化/解决 multi-evidence；不能在 multi39 上再改 k/prompt/merge 后报 primary。
- 已有 qcover、answer pilot、judge v2 等结论不因本实验而变成人类对齐/确认性；本实验没有重跑 answer generation/judge。

## 8. 设计文档/记忆库已查与下一决策
- 设计文档已查：`definitions_spec.md:1-2`（文件范围/方法）、`:25`（hybrid+rerank 定义）；`run_eval.py:1-2`（脚本声明）、`:21-25`（模型/候选深度 env）、`:137-138`（chunk 0-based 映射）；`decomp_preregistration.md`（冻结日期 2026-12-24，先于子查询检索）。
- 记忆库已查：grep `query decomposition|子问题分解|预算不对称|round-robin` 于 `C:/Users/<USER>\.claude\projects\C--Users-<USER>\memory`（排除备份），命中 `work-style-asymmetric-sampling-budget-fakes-a-win.md`（两臂采样预算不同可伪造胜利）等；本报告按该教训显式列预算并在 matched B=100 下复核。
- 下一决策：**停止在 multi39 上调 merges/prompt 的确认性尝试**；若继续，应先建立独立 held-out multi-evidence 集（或扩大多证据题数并预注册 primary），并补 same-k paraphrase/重复查询 placebo 与盲性分解忠实度审计；预计需要至少 6 条净 discordant 才有统计功效。当前冻结：primary round-robin 只作为探索性候选机制，不替换 BGE top50→top5 baseline 的默认配置。


---
> **订正（统计 v3.1，2026-12-24）**：本文“探索性趋势/接近显著”类措辞已撤回。multi39 有 52 unique docs、26 docs 复用（max 2）；paired exact McNemar p=0.2188 仅 `descriptive_unclustered`，query bootstrap CI [0,23.08] 仅 `unclustered_display`；doc-cluster pigeonhole CI（敏感性）为 [−8.57,34.00]pp，LODO 7.89–13.51pp，独立不一致簇 6<10；结论改为“方向为正但不确定，描述性/探索性，不可确认”。详见 `cluster_inference_v3_1_report.md`。
