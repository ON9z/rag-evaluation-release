# Worker24 · P2R-15 独立设计/资产审计

- 审计日期：2026-12-27
- 范围：只读静态审计；**未计算任何 FUSE 结果/Δ，未改任何旧文件，未调 LLM，未联网**。
- 审计对象：`p2r15_proposal.md`、`p2r15_prereg.md`、`advisor_reply_p2r15.md`，以及 P2R-15 声明的六项输入与 `p2r13_manifest.json`、`p2r14_manifest.json`（及其余 manifest 条目）。
- 标记约定：`[实算]` 本次命令/脚本复查；`[转述未核]` 仅引用未复算；`[未核]` 本次未做。

## 摘要（≤500字）

只读静态核对，未计算 FUSE/未改旧文件。六项输入、两 raw 的 BASE/RERANK 字段、24×100 唯一/集合相等（P2R6B 实测 1–1518，域 0–1523）、BASE≠RERANK 24/24 通过；p2r13/p2r14 manifest 36/38 项 sha 全匹配；触发证据 17/17 复算无误。融合公式、k=60、tie(-score,chunk_id)、前缀/permutation 正确。风险：交换秩对平局 P2R10 15/24、P2R6B 14/24，各有 4/5 对两秩≤5，tie-break 负载 primary；self-fusion 对任意 k 恒等，不能验 k/tie，需 1-based 断言与合成 k=61 fixture。不 pool/不择优/无 p 基本齐全，缺 blind=false。P0：缺 protected 清单与钉死 sha；输出白名单与 worker 审计冲突且引用未存在审计；P2R6B candidate_all=23/24 未披露；k=61 Stop 语义需改。补全敏感性/LODO range 后可算 FUSE。

---

## 1. 输入完整性

### 1.1 raw 字段与非空检查 `[实算]`

| bank | raw 文件 | BASE 字段 | RERANK 字段 | queries | 每 query 长度 | unique | set 相等 | BASE≠RERANK | 实测 ID 范围 / 合法域 |
|---|---|---|---|---|---|---|---|---:|---|
| P2R10 | `p2r13_rerank_raw.json` | `base_top100` | `rerank_top100` | 24 | 24×100 | 24/24 | 24/24 | **24/24** | 0–1240 / [0,1240] |
| P2R6B | `p2r14_retrieval_raw.json` | `EN_RRF_B100` | `rerank_top100` | 24 | 24×100 | 24/24 | 24/24 | **24/24** | 1–1518 / [0,1523] |

- 两侧 `per_query` 的 query 集分别与 `p2r10_bank.json` / `p2r6b_bank.json` 及对应 gold 的 24 个 pid **完全一致**；query 文本均非空。
- `rerank_top5/top10/top50` 与 `rerank_top100` 前缀 **24/24 一致**（两 bank）。
- raw 字段完整性：两 raw 每 query 的 `scores_aligned_to_base` 长度均为 100、全有限；`rerank_top100 == sorted(base_ids, key=(-score, chunk_id))` **24/24**（P2R10: 2/24 query 有等分 tie；P2R6B: 3/24；raw 已按 chunk_id 升序解 tie）。P2R14 的 `dense_en_top100`/`bm25_top100`/`EN_RRF_B100`/`ZH_RRF_B100` 均 24×100 unique；独立按 RRF k=60、1-based、`(-score,chunk_id)` 复算 `EN_RRF_B100` 与 `ZH_RRF_B100` 均 **24/24 相等**。P2R13 的 `base_top100` 与 `p2r12_retrieval_raw.json` 的 `EN_RRF_B100[:100]` **24/24 逐位一致**。
- **ID 语义陷阱**：SQLite 表 `chunks` 的 `id` 是 1-based（ext 1241 行 1–1241；old 1524 行 1–1524），项目 0-based id = 行枚举下标（实测 gold 178 ↔ DB id 179；gold 884 ↔ DB id 885）。因此 P2R6B 合法域为 `[0,1523]`，但 raw 实际只出现 1–1518（未出现 0 及 1519–1523）；自检**不得断言 min==0 或 max==1523**，只能断言 `all ids ⊂ 域`。
- 候选覆盖 `[实算]`：P2R10 `candidate_all@100 = 24/24`；P2R6B `= 23/24`，唯一缺件为 **HP19-A，acceptable chunk 778**（BASE 与 RERANK 均无 778）。P2R15 只重排同一 top100，**无法修复该候选缺失**；应写入披露/上限（P2R6B F1 最高只能到 23/24）。

