# P2R-12 独立统计/声明审计（Worker19；静态审计）

- 审计日期：2026-12-27
- 工作目录：`C:/Users/<USER>\rag_experiment_20261223`
- 范围：**只读静态审计**。未运行任何检索、rerank 或对 bank 的臂评分；未修改 `p2r10_bank.json`、`definitions_spec.md`、`metric_registry.md`、`p2r11_*` 旧结果。
- 审计对象：`p2r12_proposal.md`、`advisor_reply_p2r12.md`、`p2r11_prereg.md`、`p2r11_report.md`、`p2r11_retrieval_results.json`、`p2r11_gold_units.json`、`p2r12_pilot_old_final24_dense_lang.json`、`definitions_spec.md` §8、`metric_registry.md` §5、`cluster_inference_v3_1.py`、`eval_p2r11_metrics.py`。
- 口径：本文件中「已核」= 我用只读 Python/JSON/SQLite 静态复算或直接对照源文件；「未核」= 无法从现有文件验证；「推断」会明确标注。

## 0. 结论（先读）

**总体：方向正确，已核数值没有发现错误；但当前 `p2r12_proposal.md` 不能原样冻结。** 必须在运行前补上以下 P0 项（详见 §7）：

1. 把 `same_bank_exploratory_followup`、旧 pilot 披露、researcher df、P2R-11 与 P2R-12 并列 family、全部 contrast 报告、不择优、无 p、`confirmatory_supported=0` 写成报告/JSON 的**机器可读标签**，不只写在正文。
2. 把 primary 的可解释边界写死为「**已审计英文翻译 query vs 中文原 query 的 dense 表征对比**」，明确不能称纯语言因果；补 BM25-only 描述基线、单组件 ZH/EN dense 对照、共享 BM25 同一性；补 `ZH_RRF_B50`（若保留 EN_RRF_B50）并说明 B50/B100 非前缀。
3. **建议删除 `EN_RRF_rerank_B100`**。若保留，必须独立 family、只与 `EN_RRF_B100` 做 within-EN 对比、披露仅 EN 重排的不对称、截断>0 标注且不解释；并修掉 `p2r12_proposal.md:25` 中「可只停 rerank、primary 继续？」的问号，冻结唯一规则。
4. 把统计口径（B/seed、2×2 符号、null p、随机分母/zero_weight、node/topic、LODO 的 `n_rem` 与 sign_flip、effective clusters、全部敏感性）从概述改成可执行定义；补齐 43 docs/13 topics/19 组件/5 shared docs/4 shared chunks/nearest-old 各层计数。
5. 预检必须**新算**而非复制 P2R-11 raw：ZH_RRF 全 100 位复核（不只 top5/10/50）、BM25 对 `raw.full.bm25_100` 复核、EN dense 必须 ≠ ZH dense（防止未施加处理）、tokenizer 256/256 与 reranker 截断的负控、bootstrap 跨进程/换 seed、LODO 完整性、整份报告的禁词/标签扫描（含注入坏样本必须变红）。
6. 修正 `p2r12_proposal.md:15` 的审计措辞：`audit_leak 0` 是 **decomp leakage** 的结果，不是 translation audit 的字段；补角色披露 `author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`。
7. 修正指标细节：`p2r12_proposal.md:20` 写 `unit_first_ranks`「top100 内首次」，但 `eval_p2r11_metrics.py:80` 的 P2R-11 `unit_first_ranks` 是 **top50 内首次**；必须明确 `@top50` 还是 `@top100`，并分别标注，不能混写。
8. 全部结果仍为 `exploratory_only`；`effective_clusters<10` 不是唯一降级条件，而且即使 ≥10 也不能作确认性 cluster 推断（same-bank + 无 p + researcher df）。

---

## 1. 已核数值、结构与资产（静态复算）

### 1.1 资产哈希（本次实际计算）

