# P2R-12 设计/资产审计（Worker18，2026-12-27）

> 审计对象：`p2r12_proposal.md`（hash `5bac2afbf8193072bdea20e5ffebc4b38183550179a6899c971ade15ffbc47e8`）、`advisor_reply_p2r12.md`（`54a8ffc44913525123bffe5adcf44da00c652bb25ad2897e3321867214a5a3cc`）、P2R-11 资产、旧 pilot。
> 限制：只做静态/数据检查与文件核对；**没有对 P2R-10 bank 运行任何新检索、打分或 rerank 臂**；没有修改 bank/definitions/P2R-11/旧结果。只做了只读 SQLite、哈希、Python 重算、两种 tokenizer 统计，以及 1 条非 bank 文本的 reranker CUDA smoke。
> 重要状态：审计过程中 `p2r12_pilot_old_final24_dense_lang.json` 于 **17:54** 被补写 `meta` 并新增 `p2r12_pilot_old_final24.py`；本报告以最终文件 hash 为准，**冻结前任何再改动都必须重核**。

## 0. 结论速览

| # | 审计点 | 判定 | 关键结论 |
|---:|---|---|---|
| 1 | Primary 单变量与预算 | **PASS（操作层面）/ 风险** | 以 P2R-11 raw 的 `dense_top100` + `bm25_100` 独立重算，`D_B100` top5/top10/top50/top100 均 **24/24** 一致；200 raw 与 5/24、15/24、24/24 基线相符。但 `EN_RRF_B50` 未定义、未把“同 ext_emb”落成断言、翻译不是纯语言因果。 |
| 2 | 旧 pilot | **PASS（数值与脚本静态）/ 风险** | 复算 ZH=0/4/14/11、EN=1/6/17/17；ZH 与 P2R-5 `xl_dense_minilm` 24/24 逐位一致。当前脚本+meta 已齐，hash `435a7169…` / `013dbc75…`；审计中曾被更新，且未由本审计重跑旧 DB 检索。 |
| 3 | Reranker 资产 | **PASS（资产/离线/截断）/ FAIL（设计）** | `models/bge-reranker-base` 可离线 CUDA 加载并完成非 bank smoke；全 corpus pair 最大 219 token，预计零截断。但仅 EN 重排不对称，未按 advisor 删除或独立 exploratory；P2R-5 E 重排 top50，而拟议为 top100。 |
| 4 | 预检/自检 | **FAIL（需补）** | 清单方向正确，但缺“同一 ext_emb 的 ZH dense 24/24 校验”、BM25 独立重算、hash 命名空间/旧文件前/后守卫；多条检查有恒真或空式风险。 |
| 5 | 数据边界/敏感性 | **PASS** | 43 docs/48 units/13 topics/5 shared docs/4 shared chunks、nearest-old 18/10/2、HQ10/HQ21 近重复均复现；敏感性均可执行，但小层与空层不能推断。 |
| 6 | 其他阻止 prereg 缺陷 | **FAIL（冻结前必须修）** | stop 线有未决问号、`EN_RRF_B50` 未定义、rerank family 未定、translation confound 未写禁语、缺 manifest/旧文件保护、旧 pilot 事后选择张力。 |

## 1. 审计环境与资产哈希

### 1.1 实测环境与命令

- 数据/哈希/定义：Python **3.14.6**（Unicode **16.0.0**），`definitions_v3.N`（`65d30ab1…`）；用于 48/48 gold 复算、LCS/分层、JSON 重算。
- 检索/模型环境：Python **3.11.9**，`transformers 5.15.1`、`torch 2.6.0+cu124`（CUDA 可用）、`sentence-transformers 6.0.0`、`tokenizers 0.22.2`、`jieba 0.42.1`。
- 主要实测命令（只读）：
  - `sha256sum p2r10_bank.json p2r11_* p2r12_* p2r5_retrieval_results.json rag_p2_arxiv*.db`；
  - `python -I` 读取 `p2r11_retrieval_raw.json`，用独立 RRF 实现重算 `D_B100` / `D_B50`（`k=60`, tie `(-score, chunk_id)`）并做扰动负控；
  - `python -I` + `definitions_v3.N` 读取 `p2r10_bank.json` + 只读 `sqlite3`（`mode=ro`）复算 48/48 gold、1-based 负控、heading+text 负控；
  - Python 3.11 + `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`：仅加载 MiniLM/BGE tokenizer 统计长度；加载 `CrossEncoder(..., device='cuda', local_files_only=True)` 对 2 条**非 bank 文本**做 smoke；
  - `python -I` 解析 `p2r11_audit_reply_trans_full_1/2.md` 的 JSON 数组，核对 24 条。
- 未运行：MiniLM 编码、bank dense/BM25 检索、bank rerank 打分、旧 DB dense 重跑。所有结论中标“未核”的部分见下。

### 1.2 当前冻结资产哈希（2026-12-27 审计时）

| 文件 | sha256 | 备注 |
|---|---|---|
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | 与 P2R-11 raw/prereg 一致 |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | raw meta `gold_sha256` 一致 |
| `p2r11_queries_en.json` | `899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a` | P2R-11 manifest 一致 |
| `p2r11_audit_results.json` | `bb210b55fc917068b8ed3035247e2096e9a148896a44916ae6aba80547ecd547` | manifest 一致 |
| `p2r11_retrieval_raw.json` | `0189e5033ece601dd5e13439c6f4cfc94f28b267de88f07330db3481c243f3ad` | manifest 一致 |
| `p2r11_retrieval_results.json` | `6eede2ee4fd831a9aef5c39338c3a914e8cb38ffcf6947203ed08d12553e6408` | manifest 一致 |
| `p2r11_manifest.json` | `86b28570672030490d1d01b21ed9252eb810f799872d2b75622fe91625898e49` | 65/65 文件 hash 全部匹配 |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | ext DB；255 docs/1241 chunks |
| `rag_p2_arxiv_bge.db` | `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e` | 旧 DB；1524 chunks |
| `p2r12_proposal.md` | `5bac2afbf8193072bdea20e5ffebc4b38183550179a6899c971ade15ffbc47e8` | 提案草案，尚未是 prereg |
| `advisor_reply_p2r12.md` | `54a8ffc44913525123bffe5adcf44da00c652bb25ad2897e3321867214a5a3cc` | 顾问答复 |
| `p2r12_pilot_old_final24_dense_lang.json` | `435a7169c41e76237dd78e9045d965c946e495049fdb670bca22c906643c6ad6` | 17:54 更新为带 meta 版本 |
| `p2r12_pilot_old_final24.py` | `013dbc759e6eba94284580b199fa1c0022e371d7f4b82ef81a9620303db88ef0` | 17:54 新增 |
| `p2r5_retrieval_results.json` | `1142d8447d6e7c4ca885bc5f90f8e5064ca4b04e3f66d47217a9fd6255cddac6` | pilot ZH 的旧对照 |
| MiniLM snapshot | dir `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`；`tokenizer.json` `2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8`；`model.safetensors` `eaa086f0ffee582aeb45b36e34cdd1fe2d6de2bef61f8a559a1bbc9bd955917b` | 本地 cache |
| `models/bge-reranker-base/config.json` | `289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708` | XLMRobertaForSequenceClassification |
| `models/bge-reranker-base/model.safetensors` | `ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd` | 1,112,206,140 bytes |
| `models/bge-reranker-base/tokenizer.json` | `9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e` | XLMRobertaTokenizer |
| `models/bge-reranker-base/tokenizer_config.json` | `a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b` | `model_max_length=512` |