### 1.2 hash 与 manifest 一致性 `[实算]`

| 文件 | 实测 sha256 | manifest 匹配 |
|---|---|---|
| `p2r13_rerank_raw.json` | `b8a44469f919f7bb4654042729ebad2c5b858cd7fe38ca475a67e3c4574f7e65` | p2r13、p2r14 均一致 |
| `p2r14_retrieval_raw.json` | `fa00cb9a1099c7d4aeb9547cf54a77de833a1a0492f79b214e9e9781af38b2a0` | p2r14 一致 |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | p2r13、p2r14 均一致 |
| `p2r14_gold_units.json` | `e5299bd85bde926f3785a39a9edb60875c3d51abb938958de638d50f20a18461` | p2r14 一致 |
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | p2r13、p2r14 均一致 |
| `p2r6b_bank.json` | `c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33` | p2r14 一致 |
| `p2r13_manifest.json` | `1fae76920f191edebbc4a9ec92bd9b05babc409445e88798a984c10c73a5d457` | 被 p2r14 manifest 引用且一致 |
| `p2r14_manifest.json` | `02a402d57f8097bb914b809549e1051d6a472bdb0eba192c1d9cf474233394d5` | **无上级 manifest 钉住（自哈希缺）** |

- 逐项核对：`p2r13_manifest.json` **36/36** 条目、`p2r14_manifest.json` **38/38** 条目的 sha256 与 bytes 全匹配；两 raw 的 `protected_sha_before == protected_sha_after`，且列出的 9 个 protected 文件当前 hash 全部匹配；两 results 的 `meta.raw_sha256` 也匹配对应 raw。
- P2R15 六项输入全部位于 `p2r14_manifest.json` 中；但 **p2r15 文档没有钉住任何期望 sha 数值**，且 `p2r14_manifest.json` 本身不在 manifest 内。若只“与 manifest 比”，manifest 被换则 fail-open。
- 参考辅助资产实测：`p2r13_rerank_results.json` `dd566f54853b07b4c61b7b63ca679652a68355270af934708362c2c2ed9a46f5`；`p2r14_rerank_results.json` `43af20e79c3112be8d5f2ed5de3167144960af5fea087f88b4d3bd673ed2514a`；`p2r12_retrieval_raw.json` `7919b0d2…`；`definitions_v3.py` `65d30ab1…`；ext DB `eb31ae65…`；old DB `96d6a115…`；均与 manifest 一致。
- 当前 `p2r15_proposal.md` sha `e07911e170b599a0f4b207ed62dad5fb9fc0775880dc320c17e1fb52309cfbcb`；当前 `p2r15_prereg.md` sha `097dd6b0b9fbad9887276e8fbfad9c2ce711d0c61725f547faf0473c0719a931`（若采纳下述修改将变化，须重新冻结并写进 p2r15 manifest）。

### 1.3 protected 文件清单缺口 `[实算 + 文档核对]`

