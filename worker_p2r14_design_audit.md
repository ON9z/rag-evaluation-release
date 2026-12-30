# P2R-14 设计/资产审计（Worker22，2026-12-27）

> **审计对象与快照说明**（审计窗口 21:46–21:53；文件在窗口内陆续出现，**冻结前/引用前必须重核 hash**）：
> `p2r14_proposal.md`（`afcb04fc…`，21:44:50）、`advisor_prompt_p2r14.md`（`079ee585…`）、`advisor_reply_p2r14.md`（`2661fb93…`）、`p2r14_prereg.md`（`e192dd00…`，21:45:59，9956 B）、`build_p2r14_gold.py`（`0b3a91a6…`，21:45:40）、`p2r14_gold_units.json`（`e5299bd8…`，21:45:40）、`eval_p2r14_rerank.py`（`cb0f735e…`，21:46:19）、`eval_p2r14_metrics.py`（`86479aca…`，21:46:40）。
> **运行状态补记（只读观察，未干预）**：冻结/运行方于 21:47:57 落盘 `p2r14_retrieval_raw.json` / `p2r14_rerank_run.log`（即已完成旧 DB 检索 + bge-reranker-base 重排），21:48:05 落 `p2r14_rerank_results.json`，21:48:19 落 `p2r14_selfcheck.py/json`，21:49:15 落 `p2r14_report.md`，21:49:33 落 `p2r14_manifest.json/py`。**本审计（Worker22）在运行落盘后才完成并落盘**；`p2r14_manifest.json` 仍把 `worker_p2r14_design_audit.md`、`worker_p2r14_stats_audit.md` 记为 `missing`；但 `p2r14_prereg.md:3` 与 `p2r14_report.md:3` 已把它们列为依据 → **审计先行/前向引用缺陷（见 §8 P0-1）**。
>
> **限制**：本审计只做静态/资产检查；**没有对 P2R-6B bank 运行任何检索或 rerank 打分**；不联网、不调 LLM；不修改任何 frozen 文件（只新增本文件）。做了：sha256 核对、SQLite 只读查询、Python 3.14 `definitions_v3.N` 的 gold/边界复算、Python 3.11 tokenizer-only 统计（不打分）、对已落盘 `p2r14_retrieval_raw.json`/`p2r14_rerank_results.json` 的只读独立复算（不重跑模型）。

## 0. 结论速览

| # | 审计点 | 判定 | 关键结论 |
|---:|---|---|---|
| 1 | Gold/结构 | **PASS（数据）/ 需修自证检查** | 旧 DB 330 docs/1524 chunks（SQLite id 1..1524；候选/bank 索引 0-based 0..1523）；48/48 units 的 acceptable 与 bank acc1/acc2 逐集合一致；0 空；1-based 负控 **0/48**（本审计独立复算）；HP13-A `[479,480]`、HP31-B `[423,424]` 各 2；46 unique docs/48 slots；2 shared docs；2 shared acceptable chunks **630/590**；A_doc≠B_doc 24/24；旧 DB 330 docs 与 ext 255 docs overlap **0**；22 query components；22 doc components。**但脚本的 1-based 负控断言是空式（§8 P0-2）**。 |
| 2 | 翻译/审计披露 | **PASS（披露充分）** | `p2r7_queries_en.json` 24/24 与 bank pid/顺序对齐，`query_zh` 与 bank query 24/24 一致；`translation_bank` 审计 23/24 `fidelity_ok=true`，**HP03 `fidelity_ok=false`（issue=修饰范围错位）**，entities_ok/no_added_answer/no_expansion **24/24 全 true**（无 "critical" 字段）；ITT 24 + exclude_HP03 敏感性；未改译。注意 `audit['fidelity']`（子查询分解审计）另有 HP07/HP17 fail，**不是** bank 翻译审计，勿混用。 |
| 3 | 复现/预检 | **PASS（静态/实际）/ 需补项** | MiniLM snapshot `e8f8c211…`，运行配置 256/256；旧 chunk `heading+\n+text` token min/med/max=**12/124/191**，>256=**0**（>128=675=44.3%）；`ZH_RRF_B100`（ZH dense100 + EN BM25 100 → RRF k60 top100）定义与 P2R-7 corrected D_B100 的 top5/10/50 **24/24**；raw 组件独立 RRF 重算 EN/ZH **24/24**；EN/ZH 共享同一 BM25 列表；EN≠ZH dense/RRF **24/24**；候选池 24×100 unique、0-based、∈[0,1523]、并集 1037；reranker hash/revision 同 P2R-13；实际截断 2400 对 33/147/174/196、n>512=**0**、unique>512=**0**；本审计全 corpus 静态上界 24×1524 对 max=**225**；permutation 24/24；重复 max|Δ|=1.5e-6、top5 稳定 24/24。 |
| 4 | Reranker 输入/旧 corpus | **PASS** | 同 P2R-13：`models/bge-reranker-base`（config/model/tokenizer hash 全同）、CrossEncoder CUDA fp32 离线、Sigmoid()、`max_seq_length=512`、batch32、输入 `(query_en, body text)`、tie `(-score,chunk_id)`；旧 DB `text` 0 空、body text 可用，全 corpus 对 token max 225 远低于 512。注意旧 DB 自带 `embedding` BLOB=2048 B（512 维 fp32，非 MiniLM 384 维）**未被使用**，脚本正确地从 `heading+'\n'+text` 重编码 MiniLM。 |
| 5 | 数据/敏感性 | **PASS（可执行）/ 需披露重复子集** | shared docs/chunks 成组处理；multi-acceptable 以「任一 acceptable chunk 命中」为主口径并报 unit-level/含不含敏感性；exclude HP03；无 topic 映射（`topic_cluster_unavailable`，不报 topic bootstrap）；LODO doc 46；query components 22；discordant doc components 9（<10 → exploratory_only）。**shared/chunk 6 个标签实为 3 个不同子集（含 near-dup 共 9 标签→5 子集）**（见 §7）。已落盘结果与报告数字经本审计从 raw+gold 独立复算一致（只读，未重打分）。 |
| 6 | 其他阻止/必须修改 | **FAIL（冻结合规性；见 §8）** | P0：①审计前向引用/门未过；②1-based 负控空式且字段误标；③`checks` 硬编码；④gold 复算未与 bank 交叉断言；⑤report 扫描未实际执行。P1：protected 清单不全/4 项 null、`unique_chunks` memo bug、tie 负控未走 `order()`、raw 未嵌 `prereg_sha256`、C03–C07 多项未落盘、敏感性重复、LCS 定义未写明等。 |

