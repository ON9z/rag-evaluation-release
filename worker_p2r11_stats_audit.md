# Worker17 · P2R-11 统计与声明独立审计（纯静态；2026-12-27）

> 范围：仅静态读取与独立复算。**未运行任何检索/翻译/分解/臂评分**；未修改 `p2r10_bank.json`、`definitions_spec.md`、`metric_registry.md`、P2R-7/P2R-10 旧结果。本文数字除标「转述」外均由本地文件重算（`python -I` 只读 JSON/SQLite）；不确定处标「未核」。
> 已读文件：`p2r11_proposal.md`、`advisor_reply_p2r11.md`、`advisor_prompt_p2r11.md`、`p2r10_bank_checks.json`、`p2r10_bank.json`、`p2r10_prereg.md`、`p2r10_report.md`、`p2r10_manifest.json`、`definitions_spec.md` §8（及 §1–§3、§9）、`metric_registry.md` §5（及 §3）、`cluster_aware_v3_1_results.json`、`cluster_inference_v3_1.py`、`p2r7_prereg.md`、`p2r7_erratum.md`、`p2r7_retrieval_results_corrected.json`、`eval_p2r7_decomp.py`、`check_p2r10_bank.py`、`validate_p2r10_pilot.py`、`definitions_v3.py`。

---

## 0. 独立复算的事实底账（先量后改）

| 项目 | 复算值 | 依据/方法 | 备注 |
|---|---|---|---|
| bank | 24 queries；`usable=true` 24/24；`flags` 全空；`A_doc != B_doc` 24/24 | `p2r10_bank.json` | pid 列表与 `p2r10_bank_checks.json` 一致；sha256 `310ee0b0…e64dc87` 复算一致 |
| units / acc | 48 units；每 query `acc1`、`acc2` 各恰 1 个；0-based | 同上 | 44 个 unique acceptable chunks / 48 slots |
| gold 复算 | **48/48 与 bank `acc1/acc2` 完全一致**；0/48 `A_u=∅`；0/48 outside-doc occurrence | 在 `rag_p2_arxiv_ext_bge_b.db`（255 docs/1241 chunks）上，用 v3 `N()` 与 **body `text`** 列重算 `A_u` | 必须用 DB 的 `text`（body），不是 `heading+text`；用 `heading+text` 会给 HQ09 的 B unit 多出 chunk 903（1/48 差异） |
| 1-based 负控 | 0/48 unit 重叠；0/24 pid 双 unit 匹配 | 同上 | 与 P2R-7 的 0/24 一致 |
| docs | 43 unique docs / 48 doc slots；5 docs 复用 2 次；38 single；max reuse 2 | `p2r10_bank.json` | shared：2506.23611、2507.05248、2509.13211、2502.19982、2510.00705 |
| 涉及 shared doc 的 query | **10/24**（每 shared doc 2 个，无 query 含 2 个 shared doc）：HQ07/HQ15、HQ10/HQ21、HQ14/HQ22、HQ16/HQ20、HQ17/HQ26 | 同上 | 5 对均在**同一 topic** 内 |
| 端点结构 | A 端 unique 22；B 端 unique 24；A∩B = 3（2506.23611、2507.05248、2509.13211） | 同上 | union 43；three overlap docs 跨 A/B 角色 |
| shared acceptable chunks（新发现） | **44 unique / 48**；4 对 unit 共享同一 acceptable chunk：chunk 23（HQ07 A / HQ15 B）、664（HQ10 A / HQ21 B）、859（HQ14 A / HQ22 B）、562（HQ17 A / HQ26 A） | 对 bank 的 48 个 acc 列表做 Counter 复算 | 4/5 个 shared-doc 对连**证据 chunk 都相同**；HQ16/HQ20 同 doc（2502.19982）但 acc chunk 不同（241/239）。这比“仅 shared doc”更强 |
| near-dup | 唯一 LCS≥15 的 quote 对：HQ10/HQ21（同 doc 2507.05248，N-LCS=30）；两 query 也共用 chunk 664；同 topic 12 | 复算 N-LCS + 共享 chunk | 次高 quote LCS=14（HQ13 B/HQ25 A）、13、12、11；阈值 15 是人为的，应报次高；query LCS 最高 14（HQ10/HQ21） |
| topic | 13 topics；每个 query 的 A/B doc 同 topic；每 topic query 数 {4:4, 15:4, 12:3, 1:2, 10:2, 13:2, 3:1, 5:1, 6:1, 7:1, 17:1, 18:1, 20:1} | 从 `p2r9b_ext_docs.json` topic_batch 映射复算 | 6 个多 query topic（大小 4,4,3,2,2,2），7 个 singleton；topic 详情见 §2.4 |
| nearest-old doc cosine（BGE doc mean embedding） | min/med/max = **0.756413 / 0.856624 / 0.938419**；quartile ≈ 0.838 / 0.857 / 0.873；≥0.80 41/43；≥0.85 26/43；≥0.90 2/43 | `p2r10_bank_checks.json.nearest_old`（由 `check_p2r10_bank.py` 用 ext/old DB 的 BGE mean-chunk embedding 算） | 注意：该相似度是 **BGE** doc embedding，不是 P2R-11 主臂 MiniLM；见 §4 |
| nearest-old pair 阈值 | 18/24 pairs 触及 ≥0.85；10/24 双方 ≥0.85（HQ02,03,09,10,11,16,18,20,21,27）；2/24 触及 ≥0.90（HQ24, HQ27）；0/24 双方 ≥0.90；24/24 触及 ≥0.80；22/24 双方 ≥0.80 | 同上 + 我复算 | ≥0.90 的 2 docs：2505.13252（.9384→2504.20213）、2509.25241（.9030→2505.10792） |
| P2R-7 merge 回放 | 用 `p2r7_retrieval_results_corrected.json.slot_audit` 的 `decomp_s1/s2[:5]` + D_B50 top5/top10 回放 `merge_a2`：**top5 24/24、top10 24/24 与存档一致** | 静态回放；top50 需 S1/S2[:25]，未存，不能回放 | 证明冻结 merge 语义可被复现；P2R-11 应存完整 S1/S2 top50 |
| P2R-7 prefix 实况 | `top5 != top10[:5]`：**4/24**（HP03/07/10/25）；`top10 != top50[:10]`：**16/24**；集合包含 `top5⊆top10`、`top10⊆top50` 0 违例 | 同上复算 | 这是 P2R-7 list-concat bug 的直接原因（`p2r7_erratum.md`）；**A2_standard 不是 list-prefix 的** |
| P2R-7 primary | A2 12/24 vs D_B100 11/24；**b=3（gained）、c=2（lost）、tie=19**；Δ=+1/24=+4.17pp；D_B50 11/24；若算 exact McNemar（描述性）p=1.0（b+c=5 最小双侧 p=.0625） | `p2r7_erratum.md`、`p2r7_retrieval_results_corrected.json` | P2R-7 本身非 confirmatory +1/24；不能当成功标准 |
| bootstrap 结构模拟（只看权重、不看结果） | 5000 抽：two-way union43 `zero_weight_draws=0`，分母 min/med/max = 5/23/59；endpoint-specific（22/24）零权重 0，分母 9/24/51；node single-weight 零权重 0，分母 7/23/49 | 按 bank 结构固定 seed 模拟 | 说明分母是随机量；固定除 24 会错；零权重本次为 0，仍必须报 `zero_weight_draws` |

> 结论先行：P2R-11 的 bank 只满足 **doc/pair-ID 与旧 330/P2R-6B/final24 不交（旧 DB doc 交集 0；ext DB 255/1241）**、Partial docs 已排除（checks `partial_docs_assert_empty=true`）；**不满足**“独立语料/独立 topic/无污染”。依赖结构为：24 query（非独立）→ 13 topic（最高可识别簇）；43 doc 交叉端点（5 shared docs、10/24 queries 涉及 shared、4 对共享 acceptable chunk、1 对 near-dup）；48 units 嵌入在 24 query 内，不能当 n=48。

---

## 1. 对比结构审计：advisor 结构是否消除“分解+合并混杂”

### 1.1 结论

**advisor 的结构（primary 只留 A2_standard vs D_B100；A2_div vs A2_standard 作机制 secondary）方向正确，并且是唯一能干净解释“合并规则”效应的结构；但当前提案 §1/§3/§4 仍是“两条 primary、都 vs D_B100”，且 `A2_div` 的定义与 `A2_standard` 并不共享同一候选流，因此存在三处必须修改的残余混杂。**

1. **提案现状不合规**：`p2r11_proposal.md` §1 把 RQ1（A2_standard vs D_B100）与 RQ2（A2_div vs D_B100）并列为 primary family；§4 又写 “Primary family（2 contrasts）”。RQ2 以 D_B100 为对照，变化同时包含：①2 子查询分解；②2 个子查询的检索+RRF；③doc-diverse 合并；④更深的合并前瞻（见下）。**不能叫机制对比**。必须按 advisor：只留 1 条 primary；或若 doc-merge 是核心科学问题，primary 改为 `A2_div vs A2_standard`，把 P2R-7 锚点降 secondary——二者只能选一，且看数据前冻结。
2. **`A2_div` 的“同一交错候选流”与冻结 A2_standard 不一致（关键）**：P2R-7 冻结 merge（`eval_p2r7_decomp.py:163-191`）中，top5 只用 `[S1r1,S2r1,S1r2,S2r2,S1r3]` 5 个候选，不足填 D_B50 top5；top10 用 r=1..5；**top50 只跑 r=1..25**，不足填 D_B50 top50。而提案 §3 的 A2_div 从 **rank 1..50 交替**流（最多 100 个 unique candidates）贪心取 50。⇒ 即使“检索同、RRF 同”，**A2_div 的合并可看到 S1/S2 的 r1..50，A2_standard 的 top50 只看 r1..25**；top5/top10 的填充策略也不同（A2_standard 每深度各自填 D_B50，A2_div 提议只在最后补齐）。所以“仅改合并规则”目前**不成立**：还改了“合并前瞻深度/填充策略”。必须二选一并写死：(a) 共同候选池 P = 去重后的交错 rank 1..25 流（≤50 unique；仅当 |P|<50 时用 D_B50 top50 补），A2_div 只在 P 上贪心重排，再取前缀 top5/top10/top50；此时双方**检索与候选池同**，规则差=选择顺序 + 规则允许在 P 内看多深（后者是 diversity 规则本身，需明示）；(b) 保留 A2_div 用 rank 1..50（full union ≤100），则必须把对比命名为 “merge rule + lookahead pool” 复合对比，并追加 `A2_div_on_P50` 或 `A2_standard_on_full_union` 诊断，**不得声称纯 merge 机制**。
3. **A2_standard 的冻结 merge 不是 prefix-consistent**：P2R-7 实测 `top5!=top10[:5]` 4/24、`top10!=top50[:10]` 16/24（集合包含 0 违例）。提案 §3/§4 把 “top5⊂top10⊂top50/prefix” 当通用 sanity 是不能对 A2_standard 用的（对 A2_div 可按构造要求严格 sequence prefix）。详见 §3。

