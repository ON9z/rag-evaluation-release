# P2R-11 提案草案：P2R-10 fresh bank 上的跨语言检索 + 比较型分解复现与 doc-diversity 合并（2026-12-27；exploratory，非 confirmatory）

## 0. 当前状态（已核实）
- frozen bank `p2r10_bank.json`（24 clean queries / 48 units；sha `310ee0b0…`）；每个 query 的 `quote1/quote2` 在 `rag_p2_arxiv_ext_bge_b.db`（255 docs / 1241 chunks）中各有**恰好 1 个** acceptable chunk（0-based，48/48 非空）；A_doc≠B_doc 24/24。
- Bank 组成：43 unique docs / 48 doc slots（5 docs 复用 2 次：2506.23611、2507.05248、2509.13211、2502.19982、2510.00705）；13/20 topics；唯一近重复 quote HQ10/HQ21（同 doc 2507.05248，N-LCS=30）；Partial docs {2503.11127, 2601.23149} 交集空。
- 依赖：bank docs 最近旧 doc cosine min/med/max .756/.857/.938；≥.85 26/43；≥.90 2/43；18/24 pairs 触及 ≥.85；10/24 pairs 双 docs 均 ≥.85。只能称 doc/pair-ID disjoint，不能称独立语料/独立 topic。
- 截断实测（本机本地 tokenizer，离线）：ext chunks 的 MiniLM(paraphrase-multilingual-MiniLM-L12-v2) token 长度 min/med/max = 10/127/189；**>256 = 0**；heading 全非空；raw chunk max 570 chars。BGE-small tokenizer 未缓存，不能本轮离线复测 BGE 长度。
- 参照实验：P2R-5（旧 final24，D_B50 all@5 4/24）；P2R-7（旧 P2R-6B bank，primary A2_decomp vs D_B100 +1/24：12 vs 11；3 gain/2 loss/19 tie）；P2R-8（v2 relation-preserving prompt 在旧 bank 检索前 Stop，fidelity bad 11/24）。P2R-7 evaluator 曾有 list-concat bug（A2 secondary 被污染，primary 不受影响），本轮必须按深度独立评估、不拼列表。

## 1. 研究问题（两条 pre-registered 对比，不择优）
- **RQ1（复现）**：在 P2R-10 frozen bank 上，比较型分解 A2_decomp 是否复现 P2R-7 的 primary 对比方向？`A2_decomp all_required_units@5` vs `D_B100 all_required_units@5;B=100`（同 200 raw candidate 预算：A2 2 子查询×[dense50+BM25 50]；D_B100 [dense100+BM25 100]）。
- **RQ2（新机制，doc-diversity 合并）**：A2 的 v1 合并按 rank 交错，不知道 bank 的两 unit 位于不同 doc。新增 **A2_div_docmerge**：同样子查询检索，但合并时优先选择尚未出现在已选列表中的 doc 的候选（确定性贪心，见 §3）；primary 对比同为 vs D_B100 all@5。假设：在不引入外部知识的前提下，doc-diverse 合并能减少 top5 被同一 doc 占满，从而提升双 doc 全覆盖率。
- 两条均预先声明为 exploratory contrasts；n=24、共享 doc/topic 下**不做 p 值/显著性/确证**；`confirmatory_supported=0`。不因哪条好看改 primary/结论。

## 2. 数据与固定组件（frozen）
- 语料：ext-only `rag_p2_arxiv_ext_bge_b.db`（255 docs/1241 chunks；heading+text；BGE 别名 DB 自带 embedding 不用于本轮主臂）。
- D baseline：MiniLM `paraphrase-multilingual-MiniLM-L12-v2`（本地 cache；`max_seq_length=256`，本轮实测 ext chunk >256=0），chunk=`heading+"\n"+text` 重编码；中文 query dense top50；英文翻译 query BM25（jieba，k1=1.5,b=0.75，heading+text，score>0，tie-break `(-score,chunk_id)`）top50；RRF k=60 → top50（D_B50 用料）或 top100（D_B100 用 dense100+BM25 100）。
- 翻译：DeepSeek v4 flash；full query 24 条 + 子查询 48 条；reuse P2R-7 **零 query-specific entity 示例**模板（只传 id+中文 text），不传 gold/docs/检索结果；翻译审计（Hy4.1 独立语义）未过阈值→Stop。
- 分解：Hy4.1 flash（WorkBuddy，页脚模型核验；v1 / P2R-7 同模板，不采用 P2R-8 v2）；2 batches×12；输出恰 2 中文子查询；技术失败同 prompt 重发一次；仍失败 fallback k=1（ITT），fallback>4/24→Stop。
- 检索前审计：full translation Hy4.1 fail≥3/24 → Stop；subquery translation fail≥3/48 → Stop；decomp fidelity (DeepSeek 无 gold) fail≥3/24 → Stop；decomp leakage (DeepSeek 含 gold，仅用于 Stop) 任一 confirmed leak → Stop；qa incomplete → Stop。

