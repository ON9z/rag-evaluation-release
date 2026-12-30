# P2R-11 预注册：P2R-10 frozen bank 上的跨语言检索方向一致性检查与 doc-diverse greedy 合并（2026-12-27；exploratory，非 confirmatory）

> 依据：`advisor_reply_p2r11.md`（顾问，DeepSeek v4 flash）+ `worker_p2r11_design_audit.md`（Worker16）+ `worker_p2r11_stats_audit.md`（Worker17）+ v3.1 统计条款。**本文件在任何 P2R-11 翻译/分解/审计/检索调用前写定**；仅 `p2r11_gold_units.json` 与 prompt 文件（无 gold/无结果）先生成并记 hash。**不修改 `p2r10_bank.json`、definitions v3、metric registry v3、P2R-7/P2R-8 旧结果。** `confirmatory_supported=0`。

## 1. 研究问题与单一 primary（不择优）
- **P1（唯一 primary）**：`A2_standard`（P2R-7 冻结 rank-interleave merge 的算法实现）vs `D_B100`（full-query cross-lingual RRF top100），`all_required_units@5;B=100`（D 端标 `;B=100`；A2 端标 `;A2pool=merged`，不冒充 B=100）。只作 **exploratory directional consistency check**：观察在 P2R-10 doc-ID-disjoint bank 上 Δ 方向是否与 P2R-7 同号（P2R-7 primary 12 vs 11，Δ=+1/24，b=3/c=2/tie=19）。**不定义“复现成功”**；不把 P2R-7 的 +1/24 当确认性结论。
- **M1（secondary 机制 contrast）**：`A2_div_docgreedy` vs `A2_interleave_P50`，两者**同 S1/S2 检索列表、同候选池 P、同 fill、同 prefix 规则**，仅合并排序规则不同（doc-diverse greedy vs interleave order）。这是唯一可解释为“给定冻结子查询的 merge 规则差异”的对比。
- **M2（secondary pipeline）**：`A2_div_docgreedy` vs `D_B100`、`A2_div_docgreedy` vs `A2_standard`；只能称 pipeline 对比（分解+合并，且 vs A2_standard 还含 per-depth merge 差异），**不得称纯机制/创新成立**。
- **B1**：`D_B50` vs `D_B100` 只作两个预声明 baseline 的 operational 对比（不同 B，不称优劣）。
- **S1（operational）**：`A2_standard` vs `D_B50`。
- **Sensitivity**：`A2_swap`（仅 A2_standard 的 S1/S2 交换，逐深度独立评估）；union oracle / merge-loss / fill-free 子集。全部 secondary/exploratory，不得看结果提拔为 primary 或择优。
- `primary_family = {P1}`；全部结果标 `exploratory_only`；`mcnemar_p: null`（`not_computed_by_design`）；不做 p/McNemar/显著/非劣/趋势/边际/确认性 cluster 推断。

