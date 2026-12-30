# Worker/统计审计（运行前；由本会话子代理返回，2026-12-30）
1) 分母：三库分报n=10/12/13；all@5/10、any、docrep、cand_all分母n，micro 2n，转移n；不pool、不比差值，报B/N，cand_all仅上界且各臂同。旧BASE/RERANK/FUSE仅并置，复算一致作正控；新臂RERANK_H/FUSE_H，post-hoc。
2) 配对：旧contrasts仅all@5勿沿用；查询级0→1改/1→0差/同，micro报unit翻转；候选按id对齐Δs=sH−sB、Δr=rH−rB（rank1–100，正=降，(-s,id)定序；FUSE_H全100）；翻转分查询/top5·10/逆序，报分母、符号、分位；NA不插补（空units=NA），缺/非有限停，完整配对单列。
3) token/标题：两臂报成对总token p50/p95/max、>512、截断侧/正文预算；三库现池H max 206/216/253，仍须preflight，超限停。title-only=N(text)==N(heading)：141/760（旧253/1241，均heading==title，H即重复标题），正文含heading共151/760；17/130=17chunk/12q；分层防重复、报分数差。
4) prereg：无p2r29_prereg先落盘；post-hoc/exploratory/confirmatory=0；主指标all@5并报all@10，冻分母/分层/Stop/禁语。Stop：hash/正控不符、>512、非有限/缺候选/非100 unique、改口径。禁p/CI/bootstrap/显著/证明/提升/优于/有效/稳定/可靠/验证/泛化/accuracy等（沿用P2R-28表），只写描述性排序变化。
