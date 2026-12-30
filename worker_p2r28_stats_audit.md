# Worker/统计审计（运行前；由本会话子代理返回，2026-12-30）
1) 分母=eligible n（all/any/docrep/cand_all），micro=2n，转移=n；n 须实测；<8 停且不检索、只报流程计数。损耗逐因闭合：200 抓→窗/类目/去重→≤150 docs；20→usable→det→audit→0 命中→eligible，audit_pass−eligible 须单列。与旧 bank（255 docs/1241 chunks）仅并列：不 pool/合库/共分母/比差/称复现，注 DB、作者族、cos 带、类目时窗异。
2) 0 acceptable（缺/跨 chunk/跨 doc）须事前判 ineligible 入损耗，不当 0 分；multi 报 1/2+ 分布并做剔除敏感性；单/多 chunk 仅观察、不预设。池小则 cand_all@100 机械升：旧 8.1% vs 新 ~730≈13.7%；报 B/N，只作池内上界、禁跨库比；all@5 地板 5/N 亦变；臂间对比限同新 DB。
3) Stop：冻 UTC 快照/提交窗、类目 40 去重前后、cap、XML/hash、chunker/bge rev、审计模板盲批；重叠/泄漏、漂移/重试败/token>512/NaN/非 100 unique/<8/事后改指标即停。敏感性事前冻：cos≥0.86、剔 multi、LOO、B/N；不插补。禁语：独立/外部/held-out/验证/确认/复现/泛化/accuracy/准确率/显著/p/CI/bootstrap/因果/趋势/提升/优于/有效/随机/代表/无偏/金标；confirmatory_supported=0。
4) 易误读：同 arXiv cs.*、post-hoc、非随机高相似续段、旧结果可见⇒非验证/泛化/独立；DeepSeek 同族兼作者/审计/翻译⇒clean 偏高、非真值；审计非金标；单条 5–12.5pp；cand_all/any=上界/必要非充分非 recall；转移只计数；0 命中排除后是选择后样本；低 cos≠跨域；池小≠能力强。
