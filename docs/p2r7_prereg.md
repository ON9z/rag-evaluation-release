# P2R-7 比较型 query 分解诊断预注册（2026-12-26；P2R-6B bank；匹配预算 primary；探索性，非 confirmatory）

> 顾问 `advisor_reply_p2r7.md` + Worker9 `worker_p2r6_decomp_audit.md`：**primary 对比必须匹配原始检索预算** → 主对比 **A2 vs D_B100**（同 200 raw candidates）；A2 vs D_B50 只作 operational baseline 次要描述；不能看结果切换 primary。冻结后一次运行；不做 A3；不把 bank 当 confirmatory；含 gold leakage audit 只用于 Stop，不参与排序/检索。

## 1. 数据（frozen）
- 查询：`p2r6b_bank.json`（24 clean queries；48 units；46 unique docs，2 doc 复用，已披露；与 final24 docs/pair overlap 0；与旧 pilot/attempt doc/topic 复用已披露）。Gold mapping 重算 A_u 与 acc1/acc2 必须 48/48 一致、m=2；**chunk id 统一 0-based = DB id−1**；运行前加 1-based 负控（应 0/24 匹配/失败）确认口径。否则 Stop。
- 语料：`rag_p2_arxiv_bge.db` 330 docs/1524 chunks（heading+text；BGE 无关，本轮 dense 用 MiniLM）。
- 固定 D baseline（P2R-5 arm D）：MiniLM `paraphrase-multilingual-MiniLM-L12-v2`（本地 cache snapshot；`max_seq_length=256`，0 trunc；chunk `heading+"\n"+text` 重编码）原中文 query top50 + BM25（jieba 原样，k1=1.5,b=0.75，heading+text）翻译英文 full query top50 → RRF k60 top50。运行前先做**复现检查**：同代码在 final24 上重建 P2R-5 D top5/top50，必须与 `p2r5_retrieval_results.json` `xl_rrf` 逐位一致；不一致 → Stop（不用于 bank）。

## 2. Query 翻译（bank full queries）
- 新固定翻译 prompt `p2r7_translation_prompt_bank.md`（**零 query-specific entity 示例**；只传 id+text；不传 gold/quotes/corpus/检索结果；保留原实体/数字/比较/否定；不回答/不加事实/不做 expansion）；DeepSeek `deepseek-v4-flash`；24 条一次。
- 确定性 QA：pid 集合/顺序 24/24、实体/数字保留、无新增 Latin 锚点；独立 Hy4.1 审计（translator ≠ Hy4.1；披露 Hy4.1 也为本阶段 decomp generator，属 cross-family guardrail 非第三家族独立）；字段 fidelity/entities/no_added_answer/no_expansion；≥3/24 fail 或任何泄漏 → Stop。
- 子查询翻译另用同一零实体示例 prompt 模板（只传 sid+中文子查询；48 条一次）；同规则 QA；独立 Hy4.1 审计 48 条；≥3/48 fail → Stop。不得复用 P2R-5 `Think-Bench` prompt。

## 3. 比较型分解（Hy4.1 WorkBuddy，冻结）
- Prompt `p2r7_decomp_prompts/`（只传 pid+query；无 gold/docs/旧结果/阈值）：每 query 恰 2 个中文子查询 s1/s2，按原 query 首次提及顺序；单一自然问句（恰一个问号句末，无句号/分号/换行）；不得用“第一种/第二种/这两种/前者/后者”指代；不得点名原 query 外方法/数据集/名称；不回答/不加事实/结论/数字/关键词；只输出 `{"pid","s1","s2"}` JSON 数组。2 batches×12；技术失败同 prompt 重发一次；仍失败 fallback k=1（主分析 ITT，fallback=D_B50 top5/top10/top50），fallback>4/24 → Stop。不做 k 选择；不做 A3。
- 顺序规则：**S1/S2 = 模型输出顺序**（prompt 强制 mention order）；不按检索分数/gold 排序；记录 fidelity audit 的 `order_matches_mention`；不做事后重排。Order-swap 仅作描述性敏感性。
- 确定性 probes：schema/pid 顺序/24×2；每个子查询恰 1 个中文问号句末、无句号/分号/换行；长度总字符 4–120（软 flag >0.8×原 query）；源 query 的 Latin/数字 identifier token 并集在两子查询中保持且不新增（**bank 有 6/24 条含数字/版本 token：HP06 HY-MT1.5、HP09 m3TQA、HP17 2019、HP25 CVGR^2、HP28 Memory-T1、HP37 UniMixer-V2；不是 0 digits，按 token 保真检查**）；N(s1)!=N(s2)，均!=N(query)；无 `arxiv:`；字面 quote/answer 8-char 命中为 flag（交审计）。
- 独立审计（检索前，全部 24）：
  1) **Decomp fidelity audit（无 gold）**：DeepSeek（≠Hy4.1 generator；同 author family 披露）固定 prompt；字段 faithful_split / sub1_side / sub2_side / order_matches_mention / side_identifiable / generic_query / resolved_generic / added_entities / added_constraints / omitted_constraint / added_facts_or_external_knowledge / near_duplicate / pass / evidence。
  2) **Decomp leakage audit（含 gold 仅此处）**：DeepSeek 固定 prompt；字段 answer_leak / quote_leak / evidence；**含 gold 仅用于 Stop 审计，绝不参与排序/检索**。
  3) **Translation audit**：Hy4.1（≠translator；披露与 generator 共享），full queries 24 与 subqueries 48。
  - 阈值：任何 confirmed answer_leak/quote_leak → Stop；≥3/24 pair fidelity fail（faithful_split / added_facts_or_external_knowledge / added_constraints / omitted_constraint / **added_entities** / resolved_generic / **order_matches_mention=false** / missing **complementary_cover** 任一）或 ≥3/48 translation fail → Stop（检索前）。未达阈值保留 ITT，不排除，只报 audit-pass 子集敏感性。审计不完整 → Stop，不跑检索。
  - 披露：DeepSeek = bank author + translator + decomp fidelity/leakage auditor；Hy4.1 = bank clean-gate auditor + decomp generator + translation auditor；为交叉操作性审计/cross-family guardrail，非第三家族独立、非 human gold。