- p2r13/p2r14 prereg 均给出显式 protected 清单；**p2r15_prereg.md 只有“protected 文件前后不变 / 与 p2r13、p2r14 manifest 一致”，未枚举清单，也未给期望 hash**（`[实算]` 文本核对）。建议在 p2r15 prereg/results 写入至少：
  - 六项输入：`p2r13_rerank_raw.json`、`p2r14_retrieval_raw.json`、`p2r10_bank.json`、`p2r11_gold_units.json`、`p2r6b_bank.json`、`p2r14_gold_units.json`；
  - 两份 manifest：`p2r13_manifest.json`、`p2r14_manifest.json`（后者 sha `02a402d5…` 必须显式写死）；
  - 旧证据/结果：`p2r13_rerank_results.json`、`p2r14_rerank_results.json`、`p2r13_prereg.md`、`p2r14_prereg.md`、`p2r13_report.md`、`p2r14_report.md`、两 proposal、advisor prompt/reply；
  - 依赖资产：`p2r12_retrieval_raw/results.json`、`p2r11_queries_en.json`、`p2r7_queries_en.json`、`p2r7_retrieval_results_corrected.json`、两 DB、`definitions_spec.md`、`metric_registry.md`、`definitions_v3.py`；
  - P2R15 自身：改定后的 `p2r15_prereg.md`、`p2r15_proposal.md`、两份 worker 审计、`p2r15_manifest.json`（建议运行前生成）。
- 输出白名单冲突：prereg 第 27 行与 proposal 第 26 行写“输出仅 `p2r15_*`”，但本任务必须产出 `worker_p2r15_design_audit.md`（Worker25 同理）。须改为“输出仅 `p2r15_*` 与 `worker_p2r15_{design,stats}_audit.md`”，否则必触发 Stop。

### 1.4 gold / bank 结构核对 `[实算]`

| 项目 | P2R10 (`p2r11_gold_units.json`) | P2R6B (`p2r14_gold_units.json`) |
|---|---|---|
| queries / units | 24 / 48，每 unit 恰 1 acceptable | 24 / 48；HP13-A、HP31-B 各 2 acceptable（共 50 slots / 48 distinct） |
| unique docs | **43** | **46** |
| shared docs / chunks | 5 docs（10 queries）/ 4 chunks（8 queries） | 2 docs（2 chunks）；对应 queries 均为 `HP03,HP12,HP39` |
| components | 19 | 22（prereg 第 7 行漏记，建议补） |
| topics | 13（sizes 4,4,3,2,2,2,1×7） | 无（`topic_cluster_unavailable`） |
| near-dup | HQ10、HQ21（`near_dup_quote=true`，同 shared chunk 664） | HP03-B/HP12-A LCS51；HP08-A/HP32-A LCS24 |
| bank `acc1/acc2` vs gold | 48/48 一致 | 48/48 一致；A_doc≠B_doc 24/24；两 bank doc-ID 0 overlap |
| 可接受 chunk ID 范围 | 18–1185 | 7–1478（均在合法域内） |

- 两 bank 所有 `usable=true`、`flags=[]`、pid 唯一、query 非空。
- 触发证据复算 `[实算]`：P2R13 base→rerank `all@5 6→11`、`all@10 16→18`；P2R14 `all@5 6→8`、`all@10 18→14`，均与 results 一致。proposal 第 5 行 17 个 unit rank 例子（HP04-A 7→13 … HP32-B 8→4）**17/17 全部复算一致**。

---

## 2. 融合定义审计

### 2.1 公式、tie、前缀与 permutation `[实算 + 数学推导]`