**advisor 结构确实消除了什么**：`A2_div vs A2_standard` 在**同子查询、同检索列表、同预算**下，把分解固定住，只剩 merge selection rule；这消除了“分解效应”和“2× query-side 成本”的混杂。它不能消除的：diversity 规则内部的 lookahead/填充差异（必须定义）；以及它仍是 n=24、13 topic、43 doc、5 shared docs 的 exploratory 对比，不是因果/确认性证明。

### 1.2 各 contrast 的对照物、预算、成本、可解释边界（冻结表）

| ID | 对比（arm vs ref） | 改变的东西 | 名义 raw 候选 / 每列表深度 | query-side 成本 | 合并候选池 | 指标（例） | 允许的解释 | 禁止的解释 |
|---|---|---|---|---|---|---|---|---|
| **P1**（建议唯一 primary） | `A2_standard`（P2R-7 冻结 rank-interleave merge）vs `D_B100` | 分解（2 子查询 vs 1 full query）+ 合并（rank 交错）+ **2× query-side 检索** | A2: 2×[dense50+BM25 50] = 名义 200；**每列表 50**；D_B100: [dense100+BM25 100] = 名义 200；**每列表 100** | A2 2 次 MiniLM encode + 2 次 BM25 + 2 次 RRF；D 1 次 | A2 合并池 = 交错 rank 1..25 去重 ≤50 + D_B50 填充；union 诊断 ≤100 | `all_required_units@5;B=100`（D 端）；A2 端须标自身池 | “在冻结协议下，分解流水线相对单 query baseline 的方向性锚点（与 P2R-7 同对比形式）”；探索性 | “纯分解效应”“纯 merge 效应”“同预算同配置”“显著/复现成功” |
| **M1**（建议机制 secondary） | `A2_div_docgreedy` vs `A2_standard` | **仅**合并选择规则（doc-diverse greedy vs rank-interleave），前提：S1/S2 检索、列表、stream、fill 冻结相同 | 同 2×[50+50]；每列表 50；成本相同（retrieval 只跑一次，两 merge 复用） | 相同 | 必须同一冻结池（见 §1.1） | `all_required_units@5`（A2 自池）；`@10` secondary | “给定冻结子查询，merge rule 的差异”；可报告 mediator（唯一 doc、重复槽、被挤出） | “doc diversity 普遍提升 recall/机制成立/显著”；若池/前瞻不同还说“仅 merge” |
| **M2**（secondary pipeline） | `A2_div_docgreedy` vs `D_B100` | 分解 + doc-diverse merge + 2× 成本 | 同 P1 + diversity | 2× | A2 合并池/union | 同 P1；secondary | **只能叫** “decomposition + doc-diverse merge pipeline vs single-query baseline”；secondary pipeline | 不得叫 “机制/多样性效应”；不得用它支撑 M1 |
| **B1**（baseline） | `D_B50` vs `D_B100` | B/depth 50 vs 100（RRF 深度不同） | 100 vs 200 raw；每列表 50 vs 100 | 1× | — | 各自 `;B=50` / `;B=100` | 两个预声明 baseline 配置的 operational 对比 | 不能说 B100 更优/更差；不得用它替代 primary；不得跨 B 合并 |
| **B2**（operational） | `A2_standard` vs `D_B50` | 分解+merge+2× + baseline 深度不同 | A2 名义 200 vs D_B50 100 | 2× | A2 池 | `...;B=50` | operational baseline 描述（P2R-7 曾用） | 不得用它救 primary；不得与 primary 混比 |
| **S1**（sensitivity） | `A2_swap` vs `A2_standard` | S1/S2 顺序交换 | 同 | 同 | — | `all@5` 等 | 顺序敏感性（描述性） | 不得当 primary；不得事后重排 |
| **O1**（oracle 诊断） | union oracle / merge-loss / slot-origin | 事后诊断 | — | — | — | candidate/oracle 指标 | 诊断上界/损失分解 | 不是可部署方法；不得当主结论 |

**成本披露（必须写在表下）**：
- “200=200”只匹配 **raw candidate 计数**；A2 每列表深度 50、D_B100 每列表 100，且 A2 端 **2× encoder/BM25/RRF 调用**（每 query 2 条子查询）。A2 合并池 ≤100 unique；D_B100 candidate 列表恰 100（dense100 保证）。**禁止写“同预算”而不写这些轴**。
- `D_B100[:50] != D_B50[:50]`（RRF 分数受各自 top100/top50 列表影响），故 D_dup 与任何基线都必须用 **D_B50 自己**（dense50+BM25 50 → RRF k=60 top50），不能用 D_B100 截断。未运行检索，此点以 RRF 定义和 P2R-7 代码 `rrf_from_lists` 为依据；两者在 P2R-11 是否实际不同「未核」（待运行后检查，但必须按 D_B50 定义 D_dup）。

### 1.3 命名、family、多重性、不得择优

- **统一臂名**：`A2_standard`（= P2R-7 冻结 rank-interleave merge；别名 `A2_decomp_frozen_merge`，不要混用 `A2_decomp` 与 `A2_standard` 两个名字）。`A2_div_docgreedy`（提案的 `A2_div_docmerge` 可保留，但必须写全“确定性 doc-diverse greedy merge”）。
- **M2 的正式名称**：`A2_div_pipeline_vs_D_B100`；副标题“decomposition + doc-diverse merge pipeline vs single-query baseline（secondary, not mechanism）”。提案 RQ2 的 “新机制 A2_div_docmerge vs D_B100” 必须改。
- **family**：`primary_family = {P1}`（若 doc-merge 是核心问题则 `{M1}`）；`secondary = {M1/M2/B1/B2/S1/...}`，**全部报告**；不得在看完数据后从 secondary 提拔 primary，不得选最好看的 contrast 当结论。v3.1 S6 要求预注册 family、所有 pairwise 报告；确认性 family 才用 Holm/Bonferroni——本轮无确认性，不需也不得声称 multiplicity 校正后的显著性。
- 如果坚持两条 primary：必须同时预注册 multiplicity（如 Holm）并报调整前/后 p；但 (a) 不能解释 RQ2 的混杂，(b) n=24 下任何 p 无意义（b+c=5 最小双侧 p=.0625）；**不建议**。
- **A2 臂的 B/池标签**：`all_required_units@5;B=100` 只属于 D_B100；A2 两臂必须写 `...;A2pool=subq50x2_merged50`（或等价 manifest 字段），不要给 A2 套 `;B=100` 让读者以为其候选深度是 100。candidate 指标分别标：D_B100 `@100;B=100`、D_B50 `@50;B=50`、A2 merged `@merged50`、A2 union `@union(S1_top50,S2_top50)≤100`（逐 query 报 union 长度，可能 <100）。
- **m=2、48 units**：unit recall 的 micro 与 macro 在本 bank 恒等（每 query m=2，48 units）；报二者但不作为独立证据；任何区间按 query；不得把 48 当 n。

### 1.4 A2_div 定义审计与建议的冻结写法

提案 §3 现状（需替换/补全）：
> “按同一交错候选流（rank 1..50 交替 S1,S2；相同 chunk 去重）做贪心：每步从 S1/S2 各自下一个未用候选组成候选对，优先取「doc_id 尚未出现在已选列表」的候选；若两者新/旧状态相同，取 rank 更小者（同 rank 取 S1）；直到取满 50（不足用 D_B50 补）。”

必须补齐的语义（否则不同实现都可自称合规）：
1. **候选池/前瞻**：与 §1.1 二选一；若选共同池 P（r1..25），把 “rank 1..50” 改为 “rank 1..25 生成的去重交错流 P（≤50）”；若保留 r1..50，必须写 "full union U = dedup(S1_top50 ∪ S2_top50)，|U|≤100；与 A2_standard 的 top50 只用 r1..25 不同"，并加诊断。
2. **pair 推进规则**：每步取 S1、S2 各自“尚未选中的最小 rank 候选”组成候选对；选中一个后，**只推进被选列表**，未选候选留到下一步；跨列表已选 chunk（按 0-based chunk id）全局跳过；若某列表耗尽，另一列表候选自动成为唯一候选。
3. **去重与 tie**：同 chunk 的 S1/S2 候选视为同一候选（只加一次）；“新/旧”按候选 chunk 的 DB `doc_id` 是否已在已选 chunk 的 doc 集合中；两者同为新或同为旧 → 取 **rank 数值更小** 的候选；rank 相等 → S1；一个列表耗尽 → 取另一。
4. **不跳过旧 doc**：规则是“优先新 doc”，不是“只取新 doc”；若两者都旧仍必须按 tie 取一个，否则列表可能取不满 50。必须断言最终长度=50。
5. **fill**：仅在候选流耗尽后按 D_B50 top-k 顺序（top5/top10/top50 各自的 fill 列表）去重补齐；记录每 depth、每 query 的 fill 数、fill 的 chunk 是否在 D_B50 top-k 内、是否引入已见 doc；若共同池 P 足够，fill 应为 0。
6. **深度**：只构建一条最终列表 `L50`；`top5 = L50[:5]`、`top10 = L50[:10]`、`top50 = L50`；分别评估，**不拼接**；另报 union top50 诊断（与 A2_standard 的 union 相同，因 S1/S2 相同；若不同则说明检索不一致，Stop）。
7. **gold-blind**：merge 函数只接收 `(chunk_id, doc_id)` 与 rank；不得接收 `acc1/acc2/A_doc/B_doc/quote`；用打乱 gold 映射的负控（输出必须逐位不变）验证。
8. **假设边界（必须写入 prereg）**：仅当“top-k 被同 doc 的冗余 chunk 占满”且“required units 跨 2 个 doc”时，doc 去重可能降低冗余、改善两 doc 覆盖；它也可能把不相关 doc 塞进 top5、挤掉同 doc 内 1 个 acceptable chunk，从而**降低** all@5。方向不保证，报告负结果。
9. **mediator/负控制指标（必须报）**：`top5_unique_docs`、`top5_repeat_slot_rate`、`top5_gold_acceptable_slots`（definitions §3.4）、`doc_redundancy@5 = 1 − unique_docs/5`、`displaced_acceptable_slots`（A2_standard top5 有、A2_div top5 无的 acceptable slots）、`gained_acceptable_slots`、`non_gold_doc_slots`（top5 中非 gold doc 的 chunk 数）、`doc_represented@5`、`candidate_all_units`。只有 mediator 方向与 all@5 方向同时符合才可写 “与 doc-diversity 假设一致（exploratory）”；否则写 “未观察到该模式”，不得写机制成立。
10. **D_dup 覆盖不到 diversity 路径**：S1=S2 时没有“新 doc vs 旧 doc”的真实选择，A2_div 退化为 D_B50，**一个空操作（直接返回 D_B50）也会通过 D_dup**。必须补合成 S1≠S2 的 doc 重叠用例（见 §3）。