## 4. 检索臂与合并（frozen；一次运行；B 标注）
- **D_B50**：P2R-5 D（中文 dense50 + 英文 BM25-50 → RRF top50）；`;B=50`，operational baseline。
- **D_B100**：同 full query，中文 dense top100 + 英文 BM25 top100 → RRF k60 top100（200 raw candidates）；`;B=100`，**primary 匹配预算对照**。
- **A2_decomp**：每 query 对 S1/S2 各自跑 D 组件（中文子查询 MiniLM dense top50 + 英文子查询翻译 BM25 heading top50 → RRF top50）；A2 合并：
  - top5 序列 `[S1r1,S2r1,S1r2,S2r2,S1r3]`，去重取前5；不足用 D_B50 top5 补，仍不足 D_B50 top10 补；
  - top10 扩展 `[S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5]`，去重取前10，不足 D_B50 top10 补；
  - candidate@50 扩展：固定序列 `[S1r1,S2r1,S1r2,S2r2,…,S1r25,S2r25]`，按 pick order 跨列表去重取前 50；不足 D_B50 top50 补；另报 union S1/S2 top50（≤100）diagnostic，不与 D_B50@50 混比。
  - fallback k=1 时 A2 = D_B50 top5/top10/top50；ITT。
- **D_dup sanity**：令 S1=S2=full query D top50，跑 A2 merge，断言 top5/top10 等于 D_B50 top5/top10（24/24）；不一致 → merge bug → Stop（非科学臂）。
- **Primary 对比**：**A2 `all_required_units@5`（固定 5-slot 合并序列；A2 自身候选深度为 per-subquery top50 合并池，不标 ;B=100）vs D_B100 `all_required_units@5;B=100`**（匹配 200 raw candidates 对应 D_B100 的 100 dense+100 BM25 候选；query-side 2× 成本在 A2，披露）。Secondary：A2 vs D_B50（;B=50，operational）、A2 vs D_B100 all@10/unit recall/any/doc_represented/candidate_all@50/100；D_B100/D_B50 全表；order-swap 敏感性；union oracle/merge-loss/slot-origin/fill/fallback counts。**禁止看结果切换 primary；不得用 D_B50 结果替代 primary 结论**，不选 best。

## 5. 指标与统计
- definitions_v3 `rag-def-v3-20261224`；主 `all_required_units@5;B=100`；次 `all_required_units@10;B=100`、unit recall micro/macro、any_unit、doc_represented、candidate_all@50/100、candidate_unit_recall@50、doc_coverage@B、union_top5/top10/top50 oracle、merge_loss、slot-origin、fallback/fill；逐条 paired delta；exact 24-query 描述性，无 p 值/McNemar/显著性；可附描述性 Wilson/CP，不外推。n=24、46 docs（2 reuse）、与旧 attempts 重叠已披露；不称 confirmatory。

## 6. 停止线/不能说的话
- Stop：复现检查不匹配；gold mismatch；任一审计 incomplete；任何 confirmed leakage；≥3/24 decomp audit fail；≥3/48 translation fail；fallback>4/24；实现偏离未记录。Stop 后不改 prompt/模型/阈值/顺序/primary 重跑。
- 不能说：P2R-7 是 confirmatory/验证了假设/SOTA/可外推；不能说 bank 代表总体；不能报显著性/选择性 p；不能因 D_B100/A3 好看改主结论；不能把跨家族审计称独立/人工；不能把 P2R-6 的复用称完全独立；不能外推 560；P2R-2 Stop 不翻案；`confirmatory_supported=0`。
