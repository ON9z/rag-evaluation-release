你是 RAG 实验审稿人。按你 `advisor_reply_rag_p1_exhaust.md` 的 A 建议，已做 document-level fresh corpus 选样与构建（仅 corpus，尚未 author/query/P2）：
- 从 finagent/docs+factor-falsification 扫描非 v2_77 md：5398 extra；过滤 _tmp/backup/archive/tmp、size 1–50KB、非空/唯一sha、alnum>=500、且不含任何旧 annotated quote/keyword（stripped>=8）→ clean 4529 docs / 74 parent dirs。
- 首版随机选 180 但 108/180 来自 anchor/handoff（目录过集中）→ 发现问题后改**按 parent dir cap3 + seed 20261224**：162 docs 覆盖 74 dirs（每 dir≤3），dirs 分布均衡；doc_id 与 v2_77 交集 0；构建 `rag_p2_fresh_bge.db`（同一 build_corpus 切块 500/100/min10/heading-only skip 408、BGE-small-zh-v1.5 GPU embedding）：**162 docs / 4294 chunks / dim512 / old quote leak chunks=0**；`corpus_stats_p2_fresh.json`、sources hash 218fbe...。
- 源文件较大/小文档均存在：chunks per doc distribution? 4294/162 avg26.5; P2 需要对 240 pairs sources；162 docs with doc cap? 可用.
- 尚未做：新 author 模型（P1 author DeepSeek; 用户指定 WorkBuddy Hy4.1 flash 可作为新 author 但 UI 慢/格式风险）、新 decomp 模型（P1 decomp Hy4.1; 可改用 DeepSeek API 或 MiniMax? 用户指定 WorkBuddy Hy4.1 flash）、semantic audit、P2 n≈240 queries。
请简短回答：
1) 162 docs/74 dirs/4294 chunks/old quote leak0 是否满足 P2 document-level fresh corpus 前提？cap3 parent dir 是否够 family isolation？还需哪些 audit（doc family/长度/重复/表格/评测含旧结论可答性）？
2) 新 author/decomp 模型现实可用性：WorkBuddy 用户指定 Hy4.1 flash（authoring 280 sources UI 可能很慢/需批次稳定），DeepSeek API 快但 P1 author 同 family。P2 可否用 Hy4.1 flash 作 author + DeepSeek API 作 decomp（两者都与 P1 的对应模型对调；但 user 指定 WorkBuddy 模型 Hy4.1 flash 只限 WorkBuddy）？还是只能算部分新模型？建议最小可行模型配置与停止条件。
3) 当前下一步：先冻结 corpus/base stats 并写 P2 预注册（还不 author），还是立即 author? P2 n=240 valid 是否仍必需（162 docs能支撑多少对/风险）？给 Go/No-Go 和不能说的话。
请短答。