## 2. 数据与冻结资产（已核对）
- Bank：`p2r10_bank.json`（24 queries / 48 units；sha256 `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87`）；24/24 `usable=true`、flags 空、`A_doc≠B_doc`、每 unit `acc1/acc2` 恰 1 个；pid 集见 bank。
- 语料/索引：`rag_p2_arxiv_ext_bge_b.db`（255 docs / 1241 chunks；sha256 `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f`；ext-only；heading 全 1241 非空）。`p2r9b_ext_docs.json` sha `e434d064…` 仅用于 topic_batch join 与边界统计。
- **Gold 复算（Python 3.14，Unicode 16.0.0，`definitions_v3.N`，DB `text` body 列）**：48/48 与 bank `acc1/acc2` 一致、每 unit 恰 1 个、0/48 空、0/48 outside-doc、quote 在 heading 命中 0/48；1-based 负控 0/48。若用 heading+text 会给 HQ09-B 多出 chunk 903（说明必须 body text）。结果存 `p2r11_gold_units.json`（含所有 units/acceptable 0-based id、依赖谱系、nearest-old 分层）。
- **环境**：定义/归一化/指标/统计用 Python 3.14（Unicode 16.0.0）；MiniLM 编码检索用 Python 3.11.9（transformers 环境，Unicode 14.0.0）但**不调用 N()**，只输出原始候选列表；gold/acceptable 一律读 `p2r11_gold_units.json`。两版本均记入 manifest。
- **依赖谱系（已知，不再改）**：43 unique docs / 48 doc slots；5 shared docs 各用 2 次（2506.23611、2507.05248、2509.13211、2502.19982、2510.00705）；10/24 queries 触及 shared docs（HQ07/15、HQ10/21、HQ14/22、HQ16/20、HQ17/26）；**44 distinct acceptable chunks / 48**——4 对共享同一 acceptable chunk：chunk 23（HQ07-A/HQ15-B）、664（HQ10-A/HQ21-B）、859（HQ14-A/HQ22-B）、562（HQ17-A/HQ26-A）；2502.19982 的 HQ16-A chunk 241 / HQ20-A chunk 239 不同。HQ10/HQ21 同 doc 2507.05248、同 chunk 664、quote N-LCS=30（LCS≥15 唯一；次高 14/13/12/11，阈值敏感性另报）、query LCS=14、同 topic 12。13 topics（4=4,15=4,12=3,1/10/13=2,其余 7 个 singleton）；24 queries 按 shared-doc 连通为 19 组件。端点 A unique 22、B unique 24、A∩B=3。nearest-old（BGE doc-mean cos）：bank docs min/med/max .7564/.8566/.9384；≥.85 26/43、≥.90 2/43；pairs touch≥.85 18/24（both 10/24）、touch≥.90 2/24（HQ24、HQ27）、touch≥.80 24/24、both≥.80 22/24。全 corpus 255 docs：≥.85 105/255、≥.90 6/255（与 bank 层分开报）。
- `author/batch`：DeepSeek 为 bank author+translator+fidelity/leakage auditor；Hy4.1 为 bank clean-gate+decomp generator+translation auditor；同家族/跨家族 guardrail，非第三独立家族、非 human gold。`author_batch_dependence_unidentifiable`；`human_blind=false`, `human_certified=false`。

## 3. 固定检索组件（与 P2R-5/P2R-7 同实现；一次运行）
- **MiniLM**：`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` 本地 cache snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（tokenizer.json sha `2c3387be…`）；强制 `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`、`local_files_only=True`；`mini.max_seq_length=256` 且 `mini.tokenizer.model_max_length=256` **运行前断言**（snapshot 默认 128；实测 ext combined tokens min/med/max = 10/127/189，>256=0、>128=597/1241，故漏设 256 会截断 48.1% chunks）。chunk 文本 = `heading + "\n" + text`（全 1241）；`normalize_embeddings=True`，L2 cosine；float32；device=cuda（同 P2R-5/7）；dense 排序 tie-break `(-sim, chunk_id)`。**不加载 BGE-small 模型/tokenizer**（未缓存）；ext DB 内置 BGE embedding 只用于既有边界 cosine，不进主检索。
- **BM25**：完全复制 P2R-7 `eval_p2r7_decomp.py` 的 `STOP` 集、`tokenize`（lowercase、jieba.lcut、STOP 过滤、`[0-9a-z_./%]+` 或 len≥2、`toks or [s]`）、BM25(k1=1.5,b=0.75)、`heading+text`、`score>0`、tie-break `(-score, chunk_id)`；jieba 版本/函数源码 sha 入 manifest。
- **D_B50**：中文 full query MiniLM dense top50 + 英文 full query BM25 top50 → RRF k=60 top50（`score=Σ 1/(60+rank)`，tie `(-score, chunk_id)`）。
- **D_B100**：中文 full query dense top100 + 英文 full query BM25 top100 → RRF k=60 top100。两者分别计算，**D_B100[:50] 不等于 D_B50[:50]**，不得互代。
- **子查询 D**：每个中文子查询 `S1`/`S2` → 中文 dense top50 + 英文翻译 BM25 top50 → RRF k=60 top50（记为 `S1_top50`, `S2_top50`）。所有 query/子查询记录 dense 实际长度、BM25 正分实际长度、RRF 唯一池长度；若 BM25 不足 50/100 如实报，不补零。
- **名义预算披露**：D_B100 = dense100+BM25 100 = 200 raw；A2 = 2×(dense50+BM25 50) = 200 raw；列表深度 100 vs 50；A2 为 2× query-side 调用成本。A2 top5/top10/top50 若 fill 自 D_B50 则额外使用 full-query 100 raw，逐 query 记录 fill 数/来源；200=200 只在无 fill 时严格成立。

