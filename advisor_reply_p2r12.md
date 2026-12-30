# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文分点，≤900 字）。
> 
> 背景：P2R-11 在 P2R-10 frozen bank（24 queries/48 units/43 docs/13 topics；same bank）上完成：ZH dense（中文原 query）+ EN BM25 RRF B=100 的 all_required_units@5 = 5/24，candidate_all@100=24/24；A2_standard=7/24；M1 doc-diverse greedy 对 all@5 0 差、all@10 −2；P1 effective clusters=4 → exploratory_only。旧 P2R-5 final24 旧 DB pilot（只作假设生成）：仅换 dense 查询语言为已审计英文翻译 query，ZH dense all@5 0/cand50 14/any5 11 → EN dense all@5 1/cand50 17/any5 17。
> 
> 拟议 P2R-12（same-bank exploratory follow-up；新预注册；详见 `p2r12_proposal.md`）：
> 1) 唯一 primary：`EN_RRF_B100`（英文翻译 query dense100 + EN BM25 100 → RRF k60 top100）vs `ZH_RRF_B100`（= P2R-11 D_B100，重算逐位复核），all_required_units@5;B=100；唯一变量为 dense query language；共享同一 BM25 列表/模型/256/RRF/预算 200。
> 2) Secondary：EN_dense_B50 vs ZH_dense_B50 单组件；EN_RRF_B50；`EN_RRF_rerank_B100` = 本地 bge-reranker-base 对 EN_RRF_B100 top100 用英文 query+chunk text 重排（同 P2R-5 E 配置）只作 secondary，截断>0 则标 truncation_affected 不解释。
> 3) 预检：gold 48/48；ZH_RRF 与 P2R-11 raw 24/24 逐位一致；EN/ZH 共享 BM25 列表；MiniLM 256 断言；reranker 离线 smoke。
> 4) 统计同 P2R-11：无 p/McNemar（null）；query bootstrap unclustered_display；doc two-way pigeonhole/node/topic cluster post-hoc；LODO doc/topic；shared/near-dup/high-sim 分层排除；逐 topic；effective clusters<10 → exploratory_only；`confirmatory_supported=0`。披露 same-bank 复用/多重探索。
> 
> 请短答：
> Q1) 该设计能否作为 same-bank exploratory follow-up 冻结？旧面板 pilot 是否只能作假设生成、需如何在 prereg 披露？
> Q2) primary 单变量（仅 dense query language）是否干净？EN_RRF_rerank_B100 是否应保留为 secondary，还是删掉避免多重性？还需要哪些必须的对照/负控（如 ZH/EN dense 单组件、共享 BM25 同一性、截断）？
> Q3) 同一 bank 第二轮探索的统计/声明边界：最少必报哪些（family、多重性、role、same-bank 标签、不能说的话）？
> Q4) Stop 线与实现陷阱（reranker 加载/截断、hash、seed、缓存、翻译复用）请给可执行修改。

---

## 顾问答复

Q1) **可以冻结，但只能作为 same-bank exploratory follow-up。** 前提：运行前锁定 `p2r12_proposal.md`、翻译文件、模型/索引/配置 hash，并保留 P2R-11 raw；预检全过才跑。旧 P2R-5 final24 只能作假设生成，不得并入、不得用于事后选 primary/翻译或报告合并显著性。Prereg 必须披露：旧 pilot 来自旧 DB、仅换 dense 查询语言、n=24、结果为 0→1/all@5 与 14→17/cand50、属事后观察；P2R-12 与其独立性不足，只标 exploratory；P2R-11 同 bank 基线复用。

Q2) **primary 操作上单变量，但非“纯语言”因果。** 变量实际是“已审计英文翻译 query vs 中文原 query 的 dense 表征”；翻译语义、审计选择和质量是混杂。须冻结一对一翻译、盲审记录，结果后不得改译；结论限为“该翻译下的查询语言/表征对比”。共享 BM25 必须同一列表逐位一致；建议报 BM25-only 作描述基线。单组件 ZH/EN dense 是必需对照，保留。`EN_RRF_rerank_B100` 不是语言对比，且仅 EN 重排不对称；**更稳妥删除或降为独立 exploratory**。若保留为 secondary，须单列 family、预声明不做 primary 推断，并明确截断>0 即不解释；可考虑对称 ZH rerank 仅作描述对照。

Q3) 最少报：全部预注册 family/终点（含空结果）、primary 1 个与 secondary 列表及 multiplicity 处理（预声明 Holm/BH；或无 p 则明确仅描述）、role 标签、same-bank 复用、effective clusters=4、query bootstrap unclustered_display、doc two-way pigeonhole/node/topic、LODO doc/topic、分层排除、逐 topic、截断标记。必须写 `confirmatory_supported=0`。不能说：confirmatory、独立复现、可泛化、纯语言因果、rerank 有效（若截断/不显著）、因 exploratory 显著而改主结论。

Q4) Stop 线：gold 48/48、ZH_RRF 与 P2R-11 24/24 逐位一致、EN/ZH BM25 列表同一、MiniLM 256、reranker 离线 smoke，任一失败即停；不得换配置重跑挑选。Reranker 固定 revision/权重 hash，离线快照，固定 max_len/batch/seed/排序；记录实际截断数和 `truncation_affected`，>0 则该 secondary 不作解释。哈希覆盖 query、翻译、chunk、模型、索引、RRF k60/B100/top100、seed；缓存按 hash 分命名空间，禁覆盖 P2R-11；翻译只复用已审计文件 hash，禁临时重译；固定 seed 与并列排序规则。