---

## 1. 审计环境与实测命令

- **指标/gold 环境**：Python **3.14.6**（`unicodedata` 16.0.0），`definitions_v3.N`（sha `65d30ab1…`）。
- **tokenizer/MiniLM 环境**：Python **3.11.9**；`torch 2.6.0+cu124`、`transformers 5.15.1`、`sentence-transformers 6.0.0`、`jieba 0.42.1`、`numpy 2.4.6`；CUDA available（本审计只加载 tokenizer，**未加载/未前向 CrossEncoder、未跑 MiniLM encode**）。
- 主要命令（均为只读/非 bank 打分）：
  - `sha256sum` / Python `hashlib` 核对 `p2r14_*`、`build_p2r14_gold.py`、`eval_p2r14_*.py`、旧 bank/queries/audit/corrected/DB、`p2r13_manifest.json`、`models/bge-reranker-base/*`、MiniLM snapshot 文件；
  - Python 3.14 + `definitions_v3.N` + SQLite 只读：48 units acceptable 重算（0-based 与 1-based 双向）、空集、multi-acceptable、shared docs/chunks、A_doc≠B_doc、doc overlap、query/doc components、near-dup LCS（三种定义对照）；
  - Python 3.14 读 `p2r14_gold_units.json` 与 bank 逐字段比对（48/48 units、24/24 queries）；
  - Python 3.11 + `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`：`AutoTokenizer.from_pretrained` 分别用 MiniLM snapshot 与 `models/bge-reranker-base` 做 tokenizer-only 统计（旧 DB 1524 chunks、24 queries、24×1524 全 pair 上界）；
  - Python 3.14 只读 `p2r14_retrieval_raw.json` + `p2r14_rerank_results.json`：独立 RRF 重算、ZH_RRF vs P2R-7 corrected 比对、permutation/候选合法性、primary/all@10 对照、敏感性、churn、CI/LODO 复算（**不运行脚本、不重新打分**）；
  - 静态阅读 `eval_p2r14_rerank.py`、`eval_p2r14_metrics.py`、`build_p2r14_gold.py`、`p2r14_selfcheck.py`、`p2r14_manifest.py`、`p2r14_prereg.md`、`p2r14_report.md`。
- **未运行**：`eval_p2r14_rerank.py`（会重跑 MiniLM/BM25/CrossEncoder 并覆盖 `p2r14_*`）、`eval_p2r7_decomp.py`、`eval_p2r12_retrieval.py`；未对 bank 做任何检索/rerank 打分。

## 2. 资产哈希快照

### 2.1 P2R-14 文件（现值；21:46–21:53 核对）

| 文件 | sha256 | 备注 |
|---|---|---|
| `p2r14_proposal.md` | `afcb04fcac6d990be03fab146788d123cc6ff073930dfa94a253b00c6a4e40c1` | 21:44:50，7743 B |
| `advisor_prompt_p2r14.md` | `079ee585a737fcb11839060ece26da64d432a5eaa9086ccd54a96408e2df55b5` | 2187 B |
| `advisor_reply_p2r14.md` | `2661fb9344d00d5429c124c3d3c114493564e2b6c655281a849045bc0acb6f66` | 5015 B |
| `p2r14_prereg.md` | `e192dd0012be88c59e0a1b2eed096525754cc9cc5da3b0fedd7e6bb95ce4db44` | 21:45:59，9956 B；**mtime 先于 raw（21:47:57），且与 manifest 一致**；但 raw/results meta 未嵌其 sha |
| `build_p2r14_gold.py` | `0b3a91a6a0ac5ceea9843a6501d6e93f8e70ebc116550324b702ace536cf5082` | 21:45:40，4120 B |
| `p2r14_gold_units.json` | `e5299bd85bde926f3785a39a9edb60875c3d51abb938958de638d50f20a18461` | 21:45:40，21314 B |
| `eval_p2r14_rerank.py` | `cb0f735e42ddba70332d369ace3fbc12969858a61785436b0873d1d32695935a` | 21:46:19，11448 B |
| `eval_p2r14_metrics.py` | `86479acaf852bdbfe8ebb4d3698e7c2acacfcbb6844442c3ef2ff25941418de2` | 21:46:40，20887 B |
| `p2r14_rerank_run.log` | `692c729f3c4dca2f586e9d89343ef9444f58ad5072b45a6676e703b220ce5ea6` | 21:47:57，3301 B |
| `p2r14_retrieval_raw.json` | `fa00cb9a1099c7d4aeb9547cf54a77de833a1a0492f79b214e9e9781af38b2a0` | 21:47:57，328847 B（运行产物；只读复核） |
| `p2r14_rerank_results.json` | `c46cf2e2c179b3c3b39b84014edc26e1dcd90b37db8d712211ad0c5a4df918bb` | 21:48:05，36702 B |
| `p2r14_selfcheck.py` | `0cd09a5f00fbad59347adc73a39c4ee1f29e818f7126b8cc5aa6b8f2fc2151bb` | 21:48:19，4328 B |
| `p2r14_selfcheck.json` | `74ac062eb6df706fa95d03e0945a73a3dfb40f1e84cb97ccf51029ce55cd9fdd` | 21:48:19，1245 B |
| `p2r14_report.md` | `f429068c0aad0e41e83fecdf6c6f6e3de063b3027a30215c0efd0345b5283ac1` | 21:49:15，9522 B |
| `p2r14_manifest.py` | `e5d365feabe7c3336842c4dfb2443f81d7336ba2778f02b450228ef31433fefa` | 21:49:32 |
| `p2r14_manifest.json` | `97c1a1c7ee019409a778af7c5618f1452702363f46362909ad27a8dec149434c` | 21:49:33；**含 worker22/23 两项 `missing` + 重复 `p2r6b_bank.json` 条目** |

### 2.2 只读资产（与已知值/ manifest 一致）

