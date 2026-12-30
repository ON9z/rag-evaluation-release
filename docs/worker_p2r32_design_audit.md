# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-30）
可行但仅3/6 bank可映射：21↔13、23C↔16、25↔24（42pid非独立），27/28/31无judge；coverage_score2已存，cov=all@5（计数与bank吻合）。陷阱：NO_CONTEXT无cov勿记0；ORACLE2恒cov1且非all@5须单列；title-only须用top5_ids+DB重算（冻结表只有title_top5计数，filtered_title只含all5/10）；13/31 FUSE系RRF重建；13/16/24/27共享旧DB；三条蕴含（all@5⇒docrep@5、all@5⇒cand_all@100、any=0⇒all=0）系定义恒真，仅作自检；六bank及三答案层均post_hoc、P2R-27/28/31设计见前轮结果。
Prereg：冻hash/字段/映射；主=H1(H1a)×BASE/RERANK/FUSE逐数据×臂（分母24/8/10），D1及其他run仅敏感性；0反例survives、≥1 fails并列pid；不可映射记UNMAPPABLE；方向逐bank报improved/same/worse；hash/映射漂移即Stop；不pool、无p/CI；报告只列survives/fails、后见风险、下一步。
禁语：确认/验证/证明/复现/独立/泛化/显著/因果/机制/提升/优于/有效/稳健/支持；只写“所列单元无反例/有反例”。