P2R-11 manifest 逐文件校验：`manifest files 65 bad []`。P2R-12 尚无自己的 `p2r12_manifest.py/json`。

## 2. 审计点 1：Primary 单变量与预算

### 2.1 `D_B100` / `D_B50` 独立重算（只读 raw）

读取 `p2r11_retrieval_raw.json` 的 `per_query[*].full.dense_top100` 与 `full.bm25_100`，用独立 RRF 实现：

```python
sc = {}
for lst in (dense_top100, bm25_100):
    for rank, idx in enumerate(lst, 1):
        sc[idx] = sc.get(idx, 0.0) + 1.0 / (60 + rank)
out = [i for i, _ in sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:100]]
```

结果：

- `D_B100` 与 raw 对比：top5 **24/24**、top10 **24/24**、top50 **24/24**、top100 **24/24** 全部一致（0 mismatch）。
- `D_B50` 独立重算（dense50+bm25_50, RRF k=60, depth=50）与 raw 对比 **24/24** 一致。
- 列表长度：24/24 的 `dense_top100`、`bm25_100` 均恰为 100 且无重复；`bm25_50` 均恰为 50；24/24 的 `D_B100` 长 100 且 unique。因此 `D_B100 = dense100 + BM25 100 = 200 raw` 的定义与实际数据一致，没有补零。
- **D_B50 不是 D_B100 的前缀**：`D_B50 != D_B100[:50]` 为 **24/24**（与 P2R11 报告一致）。因此 `EN_RRF_B50` 必须按 `dense50 + BM25 50 → RRF top50` 独立计算，不能用 `EN_RRF_B100[:50]`。
- 从 raw + gold 独立复算 P2R-11 基线：`D_B50` all@5=5、all@10=14、candidate_all@50=23、any@5=22；`D_B100` all@5=5、all@10=15、candidate_all@50=22、candidate_all@100=24、any@5=22、unit_recall_micro@5=56.25%。与 `p2r11_report.md:28` 一致。

**负控（检查不是恒真）**：

- 把 k 从 60 改为 61：**14/24** query 的 D_B100 变化；
- 用“字典插入顺序”而非 `(-score, chunk_id)` 作 tie-break：top100 **24/24** 变化，top5 也有 **4/24** 变化（HQ03/HQ06/HQ16/HQ20）；top50 18/24 变化；
- 交换 HQ01 的 dense 前两位：top100 仍相等，但交换 BM25 前两位：top100 不相等；说明检查对输入次序敏感。
- 结论：tie-break 不是形式条款；**必须固定 `(-score, chunk_id)`**，并加合成 tie fixture。P2R-11 raw 的每一 query 均存在 RRF 分数并列，所以 tie 规则写错会直接改变结果。

### 2.2 单变量核验

提案 `p2r12_proposal.md:9,10,11,15,17` 的设计是：

| 组件 | EN_RRF_B100 | ZH_RRF_B100 (P2R-11 D_B100) | 是否相同 |
|---|---|---|---|
| Bank/gold/queries | 24/48 | 24/48 | 同 |
| 语料/索引 | ext DB `eb31…` 1241 chunks | 同 | 同 |
| MiniLM/阈值 | snapshot `e8f8…`, max_seq 256, float32, CUDA | 同 | 同 |
| chunk 文本 | `heading+"\n"+text` | 同 | 同 |
| Dense 输入 | `query_en`（英文翻译） | `query`（中文原文） | **唯一变化** |
| Dense 深度 | 100 | 100 | 同（raw meta 均为 100） |
| BM25 输入 | `query_en` | `query_en` | 同 |
| BM25 tokenizer/index/top100 | jieba 0.42.1 / heading+text / top100 | 同 | 条件：必须独立重算并逐位相等 |
| RRF | k=60, depth=100, tie `(-score,cid)` | 同 | 条件：同上 |
| Raw 预算 | 100+100=200 | 200 | 同 |

**PASS（操作层面）**：若按上述实现，唯一变化确实是 dense query text（中文原 query vs 已审计英文翻译）；BM25 列表可共享，但“可断言”成立的前提是 P2R-12 预检**从 ext DB + `p2r11_queries_en.json` 重算 BM25** 并断言与 raw `bm25_100` 24/24 逐位一致。当前 raw 只有一份 `bm25_100`；本审计没有重跑 BM25，也没有 EN dense 列表可测，因此“共享 BM25 24/24”是**设计断言，不是本审计实测**。

**必须明确的风险/修正**：

