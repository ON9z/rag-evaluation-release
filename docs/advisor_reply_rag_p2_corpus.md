# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。按你 `advisor_reply_rag_p1_exhaust.md` 的 A 建议，已做 document-level fresh corpus 选样与构建（仅 corpus，尚未 author/query/P2）：
> - 从 finagent/docs+factor-falsification 扫描非 v2_77 md：5398 extra；过滤 _tmp/backup/archive/tmp、size 1–50KB、非空/唯一sha、alnum>=500、且不含任何旧 annotated quote/keyword（stripped>=8）→ clean 4529 docs / 74 parent dirs。
> - 首版随机选 180 但 108/180 来自 anchor/handoff（目录过集中）→ 发现问题后改**按 parent dir cap3 + seed 20261224**：162 docs 覆盖 74 dirs（每 dir≤3），dirs 分布均衡；doc_id 与 v2_77 交集 0；构建 `rag_p2_fresh_bge.db`（同一 build_corpus 切块 500/100/min10/heading-only skip 408、BGE-small-zh-v1.5 GPU embedding）：**162 docs / 4294 chunks / dim512 / old quote leak chunks=0**；`corpus_stats_p2_fresh.json`、sources hash 218fbe...。
> - 源文件较大/小文档均存在：chunks per doc distribution? 4294/162 avg26.5; P2 需要对 240 pairs sources；162 docs with doc cap? 可用.
> - 尚未做：新 author 模型（P1 author DeepSeek; 用户指定 WorkBuddy Hy4.1 flash 可作为新 author 但 UI 慢/格式风险）、新 decomp 模型（P1 decomp Hy4.1; 可改用 DeepSeek API 或 MiniMax? 用户指定 WorkBuddy Hy4.1 flash）、semantic audit、P2 n≈240 queries。
> 请简短回答：
> 1) 162 docs/74 dirs/4294 chunks/old quote leak0 是否满足 P2 document-level fresh corpus 前提？cap3 parent dir 是否够 family isolation？还需哪些 audit（doc family/长度/重复/表格/评测含旧结论可答性）？
> 2) 新 author/decomp 模型现实可用性：WorkBuddy 用户指定 Hy4.1 flash（authoring 280 sources UI 可能很慢/需批次稳定），DeepSeek API 快但 P1 author 同 family。P2 可否用 Hy4.1 flash 作 author + DeepSeek API 作 decomp（两者都与 P1 的对应模型对调；但 user 指定 WorkBuddy 模型 Hy4.1 flash 只限 WorkBuddy）？还是只能算部分新模型？建议最小可行模型配置与停止条件。
> 3) 当前下一步：先冻结 corpus/base stats 并写 P2 预注册（还不 author），还是立即 author? P2 n=240 valid 是否仍必需（162 docs能支撑多少对/风险）？给 Go/No-Go 和不能说的话。
> 请短答。

---

## 顾问答复

**1) Corpus 前提：有条件满足，不是自动通过。**  
162 docs/74 dirs/4294 chunks、doc_id 与 v2_77 交集 0、old quote leak chunks=0、sources hash 已记录，说明 **document-level fresh 基本成立**；但“old quote leak=0”只是词面/引文级，不等于“旧结论不可答”。  
`cap3 parent dir` **只控目录集中度，不够 family isolation**。需补 audit：  
- **doc family/version/repo/report 聚类**：跨 parent dir 是否同源、同版本、近重；family cap 建议 ≤1，至少做 family 敏感性剔除。  
- **重复/近重**：exact sha、MinHash/SimHash、embedding cosine，对 v2_77 与 fresh 内部都查。  
- **长度/chunk 分布**：per-doc chunks min/p25/median/p75/max、chunk token 长度、短 chunk/heading-only/表格/代码/导航 boilerplate 比例；4294/162 均值不能替代分布。  
- **可答性/旧结论泄漏**：用 P1 旧问题/旧 gold answer 对 fresh corpus 做检索+LLM/人工 judge，标出“fresh 文档仍能回答旧结论”的 doc/chunk；不能只靠 stripped>=8 关键词。  
- 冻结 manifest：路径、parent dir、sha、bytes、repo commit、seed、过滤规则、build/embedding 版本。  

**2) 模型配置：只能算 role-swapped / 部分新，不能叫“新 author+新 decomp”。**  
P1 author=DeepSeek，decomp=Hy4.1；P2 若 author=WorkBuddy Hy4.1 flash、decomp=DeepSeek API，本质是**角色对调**，两个模型 family 都已在 P1 出现。除非 Hy4.1 flash 的 model ID/version/serving 与 P1 decomp 明确不同，否则不能声称“全新模型”。  
最小可行：**Hy4.1 flash 作 author（用户指定，仅 WorkBuddy）+ DeepSeek API 作 decomp**，但预注册中写明“role-swapped replication”，并锁定 exact model ID、provider、prompt、decoding、日期。先做 20–30 docs 的 author pilot；停止条件：schema/format valid <90%、source quote/evidence 对齐失败 >10%、trivial/重复 pair >10%、或按实测吞吐无法在预算内完成。任何中途换模型都要重写 prereg，不能静默替换。若目标是“新模型 P2”，当前配置 No-Go，至少一个角色需 P1 未出现的 model family。  

**3) 下一步：先冻结 + prereg + audit，立即 author=No-Go。**  
顺序应为：冻结 corpus/base stats → 写 P2 prereg（含 family/leak/answerability audit、模型配置、抽样与聚类分析）→ 跑 audit/pilot → Go 后才 author。  
`n=240 valid` **不是神圣数字**：162 docs 只有在允许每 doc 多 pair 且预注册 cap（如 ≤2/doc）时才可能支撑 240；若“一 pair 一 unique doc”，上限就是 162。240 pairs 也不是 240 独立样本，需按 doc/dir cluster bootstrap；若 audit 后有效 docs 下降，应在 author 前按 power/design effect 调整并 prereg，不能事后补。  

**不能说的话：**“old quote leak=0 所以无旧结论泄漏”；“cap3 已保证 family isolation”；“P2 用了全新 author/decomp 模型”；“240 valid=240 独立样本”；“162 docs 必然支撑 240 pairs”；“先 author 再补 prereg/audit”。