| 文件 | sha256 | 备注 |
|---|---|---|
| `p2r6b_bank.json` | `c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33` | 40253 B；24 queries/48 units |
| `p2r7_queries_en.json` | `649cd9cd4be3427e4719da434393fe12a5c41d03cb91a650dc744792bf29764f` | 8626 B；24 条，含 pid/query_zh/query_en |
| `p2r7_audit_results.json` | `38a77ce76accf409d6e39d5da69ccbff9a7716263b4275b5b1f1635538f79191` | 39915 B；`translation_bank` HP03 fail |
| `p2r7_retrieval_results_corrected.json` | `e32e7548b1d16d632ffceb097d3f0a101e371ec11f168573247d1c7b3550f354` | 225082 B；D_B100 top5/10/50（仅前 50 位） |
| `rag_p2_arxiv_bge.db` | `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e` | 1524 chunks / 330 docs；`chunks(id,doc_id,heading,text,embedding)`，id∈[1,1524] |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | 1241 chunks / 255 docs（只读对照） |
| `definitions_v3.py` | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | 2174 B |
| `p2r13_manifest.json` | `1fae76920f191edebbc4a9ec92bd9b05babc409445e88798a984c10c73a5d457` | 用于 protected 对照 |
| `p2r9b_ext_docs.json` | —（未存 hash） | 255 docs，与 ext DB 255 docs 完全一致；含 topic_batch（旧 bank 无映射） |

### 2.3 模型资产

- **Reranker `models/bge-reranker-base`**（与 P2R-13 manifest 逐项一致；meta revision `2cfc18c9415c912f9d8155881c133215df768a70`）：
  - `config.json` `289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708`
  - `model.safetensors` `ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd`（1,112,206,140 B）
  - `tokenizer.json` `9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e`
  - `tokenizer_config.json` `a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b`
- **MiniLM snapshot** `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（`models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2`）：
  - `config.json` `6300193cb75e01cf80c96decef7187dfb33094d97cc1490b7ead6ff134476e4e`（`max_position_embeddings=512`）
  - `sentence_bert_config.json` `70f4448f31320443fe3557cacea5abf2dcc4915dda8c80646bec9f3bb0aa5a1f`（默认 `max_seq_length=128`）
  - `tokenizer.json` `2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8`（`model_max_length=512`）
  - `tokenizer_config.json` `5036ea374ffedd706e3bef33e2e0d6953cb868ef8a490e76e32ba0faa37a6b9b`
  - `model.safetensors` `eaa086f0ffee582aeb45b36e34cdd1fe2d6de2bef61f8a559a1bbc9bd955917b`
  - `modules.json` `8f4b264b80206c830bebbdcae377e137925650a433b689343a63bdc9b3145460`；`1_Pooling/config.json` `4be450dde3b0273bb9787637cfbd28fe04a7ba6ab9d36ac48e92b11e350ffc23`
  - **缺口**：prereg/脚本只记录 snapshot ID 字符串，**未断言 MiniLM 文件 sha**；建议把上述 hash 写入 manifest/断言（P1）。

## 3. 审计点 1：Gold/结构（实测）

| 项 | 实测 | 判定 |
|---|---|---|
| 旧 DB 规模 | 1524 chunks / 330 docs；id 1..1524 连续；无空 text/heading（0/0）；chunks/doc 2–8（中位 5） | PASS |
| 0-based 约定 | 代码与 bank 使用 `index = chunks.id − 1`（0..1523）；bank `acc1/acc2` 是 0-based 索引 | PASS（但 prereg/报告未显式写 "SQLite id 1-based → 索引 0-based=id−1"，P1） |
| Gold 重算 | `definitions_v3.N(quote) in N(text)`（body text）重算 48 units：**48/48** 与 bank `acc1/acc2` 逐集合一致 | PASS |
| 1-based 负控 | 把重算值 +1 后与 stored 比对：匹配 **0/48**（本审计独立复算）；stored 最小/最大 id 16/1478 | 事实 PASS；**脚本断言空式（P0-2）** |
| 空 acceptable | 重算 0/48 空；stored 0/48 空 | PASS |
| unit 大小 | 46×1 + 2×2 = 50 acceptable slots，distinct acceptable chunks **48** | PASS |
| multi-acceptable | **HP13-A = [479,480]**、**HP31-B = [423,424]**（各 2）；其余 46 unit 各 1 | PASS |
| docs / slots | **46 unique docs / 48 doc slots**（44 docs 用 1 次，2 docs 用 2 次，max reuse 2） | PASS |
| shared docs | **2**：`arxiv:2502.03373`（HP03-A、HP39-A）、`arxiv:2504.03234`（HP03-B、HP12-A） | PASS |
| shared acceptable chunks | **2**：chunk **630**（HP03-A、HP39-A）、chunk **590**（HP03-B、HP12-A）；涉及 queries {HP03,HP12,HP39} | PASS |
| A_doc≠B_doc | **24/24** | PASS |
| doc-ID overlap | 旧 DB 330 docs ∩ ext DB 255 docs = **0**；旧 bank 46 docs ∩ ext 255 docs = **0**；旧 bank ∩ P2R-10 bank 43 docs = **0** | PASS（`build_p2r14_gold.py:43-46` 只核 46 bank docs，未核 330；P1） |
| query components | 按共享 doc：**22**（一个 3-query 组件 {HP03,HP12,HP39} + 21 singleton） | PASS |
| doc components（数据依赖图，docs 为节点、query 为 A–B 边） | **22**（一个 4-doc 组件 `{2502.03373, 2504.03234, 2505.04955, 2510.13166}` + 21 个 2-doc 对；无 singleton） | PASS（未写入 gold/results，仅本审计计算） |
| near-dup quotes | N 归一后**最长公共子串**≥15：`HP03-B/HP12-A = 51`、`HP08-A/HP32-A = 24`（仅 2 对）；复算一致 | PASS（定义未写明，P1） |
| gold 文件与 bank | `p2r14_gold_units.json` 48/48 units（pid,label,doc_id,quote,acceptable）与 bank 逐字段一致；24/24 queries 一致 | PASS |

**near-dup 定义敏感性（实测）**：用 N() 归一化 + 最长公共**子串**（连续）得 2 对（51/24，与 gold 一致）；若用 N() 归一的**子序列** LCS 则 51/39 且 1124 对 ≥15（不成立）；若用 raw 小写**子串** ≥15 则多出 2 对边界：`HP23-B/HP28-B=15`（`" candidate set "`）、`HP10-B/HP25-B=15`（`" representation"`）。→ 「LCS」必须在 prereg/产物中定义为 **N() 归一后的最长公共子串**，并记录阈值敏感性。

**脚本缺陷**：`build_p2r14_gold.py:23` 的 `assert acc1!=acc and len(acc1)==len(acc)` 恒真（acc1 是 acc 逐元素 +1，非空时必不等、长度必等），从未检查 `acc1 == stored` 的数量；`:67` 直接硬编码字符串 `"gold_verify": "48/48 sets equal; 0 empty; 1-based negative 0/48"`。`eval_p2r14_metrics.py:39-44` 同样把 `gold_1based += 1` 并 `assert == 48`，输出 `checks['gold_1based_negative_ok']=48` —— 字段名与 prereg 的「0/48」相反，读者会误读。（本审计独立复算确认真实 1-based 匹配为 0/48，所以**数值结论未受影响**，但检查不能自证，P0-2。）

## 4. 审计点 2：翻译/审计披露

- **对齐**：`p2r7_queries_en.json` 24 条，pid 顺序与 `p2r6b_bank.json` **24/24 相同**；`query_zh` 与 bank `query` 24/24 一致；`query_en` 无空值（0/24）。raw 的 `per_query[p].query_en` 与 `p2r7_queries_en.json` 24/24 一致；`query_zh` 与 bank 24/24 一致（本审计只读复算）。
- **P2R-7 `translation_bank` 审计字段**（`p2r7_audit_results.json`，24 条）：
  - `fidelity_ok`: 23 true / **1 false（仅 HP03）**；
  - `entities_ok`: 24 true；`no_added_answer`: 24 true；`no_expansion`: 24 true；
  - HP03: `{"fidelity_ok": false, "entities_ok": true, "no_added_answer": true, "no_expansion": true, "issue": "修饰范围错位", "reason": "长链推理限定仅修饰奖励塑形，未覆盖可验证奖励信号"}`。
  - **无 `critical` 字段**。判定：属「保真度的修饰范围」问题（长链推理仅修饰 reward shaping，未覆盖 verifiable reward signals），但未增删实体、未加答案、未扩张；非实体/事实级致命错误；按 prereg 作 ITT 主分析 + exclude_HP03 敏感性，不重译/不改译。
- **区分**：`audit['fidelity']`（对应 `translation_subq` 分解的 `fidelity` 字段）24 条中 **HP07、HP17 为 pass=false**；这是「子查询拆分保真」审计，**本轮不用分解**，不可与 HP03 的 bank 翻译审计混为一谈。`translation_subq` 48 条四字段全 true。
- **敏感性**：`eval_p2r14_metrics.py:229` 有 `exclude_HP03_translation_fail`；实测 n=23，rerank 7 vs base 6（Δ+1，b=5,c=4，未翻转）；报告 :47 一致。
- **HP03 与 shared/near-dup 叠加**：HP03 同时是 shared doc/chunk 与 near-dup 的一端，但 HP13/HP31 敏感性、drop HP03&HP12、drop HP03 各自可执行。

## 5. 审计点 3：复现/预检

### 5.1 MiniLM 与旧 corpus token（tokenizer-only，未 encode）

- 实际运行加载配置：`eval_p2r14_rerank.py:40-45` `SentenceTransformer(SNAP)` + `mini.max_seq_length=256` + `mini.tokenizer.model_max_length=256`，并 assert 两者 ==256 且 `max(tok_lens)<=256`、`>256=0`；raw meta 记录 `minilm_snapshot=e8f8c211…`、`minilm_max_seq_length=256`、`tokenizer_model_max_length=256`。
- 本审计独立（MiniLM tokenizer，`add_special_tokens=True, truncation=False`，文本 `heading+"\n"+text`）：
  - 1524 chunks：**min 12 / med 124（上中位）/ p95 154 / max 191**；**>256 = 0**；>128 = **675**（44.3%，与旧账 675/1524 一致）。
  - 仅 `text`（不含 heading）：min 5 / med 104 / max 167；>256=0。
  - 查询：`query_zh` 24–46 tokens、`query_en` 27–58 tokens，>256=0。
  - 注：raw 的 `old_token_min_med_max` 用 `sorted(tok_lens)[760]`；正确中位索引应为 `len//2=762`，但 124 处并列，实测 s[760]=s[762]=124，**数值无差**（P1 笔误）。
  - note：DB 自带 `embedding` BLOB 长度 2048 B = 512×fp32，**不是** MiniLM 384 维；脚本未使用它，正确重编码。