1. **不是纯语言因果**：变量是“中文原 query 的 dense 表征 vs 已审计英文翻译 query 的 dense 表征”；翻译语义、实体复数（HQ18 `Transformer`→`Transformers`）、审计选择与翻译质量都混入。应写明“结论仅限该翻译下的查询语言/表征对比；翻译不是独立人工/human”。顾问 `advisor_reply_p2r12.md:29` 已明确要求。
2. **同一 ext_emb 未落地为可执行断言**：P2R-11 只保存 `dense_top100` ID，没有保存 `ext_emb`（脚本仅在内存中 `eval_p2r11_retrieval.py:94` 使用；没有 `.npy`）。P2R-12 要为 EN 重新编码 1241 chunks，因此必须保证与 P2R-11 的 ZH 用同一 emb 矩阵。预检只写“ZH_RRF_B100 重算与 raw 的 D_B100 top5/top10/top50 24/24”不够——如果只是从 raw 两个列表重算 RRF（本审计已证明），那并没有验证新 `ext_emb`。**建议**：用 P2R-12 实际加载的 MiniLM、同 batch=64、同 max_seq=256、同 chunk 文本编码一次 `ext_emb`，再编码 24 条 ZH query，断言 `dense_top100` 与 raw 24/24 完全一致；然后 EN dense 复用同一个 `ext_emb`。否则“ZH/EN 同 emb 矩阵”只是未核假设。若失败则 Stop。
3. **`EN_RRF_B50` 定义缺失**：`p2r12_proposal.md:10` 只写 “`EN_RRF_B50` operational”。必须明确：`EN_dense_B50` 与 `ZH_dense_B50` 是 **dense-only top50**（ZH 可取 raw `dense_top100[:50]`，EN 用同 `ext_emb` 的 top100 前缀）；`EN_RRF_B50` 是 `dense50 + BM25 50 → RRF k60 depth50`，标 `;B=50`，**不是** `EN_RRF_B100[:50]`（已证两者不同 24/24），也不是 200 raw 后取 50。单组件指标需有 pool 标签，避免与 RRF `B=50` 混淆。
4. **EN dense / BM25 同文相关性**：EN arm 的 dense 和 BM25 都来自同一英文 query，这是变量本身带来的；结论写成“在同一英文 BM25 下，用该翻译做 dense vs 中文原文做 dense”，不要写成“纯语言因果”。
5. 指标标签：primary `all_required_units@5;B=100` 中的 `B=100` 是输出深度，raw 为 200；`EN_RRF_B50`/单组件不得沿用 `B=100`。P2R-12 应复用 P2R-11 `definitions_v3`/metric registry 命名。

### 2.3 翻译文件与检索前审计核对

`p2r11_queries_en.json`（24 条）：

- 24/24 id 唯一、顺序与 `p2r10_bank.json` 24/24 一致；`text_zh` 与 bank query 24/24 一致；`text_en` 非空、单行、无 CJK 字符、24 条全不同；24/24 `text_en` 是 `p2r11_retrieval_raw.json` 中 `query_en` 的逐字同一文本。
- QA：1 条非空 flag：`HQ18` `missing_tokens: ["Transformer"]`（译文用 `Transformers`；审计判定 `entities_ok=true`）；其余 23 条 QA 空。没有缺失 id 或空译文。
- 审计：`p2r11_audit_results.json:4-6` `trans_full` n=24、critical_n=0、noncritical_fail_n=0；`p2r11_audit_reply_trans_full_1.md` 含 12 条全 true，`_2.md` 含 12 条全 true（本审计解析核对）；页脚 `Hy4.1 flash`（2 batches）。`stopped=false`（`:167`），`roles` 明确 `human_blind=false, human_certified=false`（`:183-184`）。
- 注意措辞：提案 `p2r12_proposal.md:15` 写 “audit_leak 0”；`p2r11_audit_results.json` 的 `audit_leak` 实际是 `decomp_leakage.leak_n=0`（`:36-37`），是 decomp 泄漏审计，不是 full translation 的独立泄漏分数。full translation 审计含 `no_added_answer=true`、`no_expansion=true`；`decomp_det_8char_flags` 17 条均经审计判非泄漏。不要混称。
- 角色边界：DeepSeek 是 bank author/translator，Hy4.1 是翻译审计者，跨家族 guardrail，非第三独立家族/非 human。P2R-12 只能复用该已审计文件；**禁止临时重译、改译或重选翻译**。

## 3. 审计点 2：旧 pilot 文件

### 3.1 当前文件与元数据

当前 `p2r12_pilot_old_final24_dense_lang.json`（hash `435a7169…`，515 行）已含 `meta`（`:2-19`）与 `zh`（`:20-267`）、`en`（`:268-514`）：

- `purpose`: old-panel hypothesis generation only; NOT P2R-10 bank; not for confirmation；
- `db`: `rag_p2_arxiv_bge.db`，hash `96d6…`（与当前旧 DB 一致）；
- `bank`: `p2r3_final24.json`，hash `950302…`（与当前文件一致）；
- `queries_en`: `p2r5_queries_en.json`，hash `8a25d7…`（与 P2R-5 meta `translation_sha` 一致）；
- MiniLM snapshot `e8f8…`, `max_seq_length=256`, token min/med/max `[12,124,191]`, Python 3.11.9 / Unicode 14。
- 新增脚本 `p2r12_pilot_old_final24.py`（hash `013dbc…`）逻辑静态核对：同一旧 DB、同 MiniLM、max_seq 256、`heading+"\n"+text`、top50；唯一输入差别为 `q['query']` vs `qen[pid]`（`:30`）；无 BM25/rerank。故“仅换 dense query language”的代码逻辑成立。
- 本审计**没有重跑旧 DB dense**（受“只做静态/数据检查”限制）；数值来自 details 复算，EN 侧没有 P2R-5 对照运行。

### 3.2 从 details 独立复算

| arm | JSON all5 | 复算 all5 | JSON all10 | 复算 all10 | JSON cand50 | 复算 cand50 | JSON any5 | 复算 any5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ZH | 0 | **0** | 4 | **4** | 14 | **14** | 11 | **11** |
| EN | 1 | **1** | 6 | **6** | 17 | **17** | 17 | **17** |

- 每臂 24 条 details、24 个唯一 pid、48 个 rank 槽（每 query 2 units）；0 个 rank 越界（均 None 或 1–50）；每行 `all5/all10/cand50` flag 与 ranks 重算 24/24 一致。`None` 表示不在 top50；`any5=min(ranks)<=5`；`all5=max(ranks)<=5`；`all10=max(ranks)<=10`；`cand50=both non-None`。**pilot details 只存 1-based rank 位置，不存 0-based chunk ID**；脚本的 `acc1/acc2` 来自旧 `p2r3_final24`（旧 DB 0-based），共 48 units，不是 n=48。
- **与 P2R-5 A 完全一致**：P2R-5 `xl_dense_minilm` 的 `all5_count=0`、`all_required_units@10;B=50=16.67%`（=4/24）、`candidate_all50_count=14`、`any_unit@5=45.83%`（=11/24）。pilot ZH 的 `unit_first_ranks` 与 P2R-5 dense 的 `unit_first_ranks` **24/24 逐位相同**，每行 flag 也 24/24 相同。没有发现与 P2R-5 不一致。
- EN 侧没有 P2R-5 对照；无法从数值本身判断是否有误。脚本静态逻辑和 meta 解释方向；但本审计未重跑，仍应标为“脚本+meta 可复核、本审计未独立实测 EN”。
- 口径备注：pilot 的 `token_min_med_max=[12,124,191]` 用 `add_special_tokens=True`（本审计旧 DB tokenizer 复算一致）；P2R-5 meta 的 `chunk_tokens_max=189` 为不含特殊 token 的口径（旧 DB `add_special_tokens=False` 复算 10/122/189）。两者不矛盾。

### 3.3 风险