## 3. 合并定义（确定性；top5/top10/top50 各自独立、不拼列表）
- 每 query：子查询 S1/S2 各跑 D 组件（中文 dense50 + 英文翻译 BM25 50 → RRF k60 top50）。
- **A2_decomp（P2R-7 冻结合并复现）**：top5 取 `[S1r1,S2r1,S1r2,S2r2,S1r3]` 去重前 5（不足 D_B50 top5 补）；top10 取 `[S1r1,S2r1,S1r2,S2r2,...,S1r5,S2r5]` 去重前 10（不足 D_B50 top10 补）；top50 取逐 rank 交错至 25 轮去重前 50（不足 D_B50 top50 补）。三个深度分别评估。
- **A2_div_docmerge（新）**：按同一交错候选流（rank 1..50 交替 S1,S2；相同 chunk 去重）做贪心：每步从 S1/S2 各自下一个未用候选组成候选对，优先取「doc_id 尚未出现在已选列表」的候选；若两者新/旧状态相同，取 rank 更小者（同 rank 取 S1）；直到取满 50（不足用 D_B50 补）。最终列表的前 5 = top5，前 10 = top10，列表本身 50 = candidate/top50（前缀一致，不拼列表）。
- **D_dup sanity**：令 S1=S2=full-query D top50，A2 与 A2_div 的 top5/top10 必须分别等于 D_B50 top5/top10（24/24）；否则 Stop。
- **0-based 复核**：用 definitions_v3.N 重算 48/48 acceptable chunk id，与 bank acc1/acc2 逐项一致；1-based 负控应 0/24。

## 4. 指标与统计（definitions_v3 `rag-def-v3-20261224` + v3.1 统计条款）
- Primary family（2 contrasts）：A2_decomp vs D_B100、A2_div_docmerge vs D_B100 的 `all_required_units@5;B=100`（D_B100）；A2 两臂标其自身合并候选池（每子查询 top50 合并，不冒充 B=100），披露 query-side 2× 成本。
- Secondary：all@10、unit_recall micro/macro@5、any_unit@5、doc_represented@5、candidate_all_units@100（D_B100 top100 vs A2 union top100；A2 merged top50 另列）、candidate_unit_recall、doc_coverage@B、unit_first_rank、A2_div vs A2_decomp 机制对比、D_B50/D_B100 全表。
- 统计：n=24 描述性；逐条 paired delta、gained/lost/tie；不做 p 值/McNemar/显著性/非劣；query bootstrap CI 标 `unclustered_display`；doc-level 两向 pigeonhole bootstrap 与 topic-cluster bootstrap 标 post-hoc sensitivity；LODO（删一个 doc 重算总 delta）范围与是否变号；报告 unique docs/max reuse/shared docs/near-dup；排除 HQ10/HQ21 与排除每个 shared doc 的敏感性仅作 sensitivity。有效独立不一致簇 <10 或 LODO 变号 ⇒ 禁止任何确认性 cluster 结论，只写 exploratory_only。

## 5. Stop 线与不能说的话
- Stop：gold 重算不一致/任何 A_u 空；翻译/decomp 审计失败或 incomplete；任何 confirmed leakage；D_dup/0-based 自检失败；模型页脚非 Hy4.1；实现偏离未记录；baseline 复现检查失败（若做 P2R-5/P2R-7 同代码复现）。
- 不能说：P2R-11 confirmatory/复现成功/SOTA/显著/可外推 255 docs 或 1738 pairs；bank 代表总体；audit 独立人工；all@5 = answer accuracy；旧 P2R-7/P2R-8 结论翻案；`confirmatory_supported=0`。