- `score(c)=1/(60+rank_base(c))+1/(60+rank_rerank(c))`，rank 为 1..100，按 `(-score, chunk_id)` 升序取 top100；与现有 pipeline RRF k=60 一致；`top5/top10/top50` 为同一列表前缀；候选集为原 top100 的 permutation，设计正确。
- **集合变/缺/重风险**：唯一风险来自实现而非定义：① 只对交集/并集或仅 top-k 打分（应强制两列表 set 相等后对全部 100 个候选打分）；② 以 chunk_id 建 dict 时输入重复会静默压缩（输入已断言 unique，融合后再断言 len==100 且 set==BASE set）；③ tie 丢失 chunk_id 或使用 `set` 迭代顺序导致不稳定（已要求 tie key，但需在真实数据上验证）；④ 截断/补齐错误（禁 fill；top100 必须恰好 100 unique）。设计中的 permutation 断言、prefix 断言、candidate 恒等三条护栏足以覆盖，但必须直接比较 `set/list` 与 BASE，而不只比较派生指标。
- **1-based 秩陷阱**：prereg 写“rank 1..100”，实现须 `enumerate(..., start=1)`；0-based 秩等价于把 k 改成 59，self-fusion 与多数检查都抓不到。须加分数断言：单候选 `(rank_base,rank_rerank)=(1,1)` 时 `score=2/61`，`(100,100)` 时 `2/160`。
- **浮点陷阱**：交换秩对的 RRF 和由 IEEE-754 加法交换律保证**精确相等**；禁止 float32、四舍五入/截断后再比较分数；应使用 Python float（float64）并保留原分数。非交换的不同秩对在 float64 下是否可能意外撞值，本次**未穷举（未核）**；建议 selfcheck 报告实际并列组数。

### 2.2 tie 合法性：真实数据上 tie 是负载项，不是理论边角 `[实算，未生成 FUSE 列表]`

仅从 raw 的两个排列做结构性检查（对每个候选构造无序秩对 `{rank_base, rank_rerank}`；同一无序秩对即 RRF 分数必然相等；**未计算 RRF 分数或融合排名**）：

| bank | 含交换秩对平组的 query | 可证明平组数（下界） | 其中 chunk_id 升序 ≠ BASE 顺序 | ≠ RERANK 顺序 | 两秩均 ≤10 的平组 | 两秩均 ≤5 的平组 |
|---|---:|---:|---:|---:|---:|---:|
| P2R10 | **15/24** | 23 | 7 | 16 | **7** | **4** |
| P2R6B | **14/24** | 21 | 9 | 12 | **5** | **5** |

- 上述最大平组为 2；这些只是交换秩对给出的**必然**平局下界，非交换秩对的偶然等值未计算。
- 高秩具体例子：P2R10 HQ22 `{1,3}` ids `[856,831]`，BASE 顺序 `[856,831]`、chunk_id 升序 `[831,856]`；HQ27 `{2,3}` ids `[718,689]`，BASE `[718,689]`、chunk_id `[689,718]`。P2R6B HP37 `{2,3}` ids `[744,726]`，BASE `[744,726]`、chunk_id `[726,744]`。⇒ 若实现漏掉 tie-break（如稳定排序沿用 BASE/插入顺序），top5/top10 顺序会改变，直接威胁 F1/all@5。
- 结论：`(-score, chunk_id)` 必须写死为“chunk_id 升序”，且 selfcheck 须显式验证：**每个实际平组按 chunk_id 升序**；常数分数负控须走真实 sort/fuse 函数；合成 fixture 应使用显式乱序（如 chunk_ids `[5,2,9,1]` → 正确 `[1,2,5,9]`），不要依赖真实 query 列表恰好非升序（旧 selfcheck 用 `cands[::-1]` 有“若原表已降序则负控恒等”的脆弱性）。

### 2.3 self-fusion 恒等与负控设计 `[数学推导 + 实算]`