1. 审计期间文件从无 meta 版本（旧 hash `2ed09d…`）更新为当前版本（`435a…`）；`p2r12_pilot_old_final24.py` 也新增于 17:54。**必须在 prereg 中锁定当前两份 hash**，之后任何改动都失效/重核。
2. pilot 是**事后假设生成**，n=24、旧 DB（1524 chunks）、不是 P2R-10 bank；不得并入主分析、不得报告合并显著性、不得把 EN 优势当 P2R-10 结果。
3. 旧 pilot 没有保存 top50 chunk IDs（只有 ranks），无法用 chunk 级复核；但 ranks 足够复算四指标。
4. 顾问 `advisor_reply_p2r12.md:27` 说旧 pilot “不得用于事后选 primary/翻译”；而提案 primary 的方向明显由旧 pilot/P2R-11 触发。需在 prereg 明确这是事后 hypothesis-driven exploratory，不称确认性；如严格按顾问字面，应重新表述/确认 primary 的探索性质，而不是把它包装为预注册独立检验。
5. pilot 脚本未强制 `HF_HUB_OFFLINE`（仅 `local_files_only=True`）；正式 P2R-12 应强制。

## 4. 审计点 3：Reranker 资产与实现

### 4.1 资产与离线加载

- `models/bge-reranker-base` 存在：`config.json` 799 bytes，`model.safetensors` 1,112,206,140 bytes，`tokenizer.json` 17,098,107 bytes，另 `tokenizer_config.json`、`special_tokens_map.json`、`README.md`。模型卡为 `BAAI/bge-reranker-base`（MIT；en+zh；CrossEncoder）。
- 本地 cache metadata（`models/bge-reranker-base/.cache/huggingface/download/model.safetensors.metadata`）记载 revision `2cfc18c9415c912f9d8155881c133215df768a70`；P2R-12 应同时冻结该 revision 字符串与文件 hash。目录内无 `modules.json`，但 `CrossEncoder` 本地路径 smoke 成功。
- 本审计实际 smoke（**非 bank 文本**）：
  - 环境：Python 3.11.9 / transformers 5.15.1 / torch 2.6.0+cu124 / sentence-transformers 6.0.0；`HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`；`CrossEncoder(local path, device='cuda', local_files_only=True)`。
  - 结果：加载 **3.19 s**；tokenizer `XLMRobertaTokenizer`，`model_max_length=512`；`ce.predict(pairs, batch_size=32, max_length=512)` 返回 float32 shape (2,)，相关句分数 `0.2426828891` > 不相关句 `3.7423855e-05`；模型在 `cuda:0`。结论：**离线加载与 CUDA 前向可行**。
  - 备注：sentence-transformers 6.0.0 对 `ce.max_length` 属性报 DeprecationWarning（改名 `max_seq_length`）；`predict(max_length=512)` 仍工作。应记录库版本，不要在正式运行中临时改 API 行为。

### 4.2 P2R-5 E 实现（行号）

`eval_p2r5_crosslingual.py:11` 设 `B=50`；`:100-107`：

```python
# E: rerank D top50 with bge-reranker-base, translated query + chunk text
ce = CrossEncoder(str(OUT / 'models' / 'bge-reranker-base'), device=DEV)
for r, cands in zip(recs, rrf):
    pairs = [(r['query_en'], chunks[c]['text']) for c in cands]
    scores = ce.predict(pairs, batch_size=32, max_length=512, show_progress_bar=False)
    order = sorted(zip(cands, [float(x) for x in scores]), key=lambda x: (-x[1], x[0]))
```

要点：query 为翻译英文 `query_en`；chunk 为**body `text`（不含 heading）**；`max_length=512`；`batch_size=32`；`CrossEncoder` 默认 activation/单 logit；tie-break `(-score, chunk_id)`。P2R-5 E 实际重排的是 **RRF top50**（B=50），不是 top100。P2R-12 提案 `p2r12_proposal.md:11` 是 EN_RRF_B100 **top100** 重排，因此只能称“模型/输入/长度/batch/tie 相同”，不能称与 P2R-5 E 完全同配置；**候选深度 50 vs 100 必须写清**。

### 4.3 Reranker pair token/截断统计（只做 tokenizer，无打分）

使用 `models/bge-reranker-base` tokenizer（`XLMRobertaTokenizer`，`model_max_length=512`）；空 pair 特殊 token 计数验证：`len(q)+len(c)+4`（`<s> q </s></s> c </s>`）。

| 语料 | 文本 | chunk token min/med/p95/max | query token min/med/max | pair max | pair >512 | unique chunks >512 |
|---|---|---:|---:|---:|---:|---:|
| 旧 DB（1524 chunks，P2R-5 24 queries） | body `text` | 3 / 102 / 126 / 165 | 17 / 29.5 / 39 | 208 | **0/36576** | **0/1524** |
| 旧 DB | heading+text | 10 / 122 / 152 / 189 | 同上 | — | **0/36576** | 0/1524 |
| 新 ext DB（1241 chunks，P2R-11 24 queries） | body `text` | 4 / 105 / 128 / 168 | 22 / 30 / 47 | **219** | **0/29784** | **0/1241** |
| 新 ext DB | heading+text | 8 / 125 / 154 / 187 | 同上 | — | **0/29784** | 0/1241 |

- 结论：若按提案使用 body `text`，全 corpus × 全部 24 条翻译 query 的 pair 上界仅 219 token，**远小于 512，预计 `truncation_affected=false`**。正式预检仍须对实际 24×100 候选对重新统计 `max_pair_tokens`、`n_pairs`、`n_gt512`、`n_unique_chunks_gt512`；若 `n_gt512>0` 才标 `truncation_affected`，按预注册不解释该臂。不得用“预计 0”替代实际检查。
- 若使用 heading+text（与 P2R-5 E 不同）也无截断，但输入分布改变；提案应明确 **body text only**。
- 本审计未对 bank query/candidate 做 reranker 打分；上述只是 tokenizer 长度统计。

### 4.4 设计判定与 advisor 建议

