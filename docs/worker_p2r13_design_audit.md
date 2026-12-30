# P2R-13 设计/资产审计（Worker20，2026-12-27）

> 审计对象（快照时间 2026-12-27 21:18，**文件仍在被其他 worker 更新；冻结前必须重核 hash**）：
> `p2r13_prereg.md`（sha256 `3837571519792cebba7f0b0a57d8475b3170ee5018c835eb2f6d8bbc1dbbe7d7`，10311 bytes，21:12:25）、`p2r13_proposal.md`（`b3eb472d318b8241f025f63d1c2d9d1a78e27b7c02a2392711110c3d9a78cbfc`，21:02:15）、`advisor_reply_p2r13.md`（`f50073eca63a460f18bbfaecac5407d5078d754bbba8e809da3838bba23fe8ea`）、`advisor_prompt_p2r13.md`（`c00436d94a8fdc5c82b58b5f2861a611e1754b98d3061d71dd5800e6a40ee105`）、`eval_p2r13_rerank.py`（`1ef26a2efbdfb282c6af94532124de9661acb8294b27bfbcc65e7979bff939fe`，21:12:41）、`eval_p2r13_metrics.py`（`6cc63693dba2e77b17b7adc45a8e04c623f85f198203b5adef7242640142467f`，21:17:06）。
> **运行状态补记（21:20 观察，未干预）**：`p2r13_rerank_run.log` 于 **21:19:21** 出现并持续增长，说明主流程已用快照脚本 `eval_p2r13_rerank.py`（hash `1ef26a2e…`，自 21:12:41 未变）启动打分；`p2r13_rerank_raw.json` 尚未落盘。日志已打印：`candidate pool RRF recompute match 24/24`；`loaded 2.68 max_seq_length 512 tok_max 512`；`token stats {'n_pairs': 2400, 'min': 32, 'med': 144, 'p95': 166, 'max': 206, 'n_gt512': 0}`（与本审计独立 tokenizer 实测逐项一致）；合成负控 `933 > 512`；`HQ01 maxdiff 3.3527612686157227e-07 top5 [177, 187, 155, 182, 223]`、`HQ02 maxdiff 8.642673492431641e-07 top5 [708, 698, 697, 706, 707]`。→ 实际运行证实 2400 对 max=206、n_gt512=0；换序 max|Δ| 为 ~3e-7–9e-7（远小于预注册 1e-4，非零，符合「字符长度并列→batch padding 变化」预测）；该运行发生在 P0 修改前，P0 项（`unique_chunks_gt512` 未写入 preflight、常数 tie 负控空式、metric `;rerankB=100`、硬编码 check、同序重复缺失等）**仍然存在于本次运行产物口径中**；不得事后改脚本重跑择优，须如实记录偏离。
>
> **限制**：只做静态/资产检查；**没有对 P2R-10 bank 候选运行 reranker 打分或任何臂评分**；没有联网、没有调 LLM；没有修改任何 frozen 文件。做了：只读哈希、SQLite 只读查询、Python 3.14 的 gold/指标/边界复算、reranker tokenizer 的 token 统计（只读文本、不打分）、1 次离线 CUDA **加载 smoke + 合成（非 bank）文本前向/截断/重复/置换/常数 tie 演示**。`p2r13_rerank_raw.json` 于快照时**不存在**（未打分）；`p2r13_selfcheck.py`、`p2r13_manifest.py/json`、`p2r13_report.md` 尚未出现。

## 0. 结论速览

| # | 审计点 | 判定 | 关键结论 |
|---:|---|---|---|
| 1 | 候选池（EN top100） | **PASS（数据）/ 需补护栏** | 24×100 全 unique、0-based、[0,1240]；独立 RRF 重算 **24/24**；k=61 负控 **14/24** 变、插入序 tie 负控 **24/24**（top5 **6/24**）变；基臂 6/16/20/18/54.17/24/24 全复算一致。哈希已取。prereg 已删 ZH；proposal 仍是旧文（矛盾）。`candidate_all@100` 恒等是集合相等推论（空式护栏），不能当结果。 |
| 2 | Reranker 资产 | **PASS（资产/离线/加载）/ 需补记录** | 全部本地文件与 revision `2cfc18c9…` 的 HF tree 一致（lfs_sha256 / git blob）；278.04M 参数 fp32，加载 **3.42 s / 1.09 GiB VRAM**，CUDA 离线 smoke 通过；默认 **Sigmoid**、`num_labels=1`、`max_seq_length=512`；`predict(max_length=512)` 在 ST 6.0.0 经 `Transformer.preprocess` 生效。缺 `special_tokens_map.json` hash、库版本/设备/dtype/tf32/seed 记录；分数饱和（float32 sigmoid ≥16.64→1.0，~14 起出现平台）需记录。 |
| 3 | 截断预检 | **PASS（实测）** | 实际 24×100=2400 对（query_en + body，模板 `<s> q </s></s> c </s>`，`truncation=False`）：min/med/p95/max = **32/144/166/206**，**n_gt512=0**，unique chunks **935**，unique>512 **0**，逐 query max 154–206；全 corpus 上界 219（body）/238（heading）；合成 2011 token 负控 >512；`truncation=True` 时截到 512。脚本缺 C03 要求的 `unique_chunks_gt512`。 |
| 4 | 预检/负控 | **FAIL（需修）** | 有 6 个 P0：metric 标签 `;rerankB=100` 非规范；proposal/prereg 矛盾；C03 缺 `unique_chunks_gt512`；常数 tie 负控**空式**（喂的是已排序输入，缺 chunk_id 也会过）；多处恒真/硬编码 check；缺同序重复、缺 full-list 置换、缺 negative control、缺全量 protected/版本/派生 hash。 |
| 5 | 统计/标签/敏感性 | **PASS（边界）/ 需补标签与禁语** | 第 3 次探索标签、唯一 primary、无 ZH、mcnemar_p=null 已写；43 docs/48 units/13 topics/19 components/shared 5/10、4/8、near-dup、nearest-old 18/10/2 全复算一致；全部敏感性可执行（含 n=0 空层、n=2 层）；`effective_clusters` 须新算；禁语清单缺项；指标 B 标签与 churn/rank 定义需落成字段。 |
| 6 | 其他阻止 prereg 缺陷 | **FAIL（冻结前修）** | 见 §8 P0/P1 清单；最关键：`eval_p2r13_metrics.py` 的 `checks` 硬编码（`gold_48_48=True` 未验证）、`unit_rank` 用 `acceptable[0]` 依赖顺序、`base` 复现只比 5 项、敏感性只算 all5。 |

---

## 1. 审计环境与实测命令

- **统计/指标/哈希环境**：Python **3.14.6**（Unicode **16.0.0**）；`definitions_v3.N`（sha `65d30ab1…`）。
- **tokenizer / reranker 环境**：Python **3.11.9**；`torch 2.6.0+cu124`、`transformers 5.15.1`、`sentence-transformers 6.0.0`、`tokenizers 0.22.2`、`numpy 2.4.6`、`jieba 0.42.1`；GPU **NVIDIA GeForce RTX 4060 Laptop GPU**，8188 MiB，capability (8,9)，CUDA 12.4。
- **确定性相关实测**：`torch.backends.cuda.matmul.allow_tf32=False`、`cudnn.allow_tf32=True`、`cudnn.benchmark=False`、`torch.get_float32_matmul_precision()='highest'`、`torch.are_deterministic_algorithms_enabled()=False`。
- 主要命令（均为只读/非 bank 打分）：
  - `sha256sum` 对 `p2r13_prereg.md eval_p2r13_rerank.py eval_p2r13_metrics.py p2r13_proposal.md advisor_*p2r13* p2r12_retrieval_raw.json p2r12_retrieval_results.json p2r10_bank.json p2r11_* p2r5_retrieval_results.json rag_p2_arxiv*.db definitions_v3.py definitions_spec.md metric_registry.md`；
  - `python -I` 读 `p2r12_retrieval_raw.json`，独立 RRF 重算 `EN_RRF_B100`，算候选集/文本/对哈希，k=61 与插入序 tie 负控；
  - `python -I` + `definitions_v3.N` + SQLite `mode=ro` 复算 gold 48/48、1-based 0/48、heading+text 差异、基臂全部指标、数据边界与 LODO 规模；
  - Python 3.11 + `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`：`AutoTokenizer.from_pretrained('models/bge-reranker-base', local_files_only=True)` 统计全部 24×100 pairs / 全 corpus / 旧 DB；`CrossEncoder(..., device='cuda', local_files_only=True)` 对**合成非 bank 文本**做加载 smoke、重复/置换/截断/常数 tie 演示与吞吐估计；
  - `python -I` 静态阅读 `eval_p2r13_rerank.py`/`eval_p2r13_metrics.py`（`ast.parse` 通过，152/324 行），**没有执行两个脚本**（执行会打 bank 候选/写 `p2r13_*`）。