### 5.2 ZH_RRF 定义与 P2R-7 复现

- 定义（prereg §1、`eval_p2r7_decomp.py:142-152`、`eval_p2r14_rerank.py:96-101`）：`ZH_RRF_B100 = RRF_k60([dense_zh_top100, bm25(en_query)_top100], depth=100)`；`EN_RRF_B100 = RRF_k60([dense_en_top100, bm25(en_query)_top100], depth=100)`；RRF 排序键 `(-score, chunk_id)`；BM25 与 P2R-7/P2R-12 的 STOP/tokenize/k1=1.5/b=0.75 逐字符一致（已比对）。
- 参考文件：`p2r7_retrieval_results_corrected.json` D_B100 `details` 24 条（pid 对齐；top5/10/50 长度 5/10/50、前缀一致、unique、∈[0,1523]；original 与 corrected 的 D_B100 完全相同；slot_audit 与 D_B100 top5 一致）。**P2R-7 只存 top50（top100 未存）**，故只能复现 top5/top10/top50。
- **实测（只读复算 raw）**：raw `ZH_RRF_B100[:5]/[:10]/[:50]` 与 P2R-7 corrected D_B100 stored **24/24 逐位一致**（`preflight.rrf_mismatch_zh=[]`）。由 raw 组件独立 RRF 重算：EN_RRF **24/24**、ZH_RRF **24/24** 逐位一致。→ 复现与定义 PASS。
- **EN/ZH 共享 BM25**：raw 每 query 仅一份 `bm25_top100`，ZH/EN 两个 RRF 都引用它；长度均 100（`bm25 len set {100}`）。PASS。
- **EN dense ≠ ZH dense / EN RRF ≠ ZH RRF**：raw `en_eq_zh_dense=[]`、`en_eq_zh_rrf=[]`；本审计逐 query 比对均 **24/24 不同**。PASS。
- **负控**：RRF k=61 改变 **17/24**；中文 query 的 BM25（vs 英文 query BM25）在 **24/24** 不同。PASS（非恒真）。
- **未核**：raw 的 `dense_en/dense_zh/bm25` 无法与 P2R-7 组件直接比对（P2R-7 未存组件列表）；仅通过 ZH_RRF top50 与 P2R-7 对齐证明复现；本审计按限制未重跑 MiniLM/BM25。