- **数学必然性**：对同一列表 `BASE`（unique，rank 1..100），`RRF(BASE,BASE)` 每候选 `score=2/(60+rank)`，随 rank 严格递减，无任何 tie，因此排序逐位等于 BASE；对 `RERANK` 同理。此结论对**任意合法 k**都成立，也与 tie-break 无关。⇒ 24/24 self-fusion 恒等只能证明“候选没丢/没重/排序没反转”，**不能证明 k=60 正确，也不能检验 tie-break**；不宜当作主要负控（有恒真风险）。
- 建议三层验证（互补）：
  1. **恒等自检**：24/24 显式检查（保留，但定位为 permutation/完整性护栏）。
  2. **常数分数 tie 负控**：显式 fixture `[5,2,9,1]`，错 key `(-score)` 保留 `[5,2,9,1]`，正确 key `(-score,chunk_id)` 得 `[1,2,5,9]`；并额外合成“交换秩对”平组（如 BASE `[x,y]`、RERANK `[y,x]` 且 `id(x)<id(y)`），断言升序 id 胜出、错 key 不同。
  3. **k=61 负控**：单纯要求“真实 24 query 与 k=60 至少 1 处不同”可能因数据对 k 不敏感而空式，prereg 又把它列入 Stop（见 P0-5）。应加**合成可证翻序 fixture**：候选 X 秩 `(1,13)`、候选 Y 秩 `(5,8)`（补足至 13 项列表）：
     - k=60：X `1/61+1/73` > Y `1/65+1/68`，差 `31/19682260 ≈ 1.57e-6`；
     - k=61：X `1/62+1/74` < Y `1/66+1/69`，差 `-1/580382 ≈ -1.72e-6`。
     该 fixture 不依赖数据即可抓出“k 未生效/写了 59 或 61”；同时仍报告真实 24 query 中 k=61 与 k=60 不同的 query 数（作为敏感性，而非唯一正确性证据）。
- 注：P2R14 raw preflight 的 `negative_rrf_k61_diff=17` 属于**检索 RRF**，不能直接替代 P2R15 的 BASE×RERANK 融合负控（`[未核]` 真实 P2R15 k=61 差异数，因禁止计算 FUSE）。

---

## 3. 预注册 family / 标签审计

| 项 | prereg 位置 | 核对 |
|---|---|---|
| `design_label="post_hoc_two_bank_exploratory_repair"` | §0 | 有 |
| `two_bank_reuse=true`、`p2r13_result_visible=true`、`p2r14_result_visible=true`、`design_origin=post_hoc_after_p2r13_and_p2r14_results`、`researcher_df=unaccounted_post_hoc_design_selection` | §0 | 有 |
| `blind_to_trigger_evidence=false`、`human_blind=false` | §0 | 有；但缺任务要求的精确 `blind=false` 别名（建议补） |
| `inference_status="exploratory_only"`、`mcnemar_p=null`、`confirmatory_supported=0` | §0 | 有 |
| F1 primary（两 bank **分别**）`FUSE_RRF_B100−BASE` on `all_required_units@5;B=100` | §2 | 有；唯一 primary hierarchy |
| F2 secondary `FUSE_RRF_B100−RERANK` on `all@5;B=100` 与 `all@10;B=100` | §2 | 有 |
| F3 secondary `FUSE_RRF_B100−BASE` on `all@10;B=100`（回退护栏/安全性终点，非修复目标） | §2 | 有 |
| F4 descriptive 三臂全表、rank-change/churn、acceptable-chunk 移动 | §2 | 有；全指标清单见 §4 |
| 不 pool、不择优、无 p、不事后改 primary/换臂/调 k | §2、§5 | 有；§2 明确“不因结果把 primary 改为 FUSE−RERANK all@10” |
| 全 family 全报（含负/空） | §2 | 有 |

- 可展开为 8 个预注册 contrast（两 bank × 各 4 个）：每 bank 的 F1 all@5、F2 all@5、F2 all@10、F3 all@10；建议在结果中给每个 contrast 固定 ID 与规范 metric id（含 `;B=100`），避免报告时只报显著/正向项。
- 表述边界：§2 限定 F2 只能写“相对 RERANK 缓解/未回退”、只有相对 BASE 的描述性结果可写“相对 BASE 改善（探索性）”；§5 禁词覆盖 confirmatory/独立/外部验证/泛化/跨 bank 一致/reranker 有效/提升/优于/显著/证明/修复成功/合并 p/all@5=answer accuracy/48 units 独立/选 best。设计符合“禁止事后换 primary”的要求。
- **流程缺口**：prereg 开头的“依据”列出 `worker_p2r15_design_audit.md`（Worker24）与 `worker_p2r15_stats_audit.md`（Worker25），但二者在审核时**均不存在**（仅 `p2r15_proposal.md`、`p2r15_prereg.md` 存在）。这形成“预注册声称以尚未返回的审计为依据”的时序矛盾；应像 p2r14 §5 一样加“运行后补记/审计后修订”段，记录本次审计后的修改、重新冻结 prereg sha，并声明审计发生在 prereg 初稿之后、FUSE 计算之前。
- **候选上限披露**：p2r15 文档未写 P2R6B `candidate_all=23/24`（HP19-A/778 缺）；F1 的 FUSE−BASE all@5 在 P2R6B 上理论最高 23/24，不能用“修复到 24”表述。建议在 §0/§3 披露并作为 invariant 断言（P2R10 期望 24，P2R6B 期望 23）。