| 文件 | sha256 | 备注 |
|---|---|---|
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | 与 proposal/prereg 一致 |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | 与 P2R-11 manifest 一致 |
| `p2r11_queries_en.json` | `899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a` | **proposal 只写「sha 固定」，应写入此值** |
| `p2r11_retrieval_raw.json` | `0189e5033ece601dd5e13439c6f4cfc94f28b267de88f07330db3481c243f3ad` | 冻结/不得覆盖 |
| `p2r11_retrieval_results.json` | `6eede2ee4fd831a9aef5c39338c3a914e8cb38ffcf6947203ed08d12553e6408` | 旧结果只读 |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | 255 docs / 1241 chunks（只读查得） |
| `definitions_spec.md` | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` | v3.1 §8 在 `:90-103` |
| `metric_registry.md` | `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4` | §5 在 `:49-52` |

- P2R-11 manifest 中 `p2r11_queries_en.json` 的 sha256 与本次计算一致（`899fee5b…`）。
- `p2r11_retrieval_raw.json` meta 记录的 `minilm_snapshot=e8f8c211226b894fcb81acc59f3b34ba3efd5f42`、`minilm_max_seq_length=256`、`tokenizer_model_max_length=256`、`rrf_k=60`、Python 3.11.9/Unicode 14.0.0、jieba 0.42.1、cuda/float32 已核对；P2R-12 必须原样继承并写入 manifest。

### 1.2 结构与依赖（已核，来源 `p2r10_bank.json` / `p2r11_gold_units.json`）

| 项 | 数值 | 来源/说明 |
|---|---:|---|
| queries `n` | **24** | 与 proposal 一致 |
| units | **48** | 24×2，A=24/B=24，每 unit 恰 1 个 acceptable chunk；**48 不是独立 n** |
| unique docs | **43** | 48 doc slots；5 docs 复用（max reuse=2，38 个 single） |
| endpoint A unique / B unique / overlap | **22 / 24 / 3** | 与 P2R-11 报告一致 |
| distinct acceptable chunks | **44** | 48 unit-chunks 中 4 对共享 → 44 |
| 13 topics | sizes `4,4,3,2,2,2,1×7` | `{4:4,15:4,12:3,10/1/13:2,其余7个:1}`；7 个 singleton |
| doc-connected components | **19** | 用 bank A/B doc 重算得到 19（与 gold 一致） |
| shared docs | **5 个 doc、10 条 query** | 2506.23611 / 2507.05248 / 2509.13211 / 2502.19982 / 2510.00705 |
| shared acceptable chunks | **4 对、8 条 query** | 23: HQ07-A/HQ15-B；664: HQ10-A/HQ21-B；859: HQ14-A/HQ22-B；562: HQ17-A/HQ26-A |
| near-dup quote | **HQ10 / HQ21** | 同 doc 2507.05248、同 chunk 664、同 topic 12、quote N-LCS=30；bank `raw_lcs=14` |
| nearest-old（bank 层） | touch≥.85 **18**；both≥.85 **10**；touch≥.90 **2**；touch≥.80 **24**；both≥.80 **22** | 由 `gold.nearest_old_layers` 复算；exclude 后 n 见 §5.9 |
| nearest-old doc cos | min/med/max = **.756413 / .856624 / .938419** | P2R-10 checks；bank 26/43≥.85、2/43≥.90（P2R-11 prereg；本次未逐 doc 重算，标已对照 checks） |

- 全 corpus 255 docs 的 nearest-old（≥.85 105/255、≥.90 6/255）来自 P2R-11 prereg；**未核**（本次未重算），只能作独立声明，不混入本 primary（与 proposal 一致）。
- `p2r12_pilot_old_final24_dense_lang.json` 只有 `zh`/`en` 的 `details`+汇总，没有 meta/源码/DB sha/query 列表；见 §1.4。

### 1.3 P2R-11 引用数值（已对照 `p2r11_retrieval_results.json`；**未重算臂分**）

- D_B100（= ZH dense + EN BM25，RRF k=60/B=100）`all@5=5/24`、`all@10=15/24`、`candidate_all@100=24/24`、`any@5=22/24`、`doc_represented@5=18/24`；D_B50 `all@5=5/24`、`all@10=14/24`、candidate 23/24。
- A2_standard `all@5=7/24`、`all@10=16/24`；A2 union `candidate_all=23/24`（union 长度 min/med/max=57/68/85），唯一候选层 miss 为 **HQ26**；与 proposal 引用的数字一致。
- P2R-11 P1（A2_standard vs D_B100，all@5）：`a=4,b=3,c=1,d=16,tie=20,Δ=+2/24 (+8.33pp)`；b=`HQ09/HQ13/HQ19`，c=`HQ17`；`effective_clusters=4`、`cluster_inference_status=exploratory_only`、`mcnemar_p=null, reason=not_computed_by_design`；LODO doc `[4.35..13.64]`（min n_rem=23，max n_rem=22）、topic `[4.35..13.64]`、sign_flip=false；与 `p2r11_report.md:43-51` 一致。
- P2R-11 版本/环境与 metrics：`definition_version=rag-def-v3-20261224`、`stats_version=rag-stats-v3.1-20261224`、B=5000、seed=20261241。

### 1.4 旧 pilot 的静态复算（**汇总数值匹配；provenance 未核**）

从 `p2r12_pilot_old_final24_dense_lang.json` 的 `details` 逐条按 `ranks` 复算（`all5`=两 rank 均≤5，`all10`=两 rank 均≤10，`cand50`=两 rank 均非空且≤50，`any5`=至少一 rank≤5）：

| 语言 | all@5 | all@10 | candidate@50 | any@5 | 与文件汇总 |
|---|---:|---:|---:|---:|---|
| ZH dense | 0 | 4 | 14 | 11 | 全部一致 |
| EN translated dense | 1 | 6 | 17 | 17 | 全部一致 |

- 每项 `all5/all10/cand50` 标志与 `ranks` 逐条一致（0 不一致）；24 个 pid 唯一且 ZH/EN 顺序一致。
- 配对变化（EN−ZH）：all@5 `b=['RP35'], c=[]`；all@10 `b=['RP07','RP35'], c=[]`；cand50 `b=['RP02','RP13','RP28'], c=[]`；**全部是单向增加或 tie，没有损失**。这进一步说明 pilot 方向是事后观察到的，不能当确认性证据。
- **未核**：文件没有 meta、模型标识、DB sha、query 文本、原始列表、生成代码；无法验证「P2R-5 final24 旧 DB」「同 MiniLM max_seq=256」「仅换 dense 查询语言」。proposal 中这些只能作为作者声明/假设生成，不能写成已核实事实；且旧 panel 的 pids 是 `RP02…RP35`，不是 P2R-10 的 `HQxx`，不能与 P2R-10 逐题合并或算相关。

### 1.5 静态 RRF 自洽性（我实际跑的只读检查，不是臂评分）

对 `p2r11_retrieval_raw.json` 的 `full.dense_top100` 与 `full.bm25_100` 静态复算 `rrf`（k=60，tie `(-score, chunk_id)`）：

- `D_B100 = RRF(dense_top100, bm25_100, depth=100)`：**0/24 mismatch**；
- `D_B50 = RRF(dense_top100[:50], bm25_100[:50], depth=50)`：**0/24 mismatch**；
- `D_B100[:50] != D_B50`：**24/24 query 不同**；
- 24 条 query 的 `dense_top100`/`bm25_100` 均长度 100 且各自无重复；dense∩bm25 平均 **35.33**（min 21/max 68）；`bm25_50 == bm25_100[:50]` 24/24。
- 含义：P2R-12 的「ZH_RRF 复现」应能至少核对到 raw 的 100 位；**必须重新 encode + BM25 后比较**，不能只读 raw 自比；B50/B100 不可互作前缀。

---

## 2. Same-bank follow-up、family、多重性与 researcher df（审计点 1）

### 2.1 必须写入的标签/披露

P2R-12 是**在看完 P2R-11 结果与旧 pilot 之后**、在同一 P2R-10 bank 上提出的 follow-up；**不是独立验证、不是 confirmatory、不是新 bank**。建议所有结果 JSON 顶层与报告页眉/每张主表都写：

```json
{
  "design_label": "same_bank_exploratory_followup",
  "design_origin": "post_hoc_after_p2r11_results_and_old_pilot",
  "researcher_df": "unaccounted_post_hoc_design_selection",
  "bank": "p2r10_bank.json",
  "bank_sha256": "310ee0b0...",
  "p2r11_baseline_reused": true,
  "confirmatory_supported": 0,
  "inference_status": "exploratory_only",
  "mcnemar_p": null,
  "mcnemar_reason": "not_computed_by_design"
}
```

必须披露的内容：

1. **同 bank 复用**：P2R-12 与 P2R-11 使用同一个 `p2r10_bank.json`（24 queries/48 units/43 docs/13 topics）；P2R-12 的 ZH 臂 `ZH_RRF_B100` 就是 P2R-11 的 D_B100；P2R-11 的 P1/其他 contrast 结果已可见。
2. **旧 pilot**：只作假设生成；来自旧 DB/旧 final24（pids RPxx）、旧 panel、n=24，与 P2R-10 不同 bank；不得并入 P2R-12 统计、不得合并显著性、不得拿它选翻译/选 primary/选臂；其方向（EN dense 更好）已被看见，所以 P2R-12 不是盲预注册。
3. **researcher df**：P2R-12 的设计（是否看 dense 语言、选 B100/B50、用已审计 full translation、是否有 rerank、敏感性清单、阈值）是在 P2R-11 结果和旧 pilot 之后定的；即使现在写 prereg，也只是相对 P2R-12 的未来数据冻结，不是相对 P2R-11/pilot 的盲预注册。报告必须写 `researcher_df` 未受控，不得用 p 值或「方向一致」消除它。
4. **角色**：DeepSeek = bank author + translator + decomp fidelity/leak auditor；Hy4.1 = bank clean gate + decomp generator + translation auditor；cross-family guardrail，**非第三独立家族、非 human**；`human_blind=false`、`human_certified=false`、`author_batch_dependence_unidentifiable`。P2R-12 不得称「独立审计/人工 gold」。

### 2.2 Family / contrast registry（必须预注册、全部报告、不择优）

建议在 prereg 中固定一张表（不要事后加 arm；不要用结果改 role）：

| family ID | 预注册 contrast（sign: arm − ref） | role | 指标/池 | 备注 |
|---|---|---|---|---|
| `F0_P2R11_same_bank` | P2R-11 全部已报告 contrast（不变） | 旧 family（并列展示） | 见 P2R-11 | 只读复述，不覆盖；不进 P2R-12 推断 |
| `F1_P2R12_primary` | `EN_RRF_B100 − ZH_RRF_B100` | **primary（唯一）** | `all_required_units@5;B=100` | 唯一 primary；`same_bank_exploratory_followup` |
| `F2_P2R12_components` | `EN_dense_B50 − ZH_dense_B50`（若报 B100 亦同） | secondary component | dense-only all@5/all@10/any@5/…；带 `;denseB=50` 等池标签 | 必报，不择优 |
| `F2_P2R12_operational` | `EN_RRF_B50 − ZH_RRF_B50`（ZH 端=D_B50） | operational secondary | `all_required_units@5;B=50` | 若保留 EN_RRF_B50，必须补 ZH_RRF_B50；见 §3.4 |
| `F3_P2R12_rerank`（若保留） | `EN_RRF_rerank_B100 − EN_RRF_B100` | **独立 exploratory** | rerank 后 top5/top10/top50；`;rerankB=100` | 不与 F1 合并；不对称披露；截断>0 不解释；建议删 |
| `S_P2R12_sensitivity` | shared/near-dup/nearest-old 分层与排除、LODO、逐 topic | `posthoc_exploratory` | 见 §5.9 | 不得替代 primary |
| `B0_P2R12_BM25_only` | BM25-only 单臂描述 | `descriptive_baseline`（非 contrast） | all@5/all@10/candidate_all@100/…；`;BM25B=100` | 两臂共享；不是 primary，不作为 p |

**family 报告规则**：

- `F0` 与 `F1` **并列报告**（同表或相邻表）：P2R-11 的 P1 是 `A2_standard vs D_B100`，P2R-12 的 P1 是 `EN_RRF_B100 vs ZH_RRF_B100`，是**两个不同问题**；不能写成「P2R-12 验证/复现了 P2R-11」，也不能因为两个都正就合并成「一致证据」。
- **全部预注册 contrast 都要报告**，包括空结果、反向、全 tie、零候选；不得只报告有利 contrast，不得把 secondary 在事后提拔为 primary，不得选 best arm / best depth / best metric。
- **无 p**：按 P2R-11 先例 `mcnemar_p: null`（`not_computed_by_design`）；不做任何推断性检验/CI 判决。若坚持输出描述性 exact p 也只能标 `descriptive_unclustered` 且不用于决策；但 proposal 已选择 null，保持 null 最干净。无 p 时 multiplicity 不靠 Holm/BH；靠**完整预注册 + 全量报告 + 固定 role + 不择优 + `confirmatory_supported=0`**。若未来要报 p，才需要预声明 Holm/BH 并说明 family，但 n=24/same-bank/researcher df 下仍不能 confirmatory。
- **role 标签**：每个 contrast 必须带 `role=primary|secondary_component|operational|exploratory_rerank|sensitivity_posthoc|descriptive_baseline`；每个结果带 `exploratory_only`；不允许「主结果」字样出现在 secondary 上。

### 2.3 必须禁止的结论（摘要，完整见 §8）

- 独立验证 / 独立复现 / confirmatory / 确认性证据 / 复现 P2R-11 或 pilot / 验证假设；
- 纯语言因果（「English better」「Chinese hurts」「language causes」「translation improves」）；只能写「本翻译文本下的 dense 表征对比」；
- 泛化到 255 docs、20 topics、1738 pairs、其他模型/其他翻译/真实用户/生产；SOTA；
- 显著 / 趋势 / 边际 / 接近显著 / 非劣 / 等效 / 无差异（由 null p 或全 tie 得出）；
- reranker 有效（尤其截断>0 或仅 EN 时）；把 EN rerank vs ZH 当语言对比；
- 把 `all@5` 当 answer accuracy / faithfulness / 完整 RAG 有效；
- 把 `effective_clusters=4`、query bootstrap、LODO range 当 confirmatory cluster 推断；
- 把旧 pilot 当 P2R-10/P2R-12 结果；把 P2R-12 当独立新数据；把 `audit_leak 0` 当 translation 通过；把 n=48 units 当独立样本。

---

## 3. Primary 结构与可解释边界（审计点 2）

### 3.1 操作上的单变量（可以说什么）

**实际干预**：在固定的 P2R-10 bank、同一 MiniLM snapshot `e8f8c211…`/max_seq=256、同一 1241 chunk 索引与 query embedding 配置、同一 RRF k=60/top100 预算（dense100 + BM25 100 = 200 raw）、同一英文 BM25 列表（`query_en`）条件下，把**dense 查询文本**从中文原 query（`text_zh`）换为已审计英文翻译 query（`text_en`）。`ZH_RRF_B100` 必须重算并与 P2R-11 raw `D_B100` 逐位一致。

**可以写的 claim**：

> 「在 P2R-10 frozen bank（n=24；43 docs；48 units；13 topics）上，使用固定的 MiniLM(256) dense 组件与同一 English BM25 列表、RRF(k=60, B=100)，将 dense 查询文本从中文原 query 换为已审计英文翻译 query，`all_required_units@5;B=100` 从 X/24 变为 Y/24（Δ=…；b/c/tie=…）。这是**已审计英文翻译 query vs 中文原 query 的 dense 表征对比**的 same-bank exploratory follow-up，不是纯语言因果、独立验证或可泛化结论。」

### 3.2 不是「纯语言」因果：必须披露的混杂

| 混杂 | 具体机制 | 对报告的要求 |
|---|---|---|
| 翻译文本本身 | 一对一固定翻译；词汇/措辞/长度不同（实测 EN 13–30 words vs ZH 31–91 chars）；英语技术术语可能更贴近英文语料；无多翻译反事实 | 结论限定于「该 `text_en`/`text_zh` 文本对」，不能写「语言效应」 |
| 翻译/审计选择 | `p2r11_queries_en.json` 由 DeepSeek（bank author/translator）生成，Hy4.1 做 trans_full 审计 24/24 pass；24/24 全通过意味着没有 query 被过滤掉，但审计只保证 fidelity/entities/negation/numbers/operator，不保证 retrieval 措辞最优；非 human；`author_batch_dependence_unidentifiable` | 披露 audit 角色、prompt 只含 text/text_en（无 arms/results/gold）；**不得**把 `audit_leak 0` 写成 translation audit 结果（那是 decomp leakage） |
| 语言—语料匹配 | ext DB 为英文技术论文语料（P2R-11 设置；未逐 chunk 核语言）；英文 query 与英文 chunk 同语种，中文 query 跨语种；差异可能来自语言匹配/跨语言对齐，不是「英文更好」 | 写「language/corpus-domain alignment 与翻译质量共同混杂」；不能归因于语言本身 |
| 通道一致性 | EN 臂：dense query 与 BM25 query 是同一个 `text_en`（同语种/同文本）；ZH 臂：dense=`text_zh`、BM25=`text_en`（跨语种）；RRF 对比因此同时包含 dense 表征差与 dense-BM25 通道一致性差 | 必须报 BM25-only 与 dense-only 单组件；仍不能称纯 dense 因果（翻译仍混杂），只作分解 |
| MiniLM 模型/分词/长度 | multilingual MiniLM 对中英 tokenization、query 长度、规范化不同；max_seq=256 对 chunk 已断言（10/127/189，>256=0；>128=597/1241） | 记录 query token 长度；不得把 query 长度差异当无关；chunk 仍必须用 `heading+"\n"+text` 与 256 配置 |
| 同一 bank/样本 | n=24、5 shared docs、4 shared chunks、near-dup HQ10/HQ21、nearest-old 高相似层 | 所有分层/排除敏感性必报；不得外推 |

**结论边界一句话**：可解释为「**在固定 bank、固定模型/配置与固定翻译下，dense 表征换用该英文翻译 query 后的 RRF 排序差异**」；不可解释为「语言本身的影响」或「翻译提高了检索」。

### 3.3 必须补的对照/基线（advisor Q2）

1. **BM25-only 描述基线（必需补）**：仅用共享的 `query_en` BM25 top100（与两臂同一列表），报 `all@5 / all@10 / any@5 / doc_represented@5 / candidate_all@100 / candidate_unit_recall / doc_coverage@B=100`；标 `;BM25B=100`、`descriptive_baseline`。它与两臂相同，不是 primary contrast，不做检验；用于说明 dense 通道的增量及解释 channel alignment。**不要**写「BM25 无关」。
2. **单组件 ZH/EN dense 对照（必需）**：`EN_dense_B50 vs ZH_dense_B50`（dense-only，不经过 BM25/RRF）；如报 B100 则同时报 `EN_dense_B100`/`ZH_dense_B100` 并明确是 dense pool；池标签写 `;denseB=50`/`;denseB=100`，不要写 `;B=100` 冒称 RRF。dense top50 是 dense top100 的前缀（与 RRF 不同），但若报 candidate@100 必须用 dense top100。
3. **共享 BM25 同一性（必需断言）**：两臂必须用同一 `text_en`、同一 tokenizer/STOP/k1=1.5/b=0.75、同一 BM25 top100 列表；逐 query 断言列表相等且等于 P2R-11 raw `full.bm25_100`（24/24）；同时断言 `bm25_query_text == text_en`、`!= text_zh`（负控）；报实际长度（P2R-11 raw 全部 100；不足不补零）。
4. **`EN_RRF_B50` 的对照（改）**：proposal 只写「EN_RRF_B50 operational」，没有 ref。P2R-11 的 `D_B50` 就是 `ZH_RRF_B50`；若保留 EN_RRF_B50，必须成对定义 `EN_RRF_B50 vs ZH_RRF_B50`（同为 B=50；BM25 50+dense 50）并标 operational secondary；否则删掉 EN_RRF_B50，避免没有对照的「operational」数字。注意 **B50 与 B100 不是前缀**（静态检查 24/24 不同），不能从 B100 截取。
5. **`ZH_RRF_B100` 复现范围**：除 top5/top10/top50，还要核对 **top100 全列表**与 `candidate_all@100`，并核对 `dense_top100`/`bm25_100`（或至少重算 BM25 与 raw 一致）；复现必须**重算**（encode+BM25+RRF），不能读 raw 自比。
6. **`ZH_dense/EN_dense 用同 emb 矩阵` 的歧义**：应写「**同一 chunk embedding 矩阵/同一 MiniLM 配置**；query embedding 分别由 `text_zh`/`text_en` 生成」。不能写成同一 query embedding；并加断言 EN dense 列表 ≠ ZH dense 列表（至少 1 条 query；否则处理未施加，见 §6 C04）。

### 3.4 指标/池标签细节（必须修）

- `p2r12_proposal.md:20` 的 `unit_first_ranks`（top100 内首次）与 P2R-11 `eval_p2r11_metrics.py:80`（top50 内首次）**不一致**。请二选一并写死：
  - 方案 A：报 `unit_first_rank@top100`（primary B=100 池）并同时报 `unit_first_rank@top50` 以便与 P2R-11 对照；或
  - 方案 B：沿用 P2R-11 的 top50，明确标 `@top50`，不与 primary top100 混。
  两种都需报 `None` 数量与每 query 两 unit 的 rank；不要用 top100 名字套 top50 数。
- `doc_coverage@B=100` 要给出定义（两个 gold docs 是否各有 ≥1 chunk 进入候选池；P2R-11 名为 `doc_coverage_candidate_pool`）；dense-only/BM25-only 用各自实际池标签，不可统称 B=100。
- `candidate_all@100`（两 unit 的 acceptable chunks 都在 top100）、`candidate_unit_recall`（micro/macro）、`unit_recall_micro/macro@5`（m=2 相等，48 units 非独立）、`any@5`、`doc_represented@5`、`top5_unique_docs`、`repeat_slot_rate`、`gold_acceptable_slots` 的定义与分母必须随指标写出；全部 arm/池标签带 `definition_version=rag-def-v3-20261224`。
- 连续指标（recall 等）只报配对均值差/逐 query 差，不硬套 2×2/McNemar；2×2 只用于二值 `all@5`/`all@10`/`any@5`/`doc_represented@5`/`candidate_all@100` 等。

---

## 4. Reranker 处理（审计点 3）

### 4.1 推荐方案（最小多重性）

**建议删除 `EN_RRF_rerank_B100`**：

- 它不是语言对比，且只重排 EN 臂，与 ZH 臂不对称；保留会引入额外 family、截断、模型/显存/确定性、以及误读为「rerank 有效」的风险；
- 删除后 P2R-12 只有 F1 primary + F2 dense组件/operational 基线 + BM25-only 描述 + 敏感性，最小且可解释；
- 若确实需要 pipeline 探索，放到**另一次独立 exploratory 任务**或明确标 `F3_exploratory`，不混入主表/主结论；不在 P2R-12 报告里做「best pipeline」比较。

### 4.2 若保留：必须满足的最低条件

1. **独立 family**：`F3_P2R12_rerank`，role=`exploratory_rerank`；**唯一预注册 contrast = `EN_RRF_rerank_B100 − EN_RRF_B100`**（同语言、同 EN_RRF_B100 top100 候选池，仅重排顺序）；不得进入 F1；不得与 ZH_RRF 对比作语言/rerank 因果；不得称「rerank 有效」。
2. **不对称性披露**：只重排 EN；没有 ZH rerank；`EN_RRF_rerank_B100 vs ZH_RRF_B100` 若展示只能标 pipeline/asymmetric，不解释为语言或 rerank 效应。建议不展示该对比。
3. **截断检查**：用 reranker tokenizer 对每个 `query_en + separator + chunk.text` 在 `truncation=False` 下量 token 长度；记录 tokenizer 配置、`max_length=512`、总 pair 数（预期 24×100=2400，若池实际长度不同按实际）、`n_truncated (>512)`、max/med/p95、逐 query 数；**>0 则 `truncation_affected=true`，该臂不解释**；`=0` 也要报出 0 及测量方法，并用合成超长文本作负控（必须 >0）。截断>0 只停/弃该臂，不影响 primary。
4. **模型/配置冻结**：`models/bge-reranker-base` 本地快照、权重/revision hash、max_length=512、batch32、device、dtype、tie `(-score, chunk_id)`、无随机性/固定 seed；离线加载；不得换 reranker/换配置重跑挑选。重复评分同 query 应一致；若 GPU 非确定性需记录并报告。
5. **加载失败规则（修 `p2r12_proposal.md:25` 的问号）**：预注册唯一规则：「reranker 离线/加载失败/权重 hash 不符 → 仅停 rerank 臂并如实报告；primary 继续；不得替换模型或调参重跑」。去掉「可只停 rerank、primary 继续？」的不确定表述。
6. **输出**：报 rerank top5/top10/top50、truncation 统计、每个 query 的 `truncation_affected`、模型 manifest；不报 p；全部 secondary/exploratory；不选 best。
7. 若保留并想加 `ZH_RRF_rerank_B100`（对称描述）：只能作为独立 descriptive arm，预注册、全报、仍需截断检查与角色披露；从最小多重性角度**不建议**在本轮加。

---

## 5. 统计必报口径（审计点 4；公式、随机分母、空式）

> 口径基准：`definitions_spec.md:90-103`（§8 v3.1）、`metric_registry.md:49-52`、`eval_p2r11_metrics.py:130-321`、`cluster_inference_v3_1.py:27-56`。P2R-12 全部结果 `exploratory_only`；`confirmatory_supported=0`。

### 5.1 样本与依赖必报（每个 contrast/报告头部）

`n=24` queries（paired），`48 units`（m=2，nested；不是 n=48），`43 unique docs`（48 doc slots；5 reused；max reuse=2；38 single），endpoint A unique 22 / B unique 24 / overlap 3，`13 topics`（sizes 4,4,3,2,2,2,1×7），`19 doc-connected components`，`44 distinct acceptable chunks`（4 shared chunk pairs/8 queries），shared docs 5（10 queries），near-dup HQ10/HQ21（同 doc/chunk/topic；quote N-LCS=30；next raw LCS 14），nearest-old 各层计数（§5.9），`author_batch_dependence_unidentifiable`，`human_blind=false`，`human_certified=false`。

### 5.2 配对 2×2、Δ、null p

对每个二值 endpoint（primary 为 `all_required_units@5;B=100`）：

- 约定 `arm=EN_RRF_B100`，`ref=ZH_RRF_B100`；`d_q = y_arm(q) − y_ref(q)`；
- `a = #(1,1)`（both hit），`b = #(1,0)`（arm hit/ref miss），`c = #(0,1)`（arm miss/ref hit），`d = #(0,0)`（both miss）；`tie = a+d`；
- 断言 `a+b+c+d=24`、`b+c=#discordant`、`Δ_sum = b−c = Σ_q d_q`、`Δ_pp = 100*(b−c)/24`；
- 逐 query 报 `pid, y_arm, y_ref, d_q, A_doc, B_doc, topic`；`b_queries`/`c_queries` 要列 pid+endpoints+topic；
- `mcnemar_p: null`、`mcnemar_reason: "not_computed_by_design"`；不写 p 值、不写 ns/显著；空式（b=c=0）不得写成「无差异/等效」。若报告描述性 exact McNemar，只能 `descriptive_unclustered` 且不用于决策（建议保持 null）。
- 对 `all@10`、`any@5`、`doc_represented@5`、`candidate_all@100` 同样用二值 2×2；对连续 metric（unit recall、candidate recall、均值槽位）只报均值差/逐 query 差，不强行 2×2。

