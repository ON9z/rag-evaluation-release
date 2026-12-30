# P2 external-domain fresh corpus 审计（2026-12-24；当前仍 No-Go）

> 触发：FinAgent fresh corpus 语义可答性审计失败（Full0/Partial25/65=38.5% >5%）后，按顾问 B 检查本地非 FinAgent 新领域 docs。依据 `advisor_reply_rag_ext_corpus.md`：当前外部 corpus 语义可答性通过，但 **doc family/power 不足，对确认性 P2 仍 No-Go**；不能直接全停，需按 family 去重/语义/power 顺序判断（已做）。

## 选样与构建
- 扫描非 FinAgent 本地 md：`Financial-API`、`.agents`、`_pandaai_skill_review`、`.pandadata_skill`、`kronos`、`pandaai_mining`；过滤 venv/node_modules/_tmp/backup/archive/site-packages、size 0.5–50KB、alnum≥300、唯一 sha256、旧 quote/keyword（stripped≥8）→ clean 480 docs/84 dirs。
- parent dir cap3 + seed 20261224 → **148 docs/84 dirs**（Financial-API 126、_pandaai_skill_review 7、kronos 6、.agents 4、pandaai_mining 3、.pandadata_skill 2）；构建 `rag_p2_ext_bge.db`：**1897 chunks / dim512**；doc_id 与 v2_77/fresh 均 disjoint；old quote leak chunks 0；sources sha256 `4b48cf...`。

## 审计结果（`p2_ext_corpus_audit.json` + semantic audit）
- **旧答案泄漏低**：旧 P1/multi39 159 gold_answer 的 13-gram any 仅 **1/159**（FinAgent fresh 为 24/120）；cross-old embedding max **0.8785**（>0.90=0）。
- **语义可答性 LLM audit**（同 65 sample：29 个旧13gram阳性 +36随机阴性；DeepSeek same-family screening，非独立 judge；65/65解析；`ext_answerability_audit_results.json`）：
  - 全部：**Full 0/65、Partial 2/65 = 3.1%、Not 63/65** → Full+Partial 3.1% ≤5% 阈值，**通过语义阈值**；
  - 阳性层：Full+Partial **0/29 = 0%**（≤10% 通过）；阴性层 Partial 2/36=5.6%；P1 2/54=3.7%、multi39 0/11=0%。
  - 仅 2 条 partial：B067（归因查重复/0.85相关但缺增量/MDE）；B060（Winsorize/Z-score但缺八因子/v5 0.99 VOID）。
- **但 doc family/独立性不足**：within external cross-doc embedding >0.95 有 **627 doc pairs 涉及 94 docs**（大量 README/模板/技能重复，如 kronos README、inspirations README、SKILL.zh-CN vs SKILL）；按 >0.95 连通分量：**63 doc families**（最大 component 30 docs），每 family 留最多 chunks 仅 **1022 chunks**；>0.90 则 43 families/770 chunks。
- **Power/cap**：63 families 按 family cap4 最多约 **126 pairs**（每 pair 用2 families），远低于 P2 n≈240 valid（且 pair 非独立）；要 240 pairs 需每 family 平均 7.6 次使用（cap8+），高复用破坏独立性。152/148 docs 目录级不可当 family；family=embedding >0.95 连通分量（含传递闭包）。

## 结论（按 `advisor_reply_rag_ext_corpus.md`）
1. **语义可答性审计通过**（Full0/65、Full+Partial 3.1%≤5%、阳性0%）；旧 quote leak0、13gram1/159、cross-old .8785。
2. **但确认性 P2 当前 No-Go**：去重后仅 63 families/1022 chunks，family cap4 max≈126 pairs < n≈240；power/独立 family 不足；不能把目录当 family，不能降 n 后称确认（n=120/80 只能 underpowered pilot）。
3. 排序：**C（最合规最小）**：停 confirmatory P2，写负结果/可行性报告；P2 降级 pilot/探索；可转 answer-level/Gate D 探索（需独立 docs/限制）。**A**：若坚持 confirmatory P2，需构建公开网页/外部新领域 corpus 获得 ≥120 独立 families 并重跑同审计/power。**B**：n=120/80 仅 underpowered pilot，不救 confirmatory。
4. 若继续 confirmatory，前置冻结：doc family=embedding >0.95 连通分量（>0.90仅敏感性）；family cap/ICC/design effect/power/MDE；semantic Full/Partial 阈值与独立 judge；role-swapped 模型固定（Hy4.1 author + DeepSeek decomp 非全新 family，需标注）；不能事后降 n/改阈值/选代表。

## 不能说的话
- 不能说“外部 corpus 满足 fresh family 前提/P2 confirmatory pass/63 families 足够”；不能说“降 n 仍 confirmatory”；不能说“语义审计通过就 P2 Go”；不能把目录当 family；不能事后改阈值/删 docs/选代表；不能用 FinAgent fresh 的 Partial38.5% 与外部3.1%混谈 same claim。

## 产物
- `p2_ext_docs_candidates.json`、`p2_ext_docs_selected.json`、`rag_p2_ext_bge.db`、`corpus_stats_p2_ext.json`
- `p2_ext_corpus_audit.json`、`results_ext_for_old_queries.json`、`ext_answerability_judge_mapping.json`、`ext_answerability_audit_results.json`、`ext_answerability_prompt_1..9.md`、`ext_answerability_reply_1..9.md`
- `advisor_reply_rag_ext_corpus.md`
