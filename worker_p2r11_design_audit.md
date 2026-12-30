# P2R-11 独立设计/语料审计（Worker16）

审计日期：2026-12-27；工作目录：`C:/Users/<USER>/rag_experiment_20261223`。
范围：静态/数据检查，**未运行任何检索、翻译、分解、对 bank 的排名打分或模型调用，未访问网络**；未修改 `p2r10_bank.json`、`definitions_*`、旧结果。
引用文件：`p2r11_proposal.md`（下称 proposal）、`advisor_reply_p2r11.md`（下称 advisor）、`p2r10_bank.json`、`p2r10_bank_checks.json`、`definitions_spec.md`、`metric_registry.md`、`p2r7_prereg.md`、`eval_p2r7_decomp.py`、`p2r10_semantic_audit_results.json`、`p2r7_translation_prompt_bank.md`、`p2r7_translation_prompt_subq.md`、`p2r7_decomp_prompts/`、`p2r7_audit_prompts/`、`p2r7_audit_results.json`、`p2r7_erratum.md`、`check_p2r10_bank.py`、`p2r9b_ext_docs.json`、`p2r10_prereg.md`、`p2r10_report.md`、`worker_p2r8_design.md`。

环境/哈希实测（sha256）：
- `p2r10_bank.json` = `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87`（与 `p2r10_manifest.json`/`p2r10_bank_checks.json` 一致）
- `rag_p2_arxiv_ext_bge_b.db` = `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f`（与 `p2r9b_manifest.json` 一致）
- `rag_p2_arxiv_bge.db` = `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e`
- `p2r9b_ext_docs.json` = `e434d064a4e03822dac3d032ca60e52a33866eeee119dfef67af37a11bc5c845`
- `definitions_spec.md` = `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86`；`metric_registry.md` = `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4`；`definitions_v3.py` = `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d`
- MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`；`tokenizer.json` = `2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8`
- Python：指定路径 `C:/Users/<USER>/AppData/Local/Programs/Python/Python311/python.exe` 为 Python 3.11.9，`unicodedata.unidata_version` = **14.0.0**；默认 `python` 为 Python 3.14.6，Unicode = **16.0.0**。`definitions_spec.md:4` 声明 normalizer 依赖 Unicode **16.0.0**（见 §6 环境风险）。

---

## 1. Gold / 索引（结论：PASS；环境有 caveat）

实测命令：用 Python 读 `rag_p2_arxiv_ext_bge_b.db` 的 `chunks(id,doc_id,heading,text)`，令 0-based `cid=id-1`；对每个 bank unit 计算
`acc0={cid: doc_id==D_u and N(quote) in N(text)}`（`from definitions_v3 import N`），与 `acc1/acc2` 比较；再做 1-based 负控 `acc1b={id: doc_id==D_u and N(quote) in N(text)}`。

| 检查项 | 实测结果 |
|---|---|
| DB 规模 | 255 docs / 1241 chunks；`min(id)=1, max(id)=1241` |
| 48 units 0-based 重算与 `acc1/acc2` 一致 | **48/48**（每个 unit 的 acceptable 列表长度 min=max=1） |
| 每个 unit 恰 1 个 acceptable chunk | **48/48** |
| `A_doc != B_doc` | **24/24** |
| 1-based 负控（stored 与重算 1-based 相同） | **0/48**（等价 0/24 queries；符合预期） |
| 0-based acceptable id 范围 | 18..1185 |
| 48 个 `N(quote)` 互不相同 | 48/48 |
| 48 unit 所占 distinct acceptable chunk | **44/48**（见下：4 个 chunk 各覆盖 2 个 unit） |
| `N(quote)` 出现在任一 chunk 的 heading | **0/48** |
| quote 在 `D_u` 之外的其他 doc 的 text 中出现（outside occurrence） | **0/48** |
| raw 子串匹配 vs N 匹配 | 48/48 相同（N 对 48/48 quote 去掉空格；本 bank 结果不受影响） |

证据/交叉：
- `p2r10_bank_checks.json:306` `bank_sha256` 与当前一致；`p2r10_prereg.md:39` 报告 48/48、0-based；本次独立重算一致。
- **额外共享 chunk（proposal 未列）**：4 个 acceptable chunk 各覆盖两个不同 query 的 unit：
  - chunk 23：HQ07-A 与 HQ15-B（doc `arxiv:2506.23611`）
  - chunk 664：HQ10-A 与 HQ21-B（doc `arxiv:2507.05248`；同时是 HQ10/HQ21 near-dup）
  - chunk 859：HQ14-A 与 HQ22-B（doc `arxiv:2509.13211`）
  - chunk 562：HQ17-A 与 HQ26-A（doc `arxiv:2510.00705`）
  - 另有 `arxiv:2502.19982` 被 HQ16-A（chunk 241）与 HQ20-A（chunk 239）使用不同 chunk。
  ⇒ 48 units 的覆盖事件并非按 chunk 独立；advisor 的 “发现未标记 shared/near-dup → Stop” 若按 shared chunk 解释，proposal 当前清单不完整，须先补记。
- **Unicode 版本 caveat**：Python 3.11（Unicode 14）与 Python 3.14（Unicode 16）均得到 **48/48、1-based 0/48**；但 `definitions_spec.md:4` 要求 Unicode 16.0.0，而检索/评测环境若只用 Python 3.11，`definitions_v3.UNICODE_VERSION` 会记录 14.0.0。本 bank 的 quote 为 ASCII，结果相同；仍须在 prereg/manifest 固定解释器或写出两侧复核结果，否则属于环境漂移风险。

**结论：PASS。** 48/48、恰 1 个、A_doc≠B_doc 24/24、1-based 0/48 均成立；quote 仅落在 text（heading 0/48，outside 0/48）；须补记 4 个跨 query 共享 chunk 与 Python/Unicode 环境。

---

## 2. 截断 / 编码（结论：PASS；必须加运行时 256 断言）

实测命令（离线、未联网）：
```
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 C:/Users/<USER>/AppData/Local/Programs/Python/Python311/python.exe
snap = .../models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42
tok = AutoTokenizer.from_pretrained(snap, local_files_only=True)
n = len(tok.encode(heading + "\n" + text, add_special_tokens=True, truncation=False))
```
结果（n=1241 chunks；含 special tokens）：

| 语料 token 长度 | min | median | max | 备注 |
|---|---:|---:|---:|---|
| `heading + "\n" + text` | **10** | **127** | **189** | mean 106.04；**>256 = 0**；>192 = 0 |
| text-only | 6 | 107 | 170 | |
| heading-only | 6 | 23 | 39 | heading 空 = **0/1241**（全部非空） |

- 与 proposal §0（`p2r11_proposal.md:7`）一致：min/med/max = 10/127/189，`>256 = 0`，heading 全非空。
- **raw max 570 chars chunk**：DB `id=734`（0-based `733`），doc `arxiv:2602.09113`，text 570 chars，heading 68 chars，`heading+"\n"+text` = 639 chars；MiniLM token：combined **138**，text-only 121；该 doc 不在 bank 43 docs 中。全库最大 combined chars 也是该 chunk（639）。
- **最大 token chunk**：DB `id=349`（0-based 348），doc `arxiv:2504.06803`，combined 189 tokens（text 500 chars）。
- **关键配置风险**：MiniLM snapshot 的 `sentence_bert_config.json` 默认 `max_seq_length = 128`；实测 **597/1241 chunks（48.1%）> 128 tokens**。P2R-7 代码 `eval_p2r7_decomp.py:52` 显式 `mini.max_seq_length = 256; mini.tokenizer.model_max_length = 256`；proposal 只写 `max_seq_length=256`。若执行代码漏掉 override，近半 chunks 会被截断到 128，D/A2 全部失效。必须运行前断言 `mini.max_seq_length == 256 == mini.tokenizer.model_max_length` 并把 tokenizer snapshot/tokenizer.json hash 写入 manifest。
- **BGE-small tokenizer**：`C:/Users/<USER>/.cache/huggingface/hub/models--BAAI--bge-small-zh-v1.5` 只有 `refs/main`（40 bytes），**无 snapshots/model/tokenizer 文件**；proposal 说未缓存属实，本轮不能离线测 BGE 长度。若任何代码路径尝试加载 BGE（query encoder/tokenizer），离线会失败或触发联网；必须显式保持 `HF_HUB_OFFLINE=1`/`local_files_only=True`，主臂只用已缓存的 MiniLM。DB 内置 512-dim embedding 只可用于 corpus 边界/旧库 cosine（见 §5），不得当主检索模型。

**结论：PASS（数值复现）；风险：默认 128 vs 256 必须代码断言，BGE tokenizer 不可用须强制离线与禁用。**

---

## 3. 预算 / 合并（结论：FAIL —— 预算仅名义匹配、A2_div 定义有漏洞、顾问 Q1/Q2 未落实）

### 3.1 预算核算

| 臂 | dense raw | BM25 raw | 合计 raw | RRF/候选深度 | query-side 成本 |
|---|---:|---:|---:|---|---|
| D_B100 | 100 | 100 | **200** | RRF k=60，top100（≤100 unique） | 1 次中文 query dense + 1 次英文翻译 BM25 |
| A2_decomp / A2_div | 2×50 = 100 | 2×50 = 100 | **200** | 每子查询 RRF top50，合并/并集 ≤50/≤100 | 2 次 Chinese subquery dense + 2 次 subquery 英文 BM25（约 2×） |

- **名义总预算与分组件 raw 预算均为 200=200**（dense 100=100，BM25 100=100）；proposal §1 的 “200 vs 200” 在**列表条目**层面成立。
- 但**不是同一次检索/同候选深度**：D_B100 是单 query 的 dense100+BM25 100 → RRF top100；A2 是两子查询各自的 dense50+BM25 50 → RRF top50 → 合并 top50；unique 候选池分别 ≤100 vs 50（A2 union 仅诊断 ≤100），RRF rank horizon 100 vs 50，query-side 成本 2×。proposal §4 已披露 query-side 2×、A2 不冒充 B=100，方向正确；但 `metric_registry.md:3` 要求所有 `@k` 带 `B`，proposal 对 A2 只写“标其自身合并候选池”，**没有给出一个可写的 B 值**。须冻结例如 `all_required_units@5;B=50`（并注 `raw=200, pool=merged_top50_from_2x50`）或自定义 B 标签；不得裸写 `all@5` 与 `;B=100` 并列而不注明。
- **BM25 实际长度未核**：`eval_p2r7_decomp.py:84` 只收 `s>0` 的 chunk（`if s > 0: out.append`），理论上 BM25 返回可 <k；proposal 声称 200 raw 但未记录实际候选列表长度。运行前/后须记录每 query、每子查询 `len(dense)`、`len(bm25)`、`len(rrf)`；若实际 <名义值须报告，不能无条件称 200=200。（P2R-5 报告 `p2r5_report.md:21` 曾报 bm25_nonempty 24/24，但那是旧 bank/旧 DB；P2R-11 未测，标“未核”。）
- **fill 预算漏洞（重要）**：A2_decomp 的 top5/top10/top50 在不足时用 **D_B50** 补（proposal §3 line 24）。D_B50 是 full-query dense50+BM25 50 得到的 100 raw 候选，属于**额外的 full-query 检索**，不在 2 子查询×100=200 raw 内。P2R-7 `slot_audit` 实测 **7/24 queries 的 top5 有 fill（`fill5_n>0`，共 8 个 fill 槽）**（pid：HP03/HP04/HP07/HP10/HP13/HP18/HP25；另 4/24 `t5 != t10[:5]`）。当 fill 发生时，A2 臂实际可用候选来自 200 subquery raw + 100 full-query raw = **最多 300 raw**；与 D_B100 的 200 raw 不再是严格同预算。A2_div 的 union 两表各 50 unique，通常 ≥50 unique，理论上不需要 fill；因此 A2_decomp（可能 fill）与 A2_div（通常不 fill）还存在 fill 不对称。必须：(a) 逐 query 记录 fill 槽数/来源；(b) 把 fill 预算纳入披露，或报告 fill-free 子集/敏感性；(c) 若把 A2_div vs A2_decomp 作为机制主对比，须匹配 fill 规则或明示差异，否则不是“只改合并规则”。
- **fallback k=1**：proposal 说 fallback ITT，但未定义 fallback 时 A2/A2_div/A2_standard 具体列表。须写死为 `D_B50 top5/top10/top50`（三深度一致），记录 fallback pid/批/原因；fallback 行也计入 fill/预算披露。

### 3.2 命名与顾问 Q1/Q2

- proposal **没有 `A2_standard` 这个符号**；与 advisor Q1 的 “A2_standard” 对应的是 proposal 的 `A2_decomp`（同子查询检索 + 标准交错合并）。必须在 prereg 中显式命名并定义 `A2_standard := A2_decomp` 的标准合并，避免机制臂引用落空。
- advisor Q1/Q2（`advisor_reply_p2r11.md:28,30`）明确：
  1. 两条 contrast 只能作为 exploratory 描述性 family；若要避免事后择优，**只留一条 primary**；建议保留 (a) A2_decomp vs D_B100 作复现锚点，(b) 降 secondary；或若核心科学问题是 doc-merge，则 primary 必须改为 **A2_div_docmerge vs 匹配的 A2_standard**，否则 vs D_B100 混合了分解与合并效应，不能解释为 diversity 机制。
  2. proposal §1 仍把 **两条都列为 primary（family）**，且 (b) 是 **A2_div vs D_B100**；`A2_div vs A2_decomp` 只在 secondary（`p2r11_proposal.md:11,12,30,31`）。这**未落实 advisor Q1/Q2**：
     - 若保留两条 primary，存在多重性/事后择优风险，且 (b) 仍混杂分解与 doc-merge，无法支持“doc-merge 机制成立”；
     - 若核心问题是 doc-merge，必须把 `A2_div vs A2_standard` 提为 primary，并明确 A2_standard 的定义/预算/含 fill 规则与 A2_div 相同。
  - 建议二选一（冻结，不能看完结果再选）：(A) RQ1 唯一 primary `A2_decomp vs D_B100`；A2_div vs D_B100 与 A2_div vs A2_decomp 均 secondary/exploratory；或 (B) doc-merge 为唯一 primary `A2_div vs A2_standard`（同 S1/S2 检索、同预算、匹配 fill），RQ1 降 secondary。不能保留“双 primary + 机制 vs D_B100”。
- advisor Q2 要求：同检索、同预算、同 RRF 后仅改合并规则；确定性 tie-break；prefix 一致；不得用 gold 选 doc；同时报 required-unit recall、doc 冗余率、被挤出率与负结果。proposal 目前缺 doc 冗余率/被挤出率/负结果规则（见 §3.4）。

### 3.3 A2_standard（= proposal A2_decomp）top5/top10/top50 的歧义

按 proposal §3 line 24 + P2R-7 代码 `eval_p2r7_decomp.py:163-191`：

| 深度 | proposal 写法 | 歧义/漏洞 | 必须冻结的精确规则（与 P2R-7 code 一致） |
|---|---|---|---|
| top5 | `[S1r1,S2r1,S1r2,S2r2,S1r3]` 去重前 5（不足 D_B50 top5 补） | 是否在去重后继续读 S2r3/S1r4 直到 5 个？还是固定 5 槽后立即停并补位？ | **固定 5 槽**：依次取 `S1r1,S2r1,S1r2,S2r2,S1r3`；遇重复跳过；**S1r3 后停止**，不再看 S2r3；不足按 `D_B50[:5]` 顺序补入未出现项；断言 len=5、unique。P2R-7 实测 7/24 有 fill，不能改语义 |
| top10 | `[S1r1,S2r1,S1r2,S2r2,...,S1r5,S2r5]` 去重前 10（不足 D_B50 top10 补） | `...` 未展开；可能被读成 S1r1..S1r5 再 S2r1..S2r5（组块顺序）而非交错；重复时是否继续？ | **显式 10 槽交错**：`S1r1,S2r1,S1r2,S2r2,S1r3,S2r3,S1r4,S2r4,S1r5,S2r5`；**S2r5 后停止**；不足按 `D_B50[:10]` 顺序补；断言 len=10、unique |
| top50 | 逐 rank 交错至 25 轮去重前 50（不足 D_B50 top50 补） | 去重导致 <50 时是否继续 r=26..50？补位用 D_B50 哪一段？ | **只做 r=1..25**：每轮依次 S1r、S2r；遇重复跳过；25 轮后停止；不足按 `D_B50[:50]` 顺序补；断言 len=50、unique；不得继续 r=26..50 |
| 补位 | “不足 D_B50 top5/top10/top50 补” | 补位是 D_B50 的前 k 项列表，还是无限从 D_B50 取？是否保序去重？ | 补位为 `D_B50[:k]` 保序、跳过已出现；若补完仍 <k → implementation defect → Stop。P2R-7 `p2r7_prereg.md:30` 写“仍不足 D_B50 top10 补”，但代码 `eval_p2r7_decomp.py:170-172,179-181,188-190` 只用 `fill5=D_B50[:5]`；因 D_B50[:5] 有 5 个 distinct 且必有足够新项，实际不会再不足。须明确采用**代码语义**（单层 fill），并在 prereg 记录与旧 prereg 文字的差异，否则“P2R-7 复现”不可比 |
| 每深度独立 | proposal §3 顶部/line 24 已写“各自独立、不拼列表” | stop 线/自检未落实；P2R-7 的 D_dup 未捕获拼接 bug | 必须存 `top5_ids/top10_ids/top50_ids` 三个独立列表并分别评估；**禁止** `t5+t10[5:]+t50[10:]`。P2R-7 实测：`t5 != t10[:5]` 4/24（HP03/HP07/HP10/HP25），`t10 != t50[:10]` 16/24；拼接使 A2 `all@10 17→20`、`candidate_all@50 21→24`、`candidate_unit_recall@50 93.75→100%`、`doc_coverage@B 23→24`（`p2r7_erratum.md:4-13`）。`D_dup` 只断言内部 t5/t10、不检查写入列表，所以漏过。须加回归自检：构造/回放 `t5 != t10[:5]` 的已知样本，断言 all@10 用 t10、candidate@50 用 t50；断言每列表 len==5/10/50、无重复、ID∈[0,1240] |
| 顺序/3-2 槽 | proposal 未提 | A2_standard top5 是 3 个 S1 + 2 个 S2；P2R-7 `A2_swap` all@5 = 14/24（vs 12/24），`worker_p2r8_design.md:24-40` 归因为 3/2 槽构造效应；proposal 未预注册 order-swap | RQ1 复现须披露此既有交互；建议增加预注册的 S1/S2 交换敏感性（top5/top10/top50 分别独立评估、独立存储），否则 A2_div vs A2_decomp 可能混杂 3/2 槽不对称与 doc-merge 效应。不得把 swap 结果当主结论/择优 |
| D_dup | proposal line 26：S1=S2=full-query D top50，A2 与 A2_div top5/top10 = D_B50 top5/top10 | 未检查 top50；未检查写入列表；未对 A2_div 写预期 | 对 A2_standard 与 A2_div 均断言 top5/top10/top50 = D_B50[:5]/[:10]/[:50]（24/24），且断言写入列表无重复/长度正确；再加合成 fixture（含重复 chunk、空列表、短列表、全同 doc）验证；任何失败 Stop |

### 3.4 A2_div_docmerge 的确定性定义漏洞

proposal §3 line 25 原文：“按同一交错候选流（rank 1..50 交替 S1,S2；相同 chunk 去重）做贪心：每步从 S1/S2 各自下一个未用候选组成候选对，优先取「doc_id 尚未出现在已选列表」的候选；若两者新/旧状态相同，取 rank 更小者（同 rank 取 S1）；直到取满 50（不足用 D_B50 补）。最终列表的前 5 = top5，前 10 = top10，列表本身 50 = candidate/top50（前缀一致，不拼列表）。”

**未定义的算法选择（必须写死，否则不确定性/复现失败）：**
1. **stream-greedy vs pair-greedy**：“同一交错候选流（rank 1..50 交替）去重”是先得到单一去重流，再逐个对 doc 判新；“每步从 S1/S2 各自下一个未用候选组成候选对”是两两成对。两者结果不同。须明确到底按 pair 还是按 stream。
2. **“未用候选”的含义**：指“未被选中”还是“未被考察”？若选 S1r1 后，S2r1（同 rank 未选）在下一步是否仍是候选？**未被选中的候选是否保留指针**（推荐：只推进被选中一侧的指针，另一侧候选保留；或两者都推进，明确丢弃）；两种选择会显著改变 top5。
3. **相同 chunk 去重边界**：若 S1r5 == S2r3（跨列表不同 rank），何时判重？若已选 chunk 再次出现，跳过时指针是否推进到下一候选？是否对对侧也做全局 seen-chunk 去重？
4. **某列表耗尽**：若 S1 已无未用候选、S2 还有，是否只从 S2 取（并按 doc novelty/rank）？还是停止并补 D_B50？须定义。
5. **rank 定义**：`rank 更小者` 是原列表 1-based rank（`p+1`）还是交错流位置？tie 同 rank 取 S1；若两候选同 chunk/同 doc 如何处理（应先去重，再 tie）。
6. **doc 新/旧判定集合**：`selected_docs` 仅包含已选 chunk 的 doc_id；fill 候选在最后追加，是否更新 novelty（不影响前 50 若 fill 只在末尾）；须写明。
7. **fill 与长度**：union 两表各 50 unique 时理论 ≥50 unique，通常无需 fill；若算法丢弃候选导致 <50，补 D_B50[:50]；断言 len=50、无重复；若仍 <50 Stop。A2_div 的 top5/top10 是最终 50 列表的前缀，不能像 A2_standard 那样分别独立规则；须明确 “同一次 50 贪心，前缀一致”，并断言 `top5_ids == list50[:5]`、`top10_ids == list50[:10]`。
8. **不得用 gold**：算法输入只允许 S1/S2 列表、chunk→doc_id 元数据、D_B50 fill；不得读取 `A_doc/B_doc/acc1/acc2/quote1/quote2/answer`。须在代码检查/审计中证明；若合并函数接收 gold 字段 → Stop。
9. **实现自检**：D_dup 之外，增加合成 fixture：例如 S1=[A1,A2,...], S2=[B1,B2,...] 显式验证 “新 doc 优先 / rank tie / S1 tie / 跳过重复 / 保留未选候选” 的预期序列（写死预期输出）。如果不写，定义与代码容易分叉；P2R-7 教训（`worker_p2r8_design.md:194,233,250`）表明构造性自检必须验证**实际写入的列表**。
10. **负结果与不相关 doc 插入**：doc_id 多样性 ≠ unit 覆盖。贪心会把 rank 很靠后的未见 doc 拉进 top5，并可能挤掉：
    - 已表示 doc 的后续 acceptable chunk（尤其当该 doc 的首个 chunk 不是 acceptable chunk：它一旦被选，doc 变“旧”，后续真 acceptable chunk 被降权）；
    - 同 doc 内多个 required unit 的 acceptable chunk（本 bank 24/24 A_doc≠B_doc，但同一 doc 可被不同 query 使用；单 query 内跨 doc）。top5 可能变成 5 个不同 doc，doc_represented 升但 `all_required_units@5` 降。
    须按 advisor Q2 记录：
    - `top5_unique_docs`、`top5_repeat_slot_rate`、`top5_gold_acceptable_slots`（`metric_registry.md:24`）；
    - **被挤出率**（自定义、冻结定义）：例如 `A2_standard top5/top10 中命中的 acceptable chunk 在 A2_div 同深度被挤出的数量 / A2_standard 命中数`，同时报 `A2_div` 因新 doc 插入而替换的槽数、`doc_novel_slot_rate`、side-origin 计数（S1/S2）、fill/fallback 数；
    - 逐 query 的 `all@5`、unit_recall micro/macro、doc_represented、candidate_all@50；
    - **负结果**：若 A2_div 低于 A2_standard（或与 D_B100 比无改善），明确作为预注册的负结果报告；不得改合并规则、不得事后调 doc 阈值/剔除 query、不得改 primary；结论只能按假设边界表述“在冗余 doc 占 top-k 且多 unit 跨 doc 时可能降冗余/改覆盖”，**不得说普遍提升 recall**。advisor 还要求“在无匹配 A2_standard 时宣称 doc-merge 机制成立”为禁语（`advisor_reply_p2r11.md:30,32,34`）。
- proposal §1 line 12 的假设 “从而提升双 doc 全覆盖率” 过于无条件；须改为条件性假设并预注册负结果判读。

**结论：FAIL。** 名义 200=200 成立但 fill/unique 池/成本不对称；A2_standard 与 A2_div 的确定性规则存在多处未定义；双 primary 与 A2_div vs D_B100 不满足 advisor Q1/Q2；须按上述清单收紧后才能进入 prereg。

---

## 4. 泄漏 / 审计流程（结论：FAIL —— 模板可搬运但 critical-error / 二次裁决 / Stop 线严重缺失）

### 4.1 模板能否无 gold 搬运到 24 条 HQ bank

| 模板/文件 | 读到的内容 | 是否含 gold | 可搬运性 |
|---|---|---|---|
| `p2r7_translation_prompt_bank.md` | 规则 1-4 + 24 个 `{id,text}`（旧 HP02..HP39） | **无 gold/answer/quote/doc/检索结果** | 结构可复用；**不能原样复用**：须替换为 24 条 HQ `{id,text}`，把规则 4 示例 `{"id":"HP02",...}` 改成 HQ/通用 id，重建新 prompt 并记 sha |
| `p2r7_translation_prompt_subq.md` | 规则 + 48 个 `{sid,text}`（旧 HPxx-S1/S2） | 无 gold | 结构可复用；须替换为 48 条 HQ 子查询，规则 4 示例 HP02 改 HQ；sid 格式 `HQxx-S1/S2` |
| `p2r7_decomp_prompts/p2r7_decomp_prompt_1.md` / `_2.md` | 规则 1-4 + 每批 12 条 `{pid,query}`（旧 HP） | 无 gold/docs/检索结果 | 结构可复用；须改为 2×12 条 HQ，规则 4 `{"pid":"HP02",...}` 改 HQ；输出键 `pid/s1/s2` 保留 |
| `p2r7_audit_prompts/p2r7_fidelity_prompt_1/2.md` | 输入 `{pid,query,s1,s2}`；字段 17 键；无 gold | 无 gold | 可复用；须重建 HQ 12+12，并扩 critical 字段（见 §4.2） |
| `p2r7_audit_prompts/p2r7_leak_prompt_1/2.md` | 含 `gold_answer/quote1/quote2`（明确“gold 只用于审计，不得用于生成”） | **含 gold（仅 Stop）** | advisor/proposal 允许；须用 HQ gold 重建 12+12，与生成 prompt 隔离，记录访问；任何 confirmed leak → Stop；不得把 gold 传给 translator/decomp generator |
| `p2r7_audit_prompts/p2r7_trans_bank_prompt_1/2.md`、`trans_subq_1..4.md` | 输入原文 + `text_en`；字段 fidelity_ok/entities_ok/no_added_answer/no_expansion；无 gold | 无 gold | 可复用；须重建 HQ 24/48 分批并扩 critical 字段 |
| `p2r10_semantic_prompts/`（P2R-10 bank 审计用） | 已用于 bank clean gate；P2R-11 不需要重做 bank 审计 | — | 只需校验 bank sha/pid 集；不得把 P2R-10 bank 审计结果当 P2R-11 翻译/decomp 审计 |

- **零 query-specific entity 示例**：P2R-7 模板没有 few-shot entity 示例，规则 4 只有 id 占位；符合。P2R-5 曾因示例实体 `Think-Bench`（来自 gold answer）违规（`p2r5_report.md:16`）；P2R-11 重建时必须程序断言：翻译/分解 prompt 文本不含任何 HQ bank 的 `answer/quote1/quote2/A_doc/B_doc`、不含 bank query 作为示例、不含旧 HP 条目；prompt 只含本批 `id+text`/`pid+query`。建议 pre-flight 字符串扫描并写日志。
- **P2R-10 模型错误教训**：`p2r10_prereg.md:36-37`/`p2r10_report.md:17-19` 显示 WorkBuddy UI 曾产出 MiniMax-M4/均衡；`eval_p2r10_semantic_gate.py` 原 glob 读入 `*_INVALID*.md` 覆盖合法文件。P2R-11 必须：只匹配预定义合法文件名、逐文件断言模型页脚/模型 ID、任何非预期模型文件都不能入统计；若必需 batch 缺/混模型 → Stop。proposal §5 目前只写“模型页脚非 Hy4.1”，未覆盖翻译/审计的 DeepSeek 模型核验与 INVALID 隔离。

### 4.2 审计角色/阈值是否覆盖 advisor 的 critical error

advisor Q4（`advisor_reply_p2r11.md:34`）：
- 现阈值可作为**非关键错误线**，但须先定义 **critical error**：
  - **实体错误**
  - **否定错误**
  - **数字错误**
  - **操作词/比较词错误**
  - **gold 泄漏**
  - **query 与子查询语义反转**
  - **任一即 Stop，不能允许 3/48 阈值漏过关键错误**。
- `p2r11_proposal.md:20` 只有：
  - full translation Hy4.1 fail≥3/24 → Stop
  - subquery translation fail≥3/48 → Stop
  - decomp fidelity (DeepSeek 无 gold) fail≥3/24 → Stop
  - decomp leakage 任一 confirmed leak → Stop
  - qa incomplete → Stop
- **缺口**：proposal 全文没有“critical error”定义；按现有 ≥3 阈值，1–2 条实体/否定/数字/操作词错误/语义反转可被放行。审计 schema（P2R-7）也没有显式字段：
  - 翻译审计只有 `fidelity_ok/entities_ok/no_added_answer/no_expansion`；**没有 `negation_ok`、`numbers_ok`、`operator_relation_ok`、`semantic_inversion`、`critical_error`**；
  - decomp fidelity 有 `faithful_split/sub1_side/sub2_side/order_matches_mention/added_entities/omitted_constraint/complementary_cover/pass`，可部分覆盖语义反转/实体/比较关系，但**没有显式否定/数字/操作词字段**；`order_matches_mention=false` 或 `added_entities` 非空若只计 1 条，会被 <3/24 放行；
  - leakage 审计有 `answer_leak/quote_leak`，可作为金标泄漏 critical 项；但需明确 “confirmed” 判定（审计 true 或确定性 8-char quote/answer 命中；未裁决冲突 → Stop）。
- **必须新增的 critical 字段/规则**：
  - full translation 24 与 subq translation 48：`entities_ok`（实体/专名/缩写/数字/符号保持）、`negation_ok`、`numbers_ok`、`operator_relation_ok`（比较/差异/条件/互补/结合方向保持）、`semantic_inversion`（query↔译文语义反转）；任一 false → Stop（不看 3/24 阈值）。
  - decomp fidelity 24：`entities_ok/numbers_ok/negation_ok/operator_relation_ok/side_inversion/query_subquery_inversion/comparison_relation_preserved`；任何实体/数字/否定/操作词错误、S1/S2 反转、遗漏比较/互补/结合维度、`order_matches_mention=false` → Stop。
  - 确定性 probes（见 §4.3）与人工/二次裁决发现 critical 同样 Stop；不得因 `pass=true` 忽略。
  - 非 critical 失败仍按原阈值（3/24、3/48）判 Stop，但**所有**失败项保留 ITT 单列披露。
- **P2R-7/P2R-8 实证风险**：P2R-7 v1 fidelity bad **2/24**（HP07/HP17，遗漏“结合/互补”比较维度；`p2r7_report.md` §2、`worker_p2r8_design.md:44-46`）；P2R-8 v2 反而 bad **11/24**（`p2r8_report.md`）。P2R-11 采用 v1 模板；P2R-10 bank 中有 “共同揭示/相结合/互补/如何不同” 类 query（例如 HQ01/HQ21/HQ07 等），v1 有重演 HP07/HP17 遗漏比较关系的风险。按 advisor 的 critical 定义，v1 可能在 P2R-10 bank 上触发 Stop；proposal 必须预先接受这一风险，不能把 2/24 当通过。

### 4.3 确定性 QA / 盲审 / 二次裁决 /  disclosures

- **proposal 未列 P2R-7 的确定性 QA/probes**。P2R-7 prereg（`p2r7_prereg.md:12,18`）有：
  - 翻译：pid 集合/顺序 24/24、实体/数字保留、无新增 Latin 锚点；subq 48 同规则。
  - decomp：schema/pid 顺序/24×2；每个子查询恰 1 个中文问号句末、无句号/分号/换行；长度总字符 4–120（soft flag >0.8×原 query）；源 query 的 Latin/数字 identifier token 并集在两子查询保持且不新增；`N(s1)!=N(s2)`、均 != `N(query)`；无 `arxiv:`；字面 quote/answer 8-char 命中为 flag。
  - P2R-10 bank 24/24 query 都含 Latin/identifier token（本审计 §5 统计；HQ17/HQ20/HQ26 也各至少 1 个），这些 probes 是必需的；proposal 只用语义审计无法替代。
  - 须新增/冻结 `p2r11_probe.py`（或等价），把每个 probe 的通过/失败逐条落盘；任何 probe 失败按 Stop/flag 规则处理；q a incomplete → Stop。
  - 注意 `N()` 会把全角问号 `？` NFKC 成 ASCII `?` 并删空白；decomp probe 的“恰一个中文问号”应基于原始文本/字符检查，不要用 `N()` 后的文本判问号格式（`definitions_v3.N` 对 24 条 query 的 `？` 都会改变；见 §6）。
- **审计盲化/角色披露**：
  - P2R-7/P2R-10 的角色：DeepSeek = bank author（P2R-10）+ translator + decomp fidelity/leakage auditor；Hy4.1 = P2R-10 clean-gate auditor + decomp generator + translation auditor。二者是 **cross-family guardrail**，不是第三家族独立，也不是 human gold。proposal 目前只在 §5 禁止“audit 独立人工”，没有在 §2 角色表披露；必须写明并禁止说 “Hy4.1 独立验证”（advisor Q4）。
  - advisor 要求“盲审、失败项二次裁决并记录哈希/版本”。proposal 没有盲审输入/流程（审计员不应看到另一审计员结果、不应看到生成器身份/臂标签；只给 `{pid,query,s1,s2}` 或 `{id,text,text_en}`），没有失败项二次裁决（谁裁决、看到什么、如何记录、冲突如何停止），也没有审计 prompt/model/reply 的 sha256/时间/seed。须补：
    - 盲审规则（不告诉 auditor 模型身份、其他 auditor 分数、v1/v2 标签、检索结果）；
    - 失败项二次裁决（同家族盲二次或预先指定的裁决者；记录两轮字段/理由；仍不一致 → **未裁决审计冲突 → Stop**）；
    - 审计结果 JSON schema、逐条 evidence、哈希/版本/seed/时间戳。
- **fallback 定义缺失**：proposal line 19 “技术失败同 prompt 重发一次；仍失败 fallback k=1（ITT），fallback>4/24→Stop” 未定义：
  - 什么算技术失败（传输/截断/JSON parse/schema/pid 顺序/模型页脚）与什么算 content hard failure（加实体、遗漏、反转、泄漏 → 应 Stop/不作为 fallback）；
  - 重发必须同 prompt 同 hash 一次；不得对 content 失败重发/换 prompt；
  - fallback 行 = `D_B50 top5/top10/top50`，同时用于 A2_standard/A2_div；ITT 24/24；fallback 行如何进入 fidelity/leakage 审计（分母/是否自动计 fail）须预定义；
  - 报告 fallback pids、批、原因、每臂/每批 fallback 率、complete-case vs ITT；若 fallback 数/率跨臂或跨批不平衡、或某臂缺失 → Stop；
  - 若 fallback 行被当作 decomp 审计 fail，则 ≥3 fallback 可能先触发 decomp fail Stop；须事先说明阈值交互（不要等结果再解释）。
- **Stop 线必须补充**（advisor Q4 + 本审计发现）：
  1. 任何 critical error（实体/否定/数字/操作词/比较关系/实体泄漏/query↔subquery 语义反转）任一 → Stop（不接受 3/24、3/48 放行）。
  2. 未裁决审计冲突（两个 auditor/确定性 probe 不一致且无二次裁决记录）→ Stop。
  3. 任何 confirmed gold/quote/answer leak（含 8-char 命中）→ Stop。
  4. hash/seed/model 漂移：`p2r10_bank.json` sha、ext DB sha、ext_docs sha、`definitions_spec/metric_registry/definitions_v3.py` 版本、prompt 文件 sha、tokenizer snapshot/tokenizer.json sha、Python/Unicode 版本、模型 ID/版本/页脚、seed/温度/采样、代码文件 sha —— 任一偏离冻结 manifest → Stop。
  5. 日志不完整：prompt/reply/原始输出/页脚/解析 JSON/审计结果/probes/检索原始列表/每深度 top5/top10/top50/A2_div 逐步 trace/fill/fallback/模型文件清单，任一缺失 → Stop。
  6. fallback >4/24，或 fallback 跨臂/跨批不平衡，或一个臂缺失/多出 query → Stop。
  7. bank/unit 映射：gold 重算不一致、任何 `A_u=∅`、m≠2、1-based 负控非 0、bank pid 集不符、出现未预先标记的 shared doc/chunk/near-dup（本审计已发现 4 个 shared chunk；见 §5）→ Stop。
  8. D_dup / 0-based / 每深度独立 / A2_div 合成 fixture / 列表 len-unique-ID 自检任一失败 → Stop。
  9. 模型页脚/模型文件：decomp/translation audit 必须 Hy4.1；translation/fidelity/leakage 必须 DeepSeek v4 flash（记录实际模型标识）；任何 `*_INVALID*` 或 MiniMax-M4/均衡等文件被解析 → Stop。
  10. 审计未冻结就检索、或检索后改 prompt/模型/阈值/merge/tie-break/primary/Stop、或把旧 P2R-7/P2R-8 结果翻案 → Stop/作废。
  11. 任何网络/BGE 加载尝试（无缓存模型）或未保持 offline → Stop。
  12. baseline 复现检查失败（若执行；见 §6 建议改为强制）。
  13. 发现自己/未标记的 autor/batch 依赖（S5）未披露 → Stop/降级 `author_batch_dependence_unidentifiable`。

**结论：FAIL。** 模板本身可无 gold 搬运，但必须重建 HQ prompt、扩 critical 字段、补确定性 probes/盲审/二次裁决/角色披露/完整 Stop 线与 manifest；否则按 advisor Q4 不应进入 prereg。

---

## 5. 数据边界与分层敏感性（结论：数据 PASS；敏感性计划 FAIL/不完整）

### 5.1 实测数据边界（独立复核）

| 项目 | 实测 | 证据 |
|---|---|---|
| bank | 24 queries / 48 units（m=2 全部） | `p2r10_bank.json` |
| unique docs / doc slots | **43 / 48** | `check_p2r10_bank.py:43-44`；独立重算一致 |
| 5 shared docs（各 2 slots） | `2506.23611`、`2507.05248`、`2509.13211`、`2502.19982`、`2510.00705` | `p2r10_bank_checks.json:40-46` |
| 5 shared docs 的 query/unit 映射 | 2506.23611: HQ07-A/HQ15-B（均 chunk 23）；2507.05248: HQ10-A/HQ21-B（均 chunk 664）；2509.13211: HQ14-A/HQ22-B（均 chunk 859）；2502.19982: HQ16-A(241)/HQ20-A(239)；2510.00705: HQ17-A/HQ26-A（均 chunk 562） | 本次重算 |
| **跨 query 共享 acceptable chunk** | **4 个 chunk**（23,664,859,562）覆盖 8 units；distinct acc chunk = 44/48 | 本次重算；proposal 未提 |
| 端点 A/B unique | A unique **22**；B unique **24**；**A∩B = 3 docs**（2506.23611、2507.05248、2509.13211）；union 43；max reuse 2 | 本次重算 |
| A-only 复用 docs | 2502.19982（HQ16-A/HQ20-A）、2510.00705（HQ17-A/HQ26-A）；B 无复用 | 本次重算 |
| Partials | `{arxiv:2503.11127, arxiv:2601.23149} ∩ bank docs = ∅` | `p2r9b_report.md:19-20`；`p2r10_prereg.md:30`；独立重算一致 |
| old doc ID intersection | ∅（旧 330 docs） | 独立重算；`p2r10_bank_checks.json:49-50` |
| topics | **13/20**；24/24 pairs 的 A/B doc 同 topic；bank 本身无 topic 字段，须 join `p2r9b_ext_docs.json.topic_batch` | `check_p2r10_bank.py:9,72-76`；独立重算 |
| topic 分布 | 4=4, 15=4, 12=3, 1/10/13=2, 3/5/6/7/17/18/20=1（7 个 topic 仅 1 pair） | 本次重算；`p2r10_report.md:31` |
| 近重复 quote | 唯一 LCS≥15：**HQ10/HQ21，同 doc 2507.05248，N-LCS=30，且同 acceptable chunk 664**；exact dup=0；其余无 LCS≥15 | `p2r10_bank_checks.json:295-305`；独立重算 |
| nearest-old（bank 43 docs，per-doc mean chunk BGE embedding 512-d，L2 norm，max cosine 旧 330 docs） | min/med/max = **0.7564 / 0.8566 / 0.9384**；≥.85 **26/43（60.5%）**；≥.90 **2/43**（`2505.13252` .938419、`2509.25241` .902986）；<.85 17/43 | 本次全 255 docs 重算与 `p2r10_bank_checks.json:82-293` **0 mismatch** |
| nearest-old（full ext 255 docs） | min/med/max = **0.7471 / 0.8422 / 0.9384**；≥.85 **105/255**；≥.90 **6/255**（2502.13022、2505.13252、2509.22720、2509.25241、2602.06154、2605.10985） | 本次重算；与 `p2r10_prereg.md:31`/`p2r10_report.md:38` 一致 |
| pairs nearest-old | 触 ≥.85 **18/24**；双 docs 均 ≥.85 **10/24**；触 ≥.90 **2/24**（HQ24、HQ27）；双 docs 均 ≥.90 **0/24**；双 docs <.85 **6/24** | 本次重算；`p2r10_bank_checks.json:307-333` |

**Pair 分层（`nearest_old`；cos 四舍五入 4 位）**

| PID | topic | A_doc (cos) | B_doc (cos) | 层级 |
|---|---:|---|---|---|
| HQ01 | 3 | 2503.03149 (.8611) | 2512.24562 (.8390) | 恰一侧≥.85 |
| HQ02 | 13 | 2507.23726 (.8710) | 2509.12603 (.8534) | 双侧≥.85 |
| HQ03 | 7 | 2510.00774 (.8770) | 2512.06520 (.8887) | 双侧≥.85 |
| HQ04 | 4 | 2512.07374 (.8461) | 2611.06168 (.8601) | 恰一侧≥.85 |
| HQ06 | 4 | 2512.05648 (.8841) | 2601.10810 (.8427) | 恰一侧≥.85 |
| HQ07 | 1 | 2506.23611 (.8379) | 2604.27422 (.7564) | 双侧<.85 |
| HQ09 | 15 | 2502.17510 (.8970) | 2507.12297 (.8510) | 双侧≥.85 |
| HQ10 | 12 | 2507.05248 (.8631) | 2509.14297 (.8650) | 双侧≥.85 |
| HQ11 | 20 | 2509.10025 (.8566) | 2511.07419 (.8730) | 双侧≥.85 |
| HQ12 | 15 | 2512.08960 (.8687) | 2611.18417 (.8496) | 恰一侧≥.85 |
| HQ13 | 17 | 2510.19710 (.8364) | 2511.08884 (.8725) | 恰一侧≥.85 |
| HQ14 | 15 | 2509.13211 (.8408) | 2611.36251 (.8743) | 恰一侧≥.85 |
| HQ15 | 1 | 2506.10335 (.7949) | 2506.23611 (.8379) | 双侧<.85 |
| HQ16 | 4 | 2502.19982 (.8986) | 2611.17864 (.8558) | 双侧≥.85 |
| HQ17 | 10 | 2510.00705 (.8310) | 2510.26027 (.8333) | 双侧<.85 |
| HQ18 | 6 | 2504.06803 (.8743) | 2602.18093 (.8746) | 双侧≥.85 |
| HQ19 | 18 | 2601.20334 (.8253) | 2602.08167 (.8373) | 双侧<.85 |
| HQ20 | 4 | 2502.19982 (.8986) | 2510.24256 (.8627) | 双侧≥.85 |
| HQ21 | 12 | 2507.02844 (.8515) | 2507.05248 (.8631) | 双侧≥.85 |
| HQ22 | 15 | 2501.05559 (.8646) | 2509.13211 (.8408) | 恰一侧≥.85 |
| HQ24 | 5 | 2509.25241 (.9030) | 2607.09287 (.8351) | 恰一侧≥.85（触≥.90） |
| HQ25 | 12 | 2503.19134 (.8158) | 2509.08729 (.8295) | 双侧<.85 |
| HQ26 | 10 | 2510.00705 (.8310) | 2602.11244 (.8459) | 双侧<.85 |
| HQ27 | 13 | 2505.13252 (.9384) | 2512.18196 (.8717) | 双侧≥.85（触≥.90） |

**Docs 分层（43 docs；cos 4 位）**

- **≥.90（2）**：`arxiv:2505.13252` (.9384, topic13, HQ27-A)、`arxiv:2509.25241` (.9030, topic5, HQ24-A)。
- **≥.85 且 <.90（24）**：2502.19982 (.8986,t4)、2502.17510 (.8970,t15)、2512.06520 (.8887,t7)、2512.05648 (.8841,t4)、2510.00774 (.8770,t7)、2602.18093 (.8746,t6)、2611.36251 (.8743,t15)、2504.06803 (.8743,t6)、2511.07419 (.8730,t20)、2511.08884 (.8725,t17)、2512.18196 (.8717,t13)、2507.23726 (.8710,t13)、2512.08960 (.8687,t15)、2509.14297 (.8650,t12)、2501.05559 (.8646,t15)、2507.05248 (.8631,t12；shared)、2510.24256 (.8627,t4)、2503.03149 (.8611,t3)、2611.06168 (.8601,t4)、2509.10025 (.8566,t20)、2611.17864 (.8558,t4)、2509.12603 (.8534,t13)、2507.02844 (.8515,t12)、2507.12297 (.8510,t15)。
- **<.85（17）**：2611.18417 (.8496,t15)、2512.07374 (.8461,t4)、2602.11244 (.8459,t10)、2601.10810 (.8427,t4)、2509.13211 (.8408,t15；shared)、2512.24562 (.8390,t3)、2506.23611 (.8379,t1；shared)、2602.08167 (.8373,t18)、2510.19710 (.8364,t17)、2607.09287 (.8351,t5)、2510.26027 (.8333,t10)、2510.00705 (.8310,t10；shared)、2509.08729 (.8295,t12)、2601.20334 (.8253,t18)、2503.19134 (.8158,t12)、2506.10335 (.7949,t1)、2604.27422 (.7564,t1)。
- 注：bank_checks `nearest_old_ge085_n=26` 与上面 2+24 一致；`p2r10_report.md:32` 的 26/43、2/43 一致。

### 5.2 分层敏感性可执行性审计（按 advisor Q3）

advisor Q3（`advisor_reply_p2r11.md:32`）要求至少：
1. **按 nearest-old≥.85 分层 / 剔除高相似 105 docs 的敏感性**；
2. **剔除 5 shared docs**；
3. **分别排除 HQ10/HQ21 及两者同时排除**；
4. **LODO doc/topic 范围与变号**；
5. **doc two-way pigeonhole 与 topic-cluster bootstrap 仅 post-hoc**；
6. **逐 topic 结果及 query bootstrap 明标 unclustered**。
并禁止确认性 cluster 推断、显著性/非劣、把 24 当独立样本、宣称新库与旧库独立/无污染、把高相似/共享 doc 结果外推、在无匹配 A2_standard 时宣称 doc-merge 机制成立。

| 要求 | 可执行性 | proposal 现状 | 必须补的冻结定义 |
|---|---|---|---|
| nearest-old≥.85 分层 | **可执行**：pair 分层 n=10（双侧≥.85）/8（恰一侧）/6（双侧<.85）；doc 分层 2/24/17；topic 可 join | proposal 只报告描述统计（§0 line 6），§4 未列分层分析 | 预注册 S1/S2/S3 三层逐臂数值（descriptive only）；注明每层 n 极小；不得做层间显著性 |
| 剔除高相似 105 docs | **可执行但会改变 eligibility**：105/255 是**全 corpus**（verified）；bank 中 26/43 docs ≥.85；18/24 queries 触及 ≥.85（双侧 10 + 恰一侧 8）；若从 corpus 剔除 105 docs，18 queries 至少一 unit 的 `A_u=∅`，按 definitions_v3 §1 应算 defect/excluded，仅剩 6 queries（HQ07/15/17/19/25/26，4 topics） | proposal **完全没提** 105 docs 口径；只提 bank 26/43、18/24 | 必须区分：(a) query-level 敏感性：排除触及 ≥.85 的 18 queries，只剩 6 queries 描述；(b) corpus-level 剔除 105 docs 并重索引：会改变 D/A2 检索与 gold，只能作独立预声明的 secondary，必须先规定 18 个 ineligible queries 的处理/披露，不可与前向 primary 混在一起；不能把 105 docs 与 26/43 混写 |
| 剔除 5 shared docs | **可执行**：5 docs 各对应互不重叠的 2 queries（n=22/22/22/22/22）；同时有 4 个 shared chunks（n=22 的 4 组，除 2502.19982 外） | proposal line 32 只说“排除每个 shared doc 的敏感性”，未定义 query-level 还是 corpus-level | 明确按 query-level 排除使用该 doc 的 queries（保留 frozen corpus）；同时报告 4 shared chunk 的敏感性（至少 HQ07/15、HQ10/21、HQ14/22、HQ17/26）；若只做 doc-level 须说明 2502.19982 不同 chunk 的区别 |
| 排除 HQ10/HQ21 | **可执行**：分别 n=23/23，同时 n=22；两者同 doc+同 chunk 664 | proposal line 32 写“排除 HQ10/HQ21”，未写分别/同时 | 冻结三个变体：drop HQ10（n=23）、drop HQ21（n=23）、drop both（n=22）；同时明确 HQ10/HQ21 是唯一 near-dup quote 且同 chunk；不能只报合并排除 |
| LODO doc/topic | **可执行**：43 doc LODO + 13 topic LODO；doc 删除时若 query 使用该 doc 是 drop query 还是仅 drop 该 unit？须定义 | proposal line 32 只写“删一个 doc 重算总 delta范围/变号”，未写 topic LODO，未写 query 删除规则 | 预注册 doc LODO（43 次，drop 使用该 doc 的 query，n∈{23,22}）与 topic LODO（13 次，drop 该 topic 全部 queries；topic 4/15 n=4、12 n=3、1/10/13 n=2、7 个 topic n=1）；报告 min/max/delta/是否变号；若任何 doc 变号或有效独立不一致簇<10 → `exploratory_only` |
| query bootstrap | **可执行**；n=24 | proposal 有 `unclustered_display` | 明确 reps/seed/CI 方法（如 10k percentile），标 `unclustered_display`；不得当独立 n=24 推断 |
| doc two-way pigeonhole | **可执行但必须处理端点重叠**：A unique 22，B unique 24，A∩B=3，A-only 复用 2 docs；B 无复用 | proposal 只说“doc-level 两向 pigeonhole bootstrap”，未给权重公式/端点重叠/node 单权 | 预注册 S3 公式：`Σ W_A(i) W_B(j) d_ij / Σ W_A(i) W_B(j)`（禁止除以 n）；端点 A/B 分别有放回抽；同时报告 single physical-doc weight node bootstrap 敏感性（`metric_registry.md:49-52`、`definitions_spec.md:97`）；报告端点 overlap 3、A/B unique 22/24；post-hoc only |
| topic-cluster bootstrap | **可执行**：13 topics，7 topics n=1；topic=doc.topic_batch（须 join） | proposal 只说 post-hoc | 明确重抽 topic（13 个 cluster，不等大小）、reps/seed；post-hoc only；报告 7 个 n=1 topic 的局限 |
| 逐 topic 结果 | **可执行**：13 topics；7 个 n=1、3 个 n=2、1 个 n=3、2 个 n=4 | proposal **未提**逐 topic 表；advisor 明确要求 | 预注册逐 topic 描述表（各臂 all@5/all@10 计数、delta；不推推断）；明确 topic 来自 `p2r9b_ext_docs.json` 并纳入 manifest hash；不得因 n=1 做 topic 层推断 |
| author/batch（S0/S5） | **部分可识别**：P2R-10 author 5 batches×8（`p2r10_author_prompts_meta.json`）、Hy4.1 semantic 9 batches（`p2r10_semantic_prompts_meta.json`）；P2R-11 decomp 2×12；bank 跨多批；具体 pid→author batch 映射未在本审计核实（**未核**） | proposal 未提 author/advisor/batch 依赖 | 按 definitions_v3.1 S0/S5 记录 batch/author/advisor/model/seed；若不能分离，标 `author_batch_dependence_unidentifiable`；不得声称 author-cluster robust；P2R-11 新 decomp 2×12 batch 也应记录 batch 效应 |
| 有效独立不一致簇 | 需看结果后计算；proposal 有 <10 规则 | proposal 有 `<10`，未定义如何按 shared doc/chunk/topic 算连通分量 | 预注册：discordant query 集合；按共享 doc（并报 shared chunk/topic）算连通分量；报 discordant unique docs、doc components、topic components；<10 或任一 LODO 变号 → 禁止 confirmatory cluster 结论，只写 exploratory_only；10–19 仅描述并警告（S4） |

**数据结论：PASS**（43/48、5 docs、4 shared chunks、13 topics、HQ10/HQ21 LCS30、Partial ∅、105/255 与 26/43 均复核）。
**敏感性结论：FAIL**（proposal 漏 nearest-old≥.85 分层/105 docs、逐 topic、分别/同时 HQ10/HQ21、shared chunk/端点重叠、topic LODO、node single-weight bootstrap、author/batch；把 advisor 的 105 docs 全 corpus 口径与 bank 26/43 混同的风险未处理）。

---

## 6. 其他会阻止进入 prereg 的缺陷与必须修改项

1. **Advisor Q1/Q2 未落实（blocking）**：两条 primary 仍在，且 A2_div 只与 D_B100 作 primary、与 A2_standard 仅 secondary；必须二选一（单 primary，或 doc-merge 时改 primary=A2_div vs A2_standard），并冻结；否则不能进入 prereg。
2. **A2_standard / A2_div 合并定义不完整（blocking）**：固定槽/展开 top10/25 轮后停止/补位 D_B50 段/去重顺序/未选候选指针/单列表耗尽/rank 定义/fill/前缀/不得用 gold；必须写伪代码 + 合成 fixture + 实际写入列表断言（P2R-7 的 `D_dup` 漏掉拼接 bug，`worker_p2r8_design.md:233-234`、`p2r7_erratum.md:4`）。
3. **fill 预算不对称（blocking/必须披露）**：P2R-7 7/24 top5 有 fill；fill 来自 D_B50 full-query（+100 raw），200=200 只在无 fill 时成立；“A2_div vs A2_standard 机制对比”还受 fill 规则差异影响。须逐 query 报 fill / 实际 raw / unique 池，或加 fill-free 敏感性。
4. **per-depth 独立评估未在 Stop/自检闭环**：proposal 已写“不拼列表”，但必须：(a) 新脚本禁止 `t5+t10[5:]+t50[10:]`；(b) 存三列表；(c) 对 P2R-7 已知 `t5!=t10[:5]` fixture（HP03/HP07/HP10/HP25）做回归；(d) 断言 len==5/10/50、无重复、0-based ID 有效；(e) D_dup 对 written lists 与 top50 也断言。
5. **审计 critical-error 与 Stop 线缺口（blocking）**：见 §4.2/§4.3；必须定义实体/否定/数字/操作词/比较关系/语义反转/gold leak 任一 Stop，补盲审、失败二次裁决、角色披露、确定性 probes、模型页脚/INVALID 过滤、fallback 定义与完整 Stop 清单。
6. **敏感性缺口（blocking per advisor）**：见 §5.2；必须补 nearest-old≥.85 分层/105 docs 口径、逐 topic、HQ10/HQ21 分别+同时、shared chunk/端点 overlap、topic LODO、node single-weight bootstrap、author/batch。
7. **环境/版本漂移（blocking/必须 manifest）**：
   - `definitions_spec.md:4` 要 Unicode 16.0.0；Python 3.11（检索/transformers 环境）是 Unicode 14.0.0；Python 3.14 是 16.0.0。本 bank 48/48 在两者一致，但必须固定解释器/precompute 并记录 `UNICODE_VERSION`；不得默默用 3.11 声称 v3 16.0.0。
   - MiniLM `sentence_bert_config.json` 默认 `max_seq_length=128`，597/1241 chunks >128；必须显式设置并断言 256（否则静默截断）。
   - BGE-small 未缓存（仅 refs/main）；必须保持 offline、不得任何 BGE 加载；DB 内置 embedding 只作边界 cosine。
   - **BM25 tokenizer 未冻结**：proposal 只写 `jieba, k1=1.5, b=0.75, heading+text, score>0, tie-break (-score,chunk_id)`；P2R-7 代码 `eval_p2r7_decomp.py:58-66` 还有 STOP 词集合、lowercase、正则 token 规则、长度过滤、`toks or [s]` fallback；不冻结则 P2R-7 复现不成立。须把 tokenize 函数/版本（jieba 版本）写入 manifest。
   - **dense/RRF tie-break、device、dtype 未冻结**：P2R-7 `dense_scores` 按 `(-sim, c)`，`rrf_from_lists` 按 `(-score, idx)`；`DEV='cuda'`、`normalize_embeddings=True`、float32。proposal 只给 BM25 tie-break；须补 dense/RRF 平局规则、device/dtype、模型/库版本、种子、离线标志，避免近并列 top-k 漂移。
8. **指标 canonical 化缺口**：
   - `metric_registry.md:3` 每个 `@k` 必须带 B；A2 的 B 标签未定义；`doc_coverage@B` 在 P2R-7 代码中对所有臂用 top50（`eval_p2r7_decomp.py:138`），不能把该旧实现直接当 D_B100 top100；须逐臂定义实际 B。
   - `unit_first_rank`、`candidate_unit_recall` 不在 `metric_registry.md` 规范表；须给精确定义（在哪一深度列表、None 如何处理、聚合方式）或标 custom descriptive。
   - `m=2` 全 24；`unit_recall_micro@k` 与 `macro@k` 数值应相等（Σcovered/48 = mean(covered/2)），须同时报并说明相等原因；48 units 不是 n=48，CI 按 query；`all@5` 与 `any_unit@5`、`doc_represented@5` 不等价（`metric_registry.md:10-17`）。
   - A2 union `candidate_all_units@100` 的实际长度可能 <100（union 两 top50）；须报 actual union length，不得标成 B=100。
9. **P2R-7 复现检查标的太弱**：proposal §5 写“baseline 复现检查失败（若做 P2R-5/P2R-7 同代码复现）”。RQ1 自称复现 P2R-7，建议改为**强制**：同代码/同解析器在旧 `p2r6b_bank.json`+旧 DB 上重建 D_B50/D_B100 top5/top10/top50 与 P2R-7 corrected 已知值逐位一致；A2_standard 用修正后每深度独立逻辑复现 all@5=12/24、all@10=20/24、candidate@50=24/24；任一不符 Stop。否则只能改称“在新 bank 上重复相似实验”，不能称 P2R-7 复现。
10. **已知顺序/3-2 槽交互未处理**：P2R-7 `A2_swap` all@5=14/24（3/2 槽构造效应，`worker_p2r8_design.md:24-40`）；proposal 保留 3/2 非对称 A2_standard，未预注册 swap 敏感性；若 A2_div 比较 A2_standard，顺序/槽与 diversity 混合。建议加预注册 swap 敏感性（各深度独立），或对机制对比加对称 merge 对照，且不得择优。
11. **headroom/oracle/merge-loss 缺位**：P2R-7/P2R-8 使用 `union_top5_oracle_all`、`union_candidate_all_units@100`、merge_loss 来区分候选覆盖与 top-k 融合损失，并设 headroom 停线（`worker_p2r8_design.md:40,271`）。proposal 只列 candidate_all@100；建议补 union top5/top50 oracle 与 merge_loss，若 union oracle ≤ 基线则只报 oracle 并停止 merge 机制结论。
12. **proposal 中“可外推 255 docs 或 1738 pairs”等禁语已有；须补 advisor 禁语**：
    - 不能说“已证明无泄漏/无污染”（P2R-9B 仍有 1 generic 8-token quote collision、1 Partial、cross-old max .938；`p2r9b_report.md:25-26`）
    - 不能说“Hy4.1 独立验证”（是 cross-family guardrail，非第三家族/human；`advisor_reply_p2r11.md:34`）
    - 不能说“clean bank 与旧库无关/独立新语料”（18/24 pairs 触 ≥.85；105/255 ≥.85）
    - 不能说“确认性/显著/非劣/趋势/接近显著/聚类结论”（n=24、共享 doc/chunk/topic；S7/S8）
    - 不能把 24 当独立样本；不能把高相似/共享 doc 结果外推；不能在无匹配 A2_standard 时宣称 doc-merge 机制成立；不能把 48 units 当 48 独立观测（`advisor_reply_p2r11.md:32,34`；`definitions_spec.md` v3.1 S2-S8）
13. **author/batch 与统计 S5**：proposal 未提 `author_batch_dependence_unidentifiable`/批次/模型/seed 登记；须补，且不得称 author-cluster robust（`definitions_spec.md:99`）。
14. **旧 P2R-7 文件/旧 bank 误用风险**：proposal 使用 P2R-7 模板，但旧 prompt 文件含 HP 输入与 `HP02` 占位；旧 `eval_p2r7_decomp.py` 硬编码旧 DB/旧 bank/旧 con cat bug。新脚本必须参数化并断言输入 sha；不得改写旧文件；旧 P2R-7/P2R-8 结果不得翻案。

---

## 7. 逐条结论汇总

| 审计点 | 结论 | 最关键证据 |
|---|---|---|
| 1 Gold/索引 | **PASS（环境 caveat）** | 48/48 0-based 一致；每 unit 恰 1；A_doc≠B_doc 24/24；1-based 0/48；heading 0/48、outside 0/48；但 4 个跨 query 共享 chunk、Python 3.11 Unicode14 vs spec Unicode16 |
| 2 截断/编码 | **PASS（须 256 断言）** | MiniLM 10/127/189 tokens；>256=0；heading 全非空；raw max 570 chars = DB id 734（733 0-based）/arxiv:2602.09113，combined 138 tokens；默认 max_seq_length=128 且 597/1241 >128；BGE 未缓存 |
| 3 预算/合并 | **FAIL** | 名义 200=200（dense100+BM25 100 = 2×(50+50)）；但 fill 额外 D_B50 100 raw（P2R-7 7/24 有 fill）、unique/depth 不对称；A2_standard/A2_div 定义多处未定义；双 primary + A2_div vs D_B100 不满足 advisor Q1/Q2；per-depth 未闭环自检（P2R-7 t5≠t10[:5] 4/24；E1 订正 17→20 等） |
| 4 泄漏/审计 | **FAIL（模板结构 PASS）** | 翻译/decomp/fidelity/trans audit 无 gold，leak 仅 Stop；但旧 HP 输入/占位不能原样复用；无 critical error 定义（实体/否定/数字/操作词/反转任一 Stop）；无盲审/二次裁决/角色披露；确定性 probes 缺失；Stop 线缺 hash/seed/model/log/fallback 等 |
| 5 数据边界 | **数据 PASS；敏感性 FAIL** | 43/48、5 shared docs、4 shared chunks、13 topics、HQ10/HQ21 LCS30 同 chunk、Partial ∅、105/255≥.85、26/43≥.85、18/24 pairs 触≥.85、10/24 双≥.85、2/24 触≥.90、A/B unique 22/24 overlap3；proposal 漏分层/105 docs/逐 topic/分别 HQ10/HQ21/shared chunk/topic LODO/端点/node bootstrap/author-batch |
| 6 其他 | **FAIL** | Unicode 环境、MiniLM 默认128、BGE 不可用、BM25 STOP/分词未冻结、dense/RRF tie-break/device 未冻结、B 标签/自定义指标、m=2 micro=macro、48 units 非独立、P2R-7 复现检查可选、3/2 顺序交互、headroom/oracle、禁语清单 |

---

## 8. 最小 prereg 修改清单（必须完成后再冻结）

- [ ] 明确单一 primary（按 advisor 二选一）；把 A2_standard 命名并定义为同 S1/S2 检索的标准合并；A2_div 机制结论只允许对 A2_standard。
- [ ] 写死 A2_standard top5（5 槽，S1r3 后停）、top10（显式 10 槽，S2r5 后停）、top50（r1..25，S2r25 后停）与 D_B50[:k] 保序补位；写死 A2_div 的 pair/stream、指针/未选候选、去重、耗尽、rank/tie、fill、前缀规则；附伪代码与合成 fixture。
- [ ] 逐 query/子查询记录 dense/BM25/RRF 实际长度、fill 来源与槽数、fallback；披露 fill 的额外 100 raw 与 A2_div/A2_standard fill 不对称；给出 fill-free 敏感性。
- [ ] 新评估脚本按深度独立计算并保存 `top5_ids/top10_ids/top50_ids`；D_dup/0-based/列表 len-unique-ID 断言；对 P2R-7 已知 `t5!=t10[:5]` 样本做回归；禁止 `t5+t10[5:]+t50[10:]`。
- [ ] 审计 schema 增加 entities/negation/numbers/operator_relation/semantic_inversion/critical_error 字段；定义 critical error 任一即 Stop；补 blind audit、失败二次裁决、角色披露、确定性 probes、模型页脚/INVALID 过滤、fallback 完整定义。
- [ ] 补 Stop 线：未裁决冲突、critical error、hash/seed/model/log/fallback 漂移、bank/gold/unit 不一致、未标记 shared doc/chunk/near-dup、实现偏离、离线/BGE 违规、post-freeze 改动。
- [ ] 补敏感性：nearest-old≥.85 分层/105 docs 口径、逐 topic 表、HQ10/HQ21 分别+同时、shared doc/chunk、topic LODO、doc/topic LODO 变号、端点 22/24 overlap3、two-way pigeonhole + node single-weight + topic-cluster bootstrap、author/batch（S5）、有效不一致簇。
- [ ] 补 manifest：bank/DB/ext_docs/definitions/metric_registry/definitions_v3/prompts/tokenizer snapshot/模型/seed/代码 sha、Python/Unicode 版本；固定 BM25 tokenize 全函数与 dense/RRF 平局规则、device/dtype、offline。
- [ ] 明确 P2R-7 复现为强制 baseline check（若保留“复现”主张）；补 swap 敏感性与 union oracle/merge_loss/headroom；补禁语清单（advisor Q3/Q4 全部）。
- [ ] 全部冻结后再运行；先审计后检索；ITT 24/24；不补样/不换模型/不改阈值/不看结果择 primary。

---

## 9. 复现命令/证据索引（关键）

- Gold：`C:/Users/<USER>/AppData/Local/Programs/Python/Python311/python.exe` 读 `rag_p2_arxiv_ext_bge_b.db`，`from definitions_v3 import N`，`acc0=sorted(cid for cid,c in chunks if doc_id==doc and N(quote) in N(text))`；输出 `48/48`、`len==1 48/48`、`A_doc!=B_doc 24/24`、`1-based 0/48`、`heading 0/48`、`outside 0/48`。Python 3.14 同跑 `48/48, 0/48`。
- Tokenizer：`HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 ...Python311/python.exe`，`AutoTokenizer.from_pretrained('.../snapshots/e8f8c211...', local_files_only=True)`，`len(tok.encode(heading+'\n'+text, add_special_tokens=True, truncation=False))`；输出 min/med/max `10/127/189`，`>256 0`，`>128 597`，heading 空 `0`，raw max `id=734, doc=arxiv:2602.09113, chars=570, tokens=138`。
- 边界：全 255 docs `mean_embs` + L2 norm + max cosine old 330 docs：ext 105/255≥.85、6/255≥.90、median .8422；bank 26/43≥.85、2/43≥.90、min/med/max .7564/.8566/.9384；与 `p2r10_bank_checks.json` nearest_old 0 mismatch。
- 数据边界：`p2r10_bank.json` 43 unique docs/48 slots；`Counter` shared docs 5；shared acc chunks 4（23/664/859/562）；A/B unique 22/24、overlap 3；topics join `p2r9b_ext_docs.json.topic_batch`：13 topics；quote N-LCS：HQ10/HQ21 = 30。
- 哈希：`sha256sum` 见 §0；`p2r10_bank.json`、`rag_p2_arxiv_ext_bge_b.db`、`p2r9b_ext_docs.json` 与各自 manifest 一致。
- 模板/代码证据：`p2r7_translation_prompt_bank.md:1-8`、`p2r7_translation_prompt_subq.md:1-8`、`p2r7_decomp_prompts/p2r7_decomp_prompt_1.md:1-10`、`p2r7_audit_prompts/p2r7_fidelity_prompt_1.md:1-10`、`p2r7_audit_prompts/p2r7_leak_prompt_1.md:1-4`、`eval_p2r7_decomp.py:52,58-66,84,91,99,163-191,198,203-209`、`p2r7_erratum.md:4-13`、`worker_p2r8_design.md:24-40,44-46,194,233-234`。