- 资产 PASS；实现细节 PASS（可离线、可复现配置）。
- **设计 FAIL/风险**：
  - 顾问 `advisor_reply_p2r12.md:29` 明确：`EN_RRF_rerank_B100` 不是语言对比、仅 EN 不对称；更稳妥**删除或降为独立 exploratory**；若保留 secondary，须单列 family、预声明不做 primary 推断，截断>0 不解释；可考虑对 ZH 对称 rerank 仅作描述对照。
  - 提案 `p2r12_proposal.md:11` 仍把它列为 “Secondary rerank arm”，未给出独立 family，也没有 ZH 对称重排；这与顾问建议不一致。若保留，不能把它和语言对比混在一起解释为“rerank 有效/跨语言改善”。
  - 它重排 EN_RRF_B100 的同一 top100，候选覆盖（candidate_all@100）与 EN_RRF_B100 恒等；只有排序指标可变。不得把候选指标相同的部分当作独立增益。
  - P2R-5 E 是 top50；提案是 top100；另外 P2R-5 E 用旧 DB/旧翻译，P2R-12 用新 DB/新翻译。必须披露这些差异。
  - 建议：要么**删除 rerank**（最小多重性、最干净）；要么写成独立 `RERANK_EXPLORATORY` family，明确 pipeline/not language contrast，固定 top100、body text、tie、batch、max_len，报 top5/top10/top50 与截断；如保留，追加 ZH 对称 rerank 仅作描述对照（不得称控制因果）。

## 5. 审计点 4：预检/自检清单与恒真/空式风险

### 5.1 逐项核对

| 检查 | 当前事实/证据 | 判定 | 恒真/空式风险 | 必须加的负控/改法 |
|---|---|---|---|---|
| Gold 48/48 | 本审计用 Python 3.14.6 + `definitions_v3.N` + `text` body 列重算：**48/48**；1-based 负控 **0/48**；heading+text 多出 HQ09-B chunk **903**（body 为 902） | PASS | 若只比较 `p2r11_gold_units.json` 与自身/只查字段，恒真 | 保留 body 48/48 + 1-based 0/48 + heading+text 已知差异；再注入一个错 unit/1-based 样本必红；Python 3.14/Unicode 16 |
| ZH_RRF 复现 | 独立 RRF 重算 raw `dense_top100`+`bm25_100`：top5/10/50/100 **24/24**；`D_B50` 24/24 | PASS（仅 raw 重算） | 若直接复制 raw `D_B100` 或调用同一函数，恒真；**未证明 P2R-12 新 `ext_emb` 与 P2R-11 相同** | 独立实现；k=61 负控 14/24 变；插入序 tie 负控 24/24（top5 4/24）变；另用实际 ext_emb 重编码 ZH 断言 dense_top100 24/24 |
| EN/ZH 共享 BM25 | 设计上均为 `query_en`；raw 只有一份 `bm25_100`；query_en 24/24 与 `p2r11_queries_en` 相同；本审计未重跑 BM25 | 设计 PASS / 未实测 | 若两 arm 绑定同一 list 对象，相等检查恒真；若 tokenizer 漂移未测 | 预检独立从 ext DB + qen 重算 `bm25_100`，断言与 raw 24/24；记录 jieba 0.42.1/STOP/tokenize 源码 hash；扰动 query/参数负控必红；两 arm 用同一独立计算后的 list hash |
| MiniLM 256 | P2R-11 raw meta `minilm_max_seq_length=256`、`tokenizer_model_max_length=256`（`:8-10`）；本审计 tokenizer 统计 ext：min/med/max 10/127/189，>128 **597/1241**，>256 **0**；query 最大 ZH 42、EN 49（均 <128） | 断言 PASS（静态） | `tokenizer.model_max_length` 受加载方式影响：snapshot 的 `sentence_bert_config.json` max_seq_length=128、`tokenizer.json` truncation max_length=128，而 `tokenizer_config.json` model_max_length=512；只打印属性不等于 encode 真用 256 | 强制 `HF_HUB_OFFLINE=1/TRANSFORMERS_OFFLINE=1`；`local_files_only=True`；设置 `mini.max_seq_length=256` 且 `mini.tokenizer.model_max_length=256`；对 >128 token 的 chunk 做 128 vs 256 截断对照；断言 ext 597/1241>128、0>256；同 `ext_emb` 复算 ZH dense 24/24 |
| Reranker 离线 smoke | 本审计非 bank smoke 通过（3.19 s、CUDA、scores 0.2427 vs 3.7e-5）；revision/文件 hash 已取 | PASS（资产） | 只加载不对齐 P2R-5 E 输入、或 smoke 文本太短，无法证明 max_len/tie | smoke 用 1 相关+1 不相关；合成 >512 pair 应截断到 512；重复分数 tie 断言小 chunk_id 先；offline 下改坏路径/权重 hash 必失败；实际候选 pair 截断统计 |
| Seed / tie-break | P2R-11 selfcheck 同 seed 复算一致/换 seed 变化；RRF tie 规则对 top100 24/24、top5 4/24 有影响 | 需写入 prereg | 全部 Δ=0 时 bootstrap CI [0,0] 为空式；只断言 seed 常量不变恒真 | 固定 seed `20261241`、B=5000；合成非零向量验证同/异 seed；若 real Δ 全零标“空式/无 discordant”；四层 tie（dense/BM25/RRF/rerank）均固定 `(-score,chunk_id)` 并做合成 tie 负控 |
| Hash 命名空间/旧结果不覆盖 | P2R-11 manifest 65/65 完好；`eval_p2r11_retrieval.py:356` 会直接覆盖 `p2r11_retrieval_raw.json`；`eval_p2r5_crosslingual.py:160` 会覆盖旧结果 | **FAIL（需补）** | 若检查只读自己写的 manifest 或后置才查，可能恒真/来不及 | 建 `p2r12_manifest.py/json`；运行前/后对受保护文件做 sha256 比对；断言所有输出以 `p2r12_` 开头且不等于旧文件；禁用/不运行 P2R-11/P2R-5 脚本；缓存 key 含模型/查询/配置 hash，禁跨臂复用 |
| Audit clean | `trans_full` 24/24、critical 0、noncritical 0；raw replies 12+12 全 pass；`stopped=false` | PASS（full translation） | 只看 `stopped=false` 恒真；不解析 reply ID 会漏缺 | 解析 raw replies 24 unique IDs；注入一个 critical/fail 样本必红；核对页脚 Hy4.1；保留 HQ18 QA flag |
| `EN_RRF_B50` / 指标标签 | D_B50≠D_B100[:50] 24/24；提案未定义；单组件复用同 emb | **FAIL（需补）** | 若取 `B100[:50]` 或沿用 `;B=100`，系统性错 | 明确定义 dense50+BM25 50→RRF top50，`;B=50`；单组件标 dense/pool；负控：`B100[:50]` 必须与独立 B50 不相等（已证 24/24） |

### 5.2 `ZH_dense`/`EN_dense` 同 emb 矩阵的具体可执行要求

建议写成预检 C-EMB（fail-closed）：

