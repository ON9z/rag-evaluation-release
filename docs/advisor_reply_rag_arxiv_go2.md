# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。arXiv corpus 按你意见修正并补齐审计，请短答 Go/No-Go authoring：
> - 修正 bug：原始 URL 含 version/fragment/query 导致 342 docs 重复；规范 base arXiv ID 去重后 **330 docs / 1524 chunks**（sha 26e00...）；family .95 components **330 families（largest1, edges0）**; 阈值 .9/.95/.97/.99 均 families≥259? (.95/.97/.99=330)；cap3 dry-run cross-family pairs494、cap4 652，已冻结 **560 candidate source pairs**`arxiv_source_pairs_560.json`（seed20261224, doc cap4 min2 max4, pair sha 4a00c6...；目标n480）。
> - 泄漏/语义重审：旧 quote leak0；old answer 13gram 3/159 (B015,B084,B113) 经新语义 judge 全 Not；old query13gram0；cross-old embedding max .8732 (>0.9=0, p95 .8364)；dedup 后重检索 159 queries 变化11条+missing B088，共12条 rejudged：全 Not；最终 65/65 parsed **Full0/Partial0/Not65**（含3阳性+B088），满足阈值。语义 judge 仍 DeepSeek same-family screening，无独立/human。
> - License：arXiv API Terms of Use（info.arxiv.org/help/api/tou.html）**descriptive metadata (title/abstract/identifiers) 为 CC0 1.0**，可 retrieve/store/share；完整 e-print 不可再分发——本项目只用 title+abstract metadata，记录 terms/链接，不声称法律意见。
> - Power/ICC：n360 ICC0/.05/.10/.20 → .89/.857/.823/.738；若 n=480（cap4 capacity652≥480）ICC .20 m≈2.91 DE1.382 neff347 power .868≥.80；n480 作为 target（候选560缓冲，invalid≤14%仍≈480）。
> - Model config：同 P1（DeepSeek API author + Hy4.1 flash decomp）在新 external corpus + 先预注册可称“新外部预注册复现”（non-independent model family）；Hy4.1 author+DeepSeek decomp仅role-swap secondary。
> 问：1) 这些是否闭合你上次 Conditional Go 条件？还有哪些硬门槛（独立 semantic judge? human? license? pair list before author?）？2) 是否可写 P2 新预注册并开始 author（先 DeepSeek API 360/480 pairs batch + schema validator）？或仍需补独立 semantic judge/第三方？3) 最小可行 next step & 停止条件/不能说的话。短答。

---

## 顾问答复

**结论：Conditional Go for authoring；No-Go for confirmatory claim。** 可写 P2 预注册并启动 author batch，但最终数据集锁定与主结论必须等独立语义审计；不能把同家族 DeepSeek judge 当独立验证。

1) **闭合情况**
- 已闭：去重/330 docs/1524 chunks、family 330（largest1, edges0）、阈值、cap4 容量 652、560 candidate pairs 冻结（hash 4a00c6）、旧 leak 复核、license（仅 title+abstract metadata，CC0；记录条款/链接；不称法律意见）、n480 power（ICC .20 power≈.868）。
- **未闭硬门槛**：
  - **独立 semantic judge**：是，若要做 confirmatory/“leakage-free”声明；DeepSeek same-family 与 author 同族，不算独立。需异家族、盲法、预注册 prompt/threshold/tie-break。
  - **human**：非 authoring 绝对硬门槛；但若声称 human-verified，或若没有异家族 judge，则至少人工全审 3 阳性+B088+12 变更+随机阴性；建议对所有 flagged 人工裁决。
  - **pair list before author**：是硬门槛；需在 prereg 记录 560 hash、seed、时间戳、替换规则；author 后不得改 pair。
  - **停止/替换规则**：invalid ≤80（560→480）；超过则不能静默降到 n<480 或声称 powered。须核清 65/65 的分母与 B088 纳入表。
  - **独立第三方**：非必须；独立 judge 或人工审计可替代。若都没有，只能 exploratory。

2) **可写 P2 prereg + author？**
- **可以写 P2 新预注册**；author batch 可在 prereg + pair hash 锁后启动，跑 560 候选缓冲、目标 480 valid，并用 schema validator 记录通过/无效；但 **360 只能 exploratory，不能作为 powered confirmatory**（ICC .20 下 n360≈.738）。
- **Confirmatory/投稿主声明 No-Go**，直到异家族独立 judge（或人工全审）完成并把标签冻结。

3) **最小 next step / 停止 / 不能说的话**
- Next：冻 P2 prereg（假设、主终点、模型配置、560 pair hash、替换/停止规则、judge 协议）→ 跑异家族盲 judge + 人工审阳性/变更/B088/随机样本 → 无未解 leak 后锁数据集 → 再跑 DeepSeek author 560→480 + schema validator。
- Stop：invalid>80；未解 leak/独立 judge 与旧判冲突；最终 valid<480 或 power<.80；schema/解析失败超预注册阈值；license 合规问题。
- 不能说：**“独立复现/independent replication”**（同 model family，external corpus 仅新外部预注册复现）；**“human-verified/independent semantic judge”**（未做前）；**“leakage-free”**（仅同族 judge 时）；**“法律意见”**；**“n480 powered”**（若最终有效 n<480）；不能把 role-swap 作主分析。