- 未运行：P2R-12/P2R-5 脚本（`eval_p2r12_retrieval.py:187` 会覆盖 `p2r12_retrieval_raw.json`；`eval_p2r5_crosslingual.py:160` 会覆盖旧结果）；P2R-10 bank 的任何检索/rerank 打分。

## 2. 资产哈希快照（21:18）

### 2.1 P2R-13 文件

| 文件 | sha256 | 备注 |
|---|---|---|
| `p2r13_prereg.md` | `3837571519792cebba7f0b0a57d8475b3170ee5018c835eb2f6d8bbc1dbbe7d7` | 21:12:25，10311 B；**审计后若修改需重核** |
| `p2r13_proposal.md` | `b3eb472d318b8241f025f63d1c2d9d1a78e27b7c02a2392711110c3d9a78cbfc` | 21:02:15，6833 B；仍含 ZH secondary（`:10,16`） |
| `advisor_reply_p2r13.md` | `f50073eca63a460f18bbfaecac5407d5078d754bbba8e809da3838bba23fe8ea` | 4470 B |
| `advisor_prompt_p2r13.md` | `c00436d94a8fdc5c82b58b5f2861a611e1754b98d3061d71dd5800e6a40ee105` | 1763 B |
| `eval_p2r13_rerank.py` | `1ef26a2efbdfb282c6af94532124de9661acb8294b27bfbcc65e7979bff939fe` | 21:12:41，8933 B，152 行 |
| `eval_p2r13_metrics.py` | `6cc63693dba2e77b17b7adc45a8e04c623f85f198203b5adef7242640142467f` | 21:17:06，22703 B，324 行 |
| `p2r13_rerank_raw.json` | **21:20 仍未落盘**（`p2r13_rerank_run.log` 21:19:21 已开始增长） | 运行中；见页首「运行状态补记」 |

### 2.2 只读资产（与 manifest/已知值一致）