### 5.3 Query bootstrap（`unclustered_display`）

- `B=5000`，固定 seed（P2R-11 用 `20261241`；**P2R-12 必须写死一个 seed，建议 20261241，并在所有 bootstrap 一致**）；
- 全 24 query 有放回抽 24 次：`Δ_b = (1/24) Σ_{i=1}^{24} d_{q_i}`；
- percentile 索引与 P2R-11 一致：`sorted_vals[int(q*(B-1))]`，`q∈{.025,.975}`；
- 必报：`ci95_pp`、`mean_pp`、`frac_positive`、`B`、`seed`、`all_zero`、`tag="unclustered_display"`；
- **空式**：若所有 `d_q=0`（`all_zero=true`），CI=[0,0]、`frac_positive=0`，这是空式而非「无效应」证据；必须显式写 `all_zero=true`/空式，不得解释为等效。
- 标签 `unclustered_display`；共享 doc/chunk 存在，不能当独立 query CI 作推断。

### 5.4 Doc two-way pigeonhole bootstrap（post-hoc sensitivity；公式/随机分母/zero_weight）

- **固定支撑**：全部 `D=43` unique docs（union；预注册固定，不事后按 endpoint 改）；
- 每次 draw：`W_A` 和 `W_B` 各自做 43 次 iid 有放回抽样（或等价 multinomial(43, 1/43)）；对 query `q`（endpoints `A_q`,`B_q`）令 `w_q = W_A(A_q)·W_B(B_q)`；
- 加权差：`Δ*_h = (Σ_q w_q d_q) / (Σ_q w_q)`；若 `Σ_q w_q = 0`，丢弃该 draw 并令 `zero_weight_draws += 1`；**禁止固定除以 24 或 43**；
- `B=5000`，seed 同上；
- 必报：`weighted_diff_pp`（保留 draws 的均值×100）、`ci95_pp`、`frac_positive`（不是后验概率）、`zero_weight_draws`、实际留存 `n=B−zero_weight_draws`、`denom_min_med_max`、`support="all 43 unique docs (A/B each 43 draws)"`、`tag="posthoc_exploratory_sensitivity"`；
- 若全部 d=0，加权差恒 0，CI=[0,0]，空式；若 `zero_weight_draws>0` 必须报出；分母范围用于检查是否退化。

