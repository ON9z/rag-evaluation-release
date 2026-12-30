# 探索性二级合并实验（查看 primary 结果后提出；⛔ 非确认性、不可作为主结论）

Primary（预注册 round-robin）结果：`all@5` 32/39=82.05% vs baseline 28/39=71.79%，ao=5、bo=1、exact McNemar p=0.2188；按预注册停止条件 #4（净 discordant 4<6）只能报探索性趋势。
Union top50 oracle=35/39、union top5 oracle=35/39；primary 与 oracle 差 3 条（Q11,R03,R06），均为「两个 unit 都在子查询候选里，但 5-slot 合并只取到一个/都没取到」。

因此提出两个**事后探索性**合并器（同 BGE-reranker-base、同 DB、同子查询候选已缓存，无新 LLM 调用）：
- S-A `union_top5_origrerank`：候选 = 子查询 S1/S2 各自 rerank top5 的并集（≤10 chunks，去重），用**原 query** 与该并集做 cross-encoder 打分，取 top5。
- S-B `union_top50_origrerank`：候选 = 子查询 S1/S2 各自 top50 的并集（≤100 chunks，去重），用**原 query** 与该并集做 cross-encoder 打分，取 top5。候选预算~B100，与 `matched_B100_BGE_top5`（原 query 自身 B=100 候选）同量级。

评价：同 `all_required_units@5`、`required_unit_recall@5`、`distinct_source_all@5`，配对 exact McNemar 与 bootstrap CI；同时报 vs primary。
限制：在同一个 multi39 上看到 primary 结果后才定义，属于 post-hoc 分析，存在选择偏差；即使优于 primary/baseline 也不能称为确认性突破，必须在独立新增 multi-evidence 集（或预注册 held-out）复验。禁止再据此调参/选候选池/改 prompt。
