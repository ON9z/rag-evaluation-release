# Worker26 · P2R-16 独立设计/资产审计

- 审计日期：2026-12-28；本文件写入时点约 02:33–02:35（主流程 02:25 prereg → 02:26 gold/prompt → 02:29 翻译/审计 prompt → 02:30 审计 reply → 02:31–02:32 retrieval/rerank/results → 02:32–02:33 report/selfcheck）。
- 范围：只读静态审计。**本 Worker 未运行任何检索/翻译/rerank 打分/LLM，未改任何旧文件，未写任何 P2R-16 结果文件**；仅读取 JSON/SQLite/代码/报告、做 hash 与 Python 3.14 复算。
- 审计对象：`p2r16_proposal.md`、`p2r16_prereg.md`、`advisor_reply_p2r16.md`、`p2r10_pilot_validation.json`、`p2r10_semantic_audit_results.json`、`p2r10_bank.json`、`p2r9b_ext_docs.json`、`rag_p2_arxiv_ext_bge_b.db`、`definitions_v3.py`、`eval_p2r13_rerank.py`、`eval_p2r15_fusion.py`、`p2r15_prereg.md`，以及运行中/运行后出现的 `p2r16_*` 资产（逐一标时点）。
- 标记：`[实算]` = 本次独立复算；`[转述未核]` = 只引用未复算；`[未核]` = 本次未核。
- **时序声明（重要）**：本审计在 `p2r16_retrieval_raw.json` 与 `p2r16_results.json` 已产生之后返回，**不声称先于运行**；`p2r16_prereg.md`（02:25:53）本身写于翻译（02:29）与检索（02:31）之前；本审计与 Worker27 审计均属运行后复核（Worker27 时点 02:28，早于翻译；本文件晚于结果）。任何本条审计提出的披露/检查项均按“事后补记/报告修订”，不得写成运行前冻结的独立证据。

---

## 摘要（≤500 字）

静态复算：clean32−bank24 精确等于 8 pid（HQ32,33,34,35,36,38,39,40）；16 units/16 unique docs；Python 3.14.6 `definitions_v3.N`+ext DB body text 重算 16/16 与 acc1/acc2 一致、0 空、18 个 unique acceptable chunks、multi-acceptable 仅 HQ35-A/HQ40-A；8 条内部无 shared doc/chunk；库内 heading/body 0 空、quote 命中 heading 0/16。与 P2R-10 bank 实为 **1 doc + 1 acceptable chunk（632；HQ34-B = bank HQ10-B）**，且 **18/18 acceptable chunks、16/16 docs 曾出现在 P2R-11..14 候选列表**；18/18 与 5/8 topic 共享、7/8 同 author batch 应在 prereg/gold/results 同步披露（report/selfcheck 已补记，prereg/gold/results 仍缺）。翻译模板与 P2R-11 零 entity 模板等价（仅示例 id），实际翻译 8/8 QA 通过、header `deepseek-v4-flash`；Hy4.1 审计 8/8 全 true、无 issue、页脚 `Hy4.1 flash`；prompt 无 gold/arm 泄漏。实际 raw 预检通过：800 pairs、n_gt512=0、maxdiff=2.0e-6、FUSE permutation 8/8、BASE 复算 8/8、5 组 RRF 平局均按 chunk_id。主要缺陷：chunk 632 未写入 prereg/gold/results；审计/QA Stop 闸门未接入运行脚本；protected 清单/期望 hash 不全；`or True` 假断言、常数 tie 负控仅报告声称未实现、selfcheck 两项 hash 为 None 空式；1-based “0/16”需写明集合口径；proposal 与 prereg 的 bootstrap/LODO 口径冲突；metrics 缺 prereg 列出的多项指标。

---

## 1. 资产、哈希与时序

### 1.1 本次快照哈希 `[实算]`

| 文件 | 时点 | sha256 |
|---|---|---|
| `p2r16_proposal.md` | 02:25:12 | `5bbf13b8f2881a1871c03967fa4fa03acfd4f5c49dbed67a518b92cdfcaa338c` |
| `p2r16_prereg.md` | 02:25:53 | `8e4e32d6fdd39da74bb8b096d9d66d06bb29e5f8e8a5e67de240796a2337cc49` |
| `p2r16_gold_units.json` | 02:26:01 | `c0ea3bde4957714f595339433d7c20f594179f711c8c20db7235d980ba7c242b` |
| `p2r16_translation_prompt.md` | 02:26:01 | `1b89c05f12da355512d5115d3815d62865aaf255cfcf63121758a005600bf760` |
| `build_p2r16_gold.py` | 02:26:01 | `38fc980837155e32221cb2ab2158ffe77c9f1a93cd40388678c900aae32952d6` |
| `build_p2r16_trans_prompt.py` | 02:26:01 | `66e81f50b4b37cf586f2aa463c76ee76f9557a6aa9e8d14dec9cc95d79aa6951` |
| `p2r16_queries_en.json` | 02:29:20 | `0288a271b1b1457b9e19f3b119fd5b67d83efe87ddad08e2766be96e3fe28d35` |
| `p2r16_translation_reply.md` | 02:29:20 | `415a1b8e86c0fe3add2c75cd3b7319327ba94e5c4bc671f1218d3b819825e2ed` |
| `p2r16_audit_prompt.md` | 02:29:27 | `334ab0301a4cf37f16df220e1e6f1cb4b21c60857a10a142e2e1270364f0089b` |
| `build_p2r16_audit_prompt.py` | 02:29:27 | `c08895fc3288db8aaed7b9f140223c94da62546dfca0f8a567a5344208185413` |
| `p2r16_audit_reply.md` | 02:30:44 | `934e44c531b3b01e6908d0069ae0b9db1adeba4b495f0b53a86a656c03fcc7be` |
| `p2r16_audit_results.json` | 02:30:50 | `aa6bece1bdcca3ded15a6aad7b86981b716ba696c6e3c327cd7613b73fd88c75` |
| `eval_p2r16_heldout.py` | 02:31:03 | `83b8059e49bf40401ccc5a02dd00cf6fc79e482cb6dc76ddaf351ab8d08715f4` |
| `p2r16_retrieval_raw.json` | 02:32:09 | `e54f405556eb6159b19917968a8aed5051e6657bf8c73cc816a3ed889885718f` |
| `p2r16_run.log` | 02:32:09 | `f2fc79ef2f5a311df0bcc1bc6b52c6dff953b2f6bf52f3aba6882e0375b3c393` |
| `eval_p2r16_metrics.py` | 02:32:20 | `43c5776c44509ac497ae5a6f3916d1878bad259449f78aeac6d442f0cd9c5948` |
| `p2r16_results.json` | 02:32:20 | `93958136738963fb9579d8d167748f9d32eb47bd5a468ac692ca97ce8450f566` |
| `p2r16_report.md` | 02:32:47 | `55d3b7be6950daddca74a0f69ba8bc44d74faa130fafcaa14856f5bd76ec0a65` |
| `p2r16_report_check.py` / `.json` | 02:33:00 | `b66f1fd4a0c36aa7471e0137487036d3cb15ba061f287f248964c82f5ba252be` / `fde487db1f2638977a9eea16affdaec7013496400d0b3802ded570b437b84d7a` |
| `p2r16_selfcheck.py` / `.json` | 02:33:00–01 | `dec012ca4beb96df47924b67e725dbaaaea5626eede5872afe797dbc25e4799e` / `1b8616bc8799823cfa5b0854a76d9b6e7f6ce477cd0599f4bc181848a885de62` |