| 文件 | sha256 | 备注 |
|---|---|---|
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | 38401 B |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | 39663 B |
| `p2r11_queries_en.json` | `899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a` | 9588 B |
| `p2r11_audit_results.json` | `bb210b55fc917068b8ed3035247e2096e9a148896a44916ae6aba80547ecd547` | 3867 B |
| `p2r11_retrieval_raw.json` | `0189e5033ece601dd5e13439c6f4cfc94f28b267de88f07330db3481c243f3ad` | 349795 B |
| `p2r11_retrieval_results.json` | `6eede2ee4fd831a9aef5c39338c3a914e8cb38ffcf6947203ed08d12553e6408` | 143694 B |
| `p2r12_retrieval_raw.json` | `7919b0d2b4a04e7957901cec5098724e85d976f22c5f58717d313fbab86dd61b` | 226061 B；**P2R-13 候选池来源** |
| `p2r12_retrieval_results.json` | `4790823b5ba70ea8846796e61666ad57e2257dd7a0e37f8d126af10ba068a765` | 88049 B |
| `p2r12_prereg.md` | `b16e5410ea71eea90a1029a267208ee08d69203cbcc3dc94caf437fc41bf114c` | 16037 B |
| `p2r12_report.md` | `b905e43e30e45ce7bd5a8691d52e872e0f6ba10f0ade6bfc12ad76376e4f99ae` | 11770 B；21:11 订正（+8.33pp→+4.17pp，`:4`）；raw/results 未变 |
| `p2r5_retrieval_results.json` | `1142d8447d6e7c4ca885bc5f90f8e5064ca4b04e3f66d47217a9fd6255cddac6` | 166512 B |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | 1241 chunks（id 1..1241；0-based cid=id−1） |
| `rag_p2_arxiv_bge.db` | `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e` | 旧 DB，1524 chunks |
| `definitions_v3.py` | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | 2174 B |
| `definitions_spec.md` | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` | 20963 B |
| `metric_registry.md` | `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4` | 7759 B |
| `p2r5_queries_en.json` | `8a25d7a4965cc5d57d9c5e90c48725a4d4371a66b5ec71b7f6bba625c5347e64` | 7479 B（旧翻译，RPxx） |
| `p2r3_final24.json` | `950302e8dace6048312ac2eebb53119239b72b08b1937589fd5075f03bea7b46` | 38057 B（旧 panel） |

### 2.3 Reranker 资产（`models/bge-reranker-base`，revision `2cfc18c9415c912f9d8155881c133215df768a70`）

| 文件 | 本地 sha256 | 与 HF tree 一致性 |
|---|---|---|
| `config.json` | `289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708` | git blob `ff248a5f…` 一致（799 B） |
| `model.safetensors` | `ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd` | `lfs_sha256` 一致（1,112,206,140 B） |
| `tokenizer.json` | `9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e` | `lfs_sha256` 一致（17,098,107 B） |
| `tokenizer_config.json` | `a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b` | git blob `05921467…` 一致（443 B） |
| `special_tokens_map.json` | `d5469a60db23249c7f8945013d78df30b44b6bf686c6bb4740f4223f77b1b535` | git blob `68171d1f…` 一致（279 B）；**prereg/脚本未列** |
| `README.md` | `b4223c8c1e95538f8c79168afc501f8b2da06c63221f013b79b28af78b59366d` | git blob `0b2caedc…` 一致（34111 B） |
| `.cache/.../trees/2cfc18c9….json` | `1699a7ec438b9e5beb944671b7546b1fb16cac95af3532ffe7fa4b3265ce0e82` | 2125 B |
| `.cache/.../download/*.metadata` | 第二行与本地文件 sha1（小文件）/sha256（LFS）一致 | 证实 revision |

- 本地目录缺少 tree 中的 `.gitattributes`、`onnx/model.onnx`、`pytorch_model.bin`、`sentencepiece.bpe.model`；**不影响** CrossEncoder/`tokenizer.json`（fast tokenizer）加载；不要改用需 `sentencepiece.bpe.model` 的慢 tokenizer。
- `config.json`：`architectures=["XLMRobertaForSequenceClassification"]`、`model_type=xlm-roberta`、`num_hidden_layers=12`、`hidden_size=768`、`max_position_embeddings=514`、`id2label={"0":"LABEL_0"}`、`torch_dtype=float32`。
- safetensors header：203 tensors，dtype `F32`（+位置 `I64`），`classifier.out_proj.weight` shape `[1,768]`、`classifier.dense.weight [768,768]` → 单 logit 分类头；实测参数 **278,044,417（278.04M）**，全部 `torch.float32`。

## 3. 审计点 1：候选池（`p2r12_retrieval_raw.json`）

### 3.1 结构核对（实测）

- 24 queries（`HQ01,HQ02,HQ03,HQ04,HQ06,HQ07,HQ09,HQ10,HQ11,HQ12,HQ13,HQ14,HQ15,HQ16,HQ17,HQ18,HQ19,HQ20,HQ21,HQ22,HQ24,HQ25,HQ26,HQ27`）。
- `EN_RRF_B100`：24/24 长度=100、unique=100、全部 int 且 `0<=id<=1240`；所有 id 均可映射到 ext DB 行 `id=cid+1`。`ZH_RRF_B100` 同样 24×100 合法（只读核对；本轮不用）。
- `EN_RRF_B100 != ZH_RRF_B100`：24/24；`dense_en_top100 != dense_zh_top100`：24/24；`raw.preflight.en_eq_zh_dense=[]`、`en_eq_zh_rrf=[]`。
- `query_en` 与 `p2r11_queries_en.json` 的 `text_en`：**24/24 逐字一致**（审计独立核对）。
- **独立 RRF 重算**：用 raw 的 `dense_en_top100` + `bm25_top100`，k=60、depth=100、tie `(-score, chunk_id)`：与 raw `EN_RRF_B100` **24/24 逐位一致**。负控：k=61 → **14/24** query 列表改变；用插入序（无 chunk_id tie）→ **24/24** 列表改变、**6/24** top5 改变（HQ09/HQ15/HQ18/HQ20/HQ26/HQ27）→ 说明该重算非恒真，tie-break 必须写死。
- **P2R-12 EN 基臂复算（raw+gold）**：all@5 **6/24**、all@10 **16/24**、any@5 **20/24**、doc_represented@5 **18/24**、unit_recall micro/macro@5 **54.17%**、candidate_all@100 **24/24**、candidate recall micro/macro **100%**、doc_coverage@100 **24/24**、top5_unique_docs 均值 **2.25**、repeat_slot_rate 均值 **0.55**、gold_acceptable_slots 均值 **1.0833**、non_gold_doc_slots 均值 **0.5417**、`unit_first_rank@top50` None **1**、`@top100` None **0** —— 与 `p2r12_retrieval_results.json.arm_summaries.EN_RRF_B100` 全项一致。
- 48/48 acceptable chunks 均在各自 query 的 EN top100 内（`@top100` None=0）；A/B acceptable chunk 交集 query 数 0；故重排理论上最多把 all@5 从 6/24 推到 24/24（headroom 18），但只能改顺序。

### 3.2 派生哈希（建议写入 manifest/prereg）

| 对象 | sha256 |
|---|---|
| `EN_RRF_B100` 24×100 ID 列表（`pid:c1,c2,...` 换行） | `8704a24b78654eee31ad7f6b70b3e10c2da64f421e92788580171713628a51a1` |
| EN 基臂 top5（24×5） | `90069b0f9dcb246a24b86ef74eecd0b7b5fdfd373cafa204b75327408416e548` |
| EN pool 并集 935 chunks 的 `cid\tbody_text` | `a200a3438105a34ff3cc14a63a345c01c4ccbcce1e28b1788194c5e20b9f991a` |
| EN pool 全部 2400 对 `(query_en, body_text)` 的 pair-text | `d0af9d8b2fc6918ff28175a2cf8c0a7f927890952808cf4685a5301e405ae10e` |
| `ZH_RRF_B100` 24×100 ID 列表（仅核对） | `cc6e54835e0762a71b876c7b6aa81fc8ea71ee9f95ed08e1a767edf4c8ae2e63` |

- 统计：EN pool 并集 **935** unique chunks；ZH pool 并集 913。候选 ID 0-based = SQLite `chunks.id − 1`；`query_en` 以 raw 中 `per_query[*].query_en` 为准（与 qen 文件一致）。**脚本应断言 `qen[p] == raw12.per_query[p].query_en`（24/24）并记录 0-based 映射与上述哈希**（当前 `eval_p2r13_rerank.py:33` 只断言 pid 顺序，未断言 qen==raw query_en）。

### 3.3 EN-only / 删 ZH 对称 secondary 是否已写明

- **prereg：是**。`p2r13_prereg.md:14`「不做 ZH rerank 臂（按 advisor Q1：删 ZH 对称 secondary…）」；`:16` family registry「无 ZH rerank 臂」；`:21`「ZH 池只只读核对不进入本轮」。与 `advisor_reply_p2r13.md:21` 一致。
- **proposal：否（陈旧）**。`p2r13_proposal.md:10` 仍写「Secondary：ZH_RRF_rerank_B100 − ZH_RRF_B100…（若保留则作为独立 secondary family，全报…）」；`:16` 仍写「EN_RRF_B100/ZH_RRF_B100 top100 与 P2R-12 raw 逐位一致」。**必须更新 proposal 或在 manifest 标明 prereg 取代 proposal**，否则「是否删 ZH」在资产层面歧义。
- 脚本只读/只重排 EN pool（`eval_p2r13_rerank.py:48,97`），未触碰 ZH；与 prereg 一致。

### 3.4 `candidate_all@100` 恒等断言怎么写（建议）

```python
# 每个 query p（base 来自 raw12，rerank 来自 raw13）
base = raw12['per_query'][p]['EN_RRF_B100']
rr   = raw13['per_query'][p]['rerank_top100']
assert len(base) == 100 and len(set(base)) == 100 == len(rr) == len(set(rr))
assert all(0 <= c <= 1240 for c in rr)
assert set(rr) == set(base)                       # 强集合恒等：任何 drop/add/replace 都红
assert rr == order_by_score(base, scores_aligned_to_base)  # 排序键 (-float(score), int(cid))
assert per[p]['rerank_top5'] == rr[:5] and per[p]['rerank_top10'] == rr[:10] and per[p]['rerank_top50'] == rr[:50]
for p in PIDS:
    assert candidate_all(rr, p) == candidate_all(base, p) == 1   # 逻辑推论；标 invariant guard
# 负控（机制自证，必须让检查真的红）：
#  replace: rr2=rr[:-1]+[非池内id] → len=100、unique=100，但 set!=base → set 断言红
#  dup:     rr2=rr[:-1]+[rr[0]]    → unique=99 → 红
#  drop:    rr2=rr[:-1]            → len=99 → 红
# 注意：仅查 len/unique 的检查对 replace 会漏（实测 len=100/unique=100 均通过）→ 必须查 set。
```
- `candidate_all@100`、`candidate_unit_recall@100`、`doc_coverage@100` 都只是候选**集合**的函数；一旦 `set(rr)==set(base)`，它们在 24/24 上恒等是**数学推论**。报告只能标「permutation invariant / guard」，**不得**作为 rerank 增益或结果计数（与 prereg §4、advisor Q1 一致）。
- 当前 `eval_p2r13_metrics.py:39` 有 set 断言；`:273-276` 逐 query 比对 candidate_all/cov/doc_coverage 并 `assert inv`，但输出只写 `candidate_invariance: True` 与硬编码 `permutation_ok: True`（`:311`）；建议记录 `permutation_set_equal_n=24`、`candidate_identity_n=24` 并删硬编码。

## 4. 审计点 2：Reranker 资产与实现

### 4.1 加载 smoke（合成文本，非 bank 候选；允许）

- `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`，Python 3.11.9；`CrossEncoder('models/bge-reranker-base', device='cuda', local_files_only=True)`：
  - 加载 **3.42 s**（Worker18 曾测 3.19 s）；设备 `cuda:0`；`num_labels=1`；`activation_fn = Sigmoid()`（ST 6.0.0 默认，`get_default_activation_fn()` 对 `num_labels==1` 返回 `nn.Sigmoid()`）；`max_seq_length=512`；tokenizer `model_max_length=512`（`XLMRobertaTokenizer`，`is_fast=True`，vocab 250002）；参数 dtype 全 `torch.float32`。
  - VRAM：加载前后 `mem_get_info` 6.94→5.85 GiB（占用 **1.09 GiB**）；总 8.0 GiB；检查时 GPU 另有 ~978 MiB / 4% 占用；加载后仍余 5.8 GiB。
  - 合成 relevant/irrelevant 4 对：scores `0.9996523 / 3.737e-05 / 0.3391586 / 3.740e-05`（float32，finite）；raw logits `7.9638 / -10.1945 / -0.6670 / -10.1938`；`sigmoid(raw)` 与默认输出逐位一致。
  - 另一组合成强相关 pairs：logits `3.46–8.53`（未达饱和区）；见 §4.3。
  - 重复相同 pair：两次 score 逐位相等（`sdup[0]==sdup[1]`）；同 8 对同序重复：`max|Δ|=0.0`（bitwise equal）；8 对置换重打分：`max|Δ|=0.0`、top1 不变。
  - 截断：合成 2011-token pair，`ce.preprocess([(q,long)], max_length=512)` 输出 `input_ids.shape=(1,512)`；`predict(max_length=512)` 输出有限分数；直接 tokenizer `truncation=False` 保留 2011 → 负控 >512 成立。
- **ST 6.0.0 行为核实（静态读源码）**：`CrossEncoder.predict` 签名含 `**kwargs`；`max_length` 经 `Transformer.preprocess` 的 `max_length_override = kwargs.get("max_length")` 写入 `modality_kwargs["text"]["max_length"]` 且 `truncation="longest_first"` → **`predict(..., max_length=512)` 真实生效**（不走 kwargs 丢弃）；不传 `max_length` 时也按 tokenizer `model_max_length=512` 截到 512（实测 shape 512）。`predict` 被 `@torch.inference_mode()` 装饰并 `self.to(device)`、`self.eval()`；**按输入字符长度排序组 batch**（`_input_length` 为字符串 `len` 之和，`argsort` 非稳定）。
- **激活/分数性质**：ST 默认输出是 sigmoid 后概率状分数，不是 cross-encoder 原始 logit；BGE README 明确「scores not bounded to a specific range / relative order matters / >0.5 不表示相似」（`models/bge-reranker-base/README.md:189,335`）。P2R-5 E 用的正是默认 sigmoid（`eval_p2r5_crosslingual.py:101,105`）。**不得把 rerank 分数当校准概率或阈值**；prereg 应写死「ST 6.0.0 默认 `nn.Sigmoid`（num_labels=1）」，若换库/默认行为改变即 Stop。

### 4.2 体量 / 显存 / 耗时 / 超时

- 模型文件 1,112,206,140 B（~1.06 GiB）；参数 278.04M；fp32 权重约 1.11 GB。
- 实测吞吐（合成、非 bank）：320 个短 pair（~5–60 token 文档）**0.66 s**；32 个 ~150-token 长 pair/批 **0.53 s/批**。实际候选 pair 中位 144、max 206 token → 单 pass 约 75 批，**粗估 25–40 s/pass**（2 pass ≈ 1–1.5 min；不含加载 3.4 s）。这是**估算，不是 bank 实测**，标「未核（对 bank）」。
- 建议超时 ≥10 min；OOM 即 Stop，不改 batch/精度/device；运行前记录 `torch.cuda.mem_get_info()`；**同一时间不要并发其他 GPU 作业**（本机 8 GB，当前已有 ~1 GB 占用）。
- 无 `modules.json` 仍可被 ST 6.0.0 作为 transformer CrossEncoder 本地加载（smoke 成功）。

### 4.3 分数饱和 / tie 风险（实测 float32 sigmoid）

- `torch.sigmoid(float32)`：logit 从 **~14.0** 起开始落在同一 float32 值（如 14.0 vs 14.05、16.0 vs 16.1 映射相同）；**logit ≥ 16.64 → 恰为 `1.0`**（16.6→0.99999988）；负侧 -16.6→6.18e-8（不会到 0，但分辨率下降）。
- 合成强相关 logits 仅 3.46–8.53（未饱和）；但 bank 候选是真实相关段落，**未核**是否有 ≥14/≥16.64 的 logit；若有多个 ≥16.64，sigmoid 全为 1.0，排序将只由 chunk_id tie-break 决定（可能偏离 raw logit 顺序）。
- 要求：`eval_p2r13_rerank.py` 记录 `n_score==1.0`、`n_score==0.0`、并列组数/最大组大小、分数 min/max、top5/10/50 边界最小间隔；若 tie 跨过 top5 边界，报告 tie-break 影响（哪些名次由 chunk_id 决定）。因 P2R-5 E 也是 sigmoid，**不要事后改 activation**；若要改 Identity（raw logit）必须作为新的预注册偏离并在打分前写死（且注明与 P2R-5 E 的差异仅在饱和/舍入并列）。
- 目前 `eval_p2r13_rerank.py:117` 只记 `n_distinct_scores` 与 `n_score_ties_equal_value=100-len(set)`（重复计数，不是 tie group 数），且未记 `n_score==1.0`；`:141` 用已弃用 `default_activation_function`（返回 `Sigmoid()`，可用但建议 `type(ce.activation_fn).__name__`）。

### 4.4 与 P2R-5 E 的差异（不能称同一实验/复现）

| 项 | P2R-5 E（`eval_p2r5_crosslingual.py:100-107`） | P2R-13 |
|---|---|---|
| 候选池/深度 | 旧 DB 上 RRF **B=50**（dense top50 + BM25 top50），重排 **top50** | P2R-12 `EN_RRF_B100` **top100**（来自新 ext DB） |
| 语料 | 旧 `rag_p2_arxiv_bge.db` **1524 chunks**（sha `96d6a115…`） | 新 `rag_p2_arxiv_ext_bge_b.db` **1241 chunks**（sha `eb31ae65…`） |
| 查询/panel | 旧 `p2r3_final24.json`（RPxx）+ 旧 `p2r5_queries_en.json`（sha `8a25d7a4…`） | P2R-10 bank（24 HQxx）+ `p2r11_queries_en.json`（sha `899fee5b…`） |
| 输入 | `(query_en, chunks[c]['text'])` body text，无 heading | 同（body text，无 heading） |
| 模型/长度/batch/tie | `CrossEncoder(path, device)` 默认 activation；`predict(batch_size=32, max_length=512)`；`(-score, chunk_id)`；无 offline env、无 `local_files_only`、无 hash 校验 | 同模型/输入/batch/长度/tie；强制 offline + `local_files_only` + hash/revision 校验 |
| 预检/护栏 | 无截断预检、无 permutation、无重复评分、无 protected/输出隔离 | prereg C01–C06 + 本审计清单 |
| 结果（仅历史背景） | xl_rerank all@5 **3/24**、all@10 41.67%、cand@50 19/24（xl_rrf all@5 4/24、all@10 37.5%、cand@50 19/24）→ E 的 all@5 未升（3 vs 4） | 未运行 |
- 结论：两实验在 DB、panel、翻译、候选深度上均不同；**不得称 P2R-13 复现/验证 P2R-5 E，也不得称与 P2R-5 E 同配置/一致**；P2R-5 E 的 3/24 不能用于预测 P2R-13 或写「rerank 有效」。

## 5. 审计点 3：截断预检（实测，仅 tokenizer，无 bank 打分）

### 5.1 模板与公式核实

- tokenizer：`AutoTokenizer.from_pretrained('models/bge-reranker-base', local_files_only=True)` → `XLMRobertaTokenizer`（fast，`is_fast=True`），`model_max_length=512`，cls `<s>`=0、sep/eos `</s>`=2。
- 配对模板实测：`tokenizer('alpha','beta')` → `[0, 144, 14612, 2, 2, 51703, 2]` = `<s> α </s></s> β </s>`；非空 pair 长度 = `q(add_special)+c(add_special)` = `raw_q + raw_c + 4`（4 个 special tokens）。空字符串 pair 会被 fast tokenizer 折叠为 `[0,2]`，不要用空串做长度公式校验。
- 与 P2R-5 E / `ce.predict` 一致：`CrossEncoder` 使用同一 tokenizer 的 pair 模板，`max_length=512`、`truncation="longest_first"`。

### 5.2 实际 24×100 EN 候选对（2400 对，`truncation=False`）

| 对象 | min | med | p95 | max | >512 数 |
|---|---:|---:|---:|---:|---:|
| EN 2400 对（query_en + body） | **32** | **144** | **166** | **206** | **0** |
| query_en 长度（24） | 24 | 32 | — | 49 | 0 |
| chunk body 长度（935 个，含 special） | 6 | 112 | — | 170 | 0 ≥ |
| ZH_RRF_B100 2400 对（只读核对，本轮不用） | 32 | 144 | 166 | 206 | 0 |

- 逐 query max：**154–206**；`unique_chunks=935`，`unique_chunks_gt512=0`。
- **C03 缺口**：`eval_p2r13_rerank.py:64-74` 只算 `n_gt512` 与 per-query max，**没有算 `unique_chunks_gt512`（prereg `:23` 明确要求）**；需补 `unique_chunks`、`unique_chunks_gt512`，并补 min/med/p95/逐 query max 的落盘（现有 tstats 有 min/med/p95/max/per_query，只缺 unique 项）。

### 5.3 全 corpus 上界与负控

| 语料/文本 | 查询集 | n_chunks | pair max | n>512 | unique>512 |
|---|---|---:|---:|---:|---:|
| 新 ext DB，body | P2R-11 24 query_en | 1241 | **219** | 0 | 0 |
| 新 ext DB，heading+text | 同上 | 1241 | 238 | 0 | 0 |
| 新 ext DB，body | P2R-11 24 query_zh | 1241 | 212 | 0 | 0 |
| 旧 DB，body | P2R-11 24 query_en | 1524 | 216 | 0 | 0 |
| 旧 DB，heading+text | 同上 | 1524 | 240 | 0 | 0 |
- 与 Worker18 结论方向一致（其新 DB body 上界 219；旧 DB 用 P2R-5 旧 queries 为 208；本审计旧 DB 用 P2R-11 queries 得 216，差异来自 query 集）。
- 合成 >512 负控：`'evidence'*900`（或 `'alpha beta gamma delta'*400`）与 query 配对，`truncation=False` 实测 **2011 token（>512）**；`truncation=True/max_length=512` 时 `preprocess` 为 `(1,512)`。→ 负控能红，测量不是恒 0。
- 预计实际运行 `n_gt512=0`，但**必须由 `eval_p2r13_rerank.py` 实跑打印并落盘**；>0 即 Stop。注意 tokenizer 对 >512 的 `truncation=False` 会打印 "Token indices sequence length is longer than..." 警告，属预期，不应被当成错误或触发自动截断。
- 边界：rerank 只看 body text（无 heading），而检索 chunk 是 `heading+"\n"+text`；这是预注册固定的输入配方（与 P2R-5 E 一致），不是 bug；报告应作为边界披露（reranker 看不到 heading）。

## 6. 审计点 4：预检/负控逐项核对与恒真/空式风险

| 检查 | prereg/脚本现状 | 本审计实测/判定 | 恒真/空式风险 | 必须补的负控/改法 |
|---|---|---|---|---|
| C01 候选池非自比 | `eval_p2r13_rerank.py:46-53` 独立 RRF 重算；`:50` `cand == ...[:100]` | **PASS**：独立重算 24/24；基臂 6/16/24 等复算一致（§3.1） | `:50` 是恒真（cand 就是该切片）；缺 RRF 负控 | 删 `:50`；加 k=61（14/24 变）、插入序 tie（24/24 变、top5 6/24）负控；记录派生哈希（§3.2）；断言 `qen[p]==raw.query_en` |
| 保护旧文件 | `eval_p2r13_rerank.py:15` PROTECTED 9 项；`:17-22` 断言 5 个 sha；`:129-130` 前后比对 | **部分**：raw12/bank/gold/qen/ext DB 有断言；`p2r12_retrieval_results.json` 仅前后比、无期望 sha 断言；缺 audit_results/p2r5 results/old DB/definitions_spec/metric_registry/p2r12_prereg/report | 只查 before/after 抓不到「运行前已被改」；缺项不受保护 | 扩 PROTECTED 至完整只读集；逐项断言期望 sha（含 results `4790823b…`、audit `bb210b55…`、old DB `96d6a115…`、spec/registry、prereg hash）；写 manifest |
| C02 模型 hash/离线/加载 | `:4-5` 强制离线；`:23-26` 断言 4 个 sha；`:57` 加载；`:138` revision 字符串 | **PASS（加载）**：离线 CUDA 3.42 s；4 文件 hash 与 tree 一致；**缺 `special_tokens_map.json`**（`d5469a60…`）、未验 tree/revision 文件、meta 缺库版本/GPU/dtype/tf32/seed | revision 字符串手写=未核；不验 dtype 则环境漂移不可见 | 加 special_tokens_map hash、tree `1699a7ec…`/lfs_sha 核对；断言 `ce.max_seq_length==512`、`num_labels==1`、参 dtype float32；记录 Python/torch/transformers/ST/tokenizers/numpy、GPU 名、CUDA、allow_tf32/precision/seed；加载失败/OOM Stop |
| C03 截断 | `:61-80`；`pair_tokens` 用 `truncation=False, add_special_tokens=True`；`:76-78` 合成负控 | **PASS（实测）**：2400 对 max 206、0>512（§5）；**缺 `unique_chunks_gt512`**；未记录模板/special token 计数 | 若只抄 corpus 上界 219 而不实际量 2400 对 → 空式；script 实际量了，OK | 加 `unique_chunks`/`unique_chunks_gt512`、min/med/p95、模板串与 special token 数；记录 body only；打印后才可打分 |
| C04 permutation / candidate 恒等 | `eval_p2r13_rerank.py:112` set/len 断言；`eval_p2r13_metrics.py:39` set 断言、`:273-276` 逐 query 恒等、`:311` 硬编码 `permutation_ok: True` | **部分**：set 断言存在；缺负控；缺 full-list 排序校验；candidate 恒等是集合相等推论 | 排序代码天然 permutation → 断言恒真；`candidate_all` 恒等空式；`:311` 硬编码 | 加 replace/dup/drop 负控（§3.4；实测 replace 时 len/unique 均通过、只有 set 红）；断言 `rr==order_by_score(base,scores)`；记录 set_equal_n=24、identity_n=24；标 invariant guard 非 outcome |
| C05 重复评分/确定性 | prereg `:25` 要求全流程两次、打乱、max diff、NaN/Inf、top5；`eval_p2r13_rerank.py:96-121` 原序 + `sorted(cands)`；容差 1e-4 | **不完整**：无**同序重复**；`sorted(cands)` 是确定性重排而非「打乱」；只比 top5，未报 full-list rank 变化；未记 `n_score==1.0`/tie group；NaN/Inf 有（`:88`） | 若 top5 恒不变可能因分数全并列；容差未实测对 bank | 加同序 pass（期望 bitwise 0）；加固定 seed 真 shuffle（记录 seed）；报 full-list 位置变化/最大名次移动；记 `n_score==1.0`、tie group、边界 min gap；Δ 超 1e-4 或 top5 变 → Stop（不得重试调参）；说明字符长度并列导致 batch padding 变化（实测随机置换 22/24 query、1173/2400 对；反转 23/24、974 对），故换序不可能要求 bitwise 0；若 top5 因近并列（≤噪声）翻转，按预注册 Stop 并如实报告，不得放宽 |
| 常数分数 tie 负控 | `eval_p2r13_rerank.py:123-127` | **空式（FAIL）**：`:126` 输入 `const_cands`（原序），`:127` 输入 `sorted(const_cands)`（已升序）→ 即使漏掉 chunk_id tie，`sorted(zip, key=-score)` 也返回升序（实测 good==bad 为 True） | 负控对错误实现恒绿 | 用**乱序/逆序**输入做常数分数（0.0 与 1.0 两档）测试：正确 `(-score,cid)` 得升序；bad key `(-score)` 得输入序（与前不同）→ 必须断言 bad!=good；再测混合 tie 组（如 scores [1,1,.5,.5]  shuffled）|
| NaN/Inf | `:88` `math.isfinite` | 有；负控缺 | 若只断言不注入坏值，无法证明会红 | selfcheck 注入 NaN/Inf（给定合成数组）必红；记录 global nonfinite 计数 |
| Gold 48/48 | prereg `:26` 要求；rerank 脚本不验；metrics `:311` 硬编码 `gold_48_48: True` | 本审计复算 **48/48**；1-based **0/48**；heading+text 仅 HQ09-B 多 903；每 unit acceptable 恰 1 | 硬编码 True 恒真；只比 gold 文件自身也恒真 | 由 selfcheck/metrics 从 ext DB + `definitions_v3.N` 独立重算 48/48；记录 1-based 0/48、heading+text 差异；注入错 unit/1-based 样本必红 |
| Bootstrap/seed | prereg `:26`；script 未做（待 selfcheck） | 待验；`eval_p2r13_metrics.py:89,104` 固定 B=5000/seed=20261241 | 同 seed 同实现自比恒真；全零时 CI [0,0] 空式 | 合成非零向量同 seed 一致/换 seed 变化；真实全零标 `all_zero`（不要写无差异/等效）；记录 `frac_positive` 非后验 |
| 报告标签/禁词扫描 | prereg `:26`；脚本未做 | 待验；p2r12 的 scanner 仅测 good_text，未扫报告 | 报告必有「不能说的话」段落，若全篇扫「显著/提升」会恒红；若只扫自写样例会恒绿 | 明确扫描范围（例如结果/claim JSON 字段，或报告正文排除禁语章节）；注入坏样本必红；缺 `confirmatory_supported=0`、`mcnemar_p=null`、`same_bank_exploration_index=3` 必红 |
| Registry 完整性 | prereg `:26`；脚本未做 | 待验 | 只查「有 contrast」不查「多臂」会漏 | selfcheck：允许的 contrast 集 = {`F1_P2R13_primary`}；F0 为只读引用不重算；出现 ZH/额外臂/缺 F1 必红；base/sensitivity 键齐全 |
| Base 复现 | prereg `:21` 要求 all@5/all@10/candidate_all 等；`eval_p2r13_metrics.py:263-271` 只比 5 项（all5/all10/candidate_all/any5/doc_rep5） | 本审计 13 项全部复算一致（§3.1）；metrics 只比 5 项 | 若只比 5 项，其余基臂数值漂移看不到 | 扩到全部 summary 字段（micro/macro/any/doc_rep/candidate_all/recall/doc_coverage/top5_unique/repeat/gold_slots/non_gold/ufr_none）；断言 raw12/res12 sha |

**其它恒真/空式提醒**：
- `eval_p2r13_rerank.py:113` `assert r1[:50] == r1[:50] and all(r1[i]==r1[:100][i] ...)` **恒真**；`:50`、`:126-127` 已列；`eval_p2r13_metrics.py:311-313` 硬编码 check。
- 「truncation=0」必须来自实际 2400 对 `truncation=False` 实测（本审计已做；运行仍要重做）。
- 「all@5 6/24 基线与 P2R-12 一致」是**复用基臂**（base 已可见，`blind_to_trigger_evidence=false`），不是独立复现/新证据。
- 若 rerank 输出与 base 全同（e.g. 全 tie 按 chunk_id 恢复原序）：Δ=0、tie=24、b=c=0、churn=0、bootstrap CI [0,0]（all_zero）、LODO [0,0]、effective_clusters=0 → 如实标「空式/无 discordant」，不得写无差异/非劣/等效。

## 7. 审计点 5：统计、标签与敏感性

### 7.1 标签与唯一 primary

- `p2r13_prereg.md:6-10` 已写：`design_label=same_bank_exploratory_followup`、`same_bank_exploration_index=3`（P2R-11→12→13）、`blind_to_trigger_evidence=false`、`prior_same_bank_families=[P2R-11,P2R-12]`、`selection_policy=fixed_single_primary_all_pregistered_reported`、`design_origin=post_hoc_after_p2r12_and_p2r11_results`、`researcher_df=unaccounted_post_hoc_design_selection`、`p2r11_baseline_reused=true`、`p2r12_baseline_reused=true`、`inference_status=exploratory_only`、`mcnemar_p=null`、`mcnemar_reason=not_computed_by_design`、`confirmatory_supported=0`。**PASS**。
- 唯一 primary：`F1_P2R13_primary`（`:14,16`），无 ZH 臂；`F0_P2R11/F0_P2R12` 只读并列；`B0` base 复现/描述；`S` 敏感性 post-hoc。需给 registry 补 role 列并说明 F0 不重算/不进推断（`:16` 现只有 ID 列表）。
- 全部 secondary 仅描述、全报、不选 best、不改 role/阈值（`:30,33`）；与 advisor `:21,25` 一致。
- 报告页眉/JSON 必须带上述标签；`eval_p2r13_metrics.py:279-301` 已带大部分；`eval_p2r13_rerank.py:132-143` meta 只带 subset（缺 index/blind/prior/p2r11-12 reused/mcnemar/inference/author/human）→ 建议补齐或由 metrics 统一；加 `prereg_sha256`。
- **无 p**：metrics `:172` 每 contrast `mcnemar_p=None, reason=not_computed_by_design`；报告禁写 p/显著/趋势/边际/接近显著/非劣/等效/无差异/不显著。注：`metric_registry.md:39` 要求 paired comparison 带 `mcnemar_p_descriptive_unclustered`，P2R-11/12 已用 null+reason 的先例；P2R-13 沿用并在 meta 说明，不另外补 p。

### 7.2 数据边界与依赖（独立复算）

| 项 | 复算值 | 状态 |
|---|---|---|
| queries / units | 24 / 48（每 query 恰 2，label A、B；每 unit acceptable 恰 1） | PASS |
| unique docs / slots | 43 / 48；复用≥2 的 docs 5（max 2，38 single） | PASS |
| A/B endpoint unique | A 22、B 24、overlap 3 | PASS（来自 gold/results；与 P2R-12 meta 一致） |
| shared docs | 5：`2506.23611, 2507.05248, 2509.13211, 2502.19982, 2510.00705`；10 queries（HQ07,HQ10,HQ14,HQ15,HQ16,HQ17,HQ20,HQ21,HQ22,HQ26） | PASS |
| shared acceptable chunks | 4：23（HQ07-A/HQ15-B）、664（HQ10-A/HQ21-B）、859（HQ14-A/HQ22-B）、562（HQ17-A/HQ26-A）；8 queries（HQ07,HQ10,HQ14,HQ15,HQ17,HQ21,HQ22,HQ26） | PASS |
| distinct acceptable chunks | 44；A/B acceptable overlap query 0 | PASS |
| topics | 13：sizes 4,4,3,2,2,2,1×7（7 singleton） | PASS |
| doc-connected components | 19 | PASS（P2R-12 meta/gold；本审计未重跑 Union-Find，标未核但 consistent） |
| HQ10/HQ21 | 同 doc 2507.05248、同 chunk 664、同 topic 12、near_dup flag；quote N-LCS=30 | flag PASS；LCS=30 本审计**未重算**（来自 P2R-11） |
| nearest-old | touch≥.85 **18**、both≥.85 **10**、touch≥.90 **2**（HQ24,HQ27）、touch≥.80 **24**、both≥.80 **22**（not both = HQ07,HQ15） | PASS |
| LODO 规模 | doc 43 个：n_rem=22（5 docs）/23（38 docs）；topic 13 个：n_rem=20..23 | PASS |

### 7.3 敏感性可执行性

| 敏感性 | n | 可执行 | 备注 |
|---|---:|---|---|
| exclude shared-doc queries | 14（去掉 10） | 是 | P2R-12 同集 |
| exclude shared-chunk queries | 16（去掉 8） | 是 | |
| leave-one-shared-doc-out（5） | 各 22 | 是 | 逐 doc 报 b/c/tie/Δ |
| leave-one-shared-chunk-pair-out（4） | 各 22 | 是 | 4 对已在 metrics `:240` 写死（需从 gold 派生或断言相等） |
| drop HQ10 / drop HQ21 / drop both | 23 / 23 / 22 | 是 | **prereg `:32` 有笔误 `QH21`**，须改 HQ21 |
| touch≥.85 层 / not touch≥.85 | 18 / 6 | 是 | 小层仅描述 |
| both≥.85 / not both≥.85 | 10 / 14 | 是 | |
| touch≥.90 / not touch≥.90 | 2 / 22 | 是 | n=2 只描述（HQ24,HQ27） |
| exclude touch≥.85 / both≥.85 / touch≥.90 | 6 / 14 / 22 | 是 | |
| exclude both≥.80 | 2 | 是 | 仅 HQ07,HQ15 |
| exclude touch≥.80 | **0** | 是（报不可评估） | **空式**，不得当 0 效应 |
| per-topic 13 行 | 13 | 是 | 7 singleton 单列，不作 topic 推断 |
| query bootstrap / pigeonhole / node / topic cluster | 24/43/43/13 | 是 | B=5000、seed=20261241；公式与字段见 `eval_p2r13_metrics.py:104-133,173-196` |
| LODO doc 43 / topic 13 | 43 / 13 | 是 | 范围不是 CI/p；报 n_rem/sign_flip/hit_zero |
| effective_clusters | 按新 discordant 重算 | 是 | 不得继承 P2R-12 的 3；<10 与 ≥10 都仍 exploratory_only |
- 所有敏感性可仅从 frozen gold/bank + `p2r13_rerank_raw.json`（base/rerank top100 与分数）计算，无需再打分；全部标 post-hoc/exploratory，不得替代 primary。
- **当前 metrics 脚本只算敏感性 all@5**（`:248-251` `contrast_all5`）；prereg `:31-32` 要求敏感性全报；建议补 all@10 contrast 与 arm 计数（per-topic 已有 all@10）。
- 每个 sensitivity 应带 `tags`（posthoc_exploratory）与 `n`；空层明确 `evaluable=false`（`:230` 已实现）。

### 7.4 指标口径问题

- **P0：`all_required_units@5;rerankB=100` 非规范**（prereg `:29`；metrics `:42,291`）。`definitions_v3.metric_id()` 与 `metric_registry.md` 只定义 `;B`（候选深度）；rerank 臂候选池深度仍是 B=100。正确写法：两臂同一 canonical metric `all_required_units@5;B=100`，用 `arm=EN_RRF_rerank_B100`、`ref=EN_RRF_B100` 区分；如要标 rerank 来源，用 `candidate_pool_label="B=100+rerank"` 或 `pool_provenance` 元数据，**不要替换 `;B=100`**。否则 (a) 违反 frozen definitions/registry，(b) 两臂 metric id 不同无法配对，(c) 解析器按 `;B=` 取数会漏。
- 所有 secondary 指标应带 `;B=100`（或明确 pool 字段）：`all_required_units@10;B=100`、`unit_recall_micro@5;B=100`、`unit_recall_macro@5;B=100`、`any_unit@5;B=100`、`doc_represented@5;B=100`、`candidate_all_units@100;B=100`、`candidate_unit_recall_micro/macro@100;B=100`、`doc_coverage@100;B=100`、`unit_first_rank@top50;B=100`、`unit_first_rank@top100;B=100`、`top5_unique_docs`、`repeat_slot_rate`、`gold_acceptable_slots`、`non_gold_doc_slots`。`eval_p2r13_metrics.py` summary 用无 B 的短名（P2R-12 同样），报告/JSON 需显式 B。
- 顺序敏感 vs 不变量：不变量 = `candidate_all@100`、`candidate_unit_recall@100`、`doc_coverage@100`（集合函数，恒等）；顺序敏感 = all@5/all@10、unit recall@5、any@5、doc_represented@5、`unit_first_rank@top50/@top100`、top5_unique_docs、repeat_slot_rate、gold_acceptable_slots、non_gold_doc_slots、churn、unit rank changes。报告须分开呈现，不把不变量列进「rerank 结果」。
- `top5_set_churn = |set(rerank_top5)\set(base_top5)|`（0–5）、`top5_order_churn` = 逐位不同位置数（0–5）、`unit_rank_delta` = rerank rank − base rank（负=前移）；`eval_p2r13_metrics.py:213-226` 已实现；**`:218-219` 只用 `units_by_pid[p][0/1]['acceptable'][0]`**：本数据恰 order A,B 24/24 且 acceptable len=1/48（已核），当前结果等价；但应改为按 `u['label']` 与 min over acceptable 的稳健写法。
- `eval_p2r13_metrics.py:311-313` `checks` 硬编码 `gold_48_48/m_eq_2_all/micro_equals_macro/permutation_ok = True`；`gold_48_48` 在该脚本**从未验证**；必须由 selfcheck/metrics 真实计算并落盘（见 §6）。

## 8. 审计点 6：阻止 prereg 冻结的缺陷与必须修改清单

### P0（冻结/打分前必须修）

1. **metric id**：`p2r13_prereg.md:29`、`eval_p2r13_metrics.py:42,291` 的 `;rerankB=100` 改为 canonical `all_required_units@5;B=100`（两臂同 metric，arm 名区分）；若保留 `rerankB` 仅作 provenance 标签，须定义且不得替代 `;B=100`。所有 secondary 补 `;B=100`。
2. **proposal/prereg 矛盾**：`p2r13_proposal.md:10,16` 仍写可选 ZH rerank secondary / ZH 池；prereg `:14,16` 已删。更新 proposal 或标记 superseded；manifest 记录两份 hash；冻结后不得再改。
3. **C03 缺项**：`eval_p2r13_rerank.py:64-74` 补 `unique_chunks`、`unique_chunks_gt512`（实测 0/935）、min/med/p95、模板/special tokens；>0 即 Stop；合成 >512 负控必须记录（已有 `:76-78`）。
4. **常数 tie 负控空式**：`eval_p2r13_rerank.py:123-127` 必须对**乱序/逆序**输入做常数分数（0.0/1.0）tie-break 测试，并断言错误 key `(-score)`（无 chunk_id）会与正确结果不同；否则漏 tie-break 也恒绿（本审计已演示）。
5. **恒真/硬编码 check**：删/改 `eval_p2r13_rerank.py:50,113,126-127`；`eval_p2r13_metrics.py:311-313` 改为真实计算（gold 48/48、m_eq_2、micro=macro、permutation/candidate 计数）；加注入坏样本必红；`candidate_invariance`/`candidate_all@100` 标为 invariant guard，不计结果。
6. **重复/置换不完整**：补**同序重复**（期望 bitwise 0）；把 `sorted(cands)` 改为固定 seed 真 shuffle（记录 seed）或改 prereg 措辞；报 full-list 位置变化（不只 top5）、`n_score==1.0`/tie group/边界最小 gap；说明字符长度并列导致换序 batch padding 变化（实测 22–24/24 query），换序不要求 bitwise 0；容差 1e-4 保持预注册，超限或 top5 变 → Stop；不得重试调参。
7. **资产/版本护栏不全**：`eval_p2r13_rerank.py:15` 扩 PROTECTED（补 `p2r11_audit_results.json`、`p2r5_retrieval_results.json`、`rag_p2_arxiv_bge.db`、`definitions_spec.md`、`metric_registry.md`、`p2r12_prereg.md`、`p2r12_report.md`、`p2r13_prereg.md`）并逐项断言期望 sha（含 `p2r12_retrieval_results.json 4790823b…`）；补 `special_tokens_map.json` sha `d5469a60…`、tree `1699a7ec…`/lfs_sha 校验；记录库版本/GPU/dtype/tf32/precision/seed/tokenizer 类/template/prereg_sha；断言 `ce.max_seq_length==512`、`num_labels==1`、参数 float32；`sqlite3` 用 `mode=ro`；只从项目根运行（或 `os.chdir`）。
8. **派生哈希/映射**：记录 `EN_RRF_B100` list `8704a24b…`、top5 `90069b0f…`、union text `a200a343…`、2400 pair-text `d0af9d8b…`；断言 `qen[p]==raw12.query_en` 24/24、cid 0-based→DB id+1；`eval_p2r13_metrics.py` 断言 raw12 `7919b0d2…`/res12 `4790823b…` 并核 `rr==order_by_score(base,scores)`。
9. **metrics checks 真实化**：`eval_p2r13_metrics.py:311-313` 的 `gold_48_48=True` 必须由脚本用 ext DB + `definitions_v3.N` 复算 48/48 + 1-based 0/48 + heading+text HQ09-B 903；否则该 check 是伪造。`m_eq_2_all`/`micro_equals_macro` 真实计算。
10. **prereg 小笔误**：`:21`「ZH 池只只读核对」→「只做只读核对」；`:32`「QH21」→「HQ21」；补 4 个 shared-chunk-pair 名称、`exclude both≥.80`（HQ07,HQ15）、`touch≥.90`（HQ24,HQ27）、`exclude touch≥.80` n=0 空式；`:30` 各 secondary 补 `;B=100`。

### P1（强烈建议）

11. **激活/饱和**：在 prereg §1 写死「ST 6.0.0 默认 `nn.Sigmoid`（num_labels=1）」并记录 `n_score==1.0`、tie 组、边界 gap；说明 float32 sigmoid 从 ~14 起平台、≥16.64 恰 1.0、合成相关 logits 3.5–8.5（非 bank）；报告不得写「概率/置信度」；若 tie 跨 top5 边界须报 tie-break 影响；不得事后换 Identity。
12. **base 复现扩全**：`eval_p2r13_metrics.py:263-271` 从 5 项扩到全部 EN_RRF_B100 已报值（本审计 13 项一致，见 §3.1）；记录复现表。
13. **敏感性全报**：`eval_p2r13_metrics.py:248-251` 补 all@10 contrast 与 delta_pp/arm 计数；per-topic 已有 all@10；加 `near_dup_queries_in_discordant`（而非仅 bool both）；per-topic 保持 13 行/7 singleton 注明。
14. **registry/selfcheck 计划**：允许 contrast 集 = {`F1_P2R13_primary`}（F0 只读不重算；缺 F1/多 ZH/多臂必红）；所有 contrast/敏感性带 tags；`effective_clusters` 新算不继承；`≥10` 也 exploratory_only；落盘 `p2r13_manifest.py/json`、`p2r13_selfcheck.py/json`、运行日志、stop 记录。
15. **报告禁词扫描范围**：报告含「不能说的话」段落；扫描器必须定义扫描范围（claims/结果段或 JSON 字段）与排除禁语章节，否则全篇扫「显著/提升」恒红；注入坏样本必红；缺 `confirmatory_supported=0`、`mcnemar_p=null`、`same_bank_exploration_index=3` 必红；实际扫 `p2r13_report.md`，不要只自测 good_text。
16. **禁语补全**（prereg `:37` 现缺）：优于 BM25/旧臂/P2R-5 E、与 P2R-5 E 一致、P2R-5 E 证明 rerank、趋势/边际/接近显著/不显著/非劣/等效/无差异、机制成立/排序是主要瓶颈已证、把 sigmoid 分数当概率、P2R-13 确认/翻案 P2R-12、与 P2R-5 E 同实验；把 proposal `:29` 的条件句「若无描述性支持或 truncation>0」改为无条件禁。
17. **P2R-5 E 背景**：报告若引用，只能写旧配置/旧 DB（1524 chunks）/旧 panel/旧翻译/top50，且 xl_rerank all@5 3/24 vs xl_rrf 4/24（未升）；不得作预测/复现/对照。
18. **数据边界写入报告**：24/48 非 n=48；m=2 micro=macro；0-based 0–1240；44 distinct acceptable；5 shared docs/10 queries；4 shared chunks/8 queries；19 components；13 topics（7 singleton）；nearest-old；HQ10/HQ21；LCS 为最长公共子串（无法复算处标未核）；置信区间/ LODO 仅 exploratory；author/non-human。
19. **输出空间**：只写 `p2r13_*`；不运行 `eval_p2r12_retrieval.py`/`eval_p2r5_crosslingual.py`；不覆盖任何旧文件；manifest 记录全部输入/输出/脚本/环境/模型 hash；`p2r13_prereg.md` hash 在打分前冻结并写入 raw/results meta。
20. **p2r13_rerank_raw.json 尚未生成**：冻结前先修 P0、重核 prereg/脚本 hash、再运行；本审计的 hash 是 21:18 快照；若文件已变，以最终冻结版重审/重算。

## 9. 关键证据索引（行号/命令）

- `p2r13_prereg.md:6-10,14-18,21-26,29-33,36-37`（标签、无 ZH、registry、模型 hash、C01–C06、label、敏感性、禁语）。
- `p2r13_proposal.md:5,10,12,15-20,24,28-29`（旧 ZH secondary、资产、预检、Stop/禁语）。
- `advisor_reply_p2r13.md:21-27`（删 ZH、禁语、预检补项、全流程重复、tie 负控、hash/离线/OOM）。
- `eval_p2r13_rerank.py:4-5,15,17-26,33-37,46-53,57-59,62-80,83-92,96-121,123-130,132-150`（离线、protected、hash、候选、加载、截断、评分、重复、tie、meta）。
- `eval_p2r13_metrics.py:6-42,44-87,89-207,209-226,228-276,278-313`（读入/invariance、指标、统计、敏感性、base 复现、checks 硬编码）。
- `eval_p2r12_retrieval.py:18,21-25,187`（protected、会覆盖 raw）。
- `eval_p2r5_crosslingual.py:8,11,100-107,160`（旧 RRF/rerank top50、会覆盖旧结果）。
- `metric_registry.md:6-25,35,39,45`（canonical metric、B 标签、统计必报）；`definitions_v3.py:22-29`（`metric_id` 只接受 B）；`definitions_spec.md:28,72`（rerank 定义/截断背景）。
- `models/bge-reranker-base/config.json`、`tokenizer_config.json`、`special_tokens_map.json`、`.cache/huggingface/trees/2cfc18c….json`（架构/512/revision）；`README.md:189,335`（分数非概率/无界）。
- 命令：见 §1；关键输出：EN pool 24×100、独立 RRF 24/24、k=61 14/24、插入序 24/24（top5 6/24）、gold 48/48 + 1-based 0/48、heading+text HQ09-B 903、2400 对 token max 206 / 0>512 / 935 unique、全 corpus max 219、synthetic 2011>512、load 3.42 s / 1.09 GiB、sigmoid 阈值 ~14 / 16.64、batch 置换 22-24/24、tie 负控演示（good==bad on sorted input）。

## 10. 未核与限制

1. **未对 bank 候选打分**：P2R-13 rerank 的实际分数、all@5/all@10、top5 churn、tie/饱和、permutation/repeat 实际 Δ 全部**未核**；本审计只做静态/tokenizer/合成 smoke。
2. **旧 P2R-5 E 未重跑**：旧 DB/旧 panel/旧翻译下结果来自 `p2r5_retrieval_results.json`；旧 DB dense 未重跑。
3. **文献未核**：Zenodo DOI `10.5281/zenodo.24031388` 与 arXiv:2608.18448 仅提案 snippet，未联网/未读全文；不得作前提。
4. **HQ10/HQ21 quote N-LCS=30** 未重算（来自 P2R-11）；near-dup flag 已核。
5. **全 corpus nearest-old 105/255、BGE doc-mean 26/43、2/43** 来自既有报告/gold checks，本审计未重跑 BGE doc-mean。
6. **P2R-12 其余臂**（B50/dense/BM25）只对照 results，未全部重算；F2a/F2b 未重算。
7. **文件动态变化**：`p2r12_report.md` 21:11 订正（bytes 11606→11770、hash 变；raw/results 未变）；`p2r13_prereg.md`/`eval_p2r13_rerank.py`/`eval_p2r13_metrics.py` 在 21:02–21:17 陆续出现；本审计以 21:18 快照为准，**冻结前任何再改动都须重核 hash/重审差异**。
8. **旧 DB 与 P2R-5 查询**：旧 DB 1524 chunks，旧 panel RPxx；P2R-5 的旧翻译 sha `8a25d7a4…`；与 P2R-10 bank 不同。
9. **p2r13_selfcheck/manifest/report 尚未生成**：其实现是否覆盖本清单需在生成后复审。

## 11. 必须修改清单 ≤500 字摘要

P2R-13 固定 EN_RRF_B100 top100 仅重排的设计可行，但冻结前须修。已核 PASS：候选池 24×100 全合法；独立 RRF 重算 24/24（k=61 负控 14/24 变、插入序 tie 24/24 变）；基臂 6/16/24/24 等 13 项复算一致；reranker 离线 CUDA 加载 3.42 s / 1.09 GiB，278M fp32，默认 Sigmoid；实际 2400 对 token max 206、0>512、935 unique（全 corpus max 219），合成 2011>512 负控成立；数据边界/敏感性全可执行。P0：①`;rerankB=100` 非规范，改 `;B=100`；②proposal 仍留 ZH secondary，与 prereg 矛盾；③脚本缺 `unique_chunks_gt512`；④常数 tie 负控空式（喂已排序输入，缺 chunk_id 也过），须乱序+错 key 演示；⑤`:50/:113/:126-127` 恒真、metrics `:311-313` 硬编码 `gold_48_48=True`（未验证）；⑥缺同序重复、真 shuffle、full-list 置换；⑦protected 缺 8 项、缺 `special_tokens_map` hash/库版本/GPU/dtype/tf32/seed；⑧缺派生哈希与 `qen==raw.query_en` 断言；⑨`candidate_all@100` 恒等是空式护栏。P1：冻结 activation/饱和计数（~14 平台、≥16.64=1.0）；base 复现扩全；敏感性补 all@10；`unit_rank` 改 label 键；补 registry/selfcheck/manifest；禁语补全；P2R-5 E 仅历史背景；`p2r13_rerank_raw.json` 尚未生成，先修后冻结。