## 4. 翻译、分解与检索前审计（全在检索前完成；ITT 24/24）
- **翻译**：DeepSeek v4 flash（API，`_ask_advisor.py --domain other`；记录模型标识/finish）。Full 24 条：prompt `p2r11_translation_prompt_bank.md` sha `41d0a3ee…`（P2R-7 零 query-specific entity 示例模板，只含 `{id,text}`；不含 gold/docs/quote/旧 HP）。Subq 48 条：decomp 后按同一模板生成 `p2r11_translation_prompt_subq.md`（只含 `{sid,text}`，sid `HQxx-S1/S2`；hash 运行时记录）。技术失败（空/截断/JSON parse/schema/pid 顺序）同 prompt 重发一次；仍失败→Stop。
- **翻译确定性 QA**：pid/sid 集合与顺序 24/24、48/48；`text_en` 非空、单行、无 CJK；原文本 Latin/数字 token（正则 `[A-Za-z0-9][A-Za-z0-9._\-/%]*`，casefold 并去标点/空白比对）无缺失；数字 token 集合不增不减；新增数字/latin 记录（不自动判死，交审计）。
- **分解**：Hy4.1 flash（WorkBuddy；仅接受页脚 `Hy4.1 flash`/`hy4.1-flash-paid` 的 reply；只读合法数字文件名，INVALID/错模型文件不入统计）。prompt 2×12：`p2r11_decomp_prompts/p2r11_decomp_prompt_1.md` sha `222f63d4…`、`_2.md` sha `f0609535…`（P2R-7 v1 模板，仅改 HQ pid 占位；无 gold/docs/检索）。技术失败（空/截断/parse/schema/pid 顺序/模型页脚不符）同 prompt 重发一次；仍失败则该 pid fallback k=1（ITT，A2_standard=A2_interleave_P50=A2_div=D_B50 top5/top10/top50）；fallback >4/24 → Stop。content 失败（加实体/漏关系/反转/泄漏）不得用重发/fallback 掩盖，按审计 Stop。记录 fallback pid/批/原因/每臂率，fallback 行全量入 ITT 并单列 complete-case 敏感性。
- **分解确定性 probes**（原样字符检查，不用 N 判问号）：24×2；每子查询恰 1 个 `？`/`?` 且在句末，无 `。`/`；`/`;`/换行；长度 4–120 字符（>0.8×原 query 为 soft flag）；原 query 的 Latin/数字 token 并集在两子查询中保持且不新增（缺失/新增记 flag）；`N(s1)!=N(s2)`、均 `!=N(query)`；无 `arxiv:`；字面 quote/answer 8-char 命中为 flag（只用审计，不参与生成/排序）。任何 schema/pid/长度/问号硬失败→该 pid fallback 规则或 Stop。
- **审计（盲审：只给 query+s1+s2 或 text+text_en，不给臂/模型身份/其他审计分数/检索结果/gold，除 leakage 审计外）**：
  1) **Decomp fidelity audit**（DeepSeek，无 gold；2×12）：字段 `pid, faithful_split, sub1_side, sub2_side, order_matches_mention, side_identifiable, generic_query, resolved_generic, added_entities, added_constraints, omitted_constraint, added_facts_or_external_knowledge, near_duplicate, complementary_cover, entities_ok, numbers_ok, negation_ok, operator_relation_ok, side_inversion, query_subquery_inversion, comparison_relation_preserved, critical_error, pass, evidence`。**critical_error=true / 任一 entities/numbers/negation/operator/comparison_relation 错或 side/query 反转或 added_entities/added_facts/resolved_generic → 任一即 Stop**；非 critical 的 pass=false ≥3/24 → Stop；否则保留 ITT（不剔除）。
  2) **Decomp leakage audit**（DeepSeek，含 gold 仅用于 Stop；2×12）：`answer_leak/quote_leak/evidence`；任一 true 或确定性 8-char 命中经二次裁决确认 → Stop；绝不传回生成/检索排序。
  3) **Translation audit**（Hy4.1 WorkBuddy，页脚核验；full 2×12、subq 4×12）：字段 `id, fidelity_ok, entities_ok, negation_ok, numbers_ok, operator_relation_ok, semantic_inversion, no_added_answer, no_expansion, critical_error, issue, reason`。**任一 critical_error / entities/numbers/negation/operator 错 / semantic_inversion / no_added_answer=false → 任一即 Stop**；非 critical fail（fidelity/no_expansion false）≥3/24（full）或 ≥3/48（subq）→ Stop。所有失败项单列 ITT。
  4) **失败项二次裁决**：任何 pass1 fail/critical/flag 的条目，用聚焦二轮 prompt（同 auditor 家族、只看该条、只问 critical/通过；不给 pass1 结论）复核；二轮仍 fail/critical 或两轮冲突未裁决 → Stop。记录两轮 prompt/reply hash。
  5) 审计 incomplete（缺 pid/ parse 失败）→ Stop。角色披露：DeepSeek = bank author+translator+fidelity/leak auditor；Hy4.1 = bank clean gate+decomp generator+translation auditor；cross-family guardrail，非第三独立/非 human。