既有输入 `[实算]`：
- `p2r10_pilot_validation.json` `f306176bff3ce801bd0d3f6fba0ed116289b7aa8165eeab319636bb46a14c0f2`
- `p2r10_semantic_audit_results.json` `f62a3862c1552933e703e49b9ada89e89c0d3699dae9dbffeb4a502666d43782`
- `p2r10_bank.json` `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87`
- `p2r9b_ext_docs.json` `e434d064a4e03822dac3d032ca60e52a33866eeee119dfef67af37a11bc5c845`
- `rag_p2_arxiv_ext_bge_b.db` `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f`
- `definitions_v3.py` `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d`
- `p2r11_translation_prompt_bank.md` `41d0a3eeddbac517a9773002e777e236d94f0f7b06a147df674bd17c2ddc3614`
- `models/bge-reranker-base`: config `289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708`; model `ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd`; tokenizer `9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e`; tokenizer_config `a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b`
- MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（仅核对路径存在；模型文件 full hash 未在本审计落盘，标 `[未核]`）

### 1.2 实际时序 `[实算]`

- 02:25:12 proposal；02:25:53 prereg；02:26:01 gold + translation prompt；02:29:20 translation reply/queries_en；02:29:27 audit prompt；02:30:44 audit reply；02:30:50 audit_results；02:31:03 eval script；02:32:09 raw；02:32:20 results；02:32:47 report；02:33:00–01 report_check/selfcheck。
- **prereg 早于翻译/检索成立**；gold/prompt 是 prereg 后确定性生成；Worker27 审计（02:28）早于翻译；**本 Worker26 审计晚于结果**，仅作独立复核，不冒充审计先行。`p2r16_report.md` 头部已如实写“静态审计在主流程运行后返回；不声称审计先行”。

---

## 2. 审计点 1：8 条 held-out 查询集与 gold

### 2.1 集合推导 `[实算]`

- `valid 34` = `p2r10_pilot_validation.json` 的 `valid`（34 项）；`clean 32` = `p2r10_semantic_audit_results.json.gate.clean_ids`（32 项）；`bank 24` = `p2r10_bank.json`（24 项）。
- `valid − clean = {HQ23, HQ29}`（HQ23 `leakage_compression`；HQ29 `mechanical`）；`bank ⊂ clean`；`clean − bank = {HQ32,HQ33,HQ34,HQ35,HQ36,HQ38,HQ39,HQ40}`，**恰 8 个**；`valid − bank` 为这 8 个加 HQ23/HQ29（共 10）。`p2r10_pilot_validation.json` 内 `semantic_audit` 仍为 `"pending"`，clean 集合实际来自 semantic_audit_results；prereg/gold 引用时宜同时给出两者 hash（P2）。

### 2.2 8 条逐条（query / quote / A_doc / B_doc / acc）`[实算]`

| pid | query（中文） | A_doc; quote1; acc1 | B_doc; quote2; acc2 |
|---|---|---|---|
| HQ32 | AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？ | `arxiv:2605.25166`; `series-level prior guides token-level routing during training`; `[1223]` | `arxiv:2606.04284`; `encourages sparse routing and expert diversity during training on binary preference data`; `[1194]` |
| HQ33 | SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？ | `arxiv:2509.13148`; `decomposing complex tasks into simpler reasoning steps`; `[615]` | `arxiv:2604.15383`; `contrasts next-token logits from the original and slow-path views`; `[598]` |
| HQ34 | SFPF与HILL在生成越狱输入时所利用的信息有何不同？ | `arxiv:2508.10404`; `utilizes sparse autoencoders to identify and manipulate critical features in text`; `[679]` | `arxiv:2509.14297`; `deterministic, model-agnostic reframing framework is composed of 4 conceptual components`; `[632]` |
| HQ35 | ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？ | `arxiv:2603.15802`; `natively incorporates exogenous covariates`; `[1026,1027]` | `arxiv:2604.08400`; `multivariate time series forecasting problem as a series of scalar regression problems`; `[1023]` |
| HQ36 | MedVista3D与COLIPRI在处理放射学报告文本差异方面采用何种不同机制？ | `arxiv:2509.03800`; `language model rewrites and introduce a Radiology Semantic Matching Bank`; `[908]` | `arxiv:2510.15042`; `addresses the domain shift between long reports and short textual prompts`; `[997]` |
| HQ38 | GTM与MIRA在应对时间分辨率差异方面采用了何种不同机制？ | `arxiv:2502.03264`; `learning time granularity-aware representations`; `[1031]` | `arxiv:2506.07584`; `enables fine-grained modeling of variable time intervals`; `[1045]` |
| HQ39 | J2攻击者与LogiBreak在突破LLM安全限制的策略上有何不同？ | `arxiv:2502.09638`; `a human jailbreaks a refusal-trained LLM to make it willing to jailbreak itself or other LLMs`; `[668]` | `arxiv:2505.13527`; `converting harmful natural language prompts into formal logical expressions`; `[642]` |
| HQ40 | Bastion与PASTree在控制树状候选验证成本方面采用了何种不同机制？ | `arxiv:2605.29727`; `selects the verification budget that maximizes an online speedup estimate`; `[785,786]` | `arxiv:2612.38485`; `optimizes the two key verification operations, attention and gated delta net`; `[760]` |

- 8 条在 `p2r10_pilot_validation.json` 中 `usable=true`、`flags=[]`；`max_lcs≤3`、`max_token_run≤1`；quote 原始长度 ≤93、N 长度 39–79；semantic audit 8/8 `natural=true, one_question=true, leakage=false, both_required=true`。`[实算]`
- 8 条的 author batch：HQ32 在 `p2r10_author_reply_4.md`，HQ33–HQ40 在 `p2r10_author_reply_5.md`（**7/8 同一批**）；semantic audit 分属 5 个 reply 文件（HQ32/34 reply_8，HQ33/35 reply_1，HQ36 reply_5，HQ38/40 reply_4，HQ39 reply_2）。`[实算]`

### 2.3 用 Python 3.14 + `definitions_v3.N` + ext DB body text 独立复算 `[实算]`

