# P2R-13 提案草案：cross-encoder reranking 对 top5 多证据覆盖的固定候选池检验（P2R-10 frozen bank，same-bank exploratory follow-up；2026-12-27）

## 0. 触发证据（已发生、可复核）
- P2R-12：EN_RRF_B100 `all@5` 6/24 vs ZH_RRF_B100 5/24（Δ+1，b=2/c=1）；两臂 candidate_all@100=24/24；dense_en_B50 candidate 22/24 但 all@5 2/24；BM25_only all@5 7/24（描述性）。说明 candidate 覆盖高而 top5 覆盖低，排序/选择是主要 gap（HQ26 之外）。P2R-13 只检验一个组件：**在固定 top100 候选池上仅做 cross-encoder 重排**，不改检索/查询/融合/翻译。
- 文献（查资料）：2026 Zenodo 预印本 “Controlled Pre-Reranking Evidence Coverage and the Downstream Value of Cross-Encoder Reranking in Multi-Hop RAG”（DOI 10.5281/zenodo.24031388；仅搜索 snippet，fetch 失败，**未核全文**）提示需区分 pre-rerank 候选缺失/上下文截断与 rerank 价值；arXiv:2608.18448 讨论 top-k 之外的关系召回（仅背景）。均不能直接外推本 MiniLM/BM25/BGE-reranker 设置。
- 资产事实（Worker18 已静态核）：`models/bge-reranker-base` 本地存在（config/model/tokenizer；revision `2cfc18c9415c912f9d8155881c133215df768a70`）；离线 CUDA smoke 可行；按 body text 估算 ext pair max 219 tokens <512（预计 0 截断，**正式运行仍实测**）。P2R-5 E 曾用 top50 重排（旧 DB/旧翻译），P2R-13 用 top100（新 DB/新翻译），只能称配置相近、非同一实验。

## 1. 唯一 primary / 研究问题
- **P1（唯一 primary）**：`EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`（n=24）。两臂共享同一 `EN_RRF_B100` top100 候选列表（来自 `p2r12_retrieval_raw.json`，逐 query 断言完全相同）；唯一改变：top100 内部顺序由 cross-encoder 重排（非重排臂保持原 RRF 顺序）。candidate_all@100 恒等，只可能改变 top5/top10/top50 排序指标。
- **Secondary**：`ZH_RRF_rerank_B100 − ZH_RRF_B100`（同一 reranker 配置/同一英文 `query_en` 输入、ZH 候选池；仅作 secondary/对称描述，**不称语言对比/不称控制**；若保留则作为独立 secondary family，全报，不选 best）。**两者均用英文 `query_en` + chunk body `text` 作为 reranker 输入**（固定 reranker 输入；P2R-5 E 配置：body text、max_length=512、batch32、tie `(-score,chunk_id)`）。
- 固定 reranker：`models/bge-reranker-base`（CrossEncoder，CUDA，float32，离线 local_files_only），不换模型/不调 max_length/batch/候选深度、不做 score 归一化/混合、不做 top-k 选择/阈值、不做 answer generation。
- Same-bank 披露：P2R-13 设计于 P2R-12 结果可见之后，同一 P2R-10 bank（24/48/43/13/19；shared docs/chunks/near-dup 同 P2R-11/12）；`design_label=same_bank_exploratory_followup`；`design_origin=post_hoc_after_p2r12_and_p2r11_results`；`researcher_df=unaccounted_post_hoc_design_selection`；`confirmatory_supported=0`；`inference_status=exploratory_only`；`mcnemar_p=null`。