---

## 4. 统计 / 敏感性审计

### 4.1 两 bank 依赖与 LODO `[实算]`

- **P2R10**：43 docs（38 个仅被 1 query 使用，5 个被 2 query 使用）；LODO 成组删 query 时 `n_rem ∈ {23, 22}`；5 shared docs / 10 queries；4 shared chunks / 8 queries；13 topics；19 components；HQ10、HQ21 同 doc 同 chunk 且 near-dup；nearest-old 分层：`touch≥.85 18`、`both≥.85 10`、`touch≥.90 2`、`both≥.90 0`、`touch≥.80 24`、`both≥.80 22`。
- **P2R6B**：46 docs（44 个用 1 query，2 个用 2 query）；LODO `n_rem ∈ {23, 22}`；2 shared docs / 2 shared chunks（涉及 `HP03,HP12,HP39`）；HP13-A、HP31-B multi-acceptable；near-dup HP03-B/HP12-A、HP08-A/HP32-A；22 components；无 topic。
- prereg §4 已写：doc two-way pigeonhole support 43/46、W_A/W_B 各 len(docs) 次 iid 有放回、`ΣW_A W_B d / ΣW_A W_B`、禁固定除 n、报 `zero_weight/denom_min_med_max/CI/frac_positive`；query bootstrap B=5000 seed=20261241 `unclustered_display`；`mcnemar_p=null`；LODO 43/46 成组删 query（n_rem、sign_flip、hit_zero）；P2R10 topic bootstrap 13 topics，P2R6B 标 `topic_cluster_unavailable`；discordant unique docs/doc components、effective clusters=doc components（P2R10 与 topic components 取 min），<10→exploratory_only。方向正确。

### 4.2 需要补全的统计细节（P1）

- **LODO**：除 `n_rem/sign_flip/hit_zero` 外，应报 stats v3.1 要求的 **LODO range（min/max Δ pp）** 与 `n_rem` 分布（23/22 各多少 docs；P2R10 38/5，P2R6B 44/2）；`hit_zero` 建议定义（任一 doc 删除使 Δ=0 即 true）写入 prereg。
- **node single-weight**：prereg 只写“node single-weight”，未写 support 数；应明确 P2R10 43 docs、P2R6B 46 docs（同一 W(d) 供 A/B 角色共享）。
- **paired bootstrap**：应明确规定同一 resample 索引同时作用于两臂（以及 all@5/all@10 对比），使用同一 seed；否则配对 CI 会错。补 percentile 下标约定（`int(.025*(B-1))`、`int(.975*(B-1))`）与全 0 时 `all_zero/空式` 标记。
- **topic**：P2R10 13 topics 应按 cluster 权重公式 `Δ*=Σ_t W_t Σ_{q∈Q_t} d_q / Σ_t W_t |Q_t|` 写出；P2R6B 不得报 topic 分析，只可标 `topic_cluster_unavailable`。
- **指标实现陷阱**：P2R10 gold unit 同时有 `acceptable` 与 `acceptable_if_heading_included`，必须只用 `acceptable`（body text，HQ09-B 差 chunk 903）；P2R6B 的 HP13-A/HP31-B 必须用**全部** acceptable 集合判断 unit 覆盖（不能只取第一个）；`all_required_units@k` 需 query 内 m 个 unit **全部**覆盖；48 units 嵌套于 24 queries，不得当独立 n。
- **CI/LODO 表述**：即使 `frac_positive` 高，也不得称确认/显著/趋势；effective clusters <10 或 LODO 变号只标 exploratory_only（prereg 已有禁词与 Stop，执行即可）。