- Python 3.14.6；`unicodedata.unidata_version=16.0.0`；DB `chunks` 1241 行，SQLite `id` 1..1241（1-based），项目 **0-based id = raw id − 1**（0..1240）。`N(s)=remove_ws(NFKC(casefold(s)))`。
- 对 16 units 用 body `text` 列重算 `A_u={c: doc(c)=D_u ∧ N(quote)⊂N(text(c))}`：
  - **16/16 与 stored acc1/acc2 逐集合相等；0 空**；与 `p2r16_gold_units.json` 的 `acceptable` 16/16 相等。`[实算]`
  - 18 个 unique acceptable chunks：`[598,615,632,642,668,679,760,785,786,908,997,1023,1026,1027,1031,1045,1194,1223]`；全唯一；16 个 doc 各 1 unit，**8 条内部 0 shared doc / 0 shared chunk**。`[实算]`
  - **multi-acceptable 仅 2 个**：HQ35-A `[1026,1027]`、HQ40-A `[785,786]`；均为同一 doc 内两个 chunk；其它 14 units 均 1 个。`[实算]`
  - `A_doc≠B_doc` 8/8；16 unique docs；doc 对 `p2r10_bank.json` 重叠 = **仅 `arxiv:2509.14297`**；对 `p2r6b_bank.json` 重叠 = 0。`[实算]`
  - **关键额外事实**：同一 doc 内 **acceptable chunk 与 bank 重叠 = `{632}`**：held-out HQ34-B `acc=[632]`；bank HQ10-B `acc2=[632]`（bank HQ10 A_doc `2507.05248`, B_doc `2509.14297`；同 topic 12、同实体 HILL）。**这是 1 doc + 1 chunk 的重叠，不只是 doc**。`[实算]`
  - **更广披露**：18/18 acceptable chunks 与 16/16 held-out docs 都至少出现在 P2R-11..14 某条**其它查询**的候选列表（dense/BM25/top100/union；p2r11/12/13/14 raw 合集 1450 unique chunks；p2r15 又由 p2r13/14 顺序融合）。所以 `held-out` 仅指 8 条查询串未参与 P2R-11..15 检索/重排/融合，**不是文档盲、chunk 盲或内容盲**。`[实算]`
  - topics：按 query（A/B doc 同 topic 8/8）为 `{11:1,12:2,14:1,16:1,17:2,20:1}`，**6 topics**；按 unit 则各翻倍。与 bank 共享 topic 3/6（12/17/20）→ **5/8 查询**（HQ32,34,35,38,39）；11/14/16 为新 topic。`[实算]`
  - heading/body 空文本：全 DB 1241 chunks `empty_heading=0`、`empty_text=0`；16 docs 共 77 chunks 同样 0/0；acceptable chunks body 长度 361–500 字符。quote 命中 heading **0/16**；若用 `heading+"\n"+text` 重算 acceptable，16/16 与 body-only 相同（即 heading 不改变集合）。`[实算]`

### 2.4 1-based 负控的精确口径（必须写清）`[实算]`

- 把 DB 1-based raw id（即 `c+1`）当作 0-based acceptable 集合：**与 stored 0-based 集合相等 = 0/16**；把 `+1` 后的集合与 stored 逐元素按集合比较，16/16 不同（与 P2R-11/P2R-14 “matches 0/n”的集合口径一致）。
- **但**若把 stored 的 0-based ID **误读为 1-based**（即按 `stored-1` 查 chunk 是否含 quote），**16 units 中有 2 个仍会命中**：HQ35-A（stored `[1026,1027]` → 误读 1026/1027 实际查 1025/1026；1026 是真实 acceptable 之一）与 HQ40-A（`[785,786]` → 785 可命中）——两单位各自 raw 1-based 集合与 stored 0-based 集合恰好交 1 个 chunk（`{1027}`、`{786}`）。原因正是 multi-acceptable 相邻两个 chunk 同时含 quote。
- 因此报告“1-based 负控 matches 0/16”**必须写明是“1-based 集合与 stored 集合相等计数=0/16”**，不能写成“误用 1-based 时 0/16 命中”；后者是 2/16。build 脚本的 `assert acc1 != stored`（`build_p2r16_gold.py:19-20`）只证集合不等，且 `gold_verify` 的“16/16 sets equal; 0 empty; 1-based negative 0/16”是硬编码字符串（`line 29`），不是计算后落盘（P1/P2）。

### 2.5 gold 文件与 builder 的其他问题 `[实算 + 代码核对]`

- `p2r16_gold_units.json` 字段：`definition_version/unicode_version/source/pids/gold_verify/n_queries/n_units/unique_docs/shared_docs/shared_acceptable_chunks/multi_acceptable_units/bank_doc_overlap/topics/units/queries`。
  - 缺 `bank_chunk_overlap`（632），`shared_acceptable_chunks:{}` 是“8 条内部”语义但与 `bank_doc_overlap:["arxiv:2509.14297"]` 并列，**易被读成与 bank 也无 chunk 重叠**；应将字段改为 `shared_acceptable_chunks_within_heldout` 并新增 `bank_chunk_overlap:{"632":["HQ34-B","HQ10-B"]}` / `bank_acceptable_chunk_overlap`。P0/P1。
  - `shared_docs:{}`、`shared_acceptable_chunks:{}` 硬编码；`topics` 只从 A_doc 统计（虽然实测 A/B 同 topic 8/8）；`gold_verify` 硬编码；无 `normalizer_id` / `python` / 源文件 sha256；`source` 写 `p2r10_pilot_validation.json valid clean32` 但 clean 实际在 semantic_audit_results；缺少 `distinct_acceptable_chunks` / `n_multi_acceptable_units` / `acceptable_if_heading_included`。P1/P2。
  - `p2r16_gold_units.json` 里 16 个 unit 的 `acceptable` key 叫 `acceptable`；`definitions_v3.py:36-46` 的 `all_required_units()` 读的是 `acceptable_chunks` 或 `v3_acceptable`（**不是 `acceptable`**）。若按 prereg“definitions v3”直接调用该 helper，16 个 unit 会被当成空 acceptable → `all_required_units` 静默返回 0/8（`candidate_all` 等也可能 0），是**静默全零陷阱**；当前 `eval_p2r16_metrics.py` 自写 `cov(u['acceptable'])` 避开了，但必须在 prereg/指标脚本中显式映射（`{'acceptable_chunks':u['acceptable']}`）或只调用 `unit_coverage(set(u['acceptable']), ids)`，并加“已知正例+multi-acceptable 只命中一个 chunk”的 fixture。P1（若换用 canonical helper 则是 P0）。
- `build_p2r16_gold.py`：`pids` 手工写死仅做 membership（`line 9`），未断言 `set(pids)==clean-bank`、未断言 valid34/clean32/bank24 数量；`shared_*` 硬编码；`topics` 只看 A_doc；无 `bank_chunk_overlap`；无源 hash；`gold_verify` 硬编码。建议按 §2.1/2.3 改为计算并断言。
- `p2r16_gold_units.json` 的 6 topics 计数与 bank 实际 topic 集合一致；5/8 查询共享 topic 已由 report 披露；`p2r16_prereg.md:7` 尚未写 5/8、7/8 批次、18/18 旧候选、chunk 632（report §1 已补，prereg/gold/results 仍缺）。

---

## 3. 审计点 2：翻译/审计流程

### 3.1 prompt 模板、泄漏与 QA `[实算]`