## 2. 数据/预检（fail-closed）
- 只读资产：`p2r12_retrieval_raw.json` sha `7919b0d2…`、`p2r10_bank.json` `310ee0b0…`、`p2r11_gold_units.json` `8d888976…`、`p2r11_queries_en.json` `899fee5b…`、`rag_p2_arxiv_ext_bge_b.db` `eb31ae65…`、`definitions_spec.md`/`metric_registry.md`/`definitions_v3.py`；不覆盖任何旧文件；输出 `p2r13_*`。
- 候选池：EN_RRF_B100/ZH_RRF_B100 top100 与 P2R-12 raw 逐位一致（24/24）；两候选池各 100 unique、id∈[0,1240]；rerank 输出必须是同一候选集的 permutation（24/24），不得新增/丢失；candidate_all@100 与 P2R-12 相同（EN 24/24、ZH 24/24）。
- 模型/离线：`HF_HUB_OFFLINE=1`、`TRANSFORMERS_OFFLINE=1`，`CrossEncoder(local path, device='cuda', local_files_only=True)`；记录 revision 字符串 + model.safetensors/config/tokenizer hash；加载失败即 Stop。Reranker 非 LLM 审计者，仅本地模型。
- **截断预检（先于打分）**：用 reranker tokenizer 对全部 24×100 pairs（每个 arm 各自候选）以 `truncation=False` 量 `len(query_en)+len(chunk.text)+4`（XLMRoberta 模板）；报 n_pairs、max/med/p95、n>512、unique chunks>512、逐 query 最大；**若 n>512>0 → Stop（不继续打分/报告）**；合成 >512 长文本负控必须计为 >512（否则测量 Bug → Stop）。记录 body text（不含 heading）与 P2R-5 E 一致。
- 分数确定性：同一 query 对同一 pair 重复评分两次输出一致（至少全 24 query × 前 10 对或全量重复一次；容差 0 或记录 max|Δ|；NaN/Inf → Stop）；tie-break `(-score, chunk_id)`；记录分数范围/并列数。
- 自检：gold 48/48（复用 `p2r11_gold_units.json`）；指标/统计同 P2R-11/12；bootstrap 同 seed 一致/换 seed 变化（合成非零）；LODO doc 43/topic 13 完整；报告标签/禁词扫描负控；所有 contrast `mcnemar_p=null`；不选 best。

## 3. 指标与统计（exploratory_only；无 p）
- Primary：`all_required_units@5;B=100`（EN rerank vs EN base）；Secondary：all@10、unit recall micro/macro@5、any@5、doc_represented@5、candidate_all@100（恒等断言）、candidate_unit_recall、doc_coverage@100、`unit_first_rank@top50` 与 `@top100`、top5_unique_docs/repeat_slot_rate/gold_acceptable_slots。
- 统计：n=24 描述性；2×2 a,b,c,d/b/c queries/tie/Δ；query bootstrap B=5000 seed=20261241 `unclustered_display`；doc two-way pigeonhole（support 43 docs，随机分母 ΣW_A W_B d / ΣW_A W_B，禁固定 /24；zero_weight/denom min/med/max）、node single-weight、topic cluster（13）post-hoc sensitivity；LODO doc 43/topic 13 范围/变号/触 0；discordant unique docs/doc components/topic components、effective clusters<10 → exploratory_only；全部 shared/near-dup/nearest-old 分层与排除、逐 topic、drop HQ10/HQ21、shared chunk 4 对敏感性。
- 同 bank/tag：`same_bank_exploratory_followup`；`inference_status=exploratory_only`；`confirmatory_supported=0`；全部 family 报告（含全 tie/反向）；不择优。

## 4. Stop 线/不能说的话
- Stop：候选池与 P2R-12 raw 不一致；rerank 输出非 permutation；模型 hash/revision/离线/加载/smoke 失败；truncation>0；重复评分不一致/NaN；gold 不符；protected 文件被改；任何事后改 reranker/配置/候选深度/查询/翻译/阈值；日志不完整/未记录偏离。
- 不能说：confirmatory/独立验证/对 P2R-11/12 的验证/可泛化；纯语言因果；reranker 有效/提升/更优（若无描述性支持或 truncation>0）；把 all@5 当 answer accuracy；把 48 units 当独立 n；把 effective clusters/LODO/CI 当确认性；把 candidate 恒等部分当 rerank 增益；选 best；`confirmatory_supported=0`。