1. 加载 snapshot `e8f8…`，强制 offline，设置 `max_seq_length=256`/`tokenizer.model_max_length=256`，断言 tokenizer hash `2c3387…`；
2. 以 `heading+"\n"+text`、batch=64、normalize、float32、CUDA 编码 1241 chunks 一次，得 `ext_emb`；
3. 用 P2R-11 同款 `dense_order`（一次 encode 一条 query，`normalize_embeddings=True`，float32，tie `(-sim, chunk_id)`）对 24 条 **中文原 query** 编码，断言 `dense_top100` 与 raw `full.dense_top100` **24/24** 完全一致；
4. 用同一个 `ext_emb` 对 24 条英文翻译 query 编码，得 EN dense；断言 EN dense ≠ ZH dense 的 query 数 >0（若 24/24 全同，必查是否仍用了中文 query）；
5. 若步骤 3 失败，Stop；不得用 raw ZH 列表绕过步骤 3 而只做 RRF 重算。

### 5.3 其他空式/恒真提醒

- “`truncation_affected=false`”必须给出实际分母（24×100 对）与 `max_pair_tokens`；未跑实际候选时不能只凭本审计 corpus 上界宣布。
- “`all@5` 与 P2R-11 基线一致”是**复用基线**，不是独立复现；不能当新证据。
- 所有 D_B100 的 `B=100` 与 raw 200、D_B50 的独立计算、单组件 dense 的 pool 标签必须区分。
- 若 P2R-12 主对比 Δ 全零，bootstrap CI 为 `[0,0]` 空式、effective clusters=0，必须如实报“无 discordant”，不得当作“精确等同/非劣”。

## 6. 审计点 5：数据边界与敏感性

### 6.1 独立复算的数据边界

从 `p2r11_gold_units.json`（`n_queries:9`, `n_units:10`, `shared_docs:12`, `shared_acceptable_chunks:19`, `topics:71`, `nearest_old_layers:86`）及 bank/DB 复算：

| 项目 | 复算结果 | 核对 |
|---|---:|---|
| queries / units | 24 / 48 | 一致 |
| unique docs | 43 | 一致 |
| distinct acceptable chunks | 44 | 一致；48 units 中 4 对共享 |
| 每 unit acceptable 数 | 恰 1（全部在 0–1240） | 一致 |
| shared docs | 5（2506.23611、2507.05248、2509.13211、2502.19982、2510.00705，各 2 次） | 一致 |
| shared acceptable chunks | 4：23（HQ07-A/HQ15-B）、664（HQ10-A/HQ21-B）、859（HQ14-A/HQ22-B）、562（HQ17-A/HQ26-A） | 一致 |
| shared-doc queries / shared-chunk queries | 10 / 8 | 一致（列表见下） |
| topics | 13；sizes 4,4,3,2,2,2,1×7；7 singleton | 一致 |
| doc-connected query components | 19（本审计 Union-Find 复算） | 一致 |
| nearest-old `touch≥.85` / `both≥.85` / `touch≥.90` | 18/24 / 10/24 / 2/24（HQ24、HQ27） | 一致 |
| `touch≥.80` / `both≥.80` | 24/24 / 22/24 | 一致；not both≥.80 为 HQ07、HQ15 |
| shared doc queries | HQ07, HQ10, HQ14, HQ15, HQ16, HQ17, HQ20, HQ21, HQ22, HQ26 | 一致 |
| shared chunk queries | HQ07, HQ10, HQ14, HQ15, HQ17, HQ21, HQ22, HQ26 | 一致 |
| 2502.19982 两 unit chunk | HQ16-A=241，HQ20-A=239（不同） | 一致 |
| bank docs nearest-old cos | min/med/max .7564/.8566/.9384；≥.85 26/43，≥.90 2/43 | 来自 gold/checks；本审计未重跑 BGE doc-mean |

`p2r11_manifest` 中 `rag_p2_arxiv_bge.db`/ext DB 的 sha 与 raw meta 一致；P2R-11 报告的 full corpus 105/255 ≥.85 来自既有 checks，本审计未重算，标“未核”。

### 6.2 HQ10/HQ21 近重复与 LCS 口径

- HQ10/HQ21：同 doc `arxiv:2507.05248`；同 acceptable chunk `664`（HQ10-A 与 HQ21-B）；同 topic_batch 12；pair 均 `touch_085=true`、`both_085=true`、`near_dup_quote=true`。
- **LCS 是 N-normalized 最长公共子串（longest common substring），不是子序列（subsequence）**。本审计按 `check_p2r10_bank.py:28-40` 的 `lcs_len` 复算：
  - HQ10/HQ21 quote 最长公共子串 = **30**；全部 quote 对中 ≥15 的唯一一对；次高为 14（HQ13/HQ25）、13（HQ03/HQ17）、12（HQ09/HQ16）、11；query 最长公共子串 = **14**（HQ10/HQ21）。
  - 若误用子序列 LCS，会得到大量>30 的无意义匹配；P2R-12 报告必须写“最长公共子串/或沿用 P2R-11 `lcs_len` 定义”。
- 结论：P2R-12 必须同时报告 shared-doc/shared-chunk/near-dup 表，并把 HQ10/HQ21 分别与同时排除列出。

### 6.3 敏感性可执行性

| 敏感性 | 子集大小 | 可执行 | 备注 |
|---|---:|---|---|
| exclude shared-doc queries | 10→**n=14** | 是 | 同时触及 shared chunk 的 8 条包含在内 |
| exclude shared-chunk queries | 8→**n=16** | 是 | 4 对 |
| leave-one-shared-doc-out（5 个） | 各 **n=22** | 是 | 报每 doc 的 Δ/b/c/tie，不改 primary |
| drop HQ10 / drop HQ21 / drop both | 23 / 23 / 22 | 是 | 近重复 quote 分别/同时 |
| touch≥.85 分层 / 剔除 | 18 vs 6 / 剩 6 | 是 | 低相似层 n=6 |
| both≥.85 分层 / 剔除 | 10 vs 14 / 剩 14 | 是 | |
| touch≥.90 分层 / 剔除 | 2 vs 22 / 剩 22 | 是 | n=2 只描述 |
| exclude both≥.80 | 剩 2 | 是 | 仅 HQ07/HQ15 |
| exclude touch≥.80 | 剩 **0** | 是（只能报不可评估） | 空式，不得当 0 效应 |
| per-topic 13 行 | 13 topics | 是 | 7 个 singleton 单列，不做 topic 推断 |
| shared-chunk 4 对 | 4 对/8 queries | 是 | 报对级表 |
| LODO doc 43 / topic 13 | doc n_rem 22/23；topic n_rem 20–23 | 是 | 报 min/max、变号/触 0，不当 CI |
| query bootstrap / doc two-way pigeonhole / node / topic cluster | B=5000, seed 20261241 | 是 | 全部 post-hoc；all-zero 标空式 |
| effective clusters | 按新 contrast 重算 | 是 | 不可继承 P2R-11 的 4 |
| 全 corpus 105/255 ≥.85 | 既有报告 | 仅声明 | 不混入 primary；若做 corpus-level 重新预注册 |