- `p2r16_translation_prompt.md` 与 `p2r11_translation_prompt_bank.md` 的头部逐字符相同（仅把输出示例 `HQ01` 改为 `HQ32`）；规则为 P2R-11 零 query-specific entity 示例模板；待翻译数组仅 8 项 `{id,text}`，顺序 HQ32,33,34,35,36,38,39,40。`[实算]`
- 泄漏扫描：对 `p2r10_bank.json` 的 query/answer/quote1/quote2/A_doc/B_doc 及 `arxiv:`/`acc1`/`BASE`/`RERANK`/`FUSE`/`bank`/`gold`/`held-out`/旧 pid 等扫描，**0 命中**；builder 仅断言 quote/`arxiv:`/`HP0` 不在 prompt（`build_p2r16_trans_prompt.py:16-18`），建议加完整扫描（含 answer/doc id/旧 query/旧结果词）并落盘 prompt sha。P2。
- 实际翻译 reply（`p2r16_translation_reply.md`）：
  - 头部 `model=deepseek-v4-flash`（与 P2R-10 author 同模型家族，已披露同 author/模型家族）；`[实算]`
  - 8 项、id 顺序与 prompt 一致、每项恰 `{id,text_en}` 2 键；`text_en` 单行、无 CJK；独立按 P2R-11 token 规则（`[A-Za-z0-9][A-Za-z0-9._\-/%]*`，casefold 去标点）核：**missing=0、new_digit=0**（8/8）；`p2r16_queries_en.json` 与 reply 逐项一致。`[实算]`
  - 注意：DeepSeek 输出为 header 而非 WorkBuddy 页脚；记录模型标识应认 header `model=deepseek-v4-flash`。`[实算]`

### 3.2 实际 Hy4.1 审计 `[实算]`

- `p2r16_audit_prompt.md`：1 batch、8 项、仅 `{id,text,text_en}` 三键、顺序与 gold pids 一致；扫描 bank answer/quote/doc/`arxiv:`/`BASE`/`RERANK`/`FUSE`/`gold`/`bank`/旧 pid 等 **0 命中**；无 gold/arm 身份泄漏；12 键 schema 说明完整。`[实算]`
- `p2r16_audit_reply.md`：可解析 JSON 数组（8 项、12 键齐全、id 顺序一致、9 个布尔字段均为 bool）；`issue` 全空；`critical_error` 全 false；`fidelity_ok/entities_ok/negation_ok/numbers_ok/operator_relation_ok/no_added_answer/no_expansion` 全 true；`semantic_inversion` 全 false；**critical 0、noncritical fail 0**。`[实算]`
- 模型页脚：`已消耗 0 | Hy4.1 flash`，用 P2R-11 `footer_model` 正则解析得 `Hy4.1 flash`；截图/选择器亦显示 Hy4.1 flash；通过。`[实算]`
- `p2r16_audit_results.json`：`parsed=8`，items 与 `critical_error` 解析一致，`footer=["0","Hy4.1 flash"]`；建议增加 `all_pass`/`critical_n`/`noncritical_fail_n`/reply sha，并让下游 assert。P2。
- 注意：`p2r16_audit_reply.md` 包含 prompt 回声、UI 建议文字与页脚后建议；`extract()` 逆序找合法 `critical_error` 数组可正确解析，但解析器应只接受精确字段/顺序并用 reply sha 绑定，防止误解析 UI 文字。P2。

### 3.3 rubric、阈值、Stop 记录 `[代码/文档核对]`

- 审计字段映射（P2R-11 `eval_p2r11_audits.py:54-56` 已有；P2R-16 prereg 未写死）：
  - `critical = critical_error ∨ ¬entities_ok ∨ ¬negation_ok ∨ ¬numbers_ok ∨ ¬operator_relation_ok ∨ semantic_inversion ∨ ¬no_added_answer`
  - `noncritical_fail = ¬fidelity_ok ∨ ¬no_expansion`
  - P2R-11 原阈值：critical 任一 Stop；noncritical fail ≥3/24（full）/≥3/48（subq）Stop；P2R-16 收紧为“任一 critical 或任一 non-critical fail 或 incomplete → Stop”，更保守、顾问可接受，但**必须把谓词、12 键 schema、缺失/null/非 bool 处理、`issue` 非空处理、id 顺序/解析/页脚失败、`*_INVALID*`/MiniMax/均衡文件拒绝写入 prereg**；建议任何非空 `issue` 或任何缺键/非 bool → Stop（fail-closed），或明确 `issue` 仅记录不判死。否则“任一 fail”可被事后解释。P0/P1。
- 实际审计 8/8 全 true、issue 空、footer 正确，因此本 run 无 Stop；但“Stop 闸门”未在 `eval_p2r16_heldout.py` 中执行（见 §4.3），属于机制未接线。P0/P1。
- 不重译/技术失败：prereg §1 写“不重译/不改译”，但未定义技术失败（空/截断/JSON parse/schema/pid 顺序/页脚不符）是否同 prompt 重试一次（P2R-11 曾允许一次重试）。建议明确：本次**任何失败均 Stop、不重试/不重译**（与“任一 fail→Stop”一致），或预先写一次同 prompt 技术重试；不得在见到译文后重译/换模型/改 prompt。实际只译一次、审计通过，无重译。P1/P2。
- Stop 记录：prereg §4 列 Stop 条件，但**没有规定记录格式**。建议 `p2r16_stop.json`（`stage`, `reason_code`, `failing_ids`, `checks`, `artifact_sha256`, `prereg_sha256`, `downstream_started:false`, `retranslation_attempted:false`）+ manifest `status="stopped"`；保留已有 artifacts，不生成后续 raw/results/report 分析，退出非零；在 `p2r16_report.md`/STOP 记录说明。本 run 未触发 Stop。P1。

---

## 4. 审计点 3：流程 / 预检 / 实现

### 4.1 固定流程与公式核对 `[实算 + 代码核对]`

