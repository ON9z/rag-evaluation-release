# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-28）
审计结论：设计作为探索性诊断成立，但只能部分区分“缺上下文的假幻觉”与“家族严格性差异”，不能因果确认。
1) 区分力：14分歧中12条DS=0（9条2→0）所指“gold外细节”均可在各自生成context检出（多数逐字，K025为标题级转述）；K002/K044属遗漏/拒答，K023混合。可估“假幻觉”成分；但context与rubric同改、无context-only臂、无真值；DS的16个0恰=16个halluc，Hy4.1 35/48已为2（天花板），无法干净分离家族严格性。建议预先分类A/B/C/D并加context+旧rubric臂（或至少1批旧prompt重测）分离rubric/context/API抖动。
2) 混淆/修正：①ORACLE2⊂DOCS（2 chunks~1.16k vs 8–11~3.4–5.2k）；按臂分层、主看臂内orig→context。②长度暴露臂，非真盲，披露。③固定顺序、不截断，记token与证据位置；batch5/6的HQ16/HQ20共享doc，剔除敏感性。④DeepSeek=generator且API，Hy=WorkBuddy，家族×通道混淆。⑤完整score规则：context支持extra不罚；漏gold点/矛盾仍按gold；gold-context冲突评分、半拒答refusal、missing只列gold点须定死。
3) prereg：锁hash；验48、8×6、3/3臂、context=生成ref、无臂/旧分、token超限/截断即Stop。技术失败同prompt重试1次仍败→全停，不补判/不部分分析；记录raw/model/finish/日期。敏感性：全48、按臂24、14 vs 34、剔冲突、剔batch5/6、literal/paraphrase预编码；无插补；QWK二次并报marginal；无p/CI/bootstrap；n=48非独立。
4) 必禁断言：accuracy/准确率/正确率、因果、确认/验证/证明/复现、独立、校准/更公平/更准/偏见已除、假幻觉已消除/原判错、严格性已证实、agreement提高=质量提高、DOCS更优/可部署、显著/p/CI、外推/代表性、真盲、gold标准、context支持=事实正确、score<2=真错；不并两家为真值，不把数值并列写成“改善”。