### 4.3 敏感性清单：prereg 过简，应显式枚举 `[实算核对]`

- **P2R10**（应展开冻结清单）：exclude shared-doc（10→n=14）、exclude shared-chunk（8→n=16）、leave-one-shared-doc-out（5 个，各删 2 query→n=22）、leave-one-shared-chunk-out（4 个，各→n=22）、drop HQ10 / HQ21 / both（n=23/23/22）；nearest-old：touch≥.85（18）、not touch≥.85（6）、both≥.85（10）、not both≥.85（14）、touch≥.90（2）、not touch≥.90（22）、exclude touch≥.85（6）、exclude both≥.85（14）、exclude touch≥.90（22）、exclude both≥.80（2）、exclude touch≥.80（**n=0，空子集**）；both≥.90 亦为空（0）。每子集应报 F1/F2(all@5 与 all@10)/F3 的 Δ，空子集标 `not_estimable/empty`，不得静默略去。
- **P2R6B**：exclude shared-doc 与 exclude shared-chunk 的并集均为 `{HP03,HP12,HP39}`（n=21）；leave-one-shared-doc-out 2 个（各删 2 query→n=22）；leave-one-shared-chunk-out 2 个（各→n=22）；drop HP13 / HP31 / HP03；near-dup pairs：drop HP03&HP12、drop HP08&HP32、both；unit-level recall（含/不含 HP13/HP31）。同样每个子集报 F1/F2/F3 全指标。
- prereg 第 35 行“沿用冻结清单”只是引用；为防清单漂移，建议把上述 pid 列表/计数直接写入 p2r15 prereg（post-hoc 标签保留，不得替代 F1）。
- 机制诊断（§4）应写明“每 bank 各 48 units，分别统计，不合并为 96”；`BASE→RERANK`、`BASE→FUSE` 的 promoted/demoted/unchanged 与“被 rerank 移出 top10 又被 FUSE 留回 top10”的定义（以 unit 的 acceptable chunk 首次 rank 为准；multi-acceptable 取任一）应固定，且只作描述。

---

## 5. Stop 线 / 实现陷阱 / 必须修改清单

### P0（计算 FUSE 前必须修正）

1. **protected 清单与 hash 钉死**：p2r15 prereg/results 增列明确 protected 文件清单（见 §1.3），写死六输入、两 manifest（含 `p2r14_manifest.json` sha `02a402d5…`）、旧 results 与 definitions 的期望 sha；运行前/后双检；当前“只与 manifest 比”少了 manifest 自身锚点。
2. **输出白名单与审计时序**：把“输出仅 `p2r15_*`”改为包含 `worker_p2r15_design_audit.md`、`worker_p2r15_stats_audit.md`；修正开头“依据”引用尚不存在的两份 worker 审计，增加“审计后补记”并重新冻结 `p2r15_prereg.md` sha；运行前生成 `p2r15_manifest.json`。
3. **tie/秩自证升级为硬门**：基于实际结构平局（P2R10 15/24、P2R6B 14/24；各 4/5 对两秩均≤5）增加：① 1-based 秩分数断言（(1,1)=2/61）；② 交换秩对合成平组与显式 `[5,2,9,1]` 常数分数 fixture，必须走实际 fuse 排序函数且错 key 必红；③ 真实 24 query 的每个交换秩对平组必须按 chunk_id 升序；④ 禁 float32/rounding。任一失败 Stop。
4. **披露 P2R6B candidate_all=23/24**：写明 HP19-A chunk 778 不在 top100，FUSE 是 permutation 不改 candidate_all（P2R10=24，P2R6B=23），不要写候选修复/24/24；把期望 candidate_all 写入 invariant 断言。
5. **k=61 负控语义修正**：把“真实数据必须 ≥1 query 不同，否则 Stop”改为“合成 `(1,13) vs (5,8)` fixture 必须翻序（正确性门）+ 报告真实 24 query 的 k=61 变化 query 数（敏感性证据）”；若真实差异为 0，标 `k_insensitive_on_data`，不误判实现错，也不悄悄当通过。