- 上述敏感性均可从 frozen gold/bank + 新 arm 的 top5/top10/top50 列表执行；必须与 primary 同臂、同口径、标 `posthoc_exploratory`/`sensitivity`。
- 所有层间差异仅描述；n=2/6/8 等不能支撑推断；P2R-12 已是 exploratory，`confirmatory_supported=0`。

## 7. 审计点 6：其他会阻止 prereg 的缺陷

按严重度排列：

### P0（冻结前必须修）

1. **尚无 `p2r12_prereg.md` / `p2r12_manifest.json`**：当前只有提案草案；提案 `p2r12_proposal.md:25` 仍含“可只停 rerank、primary 继续？预注册：...”的未决问号。必须写成单一、无问号的 Stop 规则并冻结。
2. **Stop 线与顾问不一致**：顾问 `advisor_reply_p2r12.md:33` 要求 gold、ZH_RRF、BM25、MiniLM、reranker 离线 smoke **任一失败即停**；提案 `:25` 对 rerank 失败保留“可只停 rerank、primary 继续？”的疑问。P2R-12 必须二选一并写死（若 rerank 是独立 family，可预先声明“rerank 失败则删该 family，primary 仍按冻结规则执行”；否则按顾问 fail-closed 全停）。不得看结果后选。
3. **`EN_RRF_B50` 未定义、单组件指标标签缺失**：见 §2、§5；需写成可执行伪代码与 `;B=50`/pool 标签。`D_B50 != D_B100[:50]` 已实测 24/24，不能用前缀。
4. **Rerank 仍不对称且未独立 family**：顾问 `:29` 已明确建议删除或独立 exploratory；当前 proposal `:11` 仍列为 secondary。二选一：删除，或单列 `RERANK_EXPLORATORY` family、披露仅 EN 不对称、不解释为语言/rerank 因果，必要时加 ZH 对称描述对照。P2R-5 E top50 vs 拟议 top100、body text vs heading、旧 DB/新 DB 必须明示。
5. **同 `ext_emb` 校验缺失**：P2R-11 没保存 embeddings；P2R-12 需重新编码 ext chunks。必须按 §5.2 用同一 `ext_emb` 复算 ZH dense 24/24 后再生成 EN dense；否则单变量结论不成立。
6. **哈希命名空间/旧文件保护未写成条款**：需建立 P2R-12 manifest；受保护文件（`p2r10_bank.json`、`p2r11_gold_units.json`、`p2r11_queries_en.json`、`p2r11_audit_results.json`、`p2r11_retrieval_raw.json`、`p2r11_retrieval_results.json`、`p2r5_retrieval_results.json`、`rag_p2_arxiv_*.db`、`definitions_v3.py`）运行前后 sha 不变；**不得运行 `eval_p2r11_retrieval.py`**（`:356` 会覆盖 raw）或 `eval_p2r5_crosslingual.py`（`:160` 会覆盖旧结果）。输出全部 `p2r12_*`；缓存按 hash 分命名空间。
7. **翻译混杂与“纯语言因果”禁语未写入**：提案 `:26` 的“不能说”没有“纯语言因果”；必须加入。只复用 `p2r11_queries_en.json`（hash `899fee…`），不得临时重译/改译；披露 HQ18 QA flag、DeepSeek translator/Hy4.1 auditor 非人类/非第三家族。
8. **旧 pilot 事后性与 primary 选择张力**：pilot 于审计期间更新；必须冻结当前 `435a…`/`013d…`，披露其生成于 P2R-11 之后、仅 hypothesis-generation、n=24 旧 DB、不得并入/合并显著性；顾问 `:27` 关于“不得用于事后选 primary”的字面要求需在 prereg 明确处理（至少明确 primary 是 post-hoc exploratory，不能称确认性/独立验证）。

### P1（强烈建议修）

9. **离线/模型 revision 条款**：P2R-11 脚本用 `os.environ.setdefault`（`:9-10`），不是强制离线；P2R-12 应强制 `os.environ["HF_HUB_OFFLINE"]="1"`、`["TRANSFORMERS_OFFLINE"]="1"`、`local_files_only=True`，记录 MiniLM snapshot/tokenizer/model hash 与 reranker revision `2cfc18…`/权重 hash；不得加载 BGE-small embedding/tokenizer（与 reranker 区分）。
10. **BM25 共享列表的独立重算**：方案应写：从 ext DB + qen 独立建 BM25，断言与 raw `bm25_100` 24/24；两臂使用同一新列表（或同一已验证对象）；记录 jieba 0.42.1、STOP/tokenize 源码 sha、tie-break；负控（换参数/换 query）必须失败。
11. **MiniLM 256 行为断言**：不能只断言属性；按 §5.1/§5.2 做 128 vs 256 截断对照与 `ext_emb`/ZH dense 复现；记录 batch=64/chunk 文本/float32/CUDA；不要改 query 或 ext 文本。
12. **统计条款不能继承错值**：P2R-11 的 `effective_clusters=4` 是 P1 的；P2R-12 必须按 EN vs ZH 的新 discordant 集重新计算 doc/topic components、LODO、bootstrap；`doc two-way pigeonhole` 用 43 docs 及 pair 权重公式，不固定 `/24`；all-zero 标空式。无 p/McNemar，`confirmatory_supported=0`。
13. **同 bank 多重探索的 family 表**：明确列出 P2R-11 的 P1/M1/M2/B1/S1 与 P2R-12 的 P1/secondary/rerank 各 family、角色、端点；并列报告，不选 best，不改 P2R-11/P2R-7/P2R-8 结论。单列 `same_bank_exploratory_followup`。
14. **数据边界/口径写法**：写“0-based 0–1240，48 units 非 n=48，m=2，micro=macro”；不能把 43 docs/48 units 当独立样本；near-dup 写最长公共子串；nearest-old 是 BGE doc-mean 相似度、不等于检索泄漏；高相似层敏感性必须报，不得只报总体。
15. **P2R-5 E 与 P2R-12 rerank 差异**：明确候选深度 50→100、旧/新 DB、旧/新翻译；`chunk text` 仅 body；实际候选对截断统计；`truncation_affected` 仅在 >0 时置位，不解释该臂。
16. **报告文件与审计产物**：P2R-12 需产 `p2r12_prereg.md`（或把 `p2r12_proposal.md` 冻结为 prereg 并改 hash）、`p2r12_manifest.py/json`、`p2r12_retrieval_raw.json`、`p2r12_retrieval_results.json`、`p2r12_selfcheck.json`、`p2r12_report.md`；不覆盖任何 P2R-11/旧结果。