---

## 2. 统计设计：v3.1 S0–S9 必报字段、公式与禁止事项

### 2.1 依赖登记（S0/S5）与簇结构

- **最高可识别结构化聚类单元**：预注册 `primary_cluster_unit = topic_batch`（**13 簇**；大小 `[4,4,3,2,2,2,1,1,1,1,1,1,1]`）；doc 作为**交叉端点**（43 unique；A 端 22、B 端 24、A∩B 3）；author/batch 为**不可识别/同家族依赖**（DeepSeek 为 bank author+translator+fidelity/leakage auditor；Hy4.1 为 bank clean gate+decomp generator+translation auditor；不是第三独立家族、不是人工 gold）。必须在 prereg 写明并输出 `author_batch_dependence_unidentifiable`（或等价字段，理由：同 advisor family；batch 若记录也来自同一模型家族）。
- **query 层有效独立单位上界**：原始 24；按 shared doc 合并为 **19 个 doc-connected query 组件**（5 对 shared-doc 对，互不重叠；HQ10/HQ21 的 near-dup 已在这 5 对内）；按 topic 为 **13 簇**。⇒ 任何“n=24 独立”或“n=48”均不合格；报告 `queries=24, doc_connected_components=19, topic_clusters=13, unique_docs=43, units=48`。
- **shared docs 明细**：5 docs（各 2 次）：2506.23611（HQ07 A / HQ15 B；同 acc chunk 23）、2507.05248（HQ10 A / HQ21 B；同 acc chunk 664；quote LCS 30）、2509.13211（HQ14 A / HQ22 B；同 acc chunk 859）、2502.19982（HQ16 A / HQ20 A；acc 不同 241/239）、2510.00705（HQ17 A / HQ26 A；同 acc chunk 562）。5 对均在各自 topic 内。
- **near-dup**：HQ10/HQ21 同 doc、同 acceptable chunk 664、quote N-LCS=30、query LCS=14、同 topic 12；另报次高 quote LCS 14/13/12/11 作为阈值敏感性；仅 “LCS≥15 唯一” 不等于唯一依赖。
- **effective independent discordant clusters**：按 contrast 结果计算 `discordant_doc_components`（discordant query 间共享 doc 的连通分量）与 `discordant_topic_components`（discordant query 的 distinct topic 数）；`effective_clusters = min(doc_components, topic_components)`（或按预注册的 topic 为准，但两者都报）。**<10 或任一层 LODO 变号 ⇒ `cluster_inference_status=exploratory_only`，禁止任何确认性 cluster 结论**。注意本 bank 13 topic 是上界；n=24 时 <10 很可能发生（若 b+c 像 P2R-7 那样只有 5，则 doc components ≤5）。
- **不得**：把 48 units 当独立 n；把 24 query 当独立样本；把 13 topics 当独立重复用于 topic 推断；把 43 docs 当 43 个独立实验；把 doc/pair-ID disjoint 说成独立语料。

### 2.2 每个 contrast 的统计公式（精确、可执行）

**A. exact paired 2×2（binary metric，如 `all_required_units@5`）**

对 arm X 与 ref R，`y_q ∈ {0,1}`（q=1..24）：

```
a = Σ_q 1[y_X(q)=1 ∧ y_R(q)=1]
b = Σ_q 1[y_X(q)=1 ∧ y_R(q)=0]   # gained
c = Σ_q 1[y_X(q)=0 ∧ y_R(q)=1]   # lost
d = Σ_q 1[y_X(q)=0 ∧ y_R(q)=0]
n = a+b+c+d = 24
tie = a+d = 24 - b - c
Δ = (b-c)/n;  Δ_pp = 100·Δ
```

必须逐 query 报 `d_q = y_X(q) - y_R(q) ∈ {−1,0,+1}`、b_queries、c_queries，并断言 `a+b+c+d=24`、`tie=a+d`。**tie 必须同时报 a 与 d**（同为成功 vs 同为失败含义不同）。
对连续指标（如 unit recall），以 `d_q = m_X(q) − m_R(q)` 报配对均值、improved/worse/equal 计数、逐 query 值；不要把连续指标硬套 McNemar 2×2。

**B. query bootstrap（仅 display）**

```
q*_1..q*_24 ~iid Uniform({q_1..q_24})；B=5000；固定 seed s
Δ* = (1/24) Σ_{i=1}^{24} d_{q*_i}
CI = percentile_{2.5,97.5}({Δ*_b})   # v3.1 代码取 out[int(.025*(B-1))], out[int(.975*(B-1))]
```

标签：`unclustered_display`。它忽略 doc/topic 共享，**不是** primary 推断；若所有 d_q=0 则 CI=[0,0]（空式，必须说明）；不得写成“显著/非劣/置信”。

**C. doc two-way pigeonhole bootstrap（post-hoc sensitivity）**

令 `U = 43` unique docs；端点 A、B 的文档分别有放回抽样：

```
W_A(i) = 端点 A 的 43 次 iid 抽样中 doc i 的次数
W_B(j) = 端点 B 的 43 次 iid 抽样中 doc j 的次数（与 W_A 独立）
对 q：(i,j) = (A_q, B_q)；d_ij = Σ_{q:(A_q,B_q)=(i,j)} d_q

Δ* = Σ_q W_A(A_q) W_B(B_q) d_q / Σ_q W_A(A_q) W_B(B_q)
   = Σ_{i,j} W_A(i) W_B(j) d_ij / Σ_{i,j} W_A(i) W_B(j)
```

**分母是随机总权重，绝不能固定除 24 或 43**。报告：`weighted_diff_pp`、`ci95_pp`、`frac_positive`（**不是后验概率**）、`zero_weight_draws`、B=5000、seed、支持集（U=43 还是 A 端 22/B 端 24）。若分母=0：预注册处理（丢弃并计数 / 或预注册伪计数），不得静默 `if den` 丢弃后当无事。本 bank 结构模拟：U=43 时 5000 抽零权重 0 次，分母 min/med/max=5/23/59；endpoint-specific 0 次，分母 9/24/51。注意 v3.1 代码 `cluster_inference_v3_1.py:29-39` 对两端都从 `all_docs`（union）抽；P2R-11 若要改成 endpoint-specific（22/24）必须在 prereg 冻结，不能看完结果再选。

**D. single physical-doc node weight bootstrap（post-hoc sensitivity）**

```
W(d) = 43 次 iid 抽样（对 43 docs）中 doc d 的次数（A/B 角色共享同一 W）
Δ* = Σ_q W(A_q) W(B_q) d_q / Σ_q W(A_q) W(B_q)
```

注意：仍是对每 query 两个端点权重之积；若 A=B 会平方（本 bank 无 A=B）。它处理 3 个跨 A/B 角色的 shared docs；与 C **并列报告，不择优**。v3.1 代码 `cluster_inference_v3_1.py:40-50`；结构模拟零权重 0，分母 7/23/49。

**E. topic-cluster bootstrap（post-hoc sensitivity；13 簇）**

```
topic t=1..13，Q_t = 该 topic 的 query 集；|Q_t| ∈ {4,4,3,2,2,2,1×7}
W_t = 13 次 iid 抽样（对 13 topics）中 t 的次数
Δ* = [Σ_t W_t Σ_{q∈Q_t} d_q] / [Σ_t W_t |Q_t|]
```

报告 cluster sizes、W 分布、CI、`frac_positive`、seed；标签 `posthoc_exploratory_sensitivity`。13 簇、7 个 singleton、簇大小不等 ⇒ 区间粗、离散、覆盖率无保证；不得叫 95% CI 或用于显著性/非劣。若同时报 topic 等权均值估计，须预注册为 sensitivity；不得择优。

**F. LODO（doc 与 topic 都要；范围/变号，不是 CI/p）**

```
doc d∈43：Q(d) = {q : d ∈ {A_q, B_q}}（大小 1 或 2）
  Δ(-d) = [Σ_{q: A_q≠d ∧ B_q≠d} d_q] / [24 − |Q(d)|]；n_rem ∈ {22, 23}
topic t∈13：Q_t（大小 1–4）
  Δ(-t) = [Σ_{q∉Q_t} d_q] / [24 − |Q_t|]；n_rem ∈ {20,21,22,23}
```

报告：doc 43 个值（若某 d 不在任何 query？本 bank 无；也断言 43 个都覆盖）+ `min[Δ, n_rem, doc]`、`max[...]`、`n_docs=43`、`sign_flip`（Δ0>0 时 min<0；Δ0<0 时 max>0；另报 `hit_zero`）；topic 13 个值、`n_topics=13`、同字段。**LODO 是稳健性描述，不是 CI/p，不得把 range 当置信区间**（definitions §8 S4）。本 bank：每 doc 删 1–2 query；每 topic 删 1–4 query；小 n 下离散跳变大（见 §4.3）。

**G. discordant unique docs / doc components**