- **Prompt/输出完整性**：翻译/分解 prompt 在发送前扫描不得含 bank 的 answer/quote1/quote2/doc id/旧 HP id/arxiv:；回复文件 hash/模型页脚入 manifest；任何 `*_INVALID*`/MiniMax/均衡文件不得被解析（仅合法文件名 + 页脚断言，负控样本须被拒绝）。

## 5. 合并定义（精确；伪代码；gold-blind）
所有 merge 函数仅接收 `S1_top50`, `S2_top50`, chunk→doc_id 元数据, `D_B50_top50`；**不读取** A_doc/B_doc/acc/quote/answer；用打乱 gold 映射负控证明输出逐位不变。

- **A2_standard（P2R-7 冻结 merge；各深度独立、不拼接）**：
  - top5：固定槽序列 `[S1r1,S2r1,S1r2,S2r2,S1r3]`；遇重复 chunk 跳过；**S1r3 后停止**（不继续 S2r3）；若 <5，按 `D_B50[:5]` 顺序补未出现项；断言 len=5/unique。
  - top10：显式 10 槽 `[S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5]`；S2r5 后停止；<10 按 `D_B50[:10]` 保序补；断言 len=10/unique。
  - top50：r=1..25，每轮 S1r 后 S2r；遇重复跳过；**S2r25 后停止**（不继续 r26..50）；<50 按 `D_B50[:50]` 保序补；断言 len=50/unique。
  - 已知：P2R-7 top5≠top10[:5] 4/24、top10≠top50[:10] 16/24（非 prefix 是冻结行为）；不得把 strict prefix 套 A2_standard。
- **公共池 P（A2_interleave_P50 / A2_div 共用）**：按 r=1..25 交错流 `[S1r1,S2r1,...,S1r25,S2r25]` 去重（按 chunk id，全局 seen）得 P（≤50 unique）；若 |P|<50，按 `D_B50[:50]` 保序补齐至 50，得 `L_interleave`；`A2_interleave_P50` 的 top5=`L[:5]`、top10=`L[:10]`、top50=`L`（两 merge 共用同一 P/补位，仅排序规则不同）。
- **A2_div_docgreedy**：在 P 上贪心重排得 L50：
  - 指针 i,j 分别指向 S1/S2 中下一个尚未选中的最小 rank 候选（已选 chunk 全局跳过，跳过时推进该针；被考察但未选的候选保留在其列表指针位置等待下一步）。
  - 每步候选对 = S1 指针处候选、S2 指针处候选（列表耗尽则仅另一侧）；`seen_docs = {doc_id(c) for c in 已选}`；key = `(0 if doc_id(c) not in seen_docs else 1, rank(c), side_index)`，rank 为原列表 1-based 位置，同 rank 取 S1（side 0）；选 key 最小者，加入已选并只推进被选侧指针。
  - 重复直到 P 候选耗尽或取满 50；若 <50 按 `D_B50[:50]` 保序补；断言 len=50/unique。
  - 深度：`top5=L50[:5]`、`top10=L50[:10]`、`top50=L50`（**仅 A2_div 要求 sequence prefix**；各深度分别评估，不拼接）。
  - 负结果规则：doc 多样性≠coverage；若 A2_div 低于 A2_standard 或 mediator 方向不符，明确报负结果，不改规则/阈值/剔题。假设边界仅写“当 top-k 被同 doc 冗余 chunk 占满且 required units 跨 2 doc 时，doc 去重可能降冗余/改覆盖；也可能塞入不相关 doc 而降低 all@5”。
  - **合成 fixture（已知答案，必须过）**：手工构造 S1/S2 含同 doc 重复、跨 rank 同 chunk、列表耗尽、双侧同新/同旧、同 rank tie；断言输出等于手算序列且 ≠ 禁用 diversity 的 interleave 顺序。**回退自检**：关闭 novelty（key=(0,rank,side)）时 A2_div 的 L50 必须 == `A2_interleave_P50`（24/24）；D_dup 用 `S1=S2=D_B50 top50` 时 A2_standard/A2_interleave_P50/A2_div 的 top5/top10/top50 均 == `D_B50[:5]/[:10]/[:50]`（24/24）。注意 D_dup 对 diversity 路径为空操作，必须同时过合成 fixture。