### 5.5 Node single-weight bootstrap（post-hoc sensitivity）

- 每个 physical doc 一个权重 `W(d)`（43 次 iid 有放回），A/B 角色共享同一 `W`；对 query `q` 用 `w_q = W(A_q)·W(B_q)`；
- 同样公式 `Δ*_h = (Σ_q w_q d_q)/(Σ_q w_q)`，`Σ=0` 丢弃并计数 `zero_weight_draws`；**随机分母**，不固定除 24/43；
- 必报字段同上（`weighted_diff_pp`、`ci95_pp`、`frac_positive`、`zero_weight_draws`、`denom_min_med_max`、`support="single weight per 43 docs"`、`tag="posthoc_exploratory_sensitivity"`）。

### 5.6 Topic cluster bootstrap（post-hoc sensitivity）

- 13 topics（cluster sizes `4,4,3,2,2,2,1×7`），每次 draw 有放回抽 13 个 topic，权重 `W_t`；
- `Δ*_h = [Σ_t W_t Σ_{q∈Q_t} d_q] / [Σ_t W_t |Q_t|]`；`B=5000`、固定 seed；
- 报 `weighted_diff_pp`、`ci95_pp`、`frac_positive`、`cluster_sizes`、`tag="posthoc_exploratory_sensitivity"`；7 个 singleton 使 bootstrap 不稳定，仅描述，不作 topic 推断。