```
D = {q : d_q ≠ 0}（= b_queries ∪ c_queries）
discordant_queries = |D|
discordant_unique_docs = |∪_{q∈D} {A_q, B_q}|
doc 图：q~q' 若 {A_q,B_q}∩{A_q',B_q'}≠∅；discordant_doc_components = 连通分量数
discordant_topic_components = |{ topic(q) : q∈D }|（topic 划分下即不同 topic 数）
discordant_shared_docs = |discordant_unique_docs ∩ shared_docs(5)|
discordant_queries_using_reused_doc = #{q∈D : A_q 或 B_q 是 5 shared docs 之一}
discordant_near_dup_pair_present = 1[HQ10∈D ∧ HQ21∈D]
```

必须逐 query 报 `d_q`，并列出 `b_queries`、`c_queries`（`(pid, A_doc, B_doc, topic)`，v3.1 代码格式见 `cluster_inference_v3_1.py:57-76`，但需加 topic components 与 near-dup 标志）。

**H. 有效簇门（硬 gate，输出字段）**

```
effective_clusters = min(discordant_doc_components, discordant_topic_components)
if effective_clusters < 10 or lodo_doc_sign_flip or lodo_topic_sign_flip or lodo_doc_hit_zero:
    cluster_inference_status = "exploratory_only"
    # 禁止任何 confirmatory cluster 结论；只写 exploratory_only/descriptive_unclustered
```

即使 gate 通过，P2R-11 设计仍是 exploratory（n=24、非随机 bank、共享依赖）；gate 只是额外的禁止条件，不是“可以确认”的许可。

### 2.3 必报字段清单（v3.1 S0–S9 / metric_registry §5）

每个 contrast 的输出 JSON/MD 必须含：

1. `stats_version="rag-stats-v3.1-20261224"`、`definition_version="rag-def-v3-20261224"`、`bank_sha256`、config/model/DB hashes、`confirmatory_supported=0`。
2. `contrast_id`、`family`、`role`（primary/secondary）、`arms`（含确切臂名）、`metric_id`（含 name、k、B/池）、`n=24`、`m=2`、`units=48`、`eligible=24`。
3. 2×2：`a,b,c,d,b_queries,c_queries,tie,delta_pp,per_query_delta`；非 binary 指标另报配对分布。
4. p 字段：建议 `mcnemar_p: null, reason="not_computed_by_design"`（见 §2.5）；若为 schema 必填而计算，只能命名 `mcnemar_p_descriptive_unclustered` 并标 `descriptive_unclustered`，不得用于任何判定。
5. `query_bootstrap_CI_unclustered`（含 B、seed、`tag=unclustered_display`）。
6. `pigeonhole_CI_doc_cluster_sensitivity_posthoc`：`ci95_pp, weighted_diff_pp, frac_positive, zero_weight_draws, B, seed, support, tags`。
7. `node_single_weight_CI_doc_cluster_sensitivity_posthoc`：同字段。
8. `topic_cluster_CI_posthoc`：`ci95_pp, weighted_diff_pp, frac_positive, cluster_sizes, B, seed, tags`。
9. `LODO_range_pp`：doc `min/max`（含 n_rem 与 id）、`n_docs=43`、`sign_flip`、`hit_zero`；topic 同（`n_topics=13`）。
10. `discordant`：`b_queries, c_queries, n_discordant_queries, discordant_unique_docs, discordant_doc_components, discordant_topic_components, discordant_shared_docs, discordant_queries_using_reused_doc, near_dup_in_discordant`。
11. `doc_reuse`：`unique_docs=43, docs_reused_ge2=5, max_reuse=2, docs_single_use=38, endpoint_A_unique=22, endpoint_B_unique=24, endpoint_overlap_docs=3, per_doc_query_counts`；`queries_on_shared_docs=10`；`shared_acceptable_chunks=4 pairs`；`queries=24, doc_connected_components=19, topic_clusters=13`。
12. `author_dependence`：`advisor_authored_all` 或 bank author 记录、`author_batch_dependence_unidentifiable`、模型/家族披露（DeepSeek/Hy4.1）、`human_blind=false`, `human_certified=false`。
13. `sensitivities`（全部 post-hoc，见 §2.4）：shared/near-dup 排除、nearest-old 分层/剔除、per-topic 表、阈值敏感性。
14. `tags`：primary 也标 `exploratory_only` + `descriptive_unclustered`；secondary 加 `posthoc_exploratory`/`sensitivity`（预注册的 secondary 不必叫 posthoc，但均 exploratory_only）；`frac_positive` 不是 posterior；`effective_clusters_warning`。
15. 成本/预算：每 quote 每臂 raw/pool 长度、BM25 实际正分个数、fill 数、query-side 调用次数、每 depth slot-origin。审核扫描：任何 `p`/`显著`/`趋势`/`边际`/`非劣`/`机制成立`/`复现成功` 字样。

### 2.4 必做敏感性（全部 post-hoc / exploratory_only；先冻结清单）

**（a）shared-doc / near-dup / 共享 acc chunk 排除**

| 敏感性 | 剔除对象 | 剩余 n | 说明 |
|---|---|---|---|
| 排除全部 shared-doc query | HQ07,10,14,15,16,17,20,21,22,26 | **14** | 10/24；报告 b/c/tie/Δ；小样本仅描述 |
| leave-one-shared-doc-out（5 变体） | 每个 shared doc 的 2 个 query | 22（每变体） | 与 doc-LODO 重叠；报 range/变号 |
| 排除 HQ10 | HQ10 | 23 | 与“排除 HQ21”分别报 |
| 排除 HQ21 | HQ21 | 23 | 同上 |
| 排除 HQ10+HQ21（near-dup） | 二者 | 22 | 另报 topic12 仍有 HQ25 |
| 排除共享 acceptable chunk 的 query 对（新） | 8 queries（HQ07/15、HQ10/21、HQ14/22、HQ17/26） | 16 | 比 shared-doc 排除更强；同时报只排除一对/一侧 |
| LCS 阈值敏感性 | 报 LCS≥15（仅 HQ10/21）、次高 14/13/12/11、以及≥10 的排除 | 变化 | 阈值 15 是预注册的；其它阈值为 post-hoc |

**（b）nearest-old 分层 / 剔除高相似 pairs（post-hoc）**

- 阈值从 `p2r10_bank_checks.json` 固定（.80/.85/.90），不得看结果换阈值；所有阈值都报但以 .85 为主（advisor）。doc：41/43 ≥.80、26/43 ≥.85、2/43 ≥.90；pair：touch .80 24/24、touch .85 18/24、both .85 10/24、touch .90 2/24、both .90 0/24。
- 剔除/保留（每行报 n、b、c、tie、Δ）：
  - 剔除 touch≥.85（18）→ 剩 **6**（HQ07,15,17,19,25,26）；注意这 6 个里含 shared-doc 对（HQ07/15, HQ17/26），不是“干净”子集。
  - 剔除 both≥.85（10：HQ02,03,09,10,11,16,18,20,21,27）→ 剩 **14**。
  - 剔除 touch≥.90（2：HQ24,27）→ 剩 **22**。
  - 剔除 both≥.90（0）→ 剩 24。
  - 若做 touch≥.80 剔除 → 剩 0（空式，必须报“无法评估”而非“通过/稳健”）；both≥.80 剔除 → 剩 2（HQ07、HQ15，各有一 doc <.80；报 n=2 不作任何结论）。
- 分层：`touch .85`（18 vs 6）、`both .85`（10 vs 14）、`touch .90`（2 vs 22）、pair max-doc-cos 的中位数/四分位；每层报 n、b、c、tie、Δ；**不做层间检验**；小格一律标 `descriptive_only`。
- 说明：nearest-old 是 **BGE doc-mean embedding** 的余弦，不是 P2R-11 的 MiniLM 检索相似度；旧 DB 不在 ext 检索索引中，因此它**不是检索泄漏**，而是**语料/主题独立性**的证据；见 §4。

**（c）per-topic 表（强制）**

| topic | n | pids | 备注 |
|---:|---:|---|---|
| 1 | 2 | HQ07, HQ15 | shared doc 2506.23611；同 acc chunk 23 |
| 3 | 1 | HQ01 | singleton |
| 4 | 4 | HQ04, HQ06, HQ16, HQ20 | shared 2502.19982（HQ16/20，acc 不同） |
| 5 | 1 | HQ24 | singleton；touch ≥.90（2509.25241 .9030） |
| 6 | 1 | HQ18 | singleton |
| 7 | 1 | HQ03 | singleton |
| 10 | 2 | HQ17, HQ26 | shared 2510.00705；同 acc chunk 562 |
| 12 | 3 | HQ10, HQ21, HQ25 | shared 2507.05248 + near-dup LCS30 + 同 chunk 664 |
| 13 | 2 | HQ02, HQ27 | HQ27 touch ≥.90（2505.13252 .9384） |
| 15 | 4 | HQ09, HQ12, HQ14, HQ22 | shared 2509.13211（HQ14/22，同 chunk 859） |
| 17 | 1 | HQ13 | singleton |
| 18 | 1 | HQ19 | singleton |
| 20 | 1 | HQ11 | singleton |

每 topic 报 n、b、c、tie、Δ、doc 列表、shared/near-dup 标志；**不做 topic 级检验/CI/显著性**；7 个 singleton 的 Δ 只是单题结果，不得称“topic 效应”。

**（d）其他必报**：order-swap 敏感性（S1/S2 顺序交换；仅描述）；`fill_n` 每深度每臂；slot-origin；fallback 列表与 complete-case；每个指标的 `unit_recall micro/macro`（本 bank 恒等，写明）、`any_unit`、`doc_represented`、`candidate_all_units`（标池）、`doc_coverage@B`、`doc_first_occ_docrank@k;B`（如用）、`top5_unique_docs`/`repeat_slot_rate`/`gold_acceptable_slots`、union oracle、merge-loss。

### 2.5 禁止事项（硬性）