- **D_dup 与 fill**：每 query/arm/depth 记录 `fill_n`、fill 来源（必须 ∈ D_B50[:k]）、候选池长度；若 fill 不来自 D_B50 或长度不足 → Stop。

## 6. 实验臂、指标与统计（一次运行；不调参）
- 臂：`D_B50`, `D_B100`, `A2_standard`, `A2_interleave_P50`, `A2_div_docgreedy`, `A2_swap`（仅 A2_standard 的 S1/S2 交换敏感性）。每臂每 query 保存 `top5_ids/top10_ids/top50_ids`（独立列表）、arm candidate 列表/union、unit first ranks（在 top50 中首次 rank，None 表示不在）、fill/fallback 计数、复现/自检 flags。
- 指标（`definition_version=rag-def-v3-20261224`；所有 `@k` 带池标签）：
  - `all_required_units@5;B=100`（D_B100）；`all_required_units@5;B=50`（D_B50）；A2 各臂 `all_required_units@5;A2merge=<arm-name>`（A2_standard 为 per-depth 规则+fill；A2_interleave_P50/A2_div 为同一 P 的前缀；不冒充 B=100）；secondary `@10`。
  - `unit_recall_micro@5`/`unit_recall_macro@5`（m=2 全 24，数值相等，说明原因；48 units 非独立 n）、`any_unit@5`、`doc_represented@5`。
  - `candidate_all_units@100;B=100`（D_B100 top100）、`candidate_all_units@100;A2union(S1_top50∪S2_top50)`（逐 query 报实际 union 长度≤100；不得标 B=100）、`candidate_all_units@50;A2pool=merged50`、`candidate_unit_recall_micro@...`、`doc_coverage@B`（逐臂实际 B：D_B50=50、D_B100=100、A2 merged=50、A2 union=实际长度）、`unit_first_rank`（custom descriptive，top50 内首次，None 单列）、`union_top5_oracle_all`/`union_top10_oracle_all`/`merge_loss`（union oracle 仅诊断、非可部署）。
  - 机制 mediators：`top5_unique_docs`（均值）、`top5_repeat_slot_rate`、`top5_gold_acceptable_slots`、`doc_redundancy@5 = 1 − unique_docs/5`、`displaced_acceptable_slots`（A2_standard 命中而 A2_div 同深度未命中的 acceptable 槽数）、`gained_acceptable_slots`、`non_gold_doc_slots`、`doc_novel_slot_rate`、side-origin 计数、fill/fallback 计数。只有 mediator 与 all@5 方向一致才可写“与假设一致（exploratory）”，否则“未观察到该模式”。
