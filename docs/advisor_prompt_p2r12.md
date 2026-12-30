你是 RAG 实验审稿人。请短答（中文分点，≤900 字）。

背景：P2R-11 在 P2R-10 frozen bank（24 queries/48 units/43 docs/13 topics；same bank）上完成：ZH dense（中文原 query）+ EN BM25 RRF B=100 的 all_required_units@5 = 5/24，candidate_all@100=24/24；A2_standard=7/24；M1 doc-diverse greedy 对 all@5 0 差、all@10 −2；P1 effective clusters=4 → exploratory_only。旧 P2R-5 final24 旧 DB pilot（只作假设生成）：仅换 dense 查询语言为已审计英文翻译 query，ZH dense all@5 0/cand50 14/any5 11 → EN dense all@5 1/cand50 17/any5 17。

拟议 P2R-12（same-bank exploratory follow-up；新预注册；详见 `p2r12_proposal.md`）：
1) 唯一 primary：`EN_RRF_B100`（英文翻译 query dense100 + EN BM25 100 → RRF k60 top100）vs `ZH_RRF_B100`（= P2R-11 D_B100，重算逐位复核），all_required_units@5;B=100；唯一变量为 dense query language；共享同一 BM25 列表/模型/256/RRF/预算 200。
2) Secondary：EN_dense_B50 vs ZH_dense_B50 单组件；EN_RRF_B50；`EN_RRF_rerank_B100` = 本地 bge-reranker-base 对 EN_RRF_B100 top100 用英文 query+chunk text 重排（同 P2R-5 E 配置）只作 secondary，截断>0 则标 truncation_affected 不解释。
3) 预检：gold 48/48；ZH_RRF 与 P2R-11 raw 24/24 逐位一致；EN/ZH 共享 BM25 列表；MiniLM 256 断言；reranker 离线 smoke。
4) 统计同 P2R-11：无 p/McNemar（null）；query bootstrap unclustered_display；doc two-way pigeonhole/node/topic cluster post-hoc；LODO doc/topic；shared/near-dup/high-sim 分层排除；逐 topic；effective clusters<10 → exploratory_only；`confirmatory_supported=0`。披露 same-bank 复用/多重探索。

请短答：
Q1) 该设计能否作为 same-bank exploratory follow-up 冻结？旧面板 pilot 是否只能作假设生成、需如何在 prereg 披露？
Q2) primary 单变量（仅 dense query language）是否干净？EN_RRF_rerank_B100 是否应保留为 secondary，还是删掉避免多重性？还需要哪些必须的对照/负控（如 ZH/EN dense 单组件、共享 BM25 同一性、截断）？
Q3) 同一 bank 第二轮探索的统计/声明边界：最少必报哪些（family、多重性、role、same-bank 标签、不能说的话）？
Q4) Stop 线与实现陷阱（reranker 加载/截断、hash、seed、缓存、翻译复用）请给可执行修改。