- **禁止**任何推断性 p 值、McNemar 检验、显著性/“显著”、趋势/边际/“接近显著”、非劣/等效、确认性 cluster 推断、事后选择单侧/双侧、事后切换聚类单元/端点/分母。P2R-11 预注册应写 `no inferential p / McNemar / significance / noninferiority / confirmatory cluster inference`；结果里 `mcnemar_p: null`（`not_computed_by_design`）。
  - 与 registry 的张力说明：`metric_registry.md` §5 要求配对比较必带 `mcnemar_p_descriptive_unclustered`（只要共享）。若 schema 检查强制该字段，**只能**填 null 并注原因，或填仅用于机读的 `descriptive_unclustered` 数值并在旁注明“不得解读/不得用于判定”；不得在正文写 p 值结论。pre-reg 需明确这一例外，否则字段检查与 no-p 规则会冲突。
  - 即使退一万步计算 exact two-sided p：`b+c=5` 时最小 p=.0625（S1，definitions §8 行 95），n=24 下无显著性；b+c=0/1 时 p=1.0。
- **禁止把 24 当独立样本、把 48 units 当独立 n、把 13 topics 当独立重复**；query bootstrap 只能标 `unclustered_display`；cluster bootstrap、LODO 只能 `posthoc_exploratory/sensitivity`；`frac_positive` 不是后验概率；LODO range 不是 CI/p；**不显著 ≠ 非劣/等效**（S7）。
- **禁止**把 `all@5` 称为 answer accuracy/语义充分；它只是 required-unit retrieval coverage。
- **禁止**跨 B 混比（D_B50 vs D_B100 是不同配置）；禁止 A2 套 `;B=100`；禁止用 D_B50 结果替代 primary 结论；禁止因 D_B100/A2_div 好看改 primary/结论。
- **禁止**把 5 shared docs、HQ10/HQ21 near-dup、4 对共享 acc chunk 当成独立；禁止把 HQ10/HQ21 重复计入 evidence。
- **禁止**把 13 topics/43 docs 当“有效簇 ≥10 已满足”；必须计算实际 discordant components 并套 gate。
- **禁止**在没有任何 mediator 变化的情况下把 all@5 差异称为“doc-diversity 机制”。
- 标签：主对比也要 `exploratory_only`；secondary/sensitivity 加 `posthoc_exploratory`；`confirmatory_supported=0`。

---

## 3. 可执行最小 sanity checks（给 P2R-11 evaluator）

设计原则：**每条检查都要有正例与已知坏样本负控；问“它在什么输入下会为假”**。建议在运行检索前先跑静态/离线部分（C1–C5、C10 的静态部分、C15）。

### 3.1 检查清单

| ID | 检查 | 通过条件（fail-closed） | 失败动作 | 已知坏样本 / 负控（证明确实会红） |
|---|---|---|---|---|
| **C1** | Bank/schema 冻结 | `sha256(p2r10_bank.json)=310ee0b0…e64dc87`；24 pids；`usable=true` 24/24；`A_doc≠B_doc` 24/24；每 `acc1/acc2` 长度恰 1、非空；`max_lcs≤15`；flags 空；24 对 (A,B) 唯一；`old_doc_id_intersection=[]`；`partial_docs_assert_empty=true` | Stop | 改 1 字节 / 删 1 条 / 把 acc 置空 → C1 必红（正例先跑 48/48 为正） |
| **C2** | gold 48/48 复算（v3 `N`，**body `text`**） | 对 24×2 units，`A_u = {cid: doc(cid)==D_u 且 N(quote) in N(text(cid))}` 精确等于 bank `acc1/acc2`（排序后逐项）；48/48；0 空；0 outside-doc occurrence | Stop | (i) 1-based 复算必为 0/48、0/24（回放 P2R-7 报告）；(ii) 用 `heading+text` 会多出 HQ09 B chunk 903（1/48），说明配方必须写死 body；(iii) 把 `acc1` 改 ±1 → 必红 |
| **C3** | 0-based / 1-based 负控 | 正向 48/48；1-based 匹配 0/48 units、0/24 pid 双匹配（失败口径） | 若 1-based 命中 >0 → Stop（口径错） | 空 matcher 会让“负控通过”变成恒真：必须同时断言 C2 正向 48/48 |
| **C4** | D_dup sanity（**D_B50 自己**） | 对每 query，令 `S1=S2=D_B50_top50`（dense50+BM25 50→RRF k60），跑 `merge_a2` 与 `a2_div`：`top5==D_B50[:5]`、`top10==D_B50[:10]`、`top50==D_B50[:50]`，24/24 | 不一致 → Stop（merge bug） | **D_dup 对 A2_div 不测 diversity 路径**（S1=S2 退化；返回 D_B50 的空操作也绿色）。必须加 C6 合成测试。(i) 若 A2_div 实现“跳过旧 doc”而非 tie 取旧 → D_dup 必红；(ii) 若误用 `D_B100[:50]`，在 D_B50≠D_B100[:50] 的样本上必红（需先构造/实测差异样本） |
| **C5** | 冻结 merge 回放（静态） | 用 `p2r7_retrieval_results_corrected.json.slot_audit` 的 `decomp_s1/s2[:5]` + `D_B50.top5/top10` 跑新 `merge_a2`：top5/top10 与存档 **24/24** 一致（我已独立回放 0 mismatch） | 不一致 → Stop（未复现 P2R-7 冻结 merge） | top50 需 `s1/s2[:25]`，P2R-7 未存 → 本轮须存完整 S1/S2 top50；否则 top50 回放不能做，只能 D_dup + prefix 构造检查 |
| **C6** | A2_div 合成多样性 + 非空操作测试 | 手算小例：S1/S2 交错且含同 doc 重复（如 S1=[a(docX), b(docX), c(docY)], S2=[d(docX), e(docZ), f(docY)]；含 doc 状态切换与同 rank tie）；断言输出恰等于按冻结伪代码的手算序列，且 **≠ A2_standard**（该例中 A2_div 必须把 docY/docZ 提前） | 不等 → Stop | 负控：实现直接返回 A2_standard/D_B50 → C6 必红；实现 tie 取错（取 S2/取大 rank）→ 必红；覆盖“列表耗尽/同 chunk 去重/两者都旧/两者都新/同 rank”五分支 |
| **C7** | prefix / subset 检查（分开定义） | **A2_div**：单一 L50 前缀 `top5==L50[:5]`、`top10==L50[:10]`、无重复、长度 50；**A2_standard**：**不要求 list-prefix**（P2R-7 实测 top5≠top10[:5] 4/24、top10≠top50[:10] 16/24）；逐深度按冻结规则重算并报告 prefix/subset 违例计数（P2R-7 set containment 0 违例，但 top10⊄top50 在构造上可能，不能硬断言） | A2_div 违反 → Stop；A2_standard 若违反其自身冻结规则 → Stop | 已知坏样本：P2R-7 HP03（top5≠top10[:5]，fill5=1）→ 若把 strict prefix 套 A2_standard 必红；若把 A2_standard 改成“先建 50 再切”则偏离 P2R-7 冻结 merge，必须标为 deviation（不建议） |
| **C8** | 每 query 每臂长度/ID/去重 | 每臂每 query：`len(top5)=5, len(top10)=10, len(top50)=50`；`len(set)=len`；id ∈ [0,1240]；D_B100 candidate 列表长度 100；D_B50 50；A2 union 长度 = `|S1_top50 ∪ S2_top50|` 逐 query 报（≤100）；assert 所有 24 query 都有记录 | 缺项/重复/越界/短路 → Stop；**不得**跳过后除以更小分母 | 负控：截 1 个元素/塞重复 id/把某 query 输出空 → 必红；若 evaluator 用 `len(list)` 当分母，缺项会静默改变分母；必须硬编码 n=24 并断言 |
| **C9** | 候选/检索预算实际计数 | 每 query 每臂记录：dense 实际长度（A2 每子查询 50，D_B50 50，D_B100 100）、BM25 `score>0` 实际长度（可能 <50/<100，必须报；RRF 由 dense 保证 top50/top100 满长）、RRF 唯一池长度、fill 数、fill 来源 ∈ D_B50 top-k；名义 raw 200=200 只在“实际 dense+BM25 计数”对上时才可写“匹配” | 实际长度异常/静默补零/非 D_B50 fill → Stop 或报偏差 | 负控：BM25 只有 30 个正分时，若说“50+50=100 raw”就错；检查应读实际长度并报；若 fill 使用 gold chunk → 必红 |
| **C10** | A2_standard vs A2_div 的检索同一性 | 对 24×2 子查询，`S1/S2_top50` 与交错候选流哈希逐位相等；两臂 union 指标（candidate_all@union、union 长度）完全一致；两 merge 函数纯函数只依赖 S1/S2/fill；merge 代码不引用 `bank[].acc/A_doc/B_doc/quote`（静态扫描 + 打乱 gold 后输出不变） | 不等/引用 gold → Stop | **恒真风险**：两臂共享同一内存对象/缓存时 equality 恒真。负控：(i) 给 A2_div 的 S2 项换 1 个 chunk → 检查必红；(ii) 把 `acc1` 打乱后重跑 merge → 输出必须逐位不变（若变=gold 泄漏）；(iii) 用两个独立进程重算 S1/S2 哈希并比较 |
| **C11** | 每 depth 独立评估（无 list-concat） | 每个 arm 的 top5/top10/top50 指标分别从各自列表计算；**禁止** `t5 + t10[5:] + t50[10:]` 之类的拼接；用 P2R-7 已知坏样本回归：对 HP03，分开 top10 与拼接列表的 all@10 必须不同，且新实现取分开值（P2R-7 订正 20/24） | 若回归测试显示用了拼接 → Stop | 已知坏样本：`p2r7_retrieval_results_corrected.json.slot_audit` 的 HP03/HP07/HP10/HP25；用 P2R-7 旧 `eval_p2r7_decomp.py:198` 的 `A2.append(t5+t10[5:]+t50[10:])` 作负控，检查必须报红；positive control：分开列表回放 P2R-7 订正值 20/24 |
| **C12** | Bootstrap 可复算 + seed 真被使用 + 分母公式 | 同一输入、同 seed，在两个全新进程运行，输出 JSON 逐字节/数值一致（固定 B=5000、seed、percentile 下标 `int(.025*(B-1))`、排序）；换 seed → 数值应变化（非恒等）；断言 pigeonhole/node 用随机权重和作分母（**非 /24 或 /43**）；用合成 d 向量（非全 0）测试 | 不可复算/换 seed 无变化/分母固定 → Stop | 负控：(i) 把 seed 写死但 RNG 用全局 → 换 seed 不变，检查必红；(ii) 用 `Σw d / 24` 替代 `Σw d / Σw` → 在合成数据上必与正确值不同（本 bank 模拟分母 5–59 证明固定 24 会偏）；(iii) 全 0 d 向量会让 CI 恒 [0,0]：必须另用合成非零向量测 seed 敏感性，并报“无 discordance”而非“稳健” |
| **C13** | LODO 完整性与 sign-flip | `n_docs=43`、`n_topics=13`；每个 doc 的 `n_rem ∈ {22,23}`、每个 topic 的 `n_rem ∈ {20..23}`；min/max 带 id/n_rem；sign_flip/hit_zero 按 §2.2F 定义；若 Δ0=0，任何非零 Δ(-d) 标 sign change（不得因 strict opposite-sign 而漏报） | 少算 doc/topic、只循环 discordant docs、n_docs≠43 → Stop | 负控：只对 discordant query 的 doc 做 LODO（少算）→ `n_docs<43` 必红；构造 Δ0=0、单条 +1 的合成数据 → 删该 doc 应得 −1/23，若 check 用 strict <0 才识别会漏（需定义含 0） |
| **C14** | shared / near-dup / shared acc chunk 复算 | 复算 shared docs=5（列表）、10 queries、4 对共享 acc chunk、HQ10/HQ21 同 doc/LCS=30/同 chunk 664；LCS 阈值 15 下唯一；次高 LCS 14,13,12,11 报出；断言 bank 中无新增 shared/near-dup（若新增 → Stop） | 不符→Stop 或重报；检测器须能在合成复制样本上触发 | 负控：插入一条 HQ10 复制 quote 或把某 shared doc 加第 3 次 → 检查必红；positive：已知 HQ10/HQ21 对必被检出；避免“硬编码列表”造成恒绿 |
| **C15** | 指标恒等/NA/m=2 | 24 query 全部 `m=2`；`unit_recall_micro == macro`（本 bank 恒等；若不等 = bug/缺 unit）；`all_required_units` 无 NA（m>0 且所有 A_u 非空）；`any_unit ≥ all`；`doc_represented ≥ all`；`candidate_all@B ≥ all@5`；`all@10 ≥ all@5`（同一 arm 同一池） | 违反 → Stop（except 数据 bug 需查） | 恒真风险：这些是逻辑恒等式，**不能当作独立验证**；仍需 C2/C1 真值；构造缺 unit/空 A_u 样本验证 NA 处理（不得 vacuous true）；P2R-7 的 `all@10 20/24`、`candidate@50 24/24` 可作跨表参考但非同 bank |
| **C16** | 运行前配置/泄漏扫描/日志 | prompts 只含 id+text（无 gold/docs/quote/acc/A_doc）；翻译模板零 entity 示例；decomp 2×12；审计 prompts 哈希；页脚模型断言 Hy4.1；记录 seed/model/DB/bank/prompt hashes；日志完整、每 query 每臂有记录；fallback 列表与数；若任何缺失 → Stop | 任一缺失/泄漏 → Stop | 负控：在 prompt 中注入 quote 字符串 → 扫描器必报；把页脚改 MiniMax → 断言必红；删 1 条 arm 记录 → 检查必红（不得静默跳过） |
| **C17** | 报告字段/标签完整性 | 所有 contrast 均含 §2.3 字段；全部 `exploratory_only`；无 `p<`/显著/趋势/非劣/机制成立/复现成功词；`confirmatory_supported=0`；family=1 primary | 缺字段/出现禁词 → 不得发布 | 用模板 checker 扫 JSON/MD；负控：塞入“显著”/缺 `tags` → 必红 |