- 统计（`stats_version=rag-stats-v3.1-20261224`；n=24 描述性）：
  - 每个 contrast：2×2 `a,b,c,d,b_queries,c_queries,tie,delta_pp,per_query_delta`；`mcnemar_p: null, reason: not_computed_by_design`（不计算/不解读 p）。
  - `query_bootstrap_CI_unclustered_display`：B=5000、seed 20261241、全 24 有放回、percentile `int(.025*(B-1))/int(.975*(B-1))`；若全 d=0 标空式。
  - `pigeonhole_CI_doc_cluster_sensitivity_posthoc`：two-way：对全部 43 docs（与 v3.1 代码同口径；预注册固定为 union 43，不事后改 endpoint-specific）分别抽 W_A、W_B（各 43 次 iid 有放回）；加权比 `Σ_q W_A(A_q) W_B(B_q) d_q / Σ_q W_A(A_q) W_B(B_q)`；B=5000、seed 20261241；报 weighted_diff_pp、ci95_pp、frac_positive（非后验概率）、zero_weight_draws（分母 0 丢弃并计数）、实际分母 min/med/max；**不得固定除 24/43**。
  - `node_single_weight_CI_doc_cluster_sensitivity_posthoc`：每 physical doc 一个 W(d)（43 次 iid 有放回，A/B 角色共享）；pair 权重 W(A_q)W(B_q)；同公式；B=5000、seed 20261241。
  - `topic_cluster_CI_posthoc`：13 topics（cluster sizes 4,4,3,2,2,2,1×7）有放回抽 13 个 topic，cluster 权重 W_t，`Δ* = Σ_t W_t Σ_{q∈Q_t} d_q / Σ_t W_t |Q_t|`；B=5000、seed 20261241。
  - `LODO_range_pp`：doc 43 个（删使用该 doc 的 query，n_rem=22/23）与 topic 13 个（删该 topic 全部 query，n_rem=20..23）；报 min/max（带 id,n_rem）、sign_flip（含 Δ0=0 时任何非零变号/hit_zero）、不是 CI/p。
  - `discordant`：b_queries/c_queries（含 pid,A_doc,B_doc,topic）、discordant_unique_docs、doc 图连通分量数、discordant_topic_components、shared_docs/shared chunks 数、near-dup 是否在 discordant；`effective_clusters=min(doc_components,topic_components)`；<10 或任一 LODO 变号/触 0 → `cluster_inference_status=exploratory_only`（本就 exploratory）。
  - 必报依赖：unique docs 43/48 slots/5 shared/max reuse 2/38 single；A/B unique 22/24/overlap 3；10 shared-doc queries；4 shared acc chunks；13 topics；19 doc-connected query components；author_batch_dependence_unidentifiable；human_blind/certified=false；`confirmatory_supported=0`。
- **必做敏感性（全部 post-hoc/exploratory；预注册清单）**：
  - shared-doc/shared-chunk/near-dup：排除全部 shared-doc queries（10→n=14）；排除 4 对 shared-acc-chunk queries（8→n=16）；leave-one-shared-doc-out（5 个 n=22）；drop HQ10（23）、drop HQ21（23）、drop both（22）；LCS≥15 唯一（HQ10/HQ21；次高 14/13/12/11 报出）。
  - nearest-old 分层/剔除（阈值从 `p2r10_bank_checks.json` 固定）：exclude touch≥.85（18→n=6）、exclude both≥.85（10→n=14）、exclude touch≥.90（2→n=22）；分层 touch≥.85 (18 vs 6)、both≥.85 (10 vs 14)、touch≥.90 (2 vs 22)；每层报各臂 all@5 与 b/c/tie/Δ；不做层间检验；touch≥.80 剔除剩 0 为空式，报“无法评估”不作结论。全 corpus 105 docs 剔除会改变 eligibility（仅剩 6 queries）——只作独立声明，不混入本 primary；若做 corpus-level 需另预注册。
  - per-topic 13 行表（各臂 all@5/all@10 计数、delta、shared/near-dup 标志；7 个 singleton 只单列，不做 topic 推断）。
  - swap 敏感性 `A2_swap`（仅 A2_standard 的 S1/S2 顺序交换，各深度独立评估）；fill-free 子集；union oracle/merge-loss；exclude fallback queries（若 fallback 存在）。
  - 所有敏感性表标 `posthoc_exploratory`/`sensitivity`，不得替代 primary。