### 5.7 LODO（doc 43 / topic 13；范围/变号；不是 CI/p）

- doc LODO：对每个 `u∈43 docs`，删去所有 `A_q=u 或 B_q=u` 的 query，`Q_{-u}`；`Δ_{-u}= (1/|Q_{-u}|) Σ_{q∈Q_{-u}} d_q`；`n_rem` 应为 22（5 个共享 doc）或 23（38 个单用 doc）；`n_docs=43`；
- topic LODO：对每个 `t∈13 topics`，删去该 topic 全部 query；`n_rem∈{20,21,22,23}`（对应 cluster 4/3/2/1）；`n_topics=13`；
- 报 `min/max` 及各自 `(Δ_pp, n_rem, id)`；**全量 43/13 条**不得漏；
- `sign_flip` 规则（与 `eval_p2r11_metrics.py:210-244` 一致）：
  - `Δ0>0`：存在 `Δ_{-u}<0`（或 topic）→ true；
  - `Δ0<0`：存在 `Δ_{-u}>0` → true；
  - `Δ0=0`：存在任何 `Δ_{-u}≠0` → true（并报 `hit_zero` 若存在 0）；
- 报 `sign_flip`、`hit_zero`；明确 `LODO_range_pp` 是稳健性描述，不是 CI，也不是 p；若 `b=c=0` 则 LODO 全 0、诊断空式，必须标「无 discordant，LODO 空式」。

### 5.8 Discordant / effective clusters

- `discordant_unique_docs`：discordant（b∪c）query 的 A/B doc 并集大小；
- `discordant_doc_components`：以 discordant query 为节点、共享 A/B doc 为边，做连通分量数（与 `eval_p2r11_metrics.py:248-266` 一致）；
- `discordant_topic_components`：建议明确为「discordant query 涉及的不同 topic 数」（P2R-11 实现为 `len(set(topic_of[p]))`；不要与图分量混淆）；并分别报 `discordant_doc_components`、`discordant_topics`；
- `effective_clusters = min(discordant_doc_components, discordant_topic_components)`；报实际数值；
- 还需报 `discordant_shared_docs`、`discordant_queries_using_reused_doc`、`discordant_shared_chunk_queries`、`near_dup_in_discordant`（建议分开报 `HQ10`/`HQ21` 是否 discordant，不只报「both」）；
- **降级规则**：`effective_clusters<10` **或** 任一 LODO 变号 → 禁止任何确认性 cluster 结论；`exploratory_only`。注意：**P2R-12 无论 effective clusters 是否 <10，全部都是 exploratory_only**（same-bank、无 p、researcher df）；不得把「≥10」当成可 confirmatory 的通行证。若 b=c=0，`effective_clusters=0`，诊断空式。

### 5.9 必做敏感性清单（全部 `posthoc_exploratory`；不得替代 primary）

固定数量（已核；来源 gold/checks）：

| 敏感性 | 定义/子集 | n | 备注 |
|---|---|---:|---|
| 全样本 | 24 queries | 24 | primary 的参照 |
| 排除 shared-doc queries | 排除 10 条（HQ07/10/14/15/16/17/20/21/22/26） | **14** | 必报 |
| 排除 shared-chunk queries | 排除 8 条（HQ07/10/14/15/17/21/22/26） | **16** | 4 pairs；建议另做 leave-one-pair-out（各 n=22） |
| leave-one-shared-doc-out | 5 docs（2502.19982/2506.23611/2507.05248/2509.13211/2510.00705）各删其 2 queries | **22** each | 5 组 |
| drop HQ10 / drop HQ21 / drop both | 单删 / 同删 near-dup | **23 / 23 / 22** | 全报 |
| near-dup 阈值 | quote N-LCS≥15 唯一 HQ10/HQ21（LCS=30）；次高 14/13/12/11 | — | 不事后改阈值；`exact_dup_quotes=[]` |
| exclude touch≥.85 | 排除 18 条 | **6** | 必报 |
| exclude both≥.85 | 排除 10 条 | **14** | 必报 |
| exclude touch≥.90 | 排除 2 条（HQ24/HQ27） | **22** | 必报 |
| exclude both≥.80 | 排除 both≥.80 的 22 条 | **2**（剩 HQ07/HQ15） | 命名易混：`both_080` 有 22 条；务必写清剩余 2 条 |
| exclude touch≥.80 | 排除全部 24 条 | **0** | **空式：报「无法评估」**，不得当 0 效应 |
| strata touch≥.85 | 18 vs 6 | 18/6 | 各层报 arm hits/b/c/tie/Δ；不做层间检验 |
| strata both≥.85 | 10 vs 14 | 10/14 | 同上 |
| strata touch≥.90 | 2 vs 22 | 2/22 | 同上 |
| per-topic | 13 行：每 arm all@5/all@10、Δ、shared/near-dup flags | 24 | 7 singleton 单列；不做 topic 推断 |
| full corpus nearest-old | ≥.85 105/255、≥.90 6/255 | — | 只作独立声明；**未核**；不混入 primary |