- MiniLM：`eval_p2r12_retrieval.py:17,47-56` 使用 snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`、`max_seq_length=256`、`tokenizer.model_max_length=256`、ext DB 255 docs/1241 chunks、`heading+"\n"+text`、`mini.encode(batch_size=64, normalize_embeddings=True, dtype=float32)`；ext token 统计 `min/med/max=10/127/189`、`gt256=0`（P2R-12 raw meta）；P2R-16 设计沿用。实际 `p2r16_retrieval_raw.json.meta` 记录 `minilm_snapshot` 全串、两个 256、`ext_token_min_med_max=[10,127,189]`。`[实算]`
- BM25：`eval_p2r12_retrieval.py:60-88` 的 `STOP`、`jieba.lcut`、`[0-9a-z_./%]+`、len≥2、k1=1.5、b=0.75、heading+text、`score>0`、tie `(-score, chunk_id)`；P2R-16 `eval_p2r16_heldout.py:29-55` 逐行相同。实际 `p2r16_retrieval_raw` 中 8×`dense_en_top100`、8×`bm25_top100` 均 100 unique；独立复算 `BASE=RRF_k60(dense_en_top100,bm25_top100)` 8/8 相等；BASE 8×100 unique、0-based、0..1240。`[实算]`
- BASE 公式：`score(c)=1/(60+rank_dense(c))+1/(60+rank_bm25(c))`，rank 为各自列表 1..100，缺失列表项不计项，`(-score,chunk_id)` 升序取 100；与 P2R-12 一致。实际 raw 已验证；prereg 未显式写“仅在各自列表内排名/缺失项 0”的公式，建议补写。P2。
- RERANK：`models/bge-reranker-base`，离线 CUDA、fp32、`max_length=512`、`batch_size=32`、输入 `(query_en, body text)`、Sigmoid、tie `(-score,chunk_id)`；`eval_p2r13_rerank.py:57-92` 与 P2R-16 `eval_p2r16_heldout.py:70-90` 一致。实际 meta：`crossencoder_activation=Sigmoid()`、model hashes 4/4 与 P2R-13 已知一致。`[实算]`
- FUSE：`RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100,RERANK_top100)`；与 P2R-15 公式一致。实际 raw 独立复算 FUSE 8/8 相等；RERANK/FUSE 均为 BASE 的 permutation（8/8）；top5/10/50 前缀一致；`candidate_all@100` 三臂均 8/8。`[实算]`

### 4.2 实际预检数据（raw）`[实算]`

- `p2r16_retrieval_raw.json.preflight`：token `n_pairs=800, min/med/p95/max=34/138/161/196, n_gt512=0, unique_chunks=532, unique_chunks_gt512=0`；合成 >512 `=928`；`all_max_abs_score_diff_repeat_shuffled=1.996755599975586e-06`；`top5_mismatch_repeat=[]`；`rrf_tie_groups=5`；`hand_fixture_ok=true`；`protected_sha_before==after`（12 files）。`[实算]`
- 实际 `p2r16_run.log` 有 `Token indices sequence length ... (928 > 512)` 警告，来自合成负控 `'evidence'*900`；真实 800 pairs max=196；n_gt512=0，不构成失败。`[实算]`
- 实际真实 FUSE 平局组 5 组（HQ32 1 组 `[883,1164]`；HQ34 1 组 `[831,975]`；HQ36 1 组 `[907,908]`；HQ38 2 组 `[472,935]`, `[681,872]`），独立逐组按 chunk_id 升序通过；BASE RRF 在 top100 内也有多头平局（按我的口径 12–30 组/query），当前脚本未逐组检查 BASE。`[实算]`
- 实际 `p2r16_results.json`：BASE/RERANK/FUSE `all@5=3/5/4`、`all@10=6/7/8`、`unit_recall_micro@5=50.0/81.25/75.0%`、`any@5=5/8/8`、`doc_repr@5=6/8/8`、`candidate_all=8/8/8`；contrasts a/b/c/d/tie 与 selfcheck 复算一致。`[实算，仅核对数值/标签，不作统计推断]`

### 4.3 `eval_p2r16_heldout.py` 静态代码缺陷 `[实算/代码核对]`

1. **审计/QA Stop 闸门未接线（P0/P1）**：脚本从加载 gold/queries 直接进入 MiniLM/BM25/rerank；**未读取 `p2r16_audit_results.json`，未断言 parsed=8 / 全 pass / footer `Hy4.1 flash`，未断言 `p2r16_queries_en.json` 的 QA 全空/翻译 reply 一致，未断言翻译 reply header `deepseek-v4-flash`**。实际审计通过，故本次结果未被污染；但“任一 fail→Stop”只是人肉约定，不是 fail-closed 机制。`[实算]`
2. **`or True` 假断言（P1）**：`eval_p2r16_heldout.py:106` `assert rrf([...],61,100)!=... or True` 恒真；k=61 未实际统计 8 query 差异，也未落盘。`[实算]`
3. **常数分数 tie 负控未实现（P1/P2）**：`p2r16_report.md:16` 声称“常数 tie 负控通过”，但 `eval_p2r16_heldout.py`、`p2r16_selfcheck.py`、`eval_p2r16_metrics.py` 均无常数分数/反转输入/错 key `(-score)` 的负控代码；报告此句**无实现支撑（未核/不实）**。`[实算 grep]`
4. **`unique_chunks_gt512` 首见值 bug（P2）**：`eval_p2r16_heldout.py:72-77` `uniq[c]=len(ptok(qen[p],...))` 只取首次见到该 chunk 的 query 长度，未取跨 query 最大值；本次 n_gt512=0 未受影响，但字段口径应改为 per-message pair 或 unique chunk 的 max body/pair 长度。`[实算]`
5. **未断言/未实现项（P2）**：`RERANK` 未显式断言 len 100/unique/permutation（仅由 score 输入保证）；`bm25_top100` 未断言长度=100（若 BM25 正分<100 会静默短表）；BASE 平局未检查；`hand_fixture_ok` 为硬编码 true；`meta` 无 `prereg_sha256`/`translation_reply_sha256`/`audit_reply_sha256`/`audit_results_sha256`；`protected` 未包含 `p2r16_prereg.md`、`p2r16_proposal.md`、`p2r9b_ext_docs.json`、`p2r16_audit_results.json`、`p2r11_translation_prompt_bank.md`、`models/.../{config.json,tokenizer.json,tokenizer_config.json}`（后三者虽在 meta model_hashes 中，未做前后保护）；`tokenizer_config.json` 未断言 hash；`crossencoder_activation` 未 assert Sigmoid；`query_en` 未 assert ≤256；无 `jieba` 版本记录。`[实算]
6. **实际运行脚本与 prereg C03 不一致**：prereg C03 写“BASE≠RERANK ≥1 query（处理非空）”，但脚本未实现该检查；且该条件本身值得质疑——若 8/8 RERANK 恰好保持 BASE 顺序，是合法 null 结果，不应作为 Stop（见 §4.5）。`[实算/设计]
7. **未实现 prereg C04 报告项**：`unique_chunks_max` 未记录；`constant score tie neg` 未实现；`k=61` 未统计；`prereg` 说“重复评分 原序+换序 max|Δ|≤1e-4/top5 稳定”已实现并实际通过；其余补。`[实算]

### 4.4 `eval_p2r16_metrics.py` / `p2r16_results.json` 静态审计 `[实算]`

- 指标实现：`eval_p2r16_metrics.py:10-11` 自写 `cov(ids,p)` 用 `u['acceptable']`，**没有**调用 `definitions_v3.all_required_units`，所以 §2.5 的 key mismatch 未在本结果触发；但 `meta` 仅硬编码 `definition_version='rag-def-v3-20261224'`，未 import/断言 `DEFINITION_VERSION`。`[实算]`
- 实际输出 `arm_summaries` 只有 `all5/all10/unit_recall_micro@5_pct/any5/doc_represented@5/candidate_all@100`；`prereg §3` 列出的 `unit recall macro@5`、`candidate_unit_recall`、`doc_coverage@100`、`top5_unique_docs`、`repeat_slot_rate`、`gold_acceptable_slots`、`top5 churn`、`unit rank changes`、`unit_first_rank_top50/@100` 汇总等**未计算/未落盘**；`rows` 里有 `first_rank_top50/top100`、`cov5_dict/cov10_dict`、`top5_ids/top10_ids`，但没有 `top5_unique_docs`/slots/churn/rank 变化；report 也未列全。若这些不再报，应改 prereg 或明确“仅报子集”；否则 prereg 与 results/report 不一致（P1/P2）。`[实算]`
- 指标 key 非 canonical：`all5/all10` 而非 `all_required_units@5;B=100`；prereg 写 canonical id；建议统一或报告加映射。P2。
- `results.meta` 仅 `notes: "... 1 bank doc overlap ..."`，没有 chunk overlap、`p2r14_result_visible`、`human_blind` 等；`results.gold` 无 `bank_chunk_overlap`；`results` 无 `audit_pass`/`protected` 状态；`meta` 无 `p2r16_prereg_sha256`。P1/P2。
- `results` 没有 per-query `unit_recall_macro`；`candidate_all` 断言三臂相等（`line 43-45`）实际执行；`candidate_unit_recall/doc_coverage` 未算。P2。
- `eval_p2r16_metrics.py` 未断言 `raw` 的 `RERANK/FUSE` permutation（仅 metrics 行 assert set 相等，line 44；实际 8/8）；未断言 raw preflight `n_gt512=0`；依赖 raw 已通过。P2。