## 7. 预检/自检（fail-closed；运行前打印并落盘；任何失败 → Stop）
- C1 bank sha/pid/usable/A_doc≠B_doc/acc len1/flags；C2 gold 48/48（Python3.14 N + body text）；C3 1-based 负控 0/48（且正向 48/48 同时成立）；C4 D_dup（D_B50 自己；三臂 top5/10/50 24/24）；C5 静态回放 P2R-7 slot_audit 的 top5/top10（24/24）与分离深度评估回归（A2 all@10=20/24 corrected，不得用 H16→20 拼接）；C6 A2_div 合成 fixture（含已知预期、≠A2_standard、关闭 novelty 退化==interleave_P50）；C7 A2_div prefix 断言；A2_standard 非 prefix 已知样本（HP03/07/10/25 回放）不得被误判；C8 每 query 每臂 len 5/10/50、unique、id∈[0,1240]、n=24 硬断言；C9 记录 dense/BM25/RRF 实际长度、fill 来源/数；C10 S1/S2 跨臂逐位相同（哈希，两进程/扰动负控）、merge 不引用 gold（打乱 gold 输出逐位不变）；C11 每深度独立（禁止 `t5+t10[5:]+t50[10:]`；用 P2R-7 已知坏样本回归）；C12 bootstrap 固定 seed 跨进程复算、换 seed 数值变化（非零合成向量）、权重随机分母（不能固定 /24）；C13 LODO n_docs=43/n_topics=13/n_rem 范围与 sign-flip（含 Δ0=0 判据）；C14 shared docs=5、shared chunks=4、near-dup 复算（合成复制样本能被检出）；C15 m=2、micro=macro、any≥all、doc_represented≥all、candidate≥all；C16 prompt 泄漏扫描（注入 quote 必红）、模型页脚/INVALID 过滤（负控 MiniMax/均衡文件必须被拒）、日志完整；C17 报告字段/禁词扫描（任何 p/显著/趋势/非劣/复现成功/机制成立/创新/独立/无污染/翻案词 → 不得发布）。
- 旧 baseline 代码复现检查（强制）：在同代码/同解析下对 old DB+final24 重建 P2R-5 D 的 top5/top50 与 `p2r5_retrieval_results.json` 24/24 匹配；以及 old P2R-6B D_B50/D_B100 top5/top10/top50 与 P2R-7 corrected 匹配；任一不符 Stop。此检查不在 P2R-10 bank 上产生臂结果。

## 8. Stop 线（任一触发即停，不事后改 prompt/模型/阈值/顺序/primary/bank/merge 重跑）
- 任何 critical error（实体/否定/数字/操作词/比较关系错、gold/quote/answer 泄漏、query↔subquery 或 S1/S2 语义反转）任一即 Stop；未裁决审计冲突；审计 incomplete；任何 confirmed leak（含 8-char 命中确认）。
- fallback >4/24 或分臂/分批不平衡/缺失；模型页脚/模型标识不符合（Hy4.1 vs DeepSeek）；INVALID 文件入统计；任何 hash/seed/model/库/解释器/Unicode 漂移未记录；日志不完整；prompt 泄漏 scan 失败。
- gold/unit/A_u 不一致；bank sha 变；出现未标记 shared doc/chunk/near-dup；1-based 负控失败；D_dup/C5/C6/C7/C8/C10/C11/C12/C13/C14/C15/C16 任一失败；实现偏离未记录；联网/BGE 加载尝试；检索后才改规则；旧 P2R-7/P2R-8 结果翻案。
- 若 Stop：如实记录停在哪一步与原因，不继续检索/不补样/不换 judge。

## 9. 不能说的话
- 不能说 P2R-11 confirmatory/复现成功/验证了假设/SOTA/显著/趋势/边际/接近显著/非劣/等效/确认性 cluster 推断；不能说“新机制/创新/首创/机制成立”；不能说独立新语料/独立 topic/无污染/已证明无泄漏/clean bank 与旧库无关；不能说 Hy4.1 独立验证/人工独立审计；不能把 24 当独立、48 units 当 n=48；不能把 all@5 当 answer accuracy/语义充分；不能外推 255 docs/20 topics/1738 pairs 或真实用户查询；不能把 nearest-old 高相似说成检索泄漏或把 ID disjoint 说成独立；不能把 LODO range 当 CI；不能选 best/改 primary；`confirmatory_supported=0`。

## 10. 资产哈希（冻结）
- `p2r10_bank.json` `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87`
- `rag_p2_arxiv_ext_bge_b.db` `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f`
- `definitions_spec.md` `14b0d773…`；`metric_registry.md` `1a39673a…`；`definitions_v3.py` `65d30ab1…`
- MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`；tokenizer.json `2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8`
- prompts: translation bank `41d0a3eeddbac517a9773002e777e236d94f0f7b06a147df674bd17c2ddc3614`；decomp_1 `222f63d4e209989df38119ab9640e7ed023d1089679ff975e2a7b948eea8d60c`；decomp_2 `f0609535c1cc3cd8c0fc1c5509f169b78819479a612c747bfd268e57248ed22d`
- `p2r11_gold_units.json`（含 Python3.14/Unicode16 复算）hash 与后续生成 prompt/回复/代码 hash 均由 `p2r11_manifest.py` 记录。