- 每个敏感性都要报对应 **P2R-12 primary contrast**（EN_RRF_B100 vs ZH_RRF_B100）的 `arm_hits/ref_hits/b/c/tie/Δ_pp`；若包含 secondary（dense/RRF B50/rerank），也全报。
- 所有表标 `posthoc_exploratory`/`sensitivity`；不得因为某子集结果更有利而替换 primary 或改阈值。
- `shared-chunk 4 对` 必须列出 §1.2 的 4 对（chunk 23/664/859/562）；建议 `exclude all 8` + `leave-one-pair-out` 4×n=22，至少必须报 4 对清单及 `exclude all 8`。

### 5.10 空式/恒真风险（必须写在报告/自检里）

1. **复现检查读 raw 自比**：若 P2R-12 直接复制 P2R-11 `D_B100` 再比较 raw→raw，恒绿；必须新 encode+BM25+RRF，再比对 raw。
2. **BM25 同一性用同一对象**：两臂共用同一 `bm25_list` 对象时断言恒真；必须断言输入文本 hash=`text_en`、列表 hash、且与 raw `bm25_100` 一致；负控：`text_zh` 应产生不同列表（至少部分 query）。
3. **处理未施加**：若 EN 误用 `text_zh` 或缓存复用，两臂完全相同 → 主对比全 tie，看起来像「无差异」；必须断言 `en_dense != zh_dense`（至少 1 query）、`EN_RRF_B100 != ZH_RRF_B100`（至少 1 query），并报相同 query 数/列表相同数。
4. **截断 0 是假零**：若在已被 tokenizer 截断后的长度上量，或 `max_length` 默认不是 512，永远 0；必须 `truncation=False` 量原文，并加合成 >512 负控必须 >0。
5. **固定 seed 的 bootstrap 在零向量上恒等**：若所有 `d_q=0`，任何 seed 都是 0；必须同时用合成非零向量做跨进程一致 + 换 seed 变化测试；真实数据报 `all_zero`。
6. **LODO 全 0 空式**：若 b=c=0，LODO 无变号、全 0；必须标「no discordant / LODO vacuous」，不能当「稳健」。
7. **`touch≥.80` 排除后 n=0**：0/0 不是 0；必须报 `not_evaluable`。
8. **`effective_clusters<10 → exploratory_only` 恒真**：P2R-12 总是 exploratory；必须报 actual effective clusters 及理由；不能把该条件写成「通过某个 gate」。
9. **禁词扫描只扫模板/摘要**：必须扫最终完整报告；注入坏样本（如 `significant p=0.01`）必须变红；同时 `confirmatory_supported=0` 等必需标签必须存在（上下文感知，不能因包含 confirmatory 字样误报）。
10. **`mcnemar_p:null` 不是 p=1**：空式不得写成「无显著差异/等效」；`frac_positive` 不是后验概率。
11. **dense B50 前缀 ≠ RRF B50 前缀**：不要把 B100 的 top50 当 B50 的 RRF；静态检查显示 24/24 不同。
12. **`audit_leak 0` 误读**：translation audit 没有 leak 字段；leak 是 decomp leakage（DeepSeek）0/24；不要拿它证明翻译/检索无泄漏。
13. **`n=24` vs `48 units`**：units 嵌套，micro=macro 只是 m=2 的代数结果，不能把 48 当独立 n。
14. **旧 pilot 的「同 MiniLM/仅换 dense」**：文件无 meta，未核；不要写进「已证实」。

---

## 6. 可执行 sanity / 负控清单（审计点 5）

> 建议全部写进 `p2r12_preflight.py`/`p2r12_selfcheck.py`，运行前打印 JSON 并落盘；任一 fail → Stop（或按预注册规则停对应臂）。每条都应有「已知坏样本必须红」的负控。