### P1（强烈建议在运行前补齐）

- 展开 8 个 contrast 的稳定 ID/规范 metric id（`all_required_units@5;B=100` 等）；F2 在每个表/敏感性均同时报 all@5 与 all@10；F3 只称回退护栏。
- 补全 §4.3 敏感性清单、空子集处理、P2R6B 三 query 并集、LODO range/n_rem 分布、node support 43/46、paired bootstrap 同 resample、percentile 规则、all_zero。
- 报告扫描写清 required labels（含 `design_label`、`blind=false`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`、`mcnemar_p=null`、`inference_status=exploratory_only`、`two_bank_reuse=true`、`design_origin`、`researcher_df`）、扫描范围（仅 final report，排除禁词表引用段）、注入坏样本必红并记录实际执行结果；避免把“不显著/未提升”类句子误判或反向漏检。
- 字段/ID 实现固定：P2R10 用 `base_top100`，P2R6B 用 `EN_RRF_B100`（勿误用 `ZH_RRF_B100`/`dense_*`/`bm25_top100`）；ID 只断言 `⊂ [0,1240]` / `⊂ [0,1523]`，不得要求实测 min=0/max=1523；固定 query 遍历顺序（建议按 gold `queries` 顺序）；不加载模型/DB、不发 LLM 调用。
- 指标口径：只用 gold `acceptable`（不用 `acceptable_if_heading_included`）；HP13-A/HP31-B 用全部 acceptable；`unit_first_rank` 的 None 计入并单列；`top5_set_churn`/`order_churn` 定义按 p2r13；机制诊断按 bank 独立 48 units。
- 披露补全：P2R6B 22 components、两 bank doc-ID 0 overlap；P2R10 `near-dup` 仅指 HQ10/HQ21（共享 chunk 664）而非全部 near-old；`both≥.90` 与 `exclude touch≥.80` 为空子集。

### 关键未核项

- 未计算 FUSE 任何列表/分数/Δ（按任务限制）；真实 24 query 的 k=61 与 k=60 差异数、实际 RRF 平组总数（含非交换秩对的偶然等值）、各 arm 指标与 contrast 均 `[未核]`。
- 未运行 p2r15 selfcheck/report scan（尚无代码）；未验证 float32/舍入是否会在真实数据制造额外 tie（`[未核]`，建议直接禁用）。
- 未独立复核 Worker25 统计审计；未复核 LLM/advisor 角色与翻译审计本身（沿用历史记录，非本审计范围）；未验证 `D:\C-Moved` 模型文件（本轮无模型调用，不需）。
- 当前 p2r15_prereg 引用的 worker 审计文件在审核时不存在；p2r15 manifest 尚未创建。

---

## 6. 结论

P2R-15 的“固定 k=60 的 BASE×RERANK RRF + 两 bank 分开 + 全 family 报 + 无 p + exploratory 标签”核心设计成立，六项输入资产、hash/manifest、触发证据与两 bank 依赖均与文档相符；主要科学风险是 **tie-break 在 top-rank 平局上的负载性**（必须显式验证）与 **P2R6B 候选池上限 23/24**（必须披露），主要流程风险是 **protected/hash 未钉死、输出白名单冲突、审计时序倒置、k=61 负控语义**。修正上述 P0 并重新冻结 prereg/manifest sha 后，方可进入 FUSE 计算；计算本身不涉及任何模型/检索调用。
