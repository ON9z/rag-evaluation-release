# Query decomposition 实验预注册（冻结于 2026-12-24 02:10 之前，尚未运行子查询检索）

## 目的与定位
探索性机制诊断：在 multi39 上检验「LLM 原子子问题分解 + 固定合并」是否能在同总候选/同 rerank 预算下提高 final top5 的 `all_required_units@5`。不是确认性论文实验，不声称泛化/SOTA。

## 冻结变量
- 分解器：WorkBuddy UI，模型 **MiniMax-M4**（5 个批次输出均显示 MiniMax-M4）；每批 ≤8 条 query；prompt 见 `decomp_prompts/decomp_prompt_1..5.md`（原始 query + 要求最多 2 个原子子问题、无外部知识、只输出 JSON）；不向分解器提供 corpus/gold/数据集名。每条只分解一次，未根据结果修改 prompt/k/merge。
- 分解结果：`queries_multi39_subq.jsonl`（`multi39_decomp_validation.json`：39/39，k 分布 39 条全为 2，无缺失/超上限）。
- 检索管线：与 baseline 完全相同的 `rag_expanded_bge_v2.db`（77 docs/7317 chunks）、BGE-small-zh-v1.5 query embedding、BM25(jieba,k1=1.5,b=0.75)、RRF k=60、`BAAI/bge-reranker-base` cross-encoder；每个子查询独立 top50 候选 → rerank → top5。
- Primary endpoint：final top5 `all_required_units@5`（exact quote span 落在 chunk 内，沿用 `queries_multi39_annotated.jsonl`）；同时报 `required_unit_recall@5`、`distinct_source_all@5`（两个 required unit 的命中来自不同 doc 时才算；仅作补充，不替代 primary）。
- 合并规则（唯一 primary，运行前写死）：子查询按 S1、S2 顺序；round-robin 依次取 S1 第1、S2 第1、S1 第2、S2 第2……每轮按名次 r=1..5，遇到已出现 chunk id 跳过（去重后每个 chunk 占 1 slot），取满 5 个；不足 5 个才用原 query baseline top5 补位。记录每个 slot 的来源子查询。
- 预算对照：
  - baseline：原 query B=50（已有 `results_multi39_bgererank.json`；同 top50 候选按 doc 首次出现去重）。
  - matched-compute：按每条实际 k=2，原 query 用同一 RRF + BGE rerank 跑 **B=50k=100** 候选取 top5（`results_multi39_bge_top100.json`）；另已有的 B=50 baseline 作为曲线点。
- Oracle（不是方法结果）：
  1. 并集候选 top50 oracle：∪ C_i^(50) 中能否用 ≤5 chunk 覆盖全部 required units（每 unit 于候选并集是否命中即可，因 2 units 且每 unit 可由单 chunk 覆盖，等价于两个 unit 在并集中均命中且可选 distinct chunk 若条件要求）。
  2. 子查询 rerank top5 并集 oracle：∪ R_i^(5) 是否覆盖全部 unit。
  3. 原 baseline top50 oracle（已有数据）。
- 统计：query-level 配对 exact McNemar（双侧），bootstrap 95% CI（query 重抽样，5000 次）；unit recall 的 CI 按 query cluster bootstrap，不把 78 units 当独立。净 discordant 需 ≥6 才可称显著。

## 停止/判断条件（先写）
1. 分解审计（k 固定为 2、无缺 id、无非法输出）已通过；逐条语义忠实度只能做 LLM/人工探查，不作为自动通过闸。
2. 若 union top50 oracle ≤32/39 直接停止确认性 claim（连 headroom 都没有）；<34/39 不能称显著优于 baseline。
3. 若 matched-compute B=50k baseline ≥ primary merge：预算归因，不能说分解收益。
4. 若 primary merge 净 discordant <6：只报探索性趋势。
5. single24/para24 为 sanity；本文件不为其预注册主结果，且 24 条上「不显著」不等于非劣。

## 限制（先写）
- 分解器是 LLM，可能有表面连词偏差；prompt 未显式禁止「固定输出 2 个」，k=2 全一致是观察到的事实，不证明每个子问题都语义独立。
- 未做同 k 同义改写 placebo（需要另行生成冻结）；因此即使 primary 胜出，也不能完全分离「分解语义」与「多查一次 + LLM 改写」效应。matched-compute 只控制候选/rerank 预算，不控制改写语义。
- 39 条 synthetic multi39 仅限本语料；不宣称 human alignment/generalization。