### 5.3 候选池与 reranker 预检

- 候选池合法性（raw，24×100）：`dense_en_top100`、`dense_zh_top100`、`bm25_top100`、`EN_RRF_B100`、`ZH_RRF_B100` 全部长度 100、unique=100、int、∈[0,1523]；EN pool 并集 **1037** unique chunks。
- 脚本断言：`eval_p2r14_rerank.py:107-108` 只对 `rzh/ren` 查 unique（未查 dense/bm25 的 unique，推导上必 unique）；未记录 BM25 分数/实际匹配数；P1 小项。
- reranker 模型：`CrossEncoder(models/bge-reranker-base, device='cuda', local_files_only=True)`；assert `ce.tokenizer.model_max_length==512`；hashes/revision 与 P2R-13 同（§2.3）；raw meta `crossencoder_activation=Sigmoid()`、`max_length=512`、`batch_size=32`、`dtype=float32`、`device=cuda`、python 3.11.9。PASS。
- **截断（先于打分）**：
  - 本审计静态全上界：24 `query_en` × 1524 旧 body text = 36576 对，bge-reranker tokenizer `truncation=False, add_special_tokens=True`：**min 32 / med 140 / p95 174 / max 225；n>512=0**；per-query max 194–225；unique chunk max 225。→ 任何 24×100 子池必 ≤225。
  - 实际 preflight（raw）：2400 对 **min 33 / med 147 / p95 174 / max 196**；`n_gt512=0`；`unique_chunks=1037`、`unique_chunks_gt512=0`；合成负控 `synthetic_long_pair_tokens=960 >512`。PASS。
  - **实现 bug（P1）**：`eval_p2r14_rerank.py:123-131` 的 `unique` 以 chunk 为 key，仅记录首次遇到该 chunk 时的那条 query 的 token 长度；因 query 长度不同，`unique_chunks_gt512` 严格说应是「跨 24 query 的 chunk 最大值」而非首条 query。实际 all-pair max=196 故值为 0 正确；修复：key 用 `(pid,chunk)` 或对 chunk 取 max，并写 `unique_chunks_max`、逐 query max。
- **permutation**：raw 24/24 `set(EN_RRF_B100)==set(rerank_top100)`、len=100、unique=100（本审计独立核对）。PASS。
- **重复评分**：raw `all_max_abs_score_diff_repeat_shuffled=1.505e-6` ≤1e-4；`top5_mismatch_repeat=[]`；per-query maxdiff 3.8e-10…1.5e-6；重复为「pass1 原序 + pass2 按 chunk_id 排序换序」，无同序 bitwise 重复（自检 deviation note 已披露）。PASS（按 prereg 口径）。
- **tie 实况**：3/24 query 有等值 tie（每 query 1–2 个，distinct 98–100）；分数范围 3.7e-5…0.998；`order()` 用 `(-score, chunk_id)`；重复换序 top5 稳定。**tie 负控为 inline 复写 `sorted(...)`（`eval_p2r14_rerank.py:154-158`、`selfcheck:30-34`），未调用实际 `order()` 函数** → 若 `order()` 的 key 回归为 `(-score)` 该负控仍绿（P1）。
- **受保护文件**：raw `protected_sha_before==protected_sha_after`（9 项）+ 4 项硬编码 sha 断言（bank/queries/corrected/old DB）。PASS（前后不变）；但清单与 prereg §0 不一致（P1，见 §8）。

## 6. 审计点 4：Reranker 输入与旧 corpus 支持

- 配置与 P2R-13 相同：`bge-reranker-base`（`XLMRobertaForSequenceClassification`，单 logit → Sigmoid），`(query_en, body text)`，`max_length=512`，`batch_size=32`，tie `(-score, chunk_id)`，离线 CUDA fp32；raw meta 与原 P2R-13 meta 一致（revision `2cfc18c9…`、4 个模型文件 sha 全同）。
- **旧 corpus 支持**：旧 DB 1524 chunks 全部有非空 `text`（0 空）与 heading；body text token 长度 max 196（实际池）/225（全 corpus）≪512；不需要额外预处理。`text` 仅第一 chunk 常含标题（337/1524 以 heading 前 30 字符开头），其余为正文；与 ext DB 的 `text` 语义一致（同一抽取器 schema；ext DB 亦 0 空）。PASS。
- 提醒：reranker 输入是 **body text only**（不含 heading）；MiniLM/BM25 输入是 `heading+"\n"+text`。两者不同是 P2R-7/P2R-13 的既有设计，prereg §1 已写明（"chunk=heading+\\n+text" 用于检索；reranker 输入 "chunk body text"）。PASS。

## 7. 审计点 5：数据/敏感性（含已落盘产物只读复算）

- **shared 成组**：shared docs `{2502.03373, 2504.03234}` → queries **{HP03,HP12,HP39}**（3 条）；shared chunks `{630→HP03/HP39, 590→HP03/HP12}` → queries **{HP03,HP12,HP39}**（3 条）。→ prereg/proposal 的 "exclude shared-doc queries" 与 "exclude shared-chunk queries" 是**同一子集 n=21**（删 {HP03,HP12,HP39}）；leave-one-shared-doc-out（2 个）与 leave-one-shared-chunk-pair-out（2 个）也分别**同一对子集**（删 {HP03,HP39} 或 {HP03,HP12}，n=22）。即 shared/chunk **6 个标签实为 3 个不同子集**；`drop_HP03_HP12_near_dup` 又与 {HP03,HP12} 同集 → shared/near-dup **9 个标签共 5 个不同子集**（另 2 个为 {HP08,HP32} n=22、{HP03,HP12,HP08,HP32} n=20）。报告 :46 把它们并列列出但未注明等价，易高估独立敏感性数（P1）。
- **敏感性可执行性/实际值**（从 results/raw 只读复算，均 all5）：
  - exclude shared doc = exclude shared chunk：n=21，7 vs 5（Δ+2，b=5,c=3）；
  - leave-one doc 2502.03373 = leave-one chunk pair HP03_HP39：n=22，7 vs 6（+1）；
  - leave-one doc 2504.03234 = leave-one chunk pair HP03_HP12：n=22，7 vs 5（+2）；
  - drop HP13 n=23 8 vs 6（+2）；drop HP31 n=23 8 vs 6（+2）；drop both n=22 8 vs 6（+2）；
  - exclude HP03 n=23 7 vs 6（+1）；drop HP03&HP12 n=22 7 vs 5（+2）；drop HP08&HP32 n=22 7 vs 6（+1）；drop both near-dup pairs n=20 6 vs 5（+1）。全部 Δ≥+1，无反向。