## 8. 冻结前必须修改清单（可直接照办）

**A. 臂定义（写进 prereg 的精确表）**

- `ZH_RRF_B100`：使用 P2R-11 raw `full.dense_top100`（或同 `ext_emb` 重算且 24/24 一致）+ raw `bm25_100`（或同 tokenizer 重算且 24/24 一致），RRF k=60, depth=100, tie `(-score,chunk_id)`；`all_required_units@5;B=100`；标注 `reused_baseline=P2R-11 D_B100`。
- `EN_RRF_B100`：EN dense top100（同 `ext_emb`，qen）+ 同一 BM25 top100；同 RRF；唯一变化 dense query text。
- `ZH_dense_B50`：dense-only top50（raw `dense_top100[:50]` 或同 `ext_emb` 验证后复用）；`EN_dense_B50`：EN dense-only top50；标 dense/pool 标签。
- `EN_RRF_B50`：`EN_dense_top100[:50]` + `bm25_50` → RRF k=60 depth=50；标 `;B=50`；**禁止** `EN_RRF_B100[:50]`。
- `EN_RRF_rerank_B100`：二选一：删除；或独立 `RERANK_EXPLORATORY` family（top100、body text、batch32、max_length512、tie `(-score,chunk_id)`、同 P2R-5 E 模型配置；披露 top50→top100 差异）。若保留，可加 ZH 对称 rerank 仅作描述对照，并明确不做语言/rerank 因果推断。

**B. 预检（fail-closed，打印并落盘）**

1. gold 48/48 + 1-based 0/48 + heading+text 差异 HQ09-B 903（负控）。
2. 独立 RRF 从 raw 重算 `D_B100` top5/10/50/100 24/24、`D_B50` 24/24；k=61/插入序 tie 负控必红。
3. 独立 BM25 重算与 raw `bm25_100` 24/24；jieba/STOP/tokenize hash；扰动负控必红。
4. 强制 offline；MiniLM snapshot/tokenizer hash；`max_seq_length=256`；ext token >128=597、>256=0；用同一 `ext_emb` 复算 ZH dense_top100 24/24 后再做 EN dense；EN dense≠ZH dense 至少若干 query。
5. 同一 `qen` 文本校验（24/24）；EN/ZH 两 arm 的 BM25 列表 hash 相同；所有输出路径 `p2r12_` 且受保护文件前后 sha 不变。
6. Reranker 离线 smoke（相关>不相关；分型 >512 截断；合成 tie；实际候选 pair 统计 `max_pair_tokens`/`n_gt512`）。
7. Seed 20261241 / B=5000 同 seed 一致、异 seed 变化；非零合成向量；若真实 Δ 全零，标空式。
8. 审计 reply 24 unique IDs、critical 0；页脚 Hy4.1；外部模型/版本/哈希入 manifest。

**C. 停止线（无问号）**

- 任一预检失败即停（若 rerank 已声明独立 family，且仅 rerank 离线/加载失败，按预注册删除该 family、primary 按冻结规则继续；其他失败一律 Stop）。不得换配置重跑、换翻译、改阈值、改 tie-break、改 bank。
- 任何结果后改 query/翻译/阈值/臂；任何 hash/模型/版本漂移；任何未记录实现偏离；任何旧结果被覆盖 → Stop/作废。

**D. 报告/声明**

- 全部预注册 family/端点（含空结果）并列；`same_bank_exploratory_followup`；`exploratory_only`；`mcnemar_p=null`；`confirmatory_supported=0`；无 p/显著/非劣/趋势/确认性；不得称纯语言因果、独立复现、rerank 有效（若保留且/或截断）或外推 255 docs/1738 pairs；不得把 all@5 当 answer accuracy；不得选 best。
- 必报：shared/near-dup/nearest-old 分层排除、逐 topic、shared-chunk 4 对、HQ10/HQ21 分别/同时、LODO、cluster bootstraps、effective clusters（新算）、截断标志、依赖/角色/边界。

## 9. 关键证据索引（行号）

- `p2r12_proposal.md:5,9-11,15-17,20-21,25-26`（pilot、臂定义、资产、预检、stop、禁语）。
- `advisor_reply_p2r12.md:27,29,31,33`（pilot 限制、primary 非纯因果/rerank 建议、必报、Stop/hash）。
- `eval_p2r11_retrieval.py:9-10`（offline `setdefault`）、`:44-53`（MiniLM/max_seq/token 断言）、`:56-90`（BM25/tie）、`:94`（ext_emb 未落盘）、`:285-288`（D_B50/D_B100 定义）、`:316-317`（raw 字段）、`:356`（覆盖 P2R-11 raw）。
- `eval_p2r5_crosslingual.py:42-53`（旧 dense）、`:56-98`（旧 BM25/RRF）、`:100-107`（rerank 配置/top50）、`:160`（覆盖旧结果）。
- `check_p2r10_bank.py:28-40`（LCS 为最长公共子串）、`:60-75`（near-dup）。
- `p2r11_report.md:10,28,35-36,51-60,67-68,71`（P2R-11 基线/边界）。
- `p2r11_audit_results.json:4-17,28-37,42,167,183-184`。
- `p2r11_gold_units.json:9-19,70-86`（n/shared/topics/layers）。
- `p2r11_retrieval_raw.json:3-23`（meta）、`:25+`（preflight）、各 `per_query`。
- `p2r12_pilot_old_final24_dense_lang.json:2-19,20-24,268-272`。
- `p2r12_pilot_old_final24.py:9-12,16-21,22-35,37-43`。

## 10. 摘要（≤500 字）

审计结论：设计大方向可行，但冻结前须修。PASS：D_B100 独立重算 top5/10/50/100 均 24/24；D_B100=200 raw；gold 48/48、1-based 0/48；pilot ZH 0/4/14/11、EN 1/6/17/17，ZH 与 P2R5 24/24；数据边界与 HQ10/HQ21 近重复复现；reranker 离线 CUDA smoke 通过，pair 最大 219<512、预计零截断。FAIL/风险：EN-only rerank 不对称，未按 advisor 删除/独立 family；EN_RRF_B50 未定义（D_B50 非 D_B100 前缀）；stop 对 rerank 失败有问号；缺同 ext_emb 的 ZH dense 24/24、BM25 独立重算、离线强制、旧文件防覆盖；pilot 17:54 被更新；primary 由旧 pilot 触发，须标非纯语言、事后选择。冻结前补 prereg/manifest、hash、负控。