### 3.2 “恒真 / 静默失败”清单（必须专门做负控）

1. **D_dup 只测退化路径**：S1=S2 时 A2_div 无 diversity 行为；“返回 D_B50”也能过。→ 加 C6 合成 S1≠S2 用例，并断言 A2_div 与 A2_standard 至少在一个合成例上不同。
2. **Prefix 检查误设**：把 strict prefix 套到 A2_standard 会“误以为 A2_standard 坏了”，或有人把 A2_standard 改成 prefix 构造来让检查绿（悄悄偏离 P2R-7 冻结 merge）。→ C5 回放 + C7 分开定义；用 P2R-7 HP03 作已知非前缀样本。
3. **“检索同一性”恒真**：两臂共用一个 Python list 对象或缓存结果时，`S1_standard == S1_div` 恒真。→ 存哈希 + 独立重算/换进程 + 扰动 S2 负控。
4. **gold 检查自指**：拿 bank 的 `acc` 与 bank 比（而不是从 DB 重算）恒真。→ C2 从 DB 重算；C3 1-based+heading 负控；C1 打乱/删除负控。
5. **1-based 负控空式**：matcher 返回空时“0 命中”也通过。→ 必须同时有 C2 正向 48/48；检查两方向都夹逼。
6. **长度检查被 fill 掩盖**：列表长度都 50 但多来自 fill/重复；仅长度检查看不出来。→ C8 去重 + C9 fill 来源/计数 + C10 union 指标。
7. **bootstrap seed 空式**：所有 d_q=0 时任何 seed 都 [0,0]；或代码不用 seed。→ C12 用合成非零 d；两次全新进程 + 换 seed 差异测试。
8. **固定分母/权重错误**：pigeonhole 写成 `Σ w_q d_q / 24` 或 `Σw d / 43`；在权重和恰为 24 的少数抽中看起来差不多。→ 合成权重（如分母 5 或 59）测试；断言输出字段含随机分母统计。
9. **LODO 只删 discordant doc**：range 变窄，或漏掉“删 tie query 后 Δ 变化”。→ C13 断言 n_docs=43、n_topics=13、每 doc 的 n_rem。
10. **Δ0=0 时 sign-flip 定义漏报**：strict `Δ<0` 判据在 Δ0=0 时恒假（只报 hit_zero 或无）；→ 预注册 sign 定义含 0；负控 Δ0=0 合成。
11. **near-dup/shared 检测器硬编码**：写死只有 HQ10/HQ21 而不复算；新增 near-dup 漏检。→ C14 从 bank 重算 + 插入合成复制样本；同时识别共享 acc chunk（4 对）与 LCS 次高。
12. **泄漏扫描器 pattern 空式**：只扫 “answer” 字样/空 pattern 恒绿。→ C16 注入 quote/gold/acc 字符串必红；检查 prompt 实际内容哈希。
13. **指标用 `len(list)` 当分母**：截断/缺 query 时静默改变 n；→ 硬编码 n=24，assert 每条记录存在；负控删 1 条 query → 必红。
14. **“无 outside occurrence”/“无 duplicate”空式**：依赖空匹配函数；→ positive control（已知 quote 命中）与负控（同 quote 放错 doc）；本 bank 0/48 outside 是实测。
15. **model page footer 校验只查一次/查错文件**：P2R-10 曾因 glob 读入 `*_INVALID*.md` 导致 clean 33（`p2r10_report.md` §2）；→ C16 只匹配合法文件名 + 逐文件页脚断言 + 负控 INVALID 文件必须被拒绝/忽略，不得覆盖。
16. **“claims 无泄漏/无污染”静态词**：没有证据字段支撑的断言；→ 报告层扫描禁止词；泄漏只能写“审计未发现/未核”，不能写“已证明”。

---

## 4. 泄漏 / 污染边界、24 条与“复现成功”的界定

### 4.1 nearest-old 相似度与 5 shared docs 能说什么、不能说什么

**可以说的**：
- bank docs 与旧 330 docs（`rag_p2_arxiv_bge.db`，330 docs/1524 chunks）**doc ID 交集 0**；与 P2R-6B/final24/pair 池 ID disjoint；Partial docs {2503.11127, 2601.23149} 交集空（`p2r10_bank_checks.json` 断言 true）；ext-only DB 255 docs/1241 chunks；bank sha 冻结。
- 检索索引是 ext-only 255 docs；旧 330 docs 不在索引中 ⇒ **不是旧语料直接检索泄漏**；
- 内部近重复已披露：1 对 LCS≥15（HQ10/HQ21，LCS=30，同 doc 2507.05248、同 acceptable chunk 664、同 topic 12）；4 对共享 acceptable chunk；5 shared docs；10/24 queries 涉及 shared doc。
- bank 作者/翻译/审计的模型角色：DeepSeek 为 bank author + translator + fidelity/leakage auditor；Hy4.1 为 bank clean gate + decomp generator + translation auditor；二者为**同家族/跨家族操作护栏**，不是人工 gold、不是第三独立家族。

**不能说的**：
- 不能说“独立语料/独立 topic/新领域/无污染/已证明无泄漏/clean bank 与旧库无关”。nearest-old 中位 **.857**、≥.85 **26/43（60.5%）**、≥.90 2/43、**18/24 pairs 触及 ≥.85、10/24 双方 ≥.85**、≥.80 41/43、24/24 pairs 触及 ≥.80 —— 说明 bank 在 **BGE doc embedding 语义空间**上高度邻近旧语料；`ext-only` 只保证 doc-ID 层“新”，不保证语义/主题层独立。该相似度是 **BGE**（`check_p2r10_bank.py:12-26`）而非 P2R-11 的 MiniLM；无论如何不能把“ID 不交”说成“独立”。
- 不能把 24 条当随机/代表样本：P2R-10 是从 clean 32 按固定顺序取前 24（`p2r10_prereg.md` §3/§6；`p2r10_report.md` §2）；topic 集中（topic 4/15 各 4、topic 12 3；13/20 topics；7 singleton）；关系率/topic 异质性已披露；不得外推 255 docs、20 topics、1738 同 topic pairs 或“新语料总体”。
- 不能说“Hy4.1 独立验证/人工独立审计”；它是同阶段 generator + bank gate + translation auditor，属 cross-family guardrail；不是 human gold、不是第三家族。`human_blind=false, human_certified=false`。
- 不能说“P2R-11 证明无泄漏/无数据污染”；只能报审计流程与未发现问题（以及“未核”项）；LLM 预训练记忆、同家族 author/translator 的潜在共享偏差均未测。
- 5 shared docs 的后果：doc-connected query 组件 19（24−5），topic 簇 13；**独立单位不是 24**；4 对共享 acc chunk 使两 query 的覆盖结果直接相关（同一 chunk 被两 query 的 required unit 需要）；HQ10/HQ21 更是同 doc+同 chunk+近重复 quote；必须做 §2.4 排除敏感性，不能只报 24 条总体。
- 13 topics 是有效簇的**上界**；7 个 singleton；topic 级推断/功效/泛化均不成立。