| ID | 检查/断言 | 通过条件 | 负控/已知坏样本（必须失败） | 空式/恒真风险 |
|---|---|---|---|---|
| C01 | 资产/结构 | bank sha=`310ee0b0…`；gold 48/48、每 unit 1 chunk、A_doc≠B_doc 24/24；`queries_en` sha=`899fee5b…`；raw sha=`0189e503…`；DB 1241 chunks/255 docs；43 docs/13 topics/19 components/5 shared docs/4 shared chunks/44 chunks | 改 1 个 bank byte / gold 少 1 unit / 改 sha → 红 | 只信文件名不 hash → 恒绿；必须重算 |
| C02 | ZH_RRF_B100 复现 | **新** MiniLM encode（zh）→ dense top100；**新** BM25(query_en) top100；RRF k=60/top100 → 与 P2R-11 raw `D_B100` **全 100 位 24/24** 相等；且 `candidate_all` 一致 | 临时把 raw 中某 query 两位交换 → 必须 mismatch；把 dense 顺序扰动 → 必须 mismatch；读 raw 自比不算通过 | 若直接复制 raw 或只比 top5/10/50 → 可能漏；必须全 100+重算 |
| C03 | 共享 BM25 / BM25-only | 两臂 BM25 top100 列表逐 query 完全相同；等于 raw `full.bm25_100` 24/24；查询文本 hash=`text_en`；BM25-only 指标同；报实际长度 | 用 `text_zh` 调 BM25 → 至少部分 query 列表不同（必须红）；改 `query_en` 一条 → 必须红 | 若两臂共用同一对象而不断言输入/raw → 恒真；需 hash+raw 对照 |
| C04 | EN/ZH dense 与处理施加 | 同一 chunk embedding 矩阵（hash/配置一致）；ZH dense 复算=raw `dense_top100` 24/24；EN dense 由 `text_en` encode；assert `EN_dense != ZH_dense` ≥1 query；assert `EN_RRF != ZH_RRF` ≥1 query；记录 query token 长度；记录 EN/ZH 列表相同数 | 把 EN encoder 输入换成 `text_zh` → 必须得到 ZH 列表；若 `EN_dense==ZH_dense` 全 24 → 必须 Stop/报处理未施加 | 若 EN 误用缓存/同一文本 → 主对比会全 tie 像「无差异」；必须显式断言 |
| C05 | RRF/池标签 | k=60、tie `(-score, chunk_id)`；top5/10/50/100 为同一排序前缀；长度 100、无重复、id∈[0,1240]；`D_B100[:50]!=D_B50` 记录；dense/BM25 实际长度报；无 fill | 把 RRF 改 k=50 / tie 反序 / 截断为 50 → 必须与 raw 不符；静态命令：`rrf(full.dense_top100, full.bm25_100,60,100)==D_B100`（本次已复算 0/24 mismatch） | 只检查 len=100/无重复会恒绿；必须对照 raw 具体列表 |
| C06 | MiniLM 配置/截断 | snapshot `e8f8c211…`；`max_seq_length=256` 且 `tokenizer.model_max_length=256`；chunk token 长度 min/med/max=10/127/189、>256=0、>128=597/1241；离线；chunk text=`heading+"\n"+text`；float32/normalize | 设回默认 128 → 597/1241 被截断，必须触发断言；改 chunk 文本（body only）→ 长度/复现不符 | 只加载模型不检查 tokenizer 256 会恒绿；必须查 token 长度 |
| C07 | Reranker 截断（若保留） | 本地模型 hash/revision；max_length=512；`truncation=False` 量每个 `query_en+chunk` token 长度；报 n_truncated/max/med/p95/逐 query；>0 → `truncation_affected=true` 不解释；重复评分一致；tie 规则 | 构造 >512 的合成 chunk → counter 必须 >0；若合成样本仍报 0 → 测量/配置错，必须红 | 若在截断后量、或 tokenizer 默认 cap，永远 0；需合成负控 |
| C08 | Bootstrap 固定 seed/跨进程/换 seed | 同一 seed 在 2 个独立进程计算（query/doc two-way/node/topic）逐位相同；换 seed 在**非零**向量上数值变化；真实数据报 `all_zero`；B=5000；percentile 索引 `int(q*(B-1))` | 用已知非零合成向量测 seed 换后必变；用全 0 向量测应标 vacuous（不是「通过一致性」）；不同 docs 排序（set 无序）会跨进程不一致 → 必须排序 | 真实数据全 0 时任何 seed 都相同 → 恒真；必须合成向量 + all_zero |
| C09 | 随机分母/zero_weight | 断言 doc two-way 分母是 `Σ W_A(A_q)W_B(B_q)` 随机量，不固定 `/24` 或 `/43`；报 `denom_min_med_max`、`zero_weight_draws`；合成稀疏用例检查 den=0 被丢弃并计数；node/topic 同 | 改成固定 `/24` → 与真实随机分母结果不符；构造 den=0 → 必须 `zero_weight_draws>0` 且不除零 | 只看 CI 不查分母 → 可能把固定除法的错实现当对；必须报分母 |
| C10 | LODO 完整性 | doc entries=43、topic entries=13；doc n_rem∈{22,23}（5 个 22，38 个 23）；topic n_rem∈{20,21,22,23}；min/max 带 id/n_rem；sign_flip/hit_zero 规则；报全量 | 删一个 doc entry → 必须 fail；合成 Δ0>0 且一个 LODO<0 → sign_flip 必须 true；b=c=0 → 标 vacuous | 有 discordant 才非空；全 0 时「无变号」是空式；必须报 no-discordant |
| C11 | 报告标签/禁词扫描 | 整份最终报告+JSON：必需标签存在（`same_bank_exploratory_followup`、`exploratory_only`、`confirmatory_supported=0`、`mcnemar_p=null`、`design_origin`、`researcher_df`、`family`/`role`）；禁词/禁式（见 §8）不被肯定性使用；每 contrast 有 role；全部预注册 contrast 均在表 | 向临时副本注入 `results are significant (p=0.01)` / `独立验证成功` → 必须变红；向副本删掉 `confirmatory_supported=0` → 必须红；只在摘要扫会漏 → 必须整文件 | 若扫描正则只匹配固定模板或永远 exit 0 → 恒绿；需注入负控 + 必需标签双向检查 |
| C12 | 全部预注册 contrast/endpoint 齐全 | JSON keys 与 §2.2 family registry 一一对应；primary 唯一；secondary 全报；无未预注册 arm；无 best 选择字段；每个 contrast 带 tags/role | 删任一 contrast → fail；加一个事后 arm → fail；把 secondary 标 primary → fail | 只报有结果的 arm 会漏；必须对 registry 校验 |
| C13 | 报告/输出隔离 | 不覆盖 P2R-11 raw/results/gold；cache 按 hash 命名空间；写出 `p2r12_*` 新文件；manifest 记录所有 prompt/模型/数据/代码 hash、env（Python 3.11/3.14、Unicode、jieba、transformers、device）、seed；无临时重译 | 试图写 `p2r11_*` → 必须 fail；临时改翻译且 hash 变 → 必须 fail；缺 manifest 字段 → fail | 只写结果不记 manifest → 事后不可核；必须落盘 |
| C14 | 指标定义/池标签 | `all@5;B=100` 的 B 定义；`unit_first_rank` 明确 `@top50`/`@top100`（无歧义）；`doc_coverage` 定义；m=2 micro=macro 报原因；48 units 非独立；所有 metric id 带 definition_version/name/k/B或池 | 把 top50 数值标 top100 → fail；把 dense B50 标 `;B=100` → fail；缺 definition_version → fail | 只看数值不核 label 会混池 |

**本次已静态执行的只读检查（结果）**：`rrf(full.dense_top100, full.bm25_100, k=60, depth=100)` 与 raw `D_B100` 0/24 mismatch；`rrf(dense[:50], bm25[:50], 60, 50)` 与 `D_B50` 0/24 mismatch；`D_B100[:50]!=D_B50` 24/24；24 条 `dense_top100`/`bm25_100` 均 100 唯一；`bm25_50==bm25_100[:50]` 24/24；dense∩bm25 均值 35.33（min 21/max 68）。这证明 C02 的复现设计可行，但不替代新 encode 复算。

---

## 7. 给 prereg 的必须修改清单（简洁可执行）

### P0（冻结前必须改）

1. **标签/披露**（`p2r12_proposal.md:8,16,22`）：顶层和报告页眉加 `design_label=same_bank_exploratory_followup`、`design_origin=post_hoc_after_p2r11_results_and_old_pilot`、`researcher_df=unaccounted_post_hoc_design_selection`、`confirmatory_supported=0`、`inference_status=exploratory_only`、`mcnemar_p=null`；明确旧 pilot 仅假设生成、不并入、不合并、不用于选翻译/臂/primary；写明 P2R-11 与 P2R-12 是两个不同问题，并列报告，不互相验证。
2. **Primary 边界**（`:8-9`）：标题/§1/§4 统一写「已审计英文翻译 query vs 中文原 query 的 dense 表征对比」；列混杂（翻译措辞/长度、审计选择/角色、语言-语料匹配、EN 臂 dense=BM25 同文本而 ZH 臂跨语料、MiniLM tokenization、same-bank）；禁止「纯语言因果/English better/translation improves」。
3. **基线/对照**（`:10,17,20`）：补 BM25-only 描述基线；补 `EN_dense_B50 vs ZH_dense_B50`（若报 B100 明确 denseB=100）；若保留 `EN_RRF_B50` 必须补 `ZH_RRF_B50`（D_B50）成对并标 operational；明确 B50/B100 非前缀；共享 BM25 同一性断言；澄清「同 emb 矩阵」= 同 chunk embedding 矩阵、不同 query embedding；断言 EN dense ≠ ZH dense。
4. **Reranker**（`:11,25`）：建议删除。若保留：独立 `F3_P2R12_rerank`，唯一 contrast `EN_RRF_rerank_B100 − EN_RRF_B100`；披露仅 EN 不对称；不得与 ZH 作语言对比；截断 `truncation=False` 量、`>0` → `truncation_affected=true` 不解释；模型 hash/离线/max_len=512/batch32/tie 规则；**修掉 `:25` 的问号**，冻结「reranker 失败仅停该臂、primary 继续、不换模型重跑」。
5. **统计口径**（`:21`）：把 §5 的 2×2 符号/公式、B=5000+固定 seed、query bootstrap `unclustered_display`/`all_zero`、doc two-way 随机分母/zero_weight/denom、node、topic、LODO 43/13 + n_rem + sign_flip/hit_zero、effective clusters 定义、全部敏感性计数（§5.9）写入 prereg；明确 P2R-12 永远 exploratory；`effective_clusters<10` 不是唯一条件。
6. **预检**（`:17`）：改为**新算**：ZH_RRF_B100 全 100 位+`candidate_all` 对照 raw 24/24；BM25 重算对照 raw `bm25_100` 24/24；EN dense≠ZH dense；tokenizer 256/256 与 chunk token 断言；reranker 截断负控；bootstrap 跨进程/换 seed；LODO 完整性；报告禁词/标签扫描（注入坏样本必须红）；manifest/cache 不覆盖 P2R-11；写入 `queries_en` sha=`899fee5b…`、`gold` sha=`8d888976…`、`raw` sha=`0189e503…`。
7. **指标细节**（`:20`）：确定 `unit_first_rank` 是 `@top50` 还是 `@top100`（P2R-11 是 top50，`eval_p2r11_metrics.py:80`），或两者分列；`doc_coverage` 定义；所有 `@k` 带池标签（`B=100`/`denseB=50`/`BM25B=100`/`rerankB=100`）；48 units 非独立。
8. **审计措辞/角色**（`:15-16`）：把 `audit_leak 0` 改为「decomp leakage 0/24（DeepSeek，含 gold 仅 Stop）；translation full audit 24/24 critical 0 / noncritical fail 0（Hy4.1；无 leak 字段）」；补 `author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`、DeepSeek/Hy4.1 角色；不得称独立审计/人工 gold。
9. **Stop 线**（`:25`）：去掉问号；补「EN dense 处理未施加/全同 → Stop 或至少先调查后报 no-op」；hash/seed/缓存命名空间/不覆盖 P2R-11/不临时重译/无事后改翻译/阈值/臂/primary；实现偏离未记录 → Stop。
10. **不可说清单**（`:26`）：按 §8 扩充；报告发布前执行 C11 扫描。

