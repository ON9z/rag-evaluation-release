# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2 fresh corpus 进一步审计结果如下，请短答 Go/No-Go 与最小下一步：
> - corpus：152 docs / 3817 chunks / 69 dirs，doc-disjoint v2_77，旧 quote/keyword leak chunks=0，embedding cross-old max .891，但 within-fresh cross-doc max .9395（>0.90 14 doc pairs 涉及16 docs；大多 handoff/README/audit 类同源）；filename stem 多 README 11 docs 等。
> - 旧 P1 gold_answer 13-gram overlap 审计：120 个旧 P1 gold_answer 中 **24 个**与 fresh chunks 有 13-gram 重叠（mean fraction .99%，max .141；涉及 **97/152 fresh docs**）；旧 query 13-gram any 7/120（max .049）。若仅按“含旧答案13gram”剔除文档，仅剩 52 docs（不足 P2 所需）；说明不能简单按 n-gram 过滤，需语义可答性审计/判别旧结论是否真的可由 fresh docs 回答。
> - 文献：n-gram decontamination 对改写/语义重叠 blind，需 LLM/embedding semantic audit；subsampled/full corpus 差；doc family/version isolation。
> - P1 frozen; P2 not authorized; advisor p2_corpus earlier said before author need old-answerability audit, family/version, role-swapped pilot.
> 请回答：
> 1) 24/120 old gold_answer 13-gram overlap + 97/152 docs 是否意味着 fresh corpus 不够 fresh/应 No-Go？还是 13gram 短片段仅 lexical noise，应用多大 sample 的 LLM 语义可答性审计决定？如何定义 answerable (full/partial/not) 与阈值？
> 2) 14 doc pairs >0.90/16 docs 和 11 README family 如何处理：剔除？doc-family 聚类敏感性？会不会继续减少 docs 到不足？152 docs 对 P2 n≈240 还够吗（doc cap/power）？
> 3) 下一步最小执行：A) 做 P2 corpus 语义可答性审计（旧 P1/旧 multi39 sample 检索+独立 LLM judge，报告 answerable rate/阈值；若超标停）；B) 换外部新文档/新领域 corpus（读不到旧结论）再 P2；C) 其他；请排序与停止条件。给能写/不能写。
> 请短答，不要客套。

---

## 顾问答复

**结论：P2 当前 No-Go；只给 A 语义可答性审计 Go。** 不能据 13-gram 直接判死，也不能判 fresh。

1) **24/120 + 97/152 不是自动 No-Go，也不是可忽略 noise。**  
- 13-gram 重叠 mean .99%、max 14.1%，可能来自 boilerplate/family；但 97 docs 涉及面大，不能当纯 lexical noise。禁止按 n-gram 剔成 52 docs。  
- 最小审计样本：**全审旧 P1 120 条 + 旧 multi39（若存在则 39 条）**，共约 159；预算不足时仅可做筛查版：24 个阳性 + 随机/分层 60 个阴性，不能作最终授权依据。  
- 定义：**Full**=top-k fresh chunks 能支持旧 gold 的全部关键 answer units/结论（实体、数值、条件语义等价）；**Partial**=支持部分 key unit 或泛结论但缺关键条件/数值，不能复现旧答；**Not**=无支持/矛盾/仅术语重合。独立 LLM judge，盲于 13-gram 分组，只读问题+旧 gold+fresh evidence，须引用 chunk；报告 R@10 与 corpus-level any-chunk。  
- 建议阈值：**Full ≤2% 且 Full+Partial ≤5%**（约 ≤3/159 与 ≤8/159）；13-gram 阳性层 Full+Partial >10% 也停；单一 doc-family 驱动多条 leak 则停。超阈即不得授权 P2。

2) **>0.90 的 14 pairs/16 docs：先聚类，不要盲剔。**  
- 用 >0.90（敏感性 .85/.90/.95）+ filename stem/title/path/shared long-ngram 建 doc-family 图；11 README 视为一个/多个 family，不能算 11 个独立 doc。  
- 主分析报 raw 与 family-dedup/cluster-bootstrap 两套；family 跨 train/dev/test 或 retrieval/eval 角色必须隔离，role-swapped pilot 再做。  
- 最坏全剔 16+11 仍有约 125 docs；family 去重后大概 130–140，但不是自动够。**152 docs 对 n≈240：仅当不是 1 query/doc cap；平均 240/152≈1.6、去重后≈1.8 queries/family。** 需报有效独立 family 数、query/family cap（建议 ≤2–3）、ICC/design effect、cluster bootstrap power；若去重后 <100–120 families 或目标效应 power <0.8，则 No-Go。

3) **排序与停止条件：**  
- **A1 现在 Go：** 冻结 corpus；做 family/version 图 + 旧 P1/旧 multi39 语义可答性审计；报 Full/Partial/Not、R@10、按 13-gram/family 分层结果。**停：** Full>2% 或 Full+Partial>5% 或阳性层>10% 或单 family 驱动 leak。  
- **A2 若过：** family-dedup 敏感性 + 240-query power/doc-cap + role-swapped pilot；全过才申请 P2 授权（此时可 conditional Go）。**停：** <100–120 independent families / power<0.8 / README-family 主导。  
- **B 备选：** A 失败则换外部新文档/新领域 corpus，不能靠删 97 docs 修补；重跑同审计后再谈 P2。  
- **C：** 仅作 A 内嵌：预注册 judge/adjudication、embedding 语义审计、cluster 敏感性；不单列主路径。

**能写：** “exact quote/keyword leak=0、cross-old embedding max .891；但旧答案 13-gram 24/120、fresh 内 16 docs/11 README 高相似，P2 暂不授权，先做语义可答性与 family/power 审计。”  
**不能写：** “P2 corpus 已充分去污/fresh”“P2 Go”“13-gram 是纯 noise”“152 docs 足够 n=240”“剔除 97/52 docs 即可”“No-Go 已定论”。