**对 P2R-11 内部分析的含义**：nearest-old 高相似**不直接导致** P2R-11 的检索指标泄漏（旧 doc 不在 ext 索引；不存在 oracle 旧 chunk 混入）；它限制的是 external validity 与“新语料/独立复现”的声明。真正影响内部推断的是 **shared docs / shared acc chunks / near-dup / topic 聚集 / 同 author-LLM 家族**。这两类必须分开写，不能混成一句“污染”。

### 4.2 24 条是否可称“复现成功”

**不能。** 理由：
1. P2R-7 自身是非 confirmatory 的 +1/24：A2 12/24 vs D_B100 11/24，b=3、c=2、tie=19（`p2r7_erratum.md`；`p2r7_retrieval_results_corrected.json`）；精确描述性 McNemar p=1.0（b+c=5，最小双侧 p=.0625，S1）；没有可被“复现”的确认性结论。
2. P2R-11 的 bank 与 P2R-7 的 P2R-6B bank 不同（46 docs/2 reuse vs 43 docs/5 shared docs）；两者 topic/作者/模型家族邻近（nearest-old 中位 .857；DeepSeek author/translator；Hy4.1 generator/audit）；P2R-10 是 fixed-order 前 24 clean，不是独立随机样本；5 shared docs、4 shared acc chunks、near-dup 使 24 条非独立。
3. P2R-11 未定义“复现成功”的判据；若用“方向一致（Δ>0）”作为探索性判据，只能写 **“exploratory directional consistency check on a fresh doc-ID-disjoint bank”**；即使同向，也不能写“复现成功/证实 P2R-7”；若反向，只能写“在该 bank 上未观察到同向”，不能写“P2R-7 被推翻/失败”（P2R-7 本来非确认）。
4. 样本量：n=24，b+c 很小；同向 +1/24 可能只是 1 条题翻转；不能拿点估计方向做成功判定。若预注册要报方向，应同时报 b、c、tie、Δ、LODO 范围/变号，并标 exploratory_only。
5. `A2_standard` 是“P2R-7 冻结合并实现的复现”（可用 D_dup/C5 验证），**不是 P2R-7 结果的复现**；两个“复现”概念必须在提案中分开写，标题/RQ1 的“复现”改为“方向一致性检查（directional consistency）”。

### 4.3 LODO 在总数很小时会怎样（且为何不能当 CI）

- 本 bank：每 doc 删 1–2 query（`n_rem` 22 或 23）；每 topic 删 1–4 query（`n_rem` 20–23）。LODO 值只能取离散格点：n_rem=23 时步长 1/23=4.35pp；n_rem=22 时 4.55pp；topic 4/15 删除后 n=20 时步长 5pp。
- 示例（结构性、非预测结果）：若总 Δ=+1/24（像 P2R-7），删掉一个 +1 query 的 doc → 0/23=0 或 0/22=0；删掉一个 −1 query 的 doc → 2/23=8.70pp（若 shared 再删 1 tie → 2/22=9.09pp）；若某 shared doc 连接的两个 query 一个 +1 一个 −1 → (1-1+1? 按总 1 减净 0) 仍 1/22=4.55pp；若某 shared doc 连接两个 +1（如 HQ10/HQ21 若都 +1）→ (1−2)/22=−4.55pp，**变号**。若总 Δ=0，删任一 +1 query → −1/23=−4.35pp（变号），删任一 −1 → +4.35pp。
- topic LODO 更粗：topic 4/15 各有 4 query，删除可去掉 4/24（16.7%），Δ 可摆动至多 ~17pp；13 个值中 7 个来自 singleton（删 1 条 = 1/23≈4.35pp 摆动）。
- 因此 **LODO range 会窄/离散并不表示“稳健/精确”**：它是在 24 个固定观测上的留一描述，没有抽样分布/覆盖率，**不是 CI、不是 p、不是非劣界**（definitions §8 S4）；若范围含 0 或变号（或 Δ0=0 时出现非零），必须触发 `exploratory_only` gate；若所有 b=c=0 则 LODO=[0,0]，这是空式（没有 discordance，不是“强证据”）。
- 报告必须含 `min[Δ,n_rem,id]`、`max[...]`、`n_docs=43`、`n_topics=13`、`sign_flip`、`hit_zero`、`Δ0`；不能只报“LODO 不变号”而不给数值/n_rem。

### 4.4 24 条能说什么 / 不能说什么（总结）

- 能说：在冻结的 24 条 doc-ID-disjoint exploratory bank 上，按预注册协议，arm 间的 required-unit coverage 描述性差异、逐 query 2×2、paired 描述、post-hoc 敏感性；所有结论为 `exploratory_only`。
- 不能说：复现成功、confirmatory、显著/非劣、机制成立、创新、独立语料/独立 topic、无污染、Hy4.1 独立人工审计、模型能力/answer accuracy、可外推 255 docs/20 topics/1738 pairs、可代表真实用户查询、可推翻 P2R-7/P2R-8。

---

## 5. 给 prereg 的必须修改清单与提案措辞审计

### 5.1 必须修改（可执行、简洁；按优先级）

1. **只留 1 条 primary**：在 §1/§4 写明 `primary_family={P1}`（`A2_standard vs D_B100 all_required_units@5;B=100`）；若团队认为 doc-merge 是核心科学问题，则改为 `primary_family={M1}`（`A2_div vs A2_standard all_required_units@5`），并把 P1 降为 secondary replication anchor；**二者不可并列为 primary**；冻结后不得看结果切换；`A2_div vs D_B100` 改名为 secondary pipeline，标 “not mechanism”。
2. **修正 A2_div 定义/混杂**：按 §1.4 写死候选池（共同 P=rank1..25 去重流 或 明示 full union 并加 matched-pool 诊断）、pair 推进、去重、tie、fill、深度前缀（top5/top10 为 L50 前缀）、gold-blind；若保留 rank1..50，必须披露与 A2_standard top50 的 25 轮差异，不得写“同一交错候选流/仅改合并”。
3. **prefix/sanity 规则修正**：在 §3 写明 A2_standard 的冻结 merge **不保证 list-prefix**（P2R-7: 4/24, 16/24），各深度分别评估、不拼接；A2_div 才要求 single-list 前缀；D_dup 用 **D_B50**（不是 D_B100[:50]），检查 top5/top10/top50；增加 C5 回放与 C6 合成 diversity 测试。
4. **gold 复算口径写死**：`A_u` 用 ext DB 的 **`text`（body）列** + `definitions_v3.N()`；`heading+text` 会给 HQ09 B 多出 chunk 903；断言 48/48、0/48 outside、1-based 0/48、bank sha；`B_u` 的 `D_u` singleton；`A_u=∅`/m=0 处理按 v3。
5. **依赖登记表入 prereg**：43 unique docs/48 slots/5 shared docs/38 single/max 2；A 端 22、B 端 24、overlap 3；10/24 shared-doc queries；4 对共享 acc chunk（23/664/859/562）；HQ10/HQ21 同 doc+同 chunk 664+LCS 30+query LCS 14；13 topics 及分布；`queries=24, doc_connected_components=19, topic_clusters=13, units=48`；`primary_cluster_unit=topic(13)`，doc 交叉端点；author/batch 不可识别；`confirmatory_supported=0`。
6. **统计字段/公式写死**：按 §2.2/§2.3 写 2×2（a,b,c,d,tie）、query bootstrap（B=5000、seed、`unclustered_display`）、two-way pigeonhole（ΣW_A W_B d / ΣW_A W_B，禁固定 /24；报 zero-weight）、node single-weight、topic bootstrap（13 簇）、doc+topic LODO（n_docs=43/n_topics=13、range/变号）、discordant unique docs/doc components/topic components、tags。明确 `no inferential p/McNemar/significance/NI/confirmatory cluster`；`mcnemar_p=null` 或仅 `descriptive_unclustered` 不得解读（处理 registry §5 的张力）。
7. **敏感性清单入 prereg**：§2.4 的 shared/near-dup/shared-acc-chunk 排除；leave-one-shared-doc；HQ10/HQ21 分别/同时排除；nearest-old ≥.80/.85/.90 的 pair 剔除与分层（剔除 ≥.85 剩 6、both≥.85 剩 14、touch≥.90 剩 22；touch≥.80 剩 0 为 empty/不作结论）；per-topic 13 行表；LCS 阈值敏感性；全部 `posthoc_exploratory`/`sensitivity`；禁止事后换阈值。
8. **有效簇 gate**：计算 `effective_clusters=min(discordant_doc_components, discordant_topic_components)`；`<10` 或 LODO 变号/触 0 → `exploratory_only`；明确 13 topics 是上界、7 singleton、不能 topic 推断。
9. **审计/Stop 条款补全（advisor Q4）**：
   - 定义 **critical error**：实体/否定/数字/操作词错误、gold 泄漏、query↔subquery 语义反转；**任一即 Stop**（不得被 3/24 或 3/48 的允许数吞掉）；
   - 盲审 + 失败项二次裁决 + 记录 prompt/model/版本哈希；未裁决冲突 → Stop；
   - DeepSeek fidelity（无 gold）标“弱检查”；leakage（含 gold）只 Stop，不进排序/检索；
   - fallback k=1：仅预定义技术失败、仅重发一次、全量 ITT；报 fallback 列表/率、complete-case；fallback>4/24 或分臂不平衡/缺失 → Stop；
   - 新增 Stop：gold/unit 映射不一致、配置/seed/model/DB/bank/prompt hash 漂移、日志不完整、分臂缺失、发现未标记的 shared/near-dup/共享 acc chunk、未记录实现偏离；
   - Hy4.1 页脚断言；INVALID 文件不得覆盖合法文件（P2R-10 教训）。
