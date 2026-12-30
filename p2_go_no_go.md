# P2 Go/No-Go 与 corpus 扩展前置（2026-12-24）

> 依据 `advisor_reply_rag_p1_exhaust.md` 与剩余池审计。P1 已冻结（`sealed_b_p1_closure.md`），P1 primary 不显著/不确定；P2 不在同一 77 文档池高复用凑数。

## No-Go 结论（当前 v2_77 剩余池）
- v2_77：77 docs / 7317 chunks；排除旧 annotated acceptable/quotes + `heldout_sources` + `sealed_sources_b` 源 chunks 后：eligible **5464 chunks、仅 38 docs**；doc cap4 最多 **63 pairs**、cap6 最多 **90 pairs**（`sum min(count,6)//2=90`），**无法达到 P2 n≈240 valid**；即使 n=120 也需 doc 复用 >6–7、doc 独立性弱，不满足 fresh/doc-disjoint。
- 按文献/顾问：row shuffle/跨 doc 重用会把同源衍生题分到 train/test；P2-as-specified **No-Go**；剩余 90 pairs 若做只能叫 feasibility pilot（同 corpus/高复用/非独立，非 P2/非 fresh），不得报泛化/显著/确认；跨 P1+P2 pooling 属 post-hoc protocol deviation，不作 fresh。
- P1 已冻结：primary A3 vs A2 +2.5pp b3/c0 p=.25、doc-cluster CI[0,8.33]、3 簇<10 → 不显著/不确定；不在 P1 上调参/top10 事后跑；union top10 90% 仅 hypothesis-generating。

## 可用新文档审计（仅只读统计）
- 只读扫描 `C:/Users/<USER>\finagent\docs` + `factor-falsification` 下 md：共 **5472** 个非空 md；其中 **5398 个不在 v2_77**（总计约 **76.86 MB**）；包含大文件/归档/临时目录等，需要先做 eligibility 过滤（大小、路径排除 _tmp/backup、quote-free、与旧 docs/doc families/claims 隔离、长度/重复/泄漏审计）。
- 这说明若做 P2，应走**新文档/corpus 扩展（document-level fresh）**，而不是在 77 docs 内复用；当前未构建新索引/未生成 P2 query/未执行 P2（本轮仅审计可用性）。

## P2 Go/No-Go 前置条件（若未来执行）
1. **Docs**：与 P1/old heldout/annotated 全部 **doc-disjoint**（按 source family/author/claim cluster 隔离，不能只按 chunk id）；建议 ≥120 新 docs 缓冲（cap4 下）；过滤 _tmp/备份/超大/近重复；记录每 doc 计数、family 隔离、hash。
2. **n / power**：目标 **n≈240 valid** 为下限（按 discordant pairs 预计算 ≥80% 功效）；来源候选 ≥280（14.3% invalid attrition 缓冲）；固定 N，无 interim optional stopping；不足则报 underpowered，不补样追 p。
3. **Models**：预注册新 author 模型/版本 hash（与 P1 author 不同 family 优先）与新 decomp 模型/版本 hash（与 P1 decomp 不同 family 优先），冻结 prompt；不中途换模型/family；WorkBuddy 用用户指定 Hy4.1 flash 时记录页面标签但标 service-level unknown snapshot。
4. **Primary**：二选一预注册——**C_top10 vs RR_top10**（同 top10 候选池/同 rerank top50 模型调用；注意候选/存储预算不同）或 **C_top5 vs RR_top5**；只允许一个 primary，其余 sensitivity/exploratory；不得事后改 primary/换 k/选 merge。
5. **Semantic audit**：预注册抽样比例/盲审（不同 author/decomp family）；Go 阈值建议 semantic pass ≥90% 且 lower CI 达标、invalid ≤10–15%；missing/无效全台账，不得静默丢弃；both_required false 计入而非事后排除。
6. **Stats/claim**：exact McNemar 仅 descriptive（若 shared docs/facts）；主推断 doc-family cluster bootstrap（pigeonhole/node + LODO）；预注册 alpha/CI/多重校正；同 author/LLM-only 限制标注；`confirmatory_supported=0` 直到独立新 docs + 审计 gate 全过；不得用 secondary/A0 复合对比救 primary。
7. **停止**：若新 docs 不足/泄漏/模型漂移/审计不达标/discordant 太少/CI 过宽，停止并写 No-Go/负结果；不得重开 P1。

## 当前下一步
- A（主选）：冻结 P1 与 P2-未执行；若资源允许，先做新文档 eligibility/sampling 审计并构建新 corpus，再预注册 P2。当前未启动构建（需要用户授权/资源）。
- 不建议 B（38 docs pilot 可做但只能流程可行性，不能作研究突破）；不选 C（同数据再分析不能救 P1 primary）；可选 D（answer-level/Gate D 仅探索性，需独立 docs）。