### 4.5 候选/permutation/多 acceptable/Stop 语义 `[设计 + 实算]`

- **候选 8×100 permutation**：实际 8/8 成立；`RERANK` 与 `FUSE` 均为 `BASE` top100 的排列；`candidate_all@100` 8/8 三臂恒等；`top5/10/50` 前缀正确；`FUSE` 独立复算 8/8 相等。`[实算]`
- **multi-acceptable**：`cov(ids,p)` 用 `set(ids)&set(u['acceptable'])` 的 any 口径；HQ35-A/HQ40-A 的两个 chunk 都被当作同一 unit 命中；`gold_acceptable_slots` 若实现需另算；`candidate_all` 任一 acceptable 命中。实际 HQ35-A/HQ40-A 覆盖可在 rows 查看；建议 report/prereg 明示“unit 覆盖任一 acceptable，不按 chunk 数给分；slot 指标另计”。P2。
- **`BASE≠RERANK ≥1 query`**：实际 BASE/RERANK 8/8 不同（top5 不同），所以本次未触发；但作为 Stop 条件不合理：若 LEGIT 运行得到 8/8 相同，应报告 null（FUSE=BASE），而非 Stop；建议改为描述字段/模型加载/评分数有限性/候选 permutation 的 sanity，或若保留则写明“仅当疑实现失效，且须人工复核”。P1。
- **hand fixture**：实际 `rrf([[1,2,3,4],[2,1,4,3]],60,100)==[1,2,3,4]` 通过；无 `(1,1)=2/61` 分数断言；无合成 k61 fixture（P2R-15 有 `(1,13)` vs `(5,8)`）；建议补。P2。
- **Stop 语义**：C05 要求“独立复算三臂 counts”；`selfcheck` 实际复算通过（见下），但 `selfcheck.py` 只核对 `chk` 为硬编码预期（F1 +1 等）——若结果不同会 fail，能自证；但 `protected_ok` 中 `p2r10_pilot_validation.json`/`p2r10_semantic_audit_results.json` 的 expected 为 `None`，`sha_ok` 对 None 恒 True（空式）；且未保护 p2r16 文件；报告 `protected hash 前后一致` 仅覆盖 raw 的 12 个文件（缺 prereg/proposal/ext_docs/audit_results 等）。P1。`[实算]`

### 4.6 `p2r16_selfcheck.py` / `report_check.py` `[实算]`

- `p2r16_selfcheck.py` 已独立：gold 16/16 复算；pids 精确等于 clean−bank；multi list；bank doc overlap；chunk 632 唯一 HQ34-B；topics 预期；三臂 all5/all10 复算与硬编码预期比对；audit 全 pass；token n_pairs/n_gt512；protected 仅 4 项（2 项 None 空式）；hand fixture；report scan。实际 `p2r16_selfcheck.json` 全部 true，`chunk632_units=["HQ34-B"]`，`translation_audit_pass=8`。`[实算]`
  - 缺陷：`exp` 中 `p2r10_pilot_validation.json:None`、`p2r10_semantic_audit_results.json:None` → `sha_ok=True` 是空式；未检查 `p2r16_gold_units.json`/`p2r16_prereg.md`/translation/audit reply hashes；未实现常数 tie 负控/k61；`token_check` 仅断言 800/0/532/0；未断言 `unique_chunks` max；未检查 `BASE` RRF 独立复算（仅在 selfcheck 用 raw 的 BASE）；未断言 `candidate_all` identity（metrics 有）；notes 已披露 1 doc/1 chunk、5/8 topic、7/8 batch、非盲，但仍无 18/18 旧候选（notes 未写，report 写）。P1/P2。
- `p2r16_report_check.py`：required labels 只查 `heldout_query_checkpoint_n8`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`、`exploratory_only`、`n=8`；缺 `mcnemar_p=null`、`16 units`、`1 doc/1 chunk overlap`、`no p/no bootstrap/no topic inference`、`chunk 632` 等；banned 列表缺 `无效应`、`因果`、`bank 污染`、`topic 级结论`、`all@5=answer accuracy`、`选 best`、`不重译` 等顾问禁语；`scan` 整行含否定词即跳过（`neg` 列表含 `仅/只/非/不可/未` 等），可能漏掉同一行中“不得 X，但 Y 有效”的混合句；建议按句/分句扫描或对结果/结论段显式扫描，并加入更多负控样本。实际 report 中 `affirmative_hits=[]`、`scan_pass=true`、`injection_hits` 3 条（独立验证/泛化/reranker 有效）说明注入样本能红部分；P2。
- `p2r16_report.md` 已披露 chunk 632/HILL、18/18 chunks、5/8 topic、7/8 batch、非盲、无 p/bootstrap/CI/topic 推断；与本审计复算一致（除 `protected hash` 覆盖范围与 `常数 tie 负控` 无实现两点需订正/补实现）。`[实算]`

---

## 5. 审计点 4：统计 / 标签 / 不能说的话

### 5.1 统计口径 `[文档 + 实算]`

- n=8 queries，16 units（2 units/query 嵌套，**不是 n=16**）；`all@5/all@10` 为 query 级全 required unit 覆盖（0/1，分母 8）；unit recall micro 分母 16，macro 为 8 条 query 的 per-query recall 平均（m=2 时 micro=macro 恒等，不是独立证据）；`any@5`、`doc_represented@5` 分母 8；`candidate_all@100` 分母 8。实际 results 中 `all5/all10/micro/any5/doc_repr/cand_all` 与上述一致；`macro`/`candidate_unit_recall`/`doc_coverage` 等未实现（§4.4）。`[实算]`
- multi-acceptable：HQ35-A `[1026,1027]`、HQ40-A `[785,786]`；主口径应为“任一 acceptable chunk 命中”；建议明示不按 chunk 数给分；`gold_acceptable_slots` 如报需单独定义。`[文档+实算]`
- 统计限制：`prereg.md:29` 已写 **只报逐条/汇总 exact counts 与百分比附注；无 p/McNemar；不做 bootstrap/CI 推断；不做 LODO/topic 推断**；`results.json` 的 contrasts 设 `mcnemar_p=null`、`bootstrap='not_computed_by_design_n8'`；report 确实未报 p/bootstrap/CI/LODO/topic 推断。`[实算]`
- **冲突**：`p2r16_proposal.md:18` 仍写“可报 query bootstrap 仅作显示（标 n=8 不可推断）；不做 LODO 推断（仅描述）”，与 prereg/顾问“不建议 bootstrap/不做推断”不一致；应把 proposal 改为与 prereg 一致（不报 bootstrap/CI/LODO 推断）。P1。
- **缺失**：prereg §3 未显式写 paired 2×2 `a,b,c,d/tie` 与 `b_queries/c_queries`；实际 results 有；建议补写入 prereg/report（否则报告层级不全）。P1/P2。
- 单条翻转 = 1/8 = 12.5pp；effective clusters：8 query components / 6 topics / 2 author batches（最小 6<10），预注册“effective clusters≤8<10”成立但偏保守；report 已披露 6 topics/7/8 batch；建议把 2 author batches/6 topics 写入统计限制。P2。
- 不能说的话：prereg §4 已列大部分；顾问 Q3 还点名不可说“因果、bank 污染、无效应、topic 级结论、方向一致（无保留）、稳定/泛化/独立/外部/确认/修复成功/reranker 有效/优于/显著/证明/把 all@5 当 answer accuracy/选 best”等；prereg 缺“因果、bank 污染、无效应、topic 级结论、bootstrap/CI、不报告选择性 secondary”；`report_check` banned 列表也缺（§4.6）。P2。
- 标签：prereg §0 有 `design_label=heldout_query_checkpoint_n8`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`、`inference_status=exploratory_only`、`p2r13_result_visible=true`、`p2r15_result_visible=true`、`design_origin=post_hoc_after_p2r15_result`、`researcher_df=unaccounted_post_hoc_design_selection`；`results.meta` 有同套（`notes` 含 `blind=false`）；缺 `p2r14_result_visible=true`、`human_blind=false`/`human_certified=false`（prereg §0 有角色行但 results meta 无）、`mcnemar_p=null`（prereg §3 有，§0 无；results 有）、`n=8/16 units/1 chunk overlap` 结构化字段；建议补齐。P2。

