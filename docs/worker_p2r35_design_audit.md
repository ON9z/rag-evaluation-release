# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-30）
1) 冻结：页界120/160各40、同类页间无重、published单调、接P2R31。旧池并P2R28/31未选raw防回灌；冻id/标题/摘要指纹、盐截150、零交。两索引差异=剔除title-only + BM25重算IDF；body chunk/embedding逐位同、同qrels/query_en/B/tie、nf title=0。新正控：无title-only⇒nf≡full、注入须检出、乱序≤1e-4；盲跑；同族披露；冻模型/温度/种子/5×4/提示/裁定、quote非仅标题。
2) Stop：抓/解析败、页≠40、页间重、旧池/raw残余>0、docs<40、chunks<100、title-only=0、pairs<20、eligible<8、hash/模型/prompt漂、token>512/NaN/候选非100、不变量/正控/翻译QA败、事后改口径。
3) 禁语：确认/验证/证明/复现/独立/外部/泛化/显著/p/CI/bootstrap/因果/机制/趋势/提升/优于/有效/可靠/稳定/胜出/修复/准确率；限exact counts/探索性/post-hoc新快照/confirmatory_supported=0，不称前瞻。