- **multi-acceptable 口径**：`unit_cov` 用 `set(u['acceptable'])` 任一命中；`all_required_units` 要求 A、B 两 unit 各任一命中；`churn`/`first` 遍历整个 acceptable 列表（已修 P2R-13 的 `acceptable[0]` 偏好）；unit-level 敏感性：排除 HP13/HP31 的 micro@5 base 59.09% vs rerank 56.82%，multi-only 50% vs 50%。PASS。
- **无 topic 映射**：旧 bank 无 topic_batch；prereg 声明 `topic_cluster_unavailable`；results 每个 contrast 的 `topic_cluster_CI_posthoc = {"status":"topic_cluster_unavailable",...}`，不报 topic bootstrap。PASS。（`p2r9b_ext_docs.json` 的 topic_batch 只覆盖 ext docs，旧 bank 无映射。）
- **LODO 46 docs**：metrics `lodo_doc` 遍历全部 46 docs，删使用该 doc 的所有 query（共享 doc 不拆，n_rem=22；其余 44 docs n_rem=23）；results 存 min/max/n_docs=46/sign_flip/hit_zero。all5：`[4.35, 23, arxiv:2402.09906]`…`[13.04, 23, arxiv:2512.24092]`，sign_flip=false、hit_zero=false；all10：`[-22.73, 22, arxiv:2502.03373]`…`[-13.04, 23, arxiv:2511.00505]`，sign_flip=false。**报告 :39 写 "n=23" 未注明 2 个 shared doc 为 n_rem=22**；且 results 只存 min/max 未存 46 行全表（prereg C07 "LODO doc 46 完整" 应落全量或 n_rem 分布，P1）。
- **query components**：22（gold `query_connected_components=22`、results meta 一致）；doc components（数据依赖图）22（本审计计算，未落盘）。
- **已落盘结果的只读复核**（**注意：运行发生在 21:47，早于本审计落盘；以下只是核对报告数字，不是本审计打分**）：
  - 由 raw+gold 独立复算 primary：all@5 base **6** → rerank **8**（Δ+2，b=6,c=4,tie=14）；all@10 base **18** → rerank **14**（Δ−4，b=3,c=7,tie=14）；permutation/候选不变性 24/24 true；ZH_RRF 11/18；BM25 6/16；candidate_all 23/24、candidate recall 97.92%、doc_coverage 24/24 两臂相同；top5 churn 均值 2.167（23/24 query）、order churn 4.375；gold slots 1.208→1.167、non-gold 0.792→1.083；effective clusters=9（<10）；pigeonhole denom min/med/max=4/24/52、zero_weight=0；node denom 7/23/46。**均与 `p2r14_report.md`/`p2r14_rerank_results.json` 一致**。
  - 结论边界：primary 同向（+2，但小于 P2R-13 的 +5），all@10 反向（−4）；advisor Q4 允许的表述为“该外部旧 bank 的探索性 primary 结果与 P2R-10 方向一致”，报告 :11/:43/:52 也明确标注 all@10 不同向、非确认/非泛化 → 表述基本合规。

## 8. 审计点 6：阻止冻结/必须修改清单

> 说明：打分已于 21:47 落盘；以下 P0 项中若涉及脚本空式/缺口，**不得事后改脚本重跑择优**（违背 Stop 线）；只能 (a) 如实记录为偏离并补独立审计证据（本文件），(b) 若要修正，须作为新的 post-hoc 分析并明确标注，不得覆盖/替换本轮。

### P0（冻结合规性/审计门；必须记录或修改）

1. **审计先行失效与前向引用**：`p2r14_prereg.md:3`、`p2r14_report.md:3` 把 `worker_p2r14_design_audit.md`（Worker22）与 `worker_p2r14_stats_audit.md`（Worker23）列为依据；但 `p2r14_manifest.json`（21:49）两文件均为 `missing`，实际 run 21:47 先于两审计落盘（本审计 21:5x 才落盘；stats audit 仍缺）。→ 不得声称“审计通过后才运行”；须在 report/manifest 记录偏离、标明本审计为**运行后设计/资产复核**，stats audit 完成后重新生成 manifest；若协议要求审计签字在打分前，本轮不能称 prereg-compliant。
2. **1-based 负控空式 + 字段误标**：`build_p2r14_gold.py:23` `assert acc1!=acc and len(acc1)==len(acc)` 恒真；`:67` 硬编码 `"1-based negative 0/48"`；`eval_p2r14_metrics.py:39-44` 计 `gold_1based=48` 并写入 `checks['gold_1based_negative_ok']=48`。修复：`assert sum(1 for u if sorted(u+1)==stored)==0`，字段写 `gold_1based_match_n=0/48`（本审计独立复算确认真值 0/48）。
3. **`checks` 硬编码 / 不可自证**：`eval_p2r14_metrics.py:288-290` `m_eq_2_all/micro_equals_macro/permutation_ok/candidate_invariant=True` 硬编码（`candidate_invariant` 未逐 query 计算 `candidate_all/cov/doc_coverage` 恒等；虽由 `set(EN)==set(rerank)` 推得，但字段应写计算后的 `candidate_identity_n=24`/`permutation_n=24`；`gold_48_48_sets_recomputed` 真算了但 `gold_1based` 空式）。`p2r14_selfcheck.py:24-26` 只算 permutation，未算 candidate 指标逐 query 恒等。
4. **gold 复算未与 bank 交叉断言**：`eval_p2r14_metrics.py:35-44` 用 **gold 自己的 quote/doc** 重算并与 gold 的 acceptable 比，未 assert gold 的 pid/label/doc_id/quote/acceptable == bank 的 `quote1/quote2/A_doc/B_doc/acc1/acc2`；若 gold 建错（quote 改错）仍自洽。修复：先逐 unit 断言 `gold == bank`（本审计已核 48/48 一致），再重算。
5. **报告扫描未执行 + 朴素扫描误报**：prereg C07/Stop 要求「报告标签/禁词扫描；注入坏样本必红；缺 `confirmatory_supported=0` 必红」，但 `p2r14_selfcheck.py:50-54` 只对构造字符串做 scanner selftest，**未扫 `p2r14_report.md`**；本审计实测朴素扫描 report 会命中 3 个否定语境（`外部验证成功`、`独立验证`、`reranker 有效`，均在「不称/不是」句）。修复：定义扫描范围（结果/结论段，或排除“不能说的话/边界”章节），显式加否定排除规则，实际扫描报告并落盘；否则 Stop 线「报告扫描失败」未被真正执行。