### 5.2 实际结果数值（仅口径核对，不作推断）`[实算]`

- `p2r16_results.json` 实际：BASE `all@5=3/8, all@10=6/8`；RERANK `5/8, 7/8`；FUSE `4/8, 8/8`；unit recall micro@5 `50.0/81.25/75.0%`；any@5 `5/8/8`；doc_repr@5 `6/8/8`；candidate_all `8/8/8`。contrasts：F1 FUSE−BASE all@5 `a=2,b=2,c=1,d=3,tie=5,Δ=+1`（+HQ32,+HQ39 / −HQ40）；F1 all@10 `6,2,0,0,tie=6,Δ=+2`（+HQ34,+HQ38）；F2 FUSE−RERANK all@5 `4,0,1,3,tie=7,Δ=−1`（−HQ34）；F2 all@10 `7,1,0,0,tie=7,Δ=+1`（+HQ40）；F3 all@10 同 F1 all@10。`[实算]`
- 上述数字与 `p2r16_report.md` 表格一致；但 n=8、非盲、同 corpus/author、1 doc/1 chunk overlap、18/18 旧候选、5/8 topic 共享、7/8 同 batch；**只能作该 8 条/冻结流程的描述性 exact counts；不得称显著/泛化/独立/外部/确认/验证 P2R-13/14/15/修复成功/reranker 有效/跨 bank 一致/stable evidence/选择 best/无效应/因果/topic 级结论**。`[文档]`

---

## 6. 必须修改清单

### P0（必须先改；影响事实披露/fail-closed）

- **P0-1 披露/字段补齐**：`p2r16_prereg.md:7`、`p2r16_gold_units.json`、`p2r16_results.json.meta/notes` 仍只写 1 doc overlap；须加 **1 acceptable chunk overlap = 632（HQ34-B ≡ bank HQ10-B acc2；同实体 HILL）**、`bank_chunk_overlap` 字段、18/18 acceptable chunks & 16/16 docs 曾入 P2R-11..14 候选、5/8 topic 共享、7/8 同 author batch；将 `shared_acceptable_chunks:{}` 重命名/注明“仅 8 条内部”；report 已补；prereg/gold/results 同步。`[实算]`
- **P0-2 审计/QA Stop 闸门接入**：`eval_p2r16_heldout.py` 在加载模型/检索前 assert `p2r16_audit_results.json` parsed=8/全 pass/footer `Hy4.1 flash`、`p2r16_queries_en.json` QA 全空、translation reply header `deepseek-v4-flash` 且与 queries_en 一致、audit reply sha；任一失败 `SystemExit` 并不写 raw。实际本次 audit 全 pass，故当前 results 未受污染；机制仍必须补。`[实算]`
- **P0-3 protected/manifest/期望 hash 落盘**：补 `p2r16_prereg.md`、`p2r16_proposal.md`、`p2r9b_ext_docs.json`、`p2r16_audit_results.json`、`p2r11_translation_prompt_bank.md`、模型 4 文件（非仅 model.safetensors）到 PROTECTED 与 manifest；写入期望 sha（本报告 §1.1）；MiniLM full snapshot、reranker revision `2cfc18c9415c912f9d8155881c133215df768a70`；run 前后双检；`selfcheck.py` 的 `None` 期望改为真 hash。`[实算]`
- **P0-4 definitions v3 契约**：prereg/指标脚本写死：`all_required_units()` 读 `acceptable_chunks`/`v3_acceptable`，而 gold 用 `acceptable`；**禁止直接调用**，要么映射 `{'acceptable_chunks':u['acceptable']}`，要么只用 `unit_coverage(set(u['acceptable']),...)`；加正例 fixture（单 acceptable、multi-acceptable 命中其中一个、无命中）证明不是全 0。当前 metrics 用自定义 cov 避开，未触发。`[实算/代码核对]`
- **P0-5 审计 rubric/Stop 记录**：prereg 写死 critical/noncritical 谓词（§3.3）、12 键 schema、缺键/null/非 bool/issue 非空、顺序/页脚失败、INVALID/MiniMax 拒绝；定义 `p2r16_stop.json`/manifest `status=stopped`；明确不重译/不重试（或预注册一次同 prompt 技术重试）。实际 audit 全 pass；仍须把规则落盘。`[实算/文档]`

### P1（强烈建议在最终报告/后续复跑前补齐）

- **P1-1 实测代码缺陷**：删除 `eval_p2r16_heldout.py:106` 的 `or True`；实现 k=61 差异统计（8 query）并落盘；实现常数分数 tie 负控（反转输入 + 错 key `(-score)` 必红）并写入 selfcheck；`uniq` 改为每 chunk 跨 query 最大 pair 长度，记录 `unique_chunks_max`；补 BASE RRF 平局检查、BM25/dense len=100、RERANK permutation、activation Sigmoid、query token≤256、tokenizer_config hash；把 `hand_fixture_ok` 改实算。`[实算]`
- **P1-2 1-based 负控口径**：报告/selfcheck 改为计算 `sum(sorted(u+1)==stored)==0/16`（集合相等）并同时报“stored 误读为 1-based 会命中 2/16（HQ35-A/HQ40-A）”；去掉硬编码 `gold_verify`。`[实算]`
- **P1-3 proposal/prereg 口径冲突**：删除 proposal 的“可报 query bootstrap 仅作显示 / LODO 仅描述”，与 prereg“无 p/无 bootstrap/无 CI/无 LODO/无 topic 推断”一致；在 prereg §3 加 paired a/b/c/d/tie 与 b/c queries、mcnemar_p=null；在 report 显式写全报 F1/F2/F3/F4、不择优。`[实算/文档]`
- **P1-4 metrics/结果完整性**：`eval_p2r16_metrics.py`/results 补 prereg §3 的 `unit_recall_macro@5`、`candidate_unit_recall`、`doc_coverage@100`、`top5_unique_docs`、`repeat_slot_rate`、`gold_acceptable_slots`、`non_gold_doc_slots`、`top5 churn`、`unit_first_rank_top50/@100` 汇总、unit rank changes；统一 canonical metric id（如 `all_required_units@5;B=100`）；或修改 prereg 明确只报子集。`[实算]`
- **P1-5 selfcheck/report_check 自证**：`selfcheck.py` 的 None 期望改真 hash、纳入 p2r16 资产；`report_check.py` required labels 加 `mcnemar_p=null`、`n=8`/`16 units`、`1 doc/1 chunk overlap`、18/18、5/8 topic、7/8 batch、no p/bootstrap/topic inference；banned 加顾问禁语；修正整行否定词跳过可能漏检；report 中“常数 tie 负控通过”若无实现须删/补实现。`[实算]`
- **P1-6 `BASE≠RERANK≥1 query` Stop 语义**：从 Stop 条件改为描述性/sanity（或说明同序合法 null 不 Stop）；实际 8/8 不同，本次无影响。`[实算/设计]`
- **P1-7 gold/provenance**：断言 `set(pids)==clean_ids−bank_pids`、valid/clean/bank 数量 34/32/24；计算 `distinct_acceptable_chunks=18`；topics 从 A/B 共同统计并断言一致；加源文件 sha256 / `normalizer_id` / `python`；`shared_*` 不硬编码。`[实算]`
- **P1-8 披露补齐**：prereg/gold/results 同步 7/8 author batch 5、5/8 topic 共享、18/18 旧候选、chunk 632/HILL；明确 held-out 仅查询层、非盲；报告/限制写 effective clusters 6 topics/8 query components/2 author batches。`[实算]`