### P1（建议同时改）

11. 增 `p2r12_manifest.json` / `p2r12_selfcheck.json`，记录所有输入/输出 hash、env、seed、模型、truncation、检查结果；日志完整。
12. 敏感性表按 §5.9 全量列出（含 4 个 shared-chunk pairs 与 leave-one-pair-out、touch≥.80 空式、both≥.80 剩余 2 条命名、full corpus 独立声明）；逐 topic 13 行。
13. 若想减多重性：删去 `EN_RRF_B50`（或只作 arm 描述不进 contrast）；保留 primary + dense component + BM25-only + sensitivity 已足够；所有预注册都要报。
14. 文献/旧结果引用只作背景，不要写成已验证前提；「ranking/fusion 是主要瓶颈」是假设生成，不是已证机制。

---

## 8. 不可说清单（报告禁词/禁句）

| 类别 | 不可说（示例） | 可说/替代 |
|---|---|---|
| 独立/确认 | 独立验证、独立复现、confirmatory、确认性证据、复现了 P2R-11/pilot、验证了假设 | 「same-bank exploratory follow-up；与 P2R-11 同一 bank，并列报告；仅假设生成/方向性描述」 |
| 纯语言因果 | 英文 query 更好、中文 query 更差、语言本身导致、翻译提高检索、跨语言对齐被证明 | 「在该固定翻译文本与模型/语料下，dense 表征对比；翻译质量/文本与语料语言匹配混杂」 |
| 泛化 | 可外推到 255 docs/20 topics/1738 pairs/其他模型/其他翻译/真实用户/生产、SOTA | 「只限 P2R-10 frozen bank 的 24 queries/43 docs 与该 MiniLM/该翻译」 |
| 推断/统计 | 显著、趋势、边际、接近显著、非劣、等效、无差异、p<.05、集群稳健、确认性 CI | 「描述性配对差/null p；unclustered_display/post-hoc sensitivity；exploratory_only」 |
| 空式误读 | 由 all tie 说「无差异/等效」；由 LODO 全 0 说「稳健」；由 all_zero bootstrap 说「CI 支持 0」；把 frac_positive 当后验概率 | 「空式/vacuous；无 discordant；LODO 是范围不是 CI/p」 |
| Rerank | rerank 有效/提升/更优、RE_RRF_rerank vs ZH 是语言对比、截断>0 仍解释 | 「独立 exploratory；仅 EN 不对称；截断>0 不解释；不与 primary 合并」 |
| 答案层 | all@5 = answer accuracy、faithfulness、完整 RAG 有效、citation 正确 | 「quote-anchor required-unit retrieval coverage；未做生成/答案评估」 |
| 样本/依赖 | n=48 units、48 独立重复、24 query 独立 cluster 推断、effective clusters=4 可 confirmatory | 「n=24 paired；48 units 嵌套、m=2；43 docs/13 topics/19 组件；共享 doc/chunk；exploratory」 |
| 污染/独立性 | 新语料、独立 topic、无污染、已证明无泄漏、clean bank 与旧库无关、doc-ID disjoint = 独立 | 「doc-ID disjoint；nearest-old 高相似层已分层/排除；shared docs/chunks/near-dup 已披露」 |
| 旧 pilot | 把旧 pilot 当 P2R-10 结果、与 P2R-12 合并、拿它证明方向、把 RPxx 与 HQxx 配对 | 「旧 DB/旧 panel、仅假设生成、n=24、不可并入/不可合并显著性」 |
| 审计角色 | Hy4.1 独立验证、人工独立审计、translation 无泄漏（用 decomp leak 0 冒充） | 「cross-family guardrail，非第三独立、非 human；translation trans_full 24/24 pass；decomp leakage 0/24 是另一审计」 |
| 选择 | 选 best arm/depth/metric、把 secondary 提拔为 primary、只报有利对比、看结果改阈值/翻译 | 「全部预注册 contrast 全报，不择优，不改 primary/阈值/翻译」 |

---

## 9. 未核与限制

1. **未运行任何检索/rerank/臂评分**：P2R-12 新臂（EN_RRF_B100、EN_dense、EN_RRF_rerank）实际数值未知；本报告只审设计/口径/可执行检查。
2. **旧 pilot provenance 未核**：`p2r12_pilot_old_final24_dense_lang.json` 无 meta/源码/DB sha/query 文本/原始列表；无法验证「旧 DB」「同 MiniLM max_seq=256」「仅换 dense 查询语言」；只能确认其内部 `details` 与汇总自洽。
3. **P2R-11 臂分未重算**：引用 `p2r11_retrieval_results.json` 的数值；仅对 raw 列表做 RRF 自洽、结构、哈希、pilot 汇总静态复算；未重跑任何 bank 检索/评分。
4. **全 corpus nearest-old 105/255、6/255** 及 P2R-11 报告部分敏感性数值来自既有 prereg/report，本次未逐项重算，标「未核」。
5. **Reranker 本地模型/权重/截断实际值未核**：未加载 `models/bge-reranker-base`，未测任何 token 长度；实际 `n_truncated` 必须运行前量。
6. **翻译审计「盲」程度**：审计 prompt 只含 text/text_en、无 arms/results/gold（已读 `p2r11_audit_prompts/p2r11_trans_full_audit_prompt_1.md`）；但无独立盲审/人工认证元数据；Hy4.1 同时为 bank clean gate/decomp 生成者，不能称独立。
7. **P2R-12 proposal 中文献引用/「ranking/fusion 是主要瓶颈」**：属于背景/假设生成，本次未联网核文献，不作已证结论。

---

## 10. ≤500 字摘要

P2R-12 数值已核：P2R-11 5/24、7/24、union 23/24；旧 pilot、结构/共享依赖计数一致；raw RRF 24/24；B50≠B100。方向对但不能原样冻结：须写死 same_bank_exploratory_followup、旧 pilot 仅假设生成、researcher df、P2R-11/12 并列 family、全 contrast、不择优、null p、confirmatory_supported=0；primary 只称已审计英文翻译 vs 中文原 query 的 dense 表征对比，非纯语言因果；补 BM25-only、单组件 dense、共享 BM25 同一性、ZH_RRF_B50、EN≠ZH；rerank 建议删，若留独立 family、仅 within-EN、披露不对称、截断不解释，修 Stop 问号；统计写全随机分母/zero_weight/LODO/敏感性；预检新算全 100 位复现、截断与报告扫描负控；修 unit_first_rank 与 audit_leak 误归；补角色与非 human。禁止事项见 §8。