### P1（强烈建议/披露）

6. **protected 清单不一致**：`eval_p2r14_rerank.py:15` PROTECTED 缺 prereg §0 宣称的 `p2r11_*`、`definitions_spec.md`、`metric_registry.md`，也缺 `p2r7_retrieval_results.json`（原始）、`eval_p2r7_decomp.py`、`p2r14_prereg.md`、`p2r14_gold_units.json`；`p2r7_audit_results.json` 只有 before/after 无已知 sha 断言。`p2r14_selfcheck.py:42-49` 对 8 个文件用 `p2r13_manifest.json` 找期望 sha，其中 4 个（bank/queries/corrected/audit）不在 p2r13 manifest → `null`，而 assert 只要求 `is not False` → **4 项实际未对照任何 manifest**。补齐断言/重算 selfcheck。
7. **`unique_chunks_gt512` memo bug**：`eval_p2r14_rerank.py:123-131` 按 chunk 单 key 缓存首条 query 的长度；应改为 `(pid,chunk)` 或对 chunk 取 24 query 最大，并写 `unique_chunks_max`、逐 query max（prereg C05 要「逐 query max」）。实际值为 0 正确（全上界 225）。
8. **tie 负控未走 `order()`**：`eval_p2r14_rerank.py:154-158` / `selfcheck:30-34` 用 inline `sorted` 复写；应调用实际 `order(shuffled, [0.0]*100)` 并断言等于 `sorted(shuffled)`，另写一个错 key `(-score)` 版本证明可红（机制自证）。
9. **`prereg_sha256` 未入 raw/results meta**：raw meta 只有 `'prereg':'p2r14_prereg.md'`；manifest 21:49 才事后绑定 `e192dd…`。虽 mtime（21:45:59 < 21:47:57）与 hash 支持 prereg 先于运行，仍应在 raw/results meta 记录 `prereg_sha256`（事后补记须注明）。
10. **prereg C03–C07 若干项未落盘/未实现**：
    - C04「由 raw dense/bm25 独立 RRF 重算 24/24」：脚本未实现（本审计只读独立重算 24/24；建议写入 selfcheck）；
    - C03「BM25 实际长度记录」：未落盘（仅 assert len==100）；
    - C05「逐 query max / 记录 body only」：raw `token_stats` 无 `per_query`；`body only` 只在代码；
    - C06「同序重复」未做（已作为 deviation note）；换序用 `sorted(cands)` 而非随机 permutation（prereg 写的就是按 chunk_id 排序，一致）；
    - C07「bootstrap 同 seed 一致/换 seed 变化」已由 selfcheck 合成值检查；但未对实际 qboot 做 same-seed/换-seed；LODO 全表未落盘（仅 min/max/n_docs）。
11. **敏感性重复子集未披露**：shared/chunk **6 个标签实为 3 个不同子集**（n=21 {HP03,HP12,HP39}；n=22 {HP03,HP39}、{HP03,HP12}）；`drop_HP03_HP12` 又与 {HP03,HP12} 同集 → shared/near-dup **9 个标签共 5 个子集**。报告/JSON 应注明等价关系，避免当作独立佐证；proposal 的「exclude shared-doc queries（2 docs → n=20?）」实为 n=21。
12. **near-dup LCS 定义未写明**：`build_p2r14_gold.py:47` 注释写「>=20」但代码 `>=15`；「LCS」实为 N() 归一的**最长公共子串**（子序列会得 1124 对）；raw 小写子串 ≥15 另有 2 对边界（`HP23-B/HP28-B`、`HP10-B/HP25-B`）。须在 prereg/产物定义并附边界敏感性。
13. **`build_p2r14_gold.py` 未断言期望常量**：HP13-A/HP31-B 尺寸、shared docs 名、shared chunks 630/590、unique_docs=46、components=22、near-dup 列表均只是输出，未断言；`acc1!=acc` 空式（同 P0-2）；overlap 只核 46 bank docs vs ext，未核 330 旧 DB docs（本审计已核两者 0）。
14. **报告/元数据小误**：
    - `p2r14_report.md:14` 「20 overlap 0」应为「P2R-10 ext overlap 0」；
    - `:39` LODO「n=23」应写 n_rem=22/23（2 shared docs 为 22）；
    - `:46` leave-one 敏感性未注明与 chunk-pair 同集；
    - `p2r14_manifest.py:7,8` 文件列表 `p2r6b_bank.json` 重复两次；manifest 需在审计/统计审计落盘后重建；
    - `eval_p2r14_metrics.py:15` 未断言 labels == {'A','B'}；`:35-44` gold 未与 bank 交叉（P0-4）；
    - raw `old_token_min_med_max` 中位索引 760 vs `len//2=762`（值相同 124）；
    - `eval_p2r14_rerank.py:45` old token 断言只有 max/gt256，无 gt128 记录（本审计补 675）。
15. **DB 索引约定措辞**：prereg C02「0-based 0–1523」与 DB `id` 1..1524 并存；应明写「DB `chunks.id` 1-based；bank acc 与候选索引 0-based = id−1（脚本 `r[0]-1`）」，避免误用 DB id（若误用，gold 0/48 会 fail-closed，但候选池会 ID 错位 1）。
16. **MiniLM 文件 hash/库版本记录不全**：脚本只记录 snapshot ID 与 256/256；建议补 §2.3 的 MiniLM 文件 sha、库版本、`allow_tf32/precision`、`jieba.__version__`（P2R-12 有记录，P2R-14 未）。

## 9. 关键证据索引（文件:行）

- `p2r14_prereg.md:3`（引用 Worker22/23 审计）、`:6-10`（标签/披露/保护清单）、`:13-15`（primary/固定流程/删除 EN-ZH）、`:18-24`（C01–C07）、`:28-31`（指标/统计/敏感性/边界）、`:34-35`（Stop/禁语）。
- `p2r14_report.md:3`（引用审计）、`:7-11`（外部 bank/翻译/边界）、`:14-20`（预检/执行/自检）、`:26-29`（臂表）、`:39-43`（primary/all10/P2R-13 并列）、`:46-48`（敏感性）、`:51-52`（结论边界）。
- `build_p2r14_gold.py:11-13`（1524/330/0-based）、`:16`（A≠B）、`:19-24`（重算+空式的 1-based 断言）、`:26-30`（shared/multi）、`:32-42`（components）、`:43-46`（ext overlap 仅 46 docs）、`:47-63`（near-dup 注释 >=20/代码 >=15）、`:64-71`（硬编码 gold_verify）。
- `eval_p2r14_rerank.py:15`（PROTECTED）、`:18-21`（hash 断言）、`:30-36`（pid/chunks cid−1）、`:40-45`（MiniLM 256/old tokens）、`:79-89`（BM25/RRF/dense）、`:93-116`（复现/en_eq/负控）、`:122-131`（token stats/unique memo）、`:138`（order key）、`:139-153`（重复/Stop）、`:154-158`（常数 tie 负控）、`:159`（protected after）、`:167-172`（meta/preflight）。
- `eval_p2r14_metrics.py:15-25`（结构/shared）、`:35-44`（gold 重算/空式 gold_1based）、`:105-190`（contrast/统计/无 topic/topic unavailable）、`:220-247`（敏感性/unit_metrics）、`:250-252`（ZH 复现摘要）、`:288-290`（硬编码 checks）。
- `p2r14_selfcheck.py:17-18`（结果断言）、`:20-22`（ZH 复现）、`:24-26`（permutation）、`:28-29`（token/repeat）、`:30-34`（tie 负控）、`:35-41`（bootstrap 合成）、`:42-49`（protected vs p2r13，4 个 null）、`:50-54`（scanner 仅 selftest）。
- `p2r7_audit_results.json`：`translation_bank.HP03`（fidelity_ok=false/issue/reason）；`fidelity`（HP07/HP17 pass=false，子查询分解，非本轮用）。
- `eval_p2r7_decomp.py:30-48`（0-based gold/1-based 负控/BM25）、`:88-152`（D_B100 与复现检查）、`:212-223`（arms）。
- `p2r7_erratum.md`（D_B100 未受拼接 bug 影响；已核 original==corrected details）。
- 命令与实测输出：见 §1–§7（sha256、SQLite 只读、Python 3.14 复算、Python 3.11 tokenizer-only、raw 只读复算）。

## 10. 未核与限制

1. **未对 bank 运行检索/rerank 打分**：本审计未重跑 MiniLM dense、BM25、CrossEncoder；`p2r14_retrieval_raw.json` / `p2r14_rerank_results.json` 是 21:47–21:48 由设计方运行产生的**既有产物**，本审计只做只读复核，不为其打分细节背书。
2. **P2R-7 组件级复现未核**：P2R-7 未存 dense/BM25 组件列表；仅能验证 ZH_RRF top5/10/50 与 P2R-7 stored 一致（24/24）及 raw 内部 RRF 自洽（24/24）；无法证明 raw 的 dense/BM25 与 P2R-7 当年逐位相同（需重跑检索才有，但本审计被限制不打分）。
3. **实际脚本执行未核**：本审计静态阅读脚本；raw/results/selfcheck 与脚本一致（hash 链、输出字段、日志），但未逐行 trace 运行。
4. **统计审计（Worker23）未出**：`worker_p2r14_stats_audit.md` 仍 missing；`p2r14_manifest.json` 在审计后未重建。
5. **文献未核**：proposal 引用的 arXiv:2212.06121 / arXiv:2403.10407 仅背景 snippet，未联网/未读全文；不得作前提。
6. **topic 映射**：旧 bank 无 topic_batch；未尝试从 ext docs 映射（不应事后加）。
7. **文件动态变化**：21:46–21:49 期间 `p2r14_*` 陆续落盘；本审计 hash 为 21:5x 现状；此后若有改动须重核 hash/重审差异。
8. **near-dup 之外的同主题/同作者依赖**：仅按 quotes LCS 与 shared doc/chunk 量化；同作者/模型家族依赖（DeepSeek/Hy4.1）为设计披露项，不可统计校正。

## 11. 必须修改清单 ≤500 字摘要

审计结论：数据/资产可用，但冻结审计门与自证检查不成立。PASS：旧DB 330 docs/1524 chunks、0-based；48/48 acceptable 与 bank acc 一致、0空、1-based 0/48；46 docs/48 slots、2 shared docs/chunks(630/590)、HP13-A 479/480、HP31-B 423/424、A≠B 24/24、旧/ext 0 overlap、22 query/doc components。翻译 24/24 对齐；translation_bank 23/24 fidelity_ok（HP03 修饰范围错位，其余三字段全 true）；ITT+exclude_HP03(+1)。ZH_RRF top5/10/50 与 P2R-7 corrected 24/24；独立 RRF 24/24；EN/ZH dense/RRF 24/24 不同；MiniLM 256（旧 chunk 12/124/191，>256=0）；reranker 同 P2R-13；静态 24×1524 max 225、实际 2400 对 max 196、n>512=0、unique 1037；permutation 24/24、重复 1.5e-6。P0：①prereg/report 引用未存在的 Worker22/23，run 21:47 先于审计、manifest missing；②1-based 负控空式且误标 48；③checks 硬编码；④gold 复算未与 bank 交叉；⑤report 扫描未实跑。P1：protected 4 项 null；unique_chunks memo bug；tie 负控未走 order()；raw 缺 prereg_sha256；C03–C07 缺项；shared 6 标签→3 子集；LCS 定义未写明。须记偏离，不得改脚本重跑择优。