### P2（建议）

- P2-1 prereg 补显式 BASE RRF 公式（列表内 rank、缺失项 0、tie）、FUSE 公式、hand fixture 预期序列与 `(1,1)=2/61`、合成 k=61 fixture、tie 分组容差定义、BASE/FUSE 平局均检查。
- P2-2 记录 `jieba`/Python/torch/Unicode 版本、MiniLM 文件 hash、`prereg_sha256`、`translation_reply_sha256`、`audit_reply_sha256`、`audit_results_sha256`；生成 `p2r16_manifest.json`（含全部 p2r16 输入/输出哈希；当前未见 manifest，标 `[未核]`）。
- P2-3 report 表格补每 query 的 `query/A_doc/B_doc/acceptable/top5-10 覆盖/首次 rank/是否 multi/是否 bank overlap`（当前逐条有覆盖/rank，但缺完整 A/B docs 与 acceptable 列）；补 `candidate_unit_recall/doc_coverage`。
- P2-4 `p2r16_audit_reply.md` 含 prompt 回声/UI 建议；确保 parser 只取合法 12 键数组并绑定 reply sha；`p2r16_audit_results.json` 加 `all_pass/critical_n/noncritical_fail_n`。
- P2-5 明确 report 中 `blind=false` 与 `blind_to_trigger_evidence=false`、`human_blind=false` 的对应；加 `p2r14_result_visible=true`；不要用“方向一致”无保留表述；不要写“验证/确认/独立”。
- P2-6 若保留“测试只读审计不覆盖运行后结果”，本文件已声明；最终报告应把 Worker26/27 审计时点与报告修订分开记录，不声称 prereg 写入后未改；当前 prereg/gold 仍未含 chunk 632 字段，建议补记或修订并重新记 hash。

---

## 7. 结论与阻止 prereg/开跑的缺陷

- **审计点 1（数据/gold）**：数据复算全部通过（8 pid、16/16 sets、0 空、18 unique acceptable chunks、2 multi、16 unique docs、0 内部 shared、6 topics、0 空 heading/text）；**但披露不完整**：bank chunk 632 与 18/18 旧候选、5/8 topic、7/8 batch 未进 prereg/gold/results（report/selfcheck 已补）；1-based 负控须写集合口径；gold builder 有硬编码/口径缺口。**这是阻止 prereg 作为“完整 facts”冻结的主要缺陷（P0-1）**。
- **审计点 2（翻译/审计）**：模板/泄漏/QA/页脚/8 条审计实际**全部通过**（translation 8/8 QA、header deepseek；audit 8/8 all true、footer Hy4.1）；但 prereg 的 fail 谓词/12 键/缺字段/Stop 记录未写死（P0-5），且运行脚本未把审计/QA 通过接成 Stop 闸门（P0-2），不重译/技术失败规则需明确（P1-3）。
- **审计点 3（流程/预检）**：MiniLM/BM25/BASE/RERANK/FUSE 公式与 P2R-12/13/15 一致；实际 preflight（800 pairs、n_gt512=0、syn 928、maxdiff 2.0e-6、top5 稳、FUSE permutation 8/8、5 RRF 平局、BASE 复算 8/8、candidate_all 8/8）通过；但运行脚本有 `or True` 假断言、常数 tie 负控未实现（report 误称通过）、unique_chunks 首见 bug、protected 不完整、审计闸门缺失；metrics 缺 prereg 多项指标；`definitions_v3.all_required_units` 的 `acceptable` key 是静默全零陷阱（当前 metrics 避开）。**这些是阻止“按 prereg 可复现/可自证”的缺陷（P0-2/P0-3/P0-4 + P1）**。
- **审计点 4（统计/标签）**：n=8、16 嵌套 units、无 p/bootstrap/LODO/topic 推断、`heldout_query_checkpoint_n8`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`、`exploratory_only`、`mcnemar_p=null` 的定位正确；实际 results/report 数字一致；但 proposal 的 bootstrap/LODO 口径冲突、paired counts 未入 prereg、部分指标未实现、report_check 标签/禁语不全、结构化标签缺 chunk overlap；单条翻转 12.5pp、非盲、重叠必须随结果同报。**可在补齐 P0/P1 后接受为 exploratory query checkpoint；不得称独立/外部/确认/泛化/验证成功。**
- **是否阻止 prereg**：prereg 已写但关键事实（chunk 632 等）未入，且审计/QA Stop 与 protected/期望 hash 未落盘 → **目前不宜作为“完整、可自证、已冻结”的 prereg 引用**；若修订，应记录为运行后补记（不改变 query/臂/primary/指标）；不得把本次运行后补记写成 prereg 预先披露。

---

## 8. 未核 / 未做事项

- 本审计未运行任何检索/翻译/rerank/LLM；未核实 `p2r16_retrieval_raw.json` 中 800 个分数是否由 GPU 实际计算（只静态读 raw 与复算 RRF）；未核实 GPU/模型加载环境是否与 P2R-13 完全一致（已记录 hashes/activation）。
- 未核实 `p2r16_manifest.json`（截至 02:33 快照不存在，标 `[未核]`）；未核实 MiniLM 模型文件 full hash（只核 snapshot 路径与 P2R-12 meta）；未核实 `p2r16_report.md` 是否最终版本（可能在写入后继续更新）；未核实 `p2r16_audit_reply.md` 的 WorkBuddy 截图与文本完整对应（文本 + footer 已核）。
- 未独立运行 tokenizer 计数（`n_gt512=0` 来自 raw preflight；本审计仅复核字段/值；按限制不调模型/不跑检索）；token 统计异常 `928>512` 已确认来自合成负控。
- 实际 `p2r16_results.json`/report 的统计口径仅按文件核对，未做统计审计（由 Worker27 负责）；本文件不作 p/CI/显著性/因果推断。