10. **实现冻结清单**：BM25 分词器（P2R-7 的 `tokenize` 含 STOP 集、小写、regex、fallback、`heading+text`、`score>0`、tie `(-score, chunk_id)`）、RRF k=60 深度语义、MiniLM 模型/snapshot/`max_seq_length=256`、DB hash、bank sha、prompt hashes、`D_B50` 定义；否则 D_dup/复现都会静默漂移。提案只写“jieba”不够。
11. **预算/成本表**：§1.2 表入 prereg；禁止“同预算”笼统措辞；A2 标 `pool=merged50`/`union≤100`；D_B100 标 `;B=100`；B1/B2 仅 operational。
12. **措辞修正**：按 §5.2 替换“复现/新机制/创新/独立/无污染/显著/非劣”等；全部结果输出模板加禁词扫描；`claims ledger` 级别“无台账不入账”。
13. **可选 baseline 复现检查**：若要复现 P2R-5/P2R-7 **代码**：仅静态回放 `slot_audit`（C5）与（若跑旧库）在旧 DB/旧 final24 上同代码复现 D 列表；**不能在 P2R-11 新 bank 上谈复现旧数字**；不做则不写“复现检查”。
14. **结果报告模板**：按 §2.3 输出 JSON + 人类表；每 contrast 一表；含 b/c/tie、p=null、query CI、pigeonhole/node/topic、LODO doc/topic、discordant、doc reuse、shared/near-dup、per-topic、sensitivities、tags、hashes；`confirmatory_supported=0`。

### 5.2 提案中过度声明 / 含糊短语（逐条改）

| 位置/原句 | 问题 | 建议替换/限定 |
|---|---|---|
| 标题 “比较型分解复现” | “复现”歧义（实现 vs 结果） | “P2R-7 冻结 merge 实现复核 + 方向一致性检查（directional consistency，exploratory）” |
| §1 “RQ1（复现）…是否复现 P2R-7 的 primary 对比方向” | 无“成功”判据；P2R-7 本身 +1/24 非确认 | “RQ1（direction check）：在 P2R-10 fresh bank 上观察 A2_standard vs D_B100 的 Δ 方向是否与 P2R-7 同号；仅 exploratory；不定义‘复现成功’” |
| §1 “RQ2（新机制，doc-diversity 合并）” | “新机制/创新”过度；与 D_B100 对照混入分解 | “RQ2（merge-rule contrast, secondary）：对同一子查询检索，A2_div vs A2_standard；不称新机制/创新；不对 D_B100 作机制解释” |
| §1 “同预算：200=200” | 只匹配名义 raw；per-list 50 vs 100、2× query-side 成本不同 | “raw candidate count 名义 200=200；A2 每列表 50、D_B100 每列表 100；A2 2× encoder/BM25/RRF；不同轴分别披露” |
| §1 “两条均预先声明为 exploratory contrasts” 与 §4 “Primary family（2 contrasts）” | 两者语义冲突；“primary family” 暗示 2 条；多重性 | “primary_family 仅 1 条；其余为 secondary；全部 exploratory_only；不择优” |
| §2 “英文翻译 query BM25”/“jieba” | 未冻结 tokenizer/STOP/regex/fallback | 引用 P2R-7 `eval_p2r7_decomp.py:57-85` 或冻结代码 sha；写明 `heading+text`、score>0、tie-break |
| §2 “BGE 别名 DB 自带 embedding 不用于本轮主臂” | 易误读；nearest-old 用 BGE | 明确 MiniLM 用于 dense；BGE 仅旧/新 DB 存量与 nearest-old 统计；BGE tokenizer 未缓存 → 只影响 BGE 长度复测，不影响主臂 |
| §2 “Hy4.1 独立审计” | 非独立、非人工 | “Hy4.1 cross-family guardrail（与 decomp generator/bank gate 同家族；translator 为 DeepSeek）；不是第三独立家族、不是 human gold” |
| §3 “A2_standard（P2R-7 冻结合并复现）” | 与结果复现混淆；且未说明 top5/top10/top50 非 prefix | “P2R-7 冻结 merge 算法实现在新 bank 上的复用；各深度独立；top5≠top10[:5] 为已知冻结行为（P2R-7 4/24）” |
| §3 “按同一交错候选流（rank 1..50 …）” | 与 A2_standard 25 轮不一致 | 按 §1.1/§1.4 改为共同池 P（1..25）或明示 full union 并加诊断；不得写“同一” |
| §3 “优先取 doc_id 尚未出现…” | 未定义未选候选/去重/耗尽/tie 全分支 | 按 §1.4 补全；加合成用例 |
| §3 “D_dup … 令 S1=S2=full-query D top50” | 未写 D_B50；未含 top50；未说明退化 | “S1=S2=D_B50（dense50+BM25 50→RRF k60 top50）；断言 top5/top10/top50；D_dup 不覆盖 diversity；另加 C6” |
| §3 “0-based 复核 … 1-based 负控应 0/24” | 未写 text body vs heading；未写两 unit | “用 ext DB `text`（body）+ N()；48/48；0/48 unit、0/24 pid；heading+text 会多出 HQ09 B 903” |
| §4 “Primary family（2 contrasts）”/“A2_div vs A2_decomp 机制对比” | 同 §1；机制标注 | 改为单一 primary + secondary；M1 “merge-rule contrast conditional on frozen subqueries”；M2 pipeline |
| §4 “A2 两臂标其自身合并候选池（每子查询 top50 合并，不冒充 B=100）” | 方向对，但需固定标签 | 统一 `A2pool=merged50` / `union≤100`；D 端 `;B=100`/`;B=50`；candidate 指标分池 |
| §4 “doc two-way pigeonhole … topic-cluster …” | 无公式/零权重/seed/簇大小 | 加 §2.2 C–E 公式、B=5000、seed、support、zero_weight、cluster_sizes |
| §4 “LODO（删一个 doc…）” | 仅 doc，无 topic、无 n_rem/定义 | 加 topic LODO（13）；n_docs=43/n_topics=13；min/max[Δ,n_rem,id]；sign_flip/hit_zero；非 CI |
| §4 “有效独立不一致簇 <10 或 LODO 变号 ⇒ 禁止…” | 未定义“有效簇”计算；未含 topic | 定义 doc/topic components，min 或 topic-primary；全部 contrast 预先标 exploratory_only |
| §5 “baseline 复现检查失败（若做 P2R-5/P2R-7 同代码复现）” | 可选、含糊 | 明确仅静态 C5 回放/旧库同代码；P2R-11 新 bank 不称复现旧结果 |
| §5 “不能说：P2R-11 confirmatory/复现成功/SOTA/显著/可外推…” | 已列部分，仍缺 | 补：独立语料/独立 topic/无污染/已证明无泄漏/机制成立/创新/非劣/趋势/边际/接近显著/48 units 独立/Hy4.1 独立人工/P2R-7/P2R-8 翻案/answer accuracy |
| §0 “唯一近重复 quote HQ10/HQ21” | 阈值 15、且非唯一依赖（4 对共享 acc chunk） | “LCS≥15 唯一；另 4 对共享 acceptable chunk；次高 LCS 14/13/12/11；阈值敏感” |

### 5.3 还需补的 Stop / 登记（汇总）

- gold 映射/unit/A_u 空/1-based/0-based/bank sha 失败；D_dup/C5/C6/C7 fail；任一臂缺失/长度错/重复/越界；S1/S2 跨臂不一致；merge 引用 gold；检索配置/hash 漂移；审计 incomplete/未裁决冲突/critical error/任何 confirmed leak；模型页脚/版本异常；fallback>4/24 或分臂不平衡/缺失；日志不完整；发现未标记 shared/near-dup/共享 acc chunk；未记录实现偏离。Stop 后不改 prompt/模型/阈值/顺序/primary/bank 重跑（`p2r7_prereg.md` §6；`p2r11_proposal.md` §5；`advisor_reply_p2r11.md` Q4）。

---

## 6. 未核与限制（明确标注）

- **未运行**任何检索/翻译/分解/评分；因此无法核：P2R-11 实现是否真的按冻结 merge、BM25 每 query 实际正分长度、S1/S2 是否跨臂逐位相同、实际检索输出、LODO/CI 数值。文中所有“将通过/应”均为检查设计，不是实测结果。
- **未读** P2R-11 具体 prompt/翻译/分解实现（尚未产生或不在本轮必读列表）；Hy4.1/DeepSeek 模板、阈值、fallback 的落实情况为**未核**；仅依据 `p2r11_proposal.md` 与 advisor 意见审计。
- **未核** BGE-small tokenizer 长度（提案自述未缓存；主臂 MiniLM 已测 >256=0，属提案转述，未复测；MiniLM 截断审计数据来自提案 §0）。
- **未核** `p2r10_bank.json` 的 author/relation 上游细节（仅读 prereg/report/audit 引用；Worker15 审计已有保留发现）；本报告只对 bank 文件本身独立复算。
- nearest-old 数值来自 `p2r10_bank_checks.json`（由 `check_p2r10_bank.py` 用 ext/old DB 的 BGE mean embedding 生成）；我复算了阈值/计数与部分 cos，未重跑全部 doc embedding 逐位复算（「未核」逐 doc cos；阈值计数来自 checks 且与我的计数一致）。
- “doc-diversity/MMR 类方法在 IR 中是否首创”未做文献检索（不联网）→ 「未核」；因此禁止写“创新/首次”，只能写“本流水线内新预注册变体”。
- P2R-7 的 top50 回放受限于 `slot_audit` 只存 `decomp_s1/s2[:5]`（「未核」top50 回放）；C5 仅覆盖 top5/top10。

---

## 7. ≤500 字摘要（必须修改项与禁止说法）

必须改：①primary仅1条（A2_standard vs D_B100；若doc-merge为主则A2_div vs A2_standard）；A2_div vs D_B100仅secondary pipeline非机制。②A2_div同池同前瞻、写死pair/tie/fill/gold-blind。③A2_standard非prefix，禁套前缀/拼接；D_dup用D_B50+合成diversity测试。④必报2×2、query boot(unclustered_display)、pigeonhole随机分母、doc/topic LODO、discordant簇；簇<10或变号→exploratory_only；LODO非CI；confirmatory=0；禁p/McNemar/显著/非劣/确认cluster。⑤critical-error零容忍、fallback分臂、hash/缺臂Stop；冻结BM25、D_B50、gold body text。禁说：复现成功、新机制、独立/无污染、Hy4.1独立人工、显著/非劣、48/24独立、外推255/1738、all@5=准确率、翻案。
