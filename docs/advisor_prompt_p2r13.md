你是 RAG 实验审稿人。请短答（中文分点，≤800 字）。

背景：P2R-12（same-bank follow-up，P2R-10 24-query bank）结果：EN_RRF_B100 6/24 vs ZH_RRF_B100 5/24 all@5（Δ+1，b=2/c=1），两臂 candidate_all@100=24/24；BM25-only all@5 7/24（描述性）；dense_en_B50 candidate 22/24 但 all@5 2/24。说明候选覆盖高、top5 排序是 gap。拟 P2R-13（另一轮 same-bank exploratory）：固定 `EN_RRF_B100` top100 候选池，用本地 `models/bge-reranker-base`（CrossEncoder，CUDA，max_length=512，batch32，输入英文 query_en + chunk body text，tie (-score,chunk_id)，同 P2R-5 E 输入配方但 top100 vs 旧 top50）仅重排，primary `EN_RRF_rerank_B100 − EN_RRF_B100` on all@5;B=100；secondary 对称 `ZH_RRF_rerank_B100 − ZH_RRF_B100`（同 reranker/英文 query，仅描述）；candidate_all@100 恒等；预检含模型 hash/离线/加载/截断（body text 预计 max<512；若 >0 截断则 Stop）、permutation 断言、重复评分一致、无 p/无确认性、same-bank 标签与全部 P2R-11/12 边界；不做任何融合/权重/阈值/分解/翻译改动。

请短答：
Q1) 这个以固定候选池仅重排为唯一干预的设计能否作为 same-bank exploratory follow-up 冻结？是否应只做 EN 一条 primary，删掉 ZH 对称 secondary 以最小多重性？仍称“reranker 有效”禁语边界？
Q2) 预检/负控是否漏项（截断测量用 query_en+body、>0 Stop、permutation、重复评分、模型 revision/hash、candidate 恒等）？
Q3) 统计/分层/敏感性最小必报；同一 bank 第三次探索如何标注/禁止哪些说法？
Q4) Stop 线/实现陷阱（BGE reranker 加载/显存/确定性/分数 tie/离线/旧文件保护）请给可执行修改。