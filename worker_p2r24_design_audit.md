# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-29）
1) 可作探索性描述性检查点（新gold/author），非独立验证：pool=185、16对/32 docs零重叠、cos .875–.921；但同corpus旧池已见、post-hoc，仅报exact counts/配对转移。
2) 修正：①选对非随机（35边贪16对，14同/2跨），锁边表/tie-break/分层；②p2r24_pairs16 32/32文本重叠缺标题，按canonical摘要重建锁hash（已改用 p2r9b_ext_docs.json 全文并重建）；③Hy4.1作者锁版/提示，4批若按序与cos降序混杂→seed交错；DeepSeek审+译，译文跨家族审计；盲结果；④quote1→A/2→B，v3.N单chunk，0/跨chunk/跨doc剔除报损耗，允multi、不同非包含，对旧库/本16去重；⑤锁栈hash、rerank输入、token>512停、BASE须100 unique、candidate_all单列，v3分母all/any/docrep=n、micro=2n。
3) 预注册（先于调用）：Stop=<8 clean/evaluable、hash/模型/数量漂移、incomplete/解析错（audit FAIL计unclean）、译文fail（停后不检索/不补样）；clean须both_required/无泄漏/真关系；8–15报exact n；损耗逐阶段/batch；敏感性cos≥.90、同/跨、candidate子集；post_hoc/exploratory/confirmatory=0/blind=false/no p/CI。
4) 禁独立/外部/held-out验证、确认、泛化/复现、显著、提升/有效/优于/证明、accuracy、代表185/255、随机、P2R-16复现、reranker有效、新语料、clean真值；只说本16对exact counts。
