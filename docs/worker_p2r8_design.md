# Worker 12 — P2R-8 design：冻结 prompt v2 + 对称 merge 诊断（同 P2R-6B bank；探索性机制探针）＋ P2R-7 机制复算与 E1 勘误

**Date:** 2026-12-26
**Author:** Worker 12（RAG query decomposition / evaluation design；只写本文件）
**Scope:** 只做设计审计与复算；**未跑任何模型/检索/GPU 作业**。读：`p2r7_report.md`、`p2r7_retrieval_results.json`、`p2r7_retrieval_report.md`、`p2r7_decomp.json`、`p2r7_audit_results.json`、`p2r7_prereg.md`、`p2r6b_bank.json`、`worker_p2r7_audit.md`、`worker_p2r6_decomp_audit.md`、`advisor_reply_p2r8.md`、`advisor_prompt_p2r8.md`、`eval_p2r7_decomp.py`、`p2r7_decomp_prompts/`、`p2r7_audit_prompts/`、`p2r7_queries_en.json`、`p2r7_subq_en.json`、`p2r7_manifest.json`、`rag_p2_arxiv_bge.db`。

---

## 0. 结论（一屏）

1. **推荐路线 = 顾问方案 (1) 的一次性、冻结的同 bank 机制探针**，但必须：
   - **先落 P2R-7 勘误 E1**（§1.4：A2 合并列表拼接 bug；**primary 12 vs 11 不变**，secondary all@10 / candidate@50 报错，必须订正并在 P2R-8 代码里修掉）；
   - 冻结 **prompt v2**（§3，只改分解 prompt + 新增 `relation_type/axis` 两个诊断字段；**不含任何 bank 示例**）与 **唯一主 merge = 对称 RRF k=60**（§4）；
   - 8 格全部预列、只报一次；**主关注格固定 v2 + RRF + 原序**；其余 7 格只作机制/敏感性，不选优。
2. **P2R-8 不是验证、不是 confirmatory、不能替代 P2R-7 primary**。v2 是看过 P2R-7 审计失败（HP07/HP17 关系遗漏）后设计的；因此同 bank 上「v2 过了审计/gain」按构造不能作为 v2 有效的证据，只是**是否值得为新的 held-out bank 投钱**的资源闸（§5 P10）。
3. **为什么同 bank 探针仍值得做（而不是直接建新 bank）**：P2R-7 的两类失败是**机制性**的，且很便宜就能证伪/证成——(a) 关系保留缺陷只在 4/24 的互补/结合/综合类 query 上，且是 prompt 规则缺一句；(b) 顺序敏感性 14/24 的**全部**翻转可归因到 3/2 固定槽位的第 3 槽（3 个 S2r3 进、1 个 S1r3 出），而两个 loss（HP26/HP28）是子查询 rank-4 被 5 槽模板截掉（与顺序无关）。这两点都可以在 24 条上一次跑清。**若目标只有 confirmatory 证据**：跳过 (1)，把冻结的 v2+RRF 直接写进新 held-out bank 的预注册（走 (2)）；否则先做 (1)，通过后再建新 bank（走 (2)）；(1)/(2) 任一为「M 或 G1 不过」→ 停止 decomposition 推广（转 (3)）。
4. **P2R-8 本身不需要先扩 corpus**；但下一阶段 confirmatory 需要新 held-out bank（**剩余 154 条 unjudged 都触及 final24 docs，不自动算 clean**；需新主题/新 docs 的候选池，并按预注册 power 定 N）。

---

## 1. P2R-7 机制复算（我从冻结文件重算，非转述）

### 1.1 Primary 与翻转项
- Primary：`A2 all_required_units@5` = **12/24** vs `D_B100;B=100` = **11/24**；delta +1；gain **HP02, HP20, HP21**；loss **HP26, HP28**；tie 19。top5 列表 24/24 无重复、无缺项，**primary 不受 §1.4 bug 影响**。
- `A2_swap_sensitivity` = 14/24；相对 A2 原序翻转 4 项：**HP03 0→1、HP07 0→1、HP31 0→1、HP21 1→0**。

### 1.2 槽位机制（逐条；数字来自 `p2r7_retrieval_results.json` + `slot_audit`）

| pid | 角色 | gold 单元 | 子查询 rank（S1 / S2） | D_B100 top5 | A2 原序 top5（3/2 模板） | A2_swap top5（S2 3 槽） | all@5 (D100/A2/SW) |
|---|---|---|---|---|---|---|---|
| HP02 | gain | 884 / 872 | 884=S1r1, 872=S2r1 | 872 在 rank 7（缺） | 884,872,880,873,881 | 872,884,873,880,881 | 0/1/1 |
| HP20 | gain | 16 / 7 | 16=S1r2, 7=S2r2 | 7 在 rank 8（缺） | 17,68,16,7,15 | 68,17,7,16,618 | 0/1/1 |
| HP21 | gain（**仅原序**） | 555 / 551 | **555=S1r3**, 551=S2r1 | 555 在 rank 6（缺） | 554,551,556,552,**555** | 551,554,552,556,550（**555 出局**） | 0/1/**0** |
| HP26 | loss | 183 / 193 | **183=S1r4, 193=S2r4** | 183 r3, 193 r4（过） | 181,192,182,176,184 | 192,181,176,182,1402 | 1/0/0 |
| HP28 | loss | 960 / 1007 | 960=S1r1, **1007=S2r4** | 1007 r5（过） | 960,1006,958,1010,959 | 1006,960,1010,958,1005 | 1/0/0 |
| HP03 | swap-only | 630 / 590 | **590=S2r3** | 590 r10（缺） | 630,591,827,1128,826 | 591,630,827,**590**,826 | 0/0/**1** |
| HP07 | swap-only + fidelity fail | 1283 / 1202 | **1283=S2r3**（A2 top50 缺 u1；见 E1） | 1283 r24（缺） | 1200,1280,1201,1202,1263 | 1280,1200,1201,**1283**,1202 | 0/0/**1** |
| HP31 | swap-only | 427 / 423,424 | **424=S2r3**（427=S1r2） | 427 r6（缺） | 428,422,427,425,429 | 422,428,425,427,**424** | 0/0/**1** |

**读出的机制（描述性）：**
- **Swap 14/24 不是「mention order」效应，而是 3/2 槽配额的构造效应**：3 个 swap-only gain 全部是 `S2r3` 在换序后拿到第 3 个槽（HP03/HP07/HP31）；唯一 swap-only loss 是 `S1r3`（HP21）换序后丢了第 3 个槽。⇒ 对一个**对称** merge，这 4 项翻转都不应存在（构造上无 3/2）。
- **两个 loss 与顺序无关**：HP26 的两条 gold 分别在 S1r4、S2r4；HP28 的 gold 在 S2r4；3/2 的 5 槽模板只读 S1r1–3 / S2r1–2（swap 只多读 S2r3），所以 rank-4 永远进不了 top5。HP26 在 swap 下甚至掉到 cov=0（两条 gold 都不在 top5）。这是**融合深度/配额问题**，不是顺序问题。
- **Headroom（描述性，供 merge 探针定理由）**：从 `slot_audit.decomp_s1/decomp_s2` 的 top5 重算，`union_top5_oracle_all = 20/24`（缺 HP04/HP19/HP23/HP39），而 A2 all@5=12 ⇒ `merge_loss = 8`（HP03/HP07/HP09/HP10/HP26/HP28/HP31/HP32）。注意 oracle 用两表 top5 共 10 个槽，不是 5 槽输出，不能读成「RRF 能到 20」。
- **候选覆盖**：`union_candidate_all_units@100 = 24/24`；修正 E1 后 A2 `candidate_all@50 = 24/24`（见 §1.4）。⇒ 瓶颈在 top5 融合，不在候选池覆盖。

### 1.3 Fidelity / translation 失败（P2R-7 审计原值，未改）
- **HP07**：`faithful_split=false`、`omitted_constraint=["将两者发现相结合的综合启示"]`、`complementary_cover=false`；evidence：「把结合二者发现所得的启示改成各自启示，遗漏结合关系与综合维度。」v1 子查询 s1/s2 = 各自「…有何启示」，丢「相结合」。
- **HP17**：`faithful_split=false`、`omitted_constraint=["TREC与NeuCLIRBench在检索评测资源构建上如何互补"]`、`complementary_cover=false`；evidence：「将如何互补改成各自有何作用，遗漏两者互补关系这一核心比较维度。」**但 HP17 在 D100/A2/SW 三臂 all@5 全 = 1** ⇒ 该 fidelity 缺陷在这条上**没有**造成检索损失；修 v2 不能把 HP17 记作检索 gain。
- **HP03**：bank full-query 翻译 audit `fidelity_ok=false`（issue=修饰范围错位：长链推理限定仅修饰「奖励塑形」，未覆盖「可验证奖励信号」；`entities_ok/no_added_answer/no_expansion` 均 true）。**子查询翻译 0/48 bad**（HP03-S1/S2 译文均过审）。⇒ HP03 的翻译缺陷只落在 D 臂的英文 BM25 输入上；A2/RRF 臂的 BM25 吃的是合格子查询译文。**保留 ITT，不重译、不剔除、单列披露**；不能把 HP03 的臂间差全部归给 decomposition。
- 其余 22/24 fidelity 过；`order_matches_mention` 24/24 true；`added_entities=[]` 全 24；leakage 0/24。6/24 含数字 token（HP06/09/17/25/28/37）按 token 守恒处理。

### 1.4 **E1 勘误（blocking for P2R-8 基线；primary 不受影响）**

**位置**：`eval_p2r7_decomp.py:197-200`：
```python
t5, t10, t50 = merge_a2(l1, l2, fill5, fill10, fill50)
A2.append(t5 + t10[5:] + t50[10:])
sw5, sw10, sw50 = merge_a2(l2, l1, fill5, fill10, fill50)
A2_swap.append(sw5 + sw10[5:] + sw50[10:])
```
`t5` 用 3/2 非对称槽 + `D_B50 top5` 补位；`t10` 用 5/5 对称交错 + `D_B50 top10` 补位。两者**前 5 项可以不同**。拼接 `t5 + t10[5:]` 假定 `t5 == t10[:5]`；当不等时，它**丢掉 `t10[4]`（第 5 项）并重复 `t5[4]`**。

**实测**（我从 `slot_audit` 的 `top5/top10/top50`＝`merge_a2` 内部输出复算；重写 `merge_a2` 在 A2 上复现 `top5`/`top10` **24/24**、swap `top5` **24/24**）：
- `t5 != t10[:5]` 的 pid：**HP03, HP07, HP10, HP25**（4/24）；被丢的第 5 项分别是 590 / 1283 / 1473 / 712。
- 拼接后的列表含重复 id：**A2 top10 4/24**、**A2 top50 16/24**；**swap top10 3/24**（HP03/HP04/HP10）、**swap top50 15/24**。
- **受影响指标（报出 → 按预注册 §A7 各深度独立规则订正）**：

| 指标 | P2R-7 报出 | 订正 | 翻转 pid |
|---|---:|---:|---|
| A2 `all_required_units@5`（primary） | 12/24 | **12/24（不变）** | — |
| A2 `all_required_units@10` | 17/24 | **20/24** | HP03, HP07, HP10 (0→1) |
| A2 `candidate_all_units@50` | 21/24 | **24/24** | HP03, HP07, HP10 (0→1) |
| A2 `candidate_unit_recall_micro@50` | 93.75% | **100.0% (48/48)** | 同上 |
| A2 `doc_coverage@B`（k=50） | 23/24 | **24/24** | HP03, HP07, HP10 |
| A2_swap `all_required_units@10` | 19/24 | **20/24**（由重建 t10 算出） | HP10 (0→1) |
| A2_swap `candidate_all_units@50` | 23/24 | **不可由冻结文件重算**（需 S1/S2 top25） | 须修复代码重跑 |
| D_B50 / D_B100 全部指标 | — | **不变**（列表 24/24 无重复） | — |

- **为何 D_dup sanity 没抓到**（`eval_p2r7_decomp.py:203-209`）：它断言的是 `merge_a2` 返回的 `t5/t10` 与 D_B50 相等，**从未断言被写入 `A2` 的拼接列表**，也没断言列表无重复/长度。这正是「量到的那一份必须就是写下的那一份」失效：自检绕过了出错的拼接行。
- **对 P2R-7 报告的影响**：`p2r7_report.md` §3 的「A2 all@10 17 vs D_B100 18」「candidate@50 A2 21 vs 23（A2 合并候选略低）」「candidate_unit_recall@50 93.75%」三句需订正为 20 vs 18、24 vs 23、100.0%。**primary 结论（+1/24，3 gain/2 loss）与 swap 14/24（all@5）不变**。建议以单独 `p2r7_erratum.md` 记录（不静默覆盖被 manifest 哈希的旧文件），并标注这是**算术订正、不是重新分析**。
- **P2R-8 的修复**：`all@5`/`all@10`/`candidate@50` **分别在各自的规则列表（t5 / t10 / t50）上计算**，不做跨深度拼接；断言 `len==5/10/50`、`len(set)==len`、`t5` 与 `t10[:5]` 允许不同（这是两条规则的定义差异，不是 bug）。

**复算最小片段**（可用冻结文件复核我上面的数字）：
```python
import json
bank=json.load(open('p2r6b_bank.json',encoding='utf-8'))
res=json.load(open('p2r7_retrieval_results.json',encoding='utf-8'))
sa={s['pid']:s for s in res['slot_audit']}
def allcov(ids,b,k):
    t=set(ids[:k]); return int(bool(t&set(b['acc1'])) and bool(t&set(b['acc2'])))
print(sum(allcov(sa[b['pid']]['top10'],b,10) for b in bank),   # 20 (report 17)
      sum(allcov(sa[b['pid']]['top50'],b,50) for b in bank))   # 24 (report 21)
```

---

## 2. Post-hoc vs valid（判据表）

| 动作 | 判定 | 说明 |
|---|---|---|
| 看 P2R-7 审计/结果后设计 v2 关系保留规则（泛化规则，不含 bank 示例） | **允许，但必须披露** | 这使 P2R-8 按构造**非 confirmatory**；同 bank 结果只作机制探针 |
| 把 HP07/HP17 或任何 bank query 写进 v2 prompt 或示例 | **禁止** | 变成按题修；审计/报告作废 |
| 在跑之前冻结 v2 文本+hash、RRF 公式/k=60/平局规则、审计 rubric v2、主关注格、stop/G1 | **valid（唯一有效路径）** | 先冻结后生成；manifest 记 sha256 与时间 |
| 主关注格固定 `v2 + RRF + 原序`，其余 7 格全报 | **valid** | 不得看完结果换格/换 merge/换 k/加权 |
| 预注册 §A7 各深度独立规则下的 E1 算术订正（对称施加于 A2/swap） | **valid（erratum）** | primary 不变；须单独记录，不称「提升」；raw 文件保留 |
| 修复代码后重跑 v1 检索作复现断言（top5 24/24=12/24；corrected 20/24、24/24） | **valid** | 复现不符 → Stop |
| RRF 交换不变性检查 24/24 相同 | **valid，但只是构造性质的自检** | 不是「消除了顺序偏置」的实证发现 |
| 把 `A2_swap 14/24` 当主结果、或说 S2 优先更好 | **invalid** | 它只是 3/2 槽位的敏感性；描述性、不选优 |
| 报告 swap 14/24 或 `v2+RRF ≥ 12/24` 为「显著/更好/被验证」 | **invalid** | n=24 只报计数/逐条差；G1 是资源闸，不是推断检验 |
| 对同一 bank 再改 prompt/merge 迭代第二次 | **invalid** | 一次运行；失败即停 decomposition 推广 |
| 剔除 HP03/HP07/HP17 或只报 audit-pass 子集为主结果 | **invalid** | ITT 24/24；子集仅描述性 |
| 把 union oracle（top5=20/24、all@100=24/24）当方法结果 | **invalid** | 只是覆盖上限 |
| 用 n=24 报 p/McNemar/显著性 | **invalid** | 只可描述性（3 vs 2 的精确 McNemar 也是 p=1.0，仅用于说明 n=24 检不出 +1，不是 P2R-7 的推断结论） |
| P2R-8 通过 → 写入新 held-out bank 的新预注册再验证 | **valid** | P2R-8 本身仍不能引用为验证证据；confirmatory 只能来自新 bank 新预注册 |

---

## 3. 冻结 prompt v2（只改分解 prompt）

**不变**（与 P2R-7 逐项冻结一致）：语料 `rag_p2_arxiv_bge.db`、bank `p2r6b_bank.json`（24 clean / 48 units / 46 unique docs / 2 doc 复用）、gold 0-based 映射、generator（Hy4.1 flash WorkBuddy，UI 标签核验）、两次 12 条 batch 切分（HP02–HP17 / HP18–HP39）、解码/无 few-shot、MiniLM snapshot/`max_seq_length=256`、BM25（jieba 0.42.1、k1=1.5、b=0.75）、per-subquery dense50+BM25-50→RRF k=60 top50、D_B50/D_B100、候选深度、z 值/温度（UI 不可控，按同 UI 同模型冻结并披露）、既有 full-query 英文译文 `p2r7_queries_en.json`（HP03 fail 保留）。

### 3.1 v2 分解 prompt 精确文本（`p2r8_decomp_prompts/p2r8_decomp_prompt_1.md` / `_2.md` 的 head，两文件逐字相同；下面 `[...]` 处只放 `{pid, query}` 的 12 条，格式同 v1）

```
你是比较型检索问题的分解器。下面每个条目给出一个中文比较型 query。请将每个 query 分解为恰好 2 个中文子查询 s1、s2：分别对应原 query 中**先提及**与**后提及**的被比较对象/方面（保持原 query 的首次提及顺序；s1 对应先提及的一侧，s2 对应后提及的一侧）。
严格规则：
0) 先判定关系类型 relation_type（四选一，只能取以下小写英文代码之一）："comparison"（不同/差异/异同/分别，即比较差异或分别陈述）、"complementary"（互补/互为补充）、"combined"（相结合/结合）、"synthesis"（共同揭示/综合…方向/综合启示）。判定以原 query 句末所问的关系为准，不要被对象名称内部的“不同/结合”等修饰词误导。再抽取共同轴 axis：axis 必须是原 query 中承载该关系所问维度的连续原文片段（逐字复制，不改写、不概括、不增删；原 query 说“在…上有何不同”，axis 取“在…上”这一连续片段；原 query 说“在…上如何互补”，axis 取“在…上”这一连续片段）。
0a) 若 relation_type = "comparison"：两个子查询各自只问一侧对象（把该侧作为一个整体，不得把同一侧内部并列列出的多个方法/工作拆到不同子查询）在 axis 上的取值/做法，必须保留原 query 的比较维度与限定关系；不要求提及另一侧对象（与 v1 行为相同）。
0b) 若 relation_type 是 "complementary"、"combined" 或 "synthesis"：两个子查询都必须保留原 query 的关系谓词（用原 query 的原文措辞，例如“互补”“相结合”“共同揭示”以及原 query 的“如何/有何启示/哪些…方向”问法），并且每个子查询都必须把原 query 中的另一侧对象作为该关系谓词的对象显式写出（用原 query 已有的名称/描述；这不算新增实体），形成互为镜像的两问：s1 以先提及的一侧为主语、后提及的一侧为关系对象；s2 以后提及的一侧为主语、先提及的一侧为关系对象。不得把互补/结合/综合关系改写成两个互不相关的独立问题（例如不得把“如何互补”改成“各自有何作用”，不得把“相结合…有何启示”改成“各自有何启示”）。
1) 每个子查询必须是单一、自然、自包含的中文问句：恰好一个问号且位于句末，不得含句号/分号/换行；不得把两个子查询合并或重复。
2) 保留原 query 的实体专名、方法/模型/数据集名、比较维度与限定关系；不得使用“第一种/第二种/这两种/这两类/前者/后者”等依赖上下文或原文的指代；无法点名具体对象时保留原 query 已有的描述性对象名，不得编造或猜测新名称。
3) 不得点名原 query 中没有出现的方法/数据集/模型/名称；不得引入外部知识、事实、数字、结论、理由或证据；不得回答原问题；不得添加检索关键词、同义词、query expansion 或额外限定。
4) 只做分解，不输出解释。只输出一个 ```json 代码块，顶层数组；每个输入 pid 恰一个对象，顺序与输入一致；对象恰好 5 键：{"pid":"<输入pid>","relation_type":"<四选一>","axis":"<原query连续原文片段>","s1":"...","s2":"..."}。不要输出其他文字。

下面是要分解的 query：
[ ... 12 条 {"pid","query"}，格式同 P2R-7 ... ]
```

**相对 v1 的最小 diff**（只有三处）：(i) 新增规则 0/0a/0b；(ii) 规则 1–3、intro、batch 切分、query 列表**逐字不改**；(iii) 规则 4 的 schema 从 3 键 `{pid,s1,s2}` 变 5 键，示例用占位符（**不用 HP02 等 bank pid 当示例**，避免锚定）。**没有任何 bank query/术语/示例写进 prompt**；`relation_type/axis` **只作诊断，不进检索，不进任何语义 gate**（除下方确定性一致性检查）。

**可行性实测**（只是我构造的示例，**不写入 prompt**；验证 0b 在 4 条关系型 query 上能同时满足 v1 全部确定性 probes：长度 ≤120、单一 `？`、无 `。；\n`、`N(s)≠N(q)`、`N(s1)≠N(s2)`、anchors 两侧相等、数字守恒）：
- HP07（结合）：s1「Multilingual Vision-Language Models, A Survey 如何与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？」；s2 镜像。长度 87/87；anchors 5/5 两侧齐；`结合` 两侧均在。
- HP17（互补）：s1「TREC Deep Learning 2019 的重标注结果在检索评测资源构建上如何与 NeuCLIRBench 的多语种集合设计互补？」；s2 镜像。长度 68/68；`2019` 两侧均在；`互补` 两侧均在。
- HP20（互补）：s1「对 RAG 而言，查询级扰动实验在判断系统适用性时如何与不同 LLM 能力条件下检索贡献的分析互补？」；s2 镜像。长度 50/50；`互补` 两侧均在。
- HP21（综合）：s1「长上下文和 RAG 在长临床记录摘要与预测上的表现如何与长文档摘要中的幻觉位置分布共同揭示长回应忠实性改进方向？」；s2 镜像。长度 56/56；`共同揭示` 两侧均在。
- **关系型 query 集合（从 query 原文冻结判定，不靠模型）**：`REL = {HP07:[结合], HP17:[互补], HP20:[互补], HP21:[共同揭示]}`（词表 `互补/结合/共同揭示/综合` 全 bank 只命中这 4 条；注意 HP20 的“不同 LLM 能力条件”是对象名里的“不同”，关系是句末“如何互补”→ 规则 0 已写“以句末所问关系为准”）。

### 3.2 v2 确定性 QA（解压后、审计前；预注册）

定义：`A(x)=re.findall(r"[A-Za-z][A-Za-z0-9\-\.\^]*", x)`（大小写敏感；`anchors≥2`=长度≥2 的 token；单字母 token 如 HP07 的 `A` 仅 soft flag）；`D(x)=re.findall(r"\d+(?:\.\d+)?", x)`；`N(x)`=规范化文本；`REL` 与 `rel_terms` 如上冻结。

- **Q1 schema**：24 个对象、pid 与 bank 顺序逐位一致；每对象恰 5 键 `{pid, relation_type, axis, s1, s2}`，全为字符串；`s1,s2` 非空。
- **Q2 enum**：`relation_type ∈ {comparison, complementary, combined, synthesis}`。
- **Q3 关系一致性（v2 新增，content hard）**：
  - pid ∈ REL：`relation_type ∈ {complementary, combined, synthesis}`；且 `∀w∈rel_terms(q): w∈s1 ∧ w∈s2`（HP07 要求 `结合`；HP17/HP20 要求 `互补`；HP21 要求 `共同揭示`）。
  - pid ∉ REL：`relation_type == "comparison"`。
- **Q4 axis**：`axis` 非空字符串；若 `axis not in query` → 记 soft flag `axis_verbatim=false`；**≥3/24 → 检索前 Stop**；不按行 fallback。
- **Q5 问句形态**：每个 s 恰一个 `？` 且在句末；不含 `。；\n`；总字符 4–120；`len(s) > 0.8×len(q)` → soft flag。
- **Q6 去重/非原问**：`N(s1) != N(s2)`；`N(s1) != N(q)`；`N(s2) != N(q)`。
- **Q7 锚点/数字守恒**：
  - pid ∈ REL 且 `anchors≥2(q) ≠ ∅`：`set(anchors≥2(s1)) == set(anchors≥2(s2)) == set(anchors≥2(q))`（两侧对象名在两个子查询都出现）；
  - 其余 pid（及 anchors 为空的 REL 项）：`set(anchors≥2(s1)) ∪ set(anchors≥2(s2)) == set(anchors≥2(q))`；
  - 数字：REL 且 `D(q)≠∅` 时 `set(D(s1))==set(D(s2))==set(D(q))`；其余 `set(D(s1))∪set(D(s2))==set(D(q))`；
  - 新增标识类 token（all-caps len≥2、含数字、或 mixed-case 且不在源）→ hard fail；无 `arxiv:`。
- **Q8 泄漏 probe**：8-char `N(gold answer/quote)` 命中或 5-token quote overlap → flag 交 leakage 审计（不自动判 leak，保守交审计）。
- **Q9 失败分类**：格式/传输/parse/schema/pid/非恰 2 条 → **同 prompt 同 hash 重发一次**；仍失败 → fallback。**content hard**（Q3 关系一致性、Q5 形态/长度、Q6、Q7、Q8 保守复核）→ 不重发内容，per-row fallback。fallback 行 = `D_B50 top5/top10/top50`（整行，不是单子查询），ITT 全 24；`fallback >4/24 → Stop`。
- **Q10**：`relation_type/axis` 存入 `p2r8_decomp.json` 仅作诊断；不进检索、不进 fidelity 审计输入（见 §3.3）。

### 3.3 v2 审计（检索前，全部 24；盲于条件）

1) **Decomp fidelity audit v2**（auditor 同 P2R-7 = DeepSeek，≠Hy4.1 generator；披露其为 bank author；输入**只给 `{pid, query, s1, s2}`**，**不传 `relation_type/axis`**，不告诉 auditor 是 v1/v2）：
   - 保留 v1 的 16 键全部字段与定义；**新增 1 键 `relation_preserved`**（总 **17 键**；注：v1 prompt 写“17 键”实列 16 键，v2 修正为实列 17 键）：
     `{"pid","faithful_split","sub1_side","sub2_side","order_matches_mention","side_identifiable","generic_query","resolved_generic","added_entities","added_constraints","omitted_constraint","added_facts_or_external_knowledge","near_duplicate","complementary_cover","relation_preserved","pass","evidence"}`。
   - `sub1_side/sub2_side` 定义**澄清（不是放宽）**：若某子查询同时写出两侧对象，按该子查询的**主语/被问侧**记（问的是哪一侧在该关系中的贡献/取值）；仅当两侧并列为主语时记 `both`。`order_matches_mention` = s1 的主语侧是否为先提及侧。
   - `relation_preserved`：两子查询是否**各自**保留原 query 的关系谓词（互补/相结合/共同揭示等）或（比较型）共同比较轴，且未把关系改写成互不相关的独立问题；两子查询合起来能否回答原 query 所问的比较/互补/结合/综合问题。
   - `complementary_cover` 保留 v1 定义（两子查询合起来是否覆盖两侧及关系维度）。
   - `pass` = 以上全部通过（含 `relation_preserved=true` 且 `complementary_cover=true`）。
   - **fail 清单**（任一成立即该条 fail）：`not faithful_split`；`added_entities` 非空；`added_facts_or_external_knowledge`；`added_constraints` 非空；`omitted_constraint` 非空；`resolved_generic`；`order_matches_mention=false`；`complementary_cover=false`；**`relation_preserved=false`**。`≥3/24 → Stop`（检索前）。`near_duplicate` 只记录、不入 fail 清单（镜像式关系子查询可能被标 near_duplicate，属预期，见 P5 披露）。
2) **Leakage audit**：沿用冻结 v1 prompt（含 gold 仅作 Stop），输入 `{pid, query, s1, s2, gold answer/quotes}`；任何 confirmed `answer_leak/quote_leak` → Stop。
3) **子查询翻译**：v2 的 48 条 s1/s2 用同一冻结 zero-entity 模板（`p2r7_translation_prompt_subq.md`，sha `01cf624a…`；只换数据）DeepSeek 新译；sid=`HPxx-S1/HPxx-S2`；确定性 QA 同 v1 + 同 Q7 锚点/数字守恒；Hy4.1 审计 48 条，`≥3/48 fail` 或任何 leak → Stop（披露 Hy4.1 也是 generator）。**full-query 英文译文不重译**（沿用 `p2r7_queries_en.json`；HP03 fail 保留 ITT，单列）。
4) **可选第二家族盲审**（若可得 minimax/human，预注册为 secondary，同一 rubric、只看 `{pid,query,s1,s2}`）：仅用于检查 primary auditor 的 `relation_preserved`；任一 relation-family 项 second 判 false 而 primary 判 true → 记 `relation_unresolved`，**M1 视为未过（fail-closed）**，不建新 bank。若不可得，在报告披露为限制。

---

## 4. Merge 诊断设计

### 4.1 唯一主 merge：`M_RRF`（对称，顺序不变，预注册）

- 每 query 的两个子查询列表 `L1, L2` = 与 P2R-7 **同配置**的 per-subquery D（中文 dense top50 + 英文子查询 BM25 top50 → RRF k=60 top50）；**保存 L1/L2 完整 top50 与 RRF 分数**（P2R-7 只存了 top5，导致 swap 的 candidate@50 无法复算——P2R-8 必须存全）。
- 对 `d ∈ L1 ∪ L2`（各取 top50）：
  `s(d) = Σ_{i∈{1,2}} [rank_i(d) ≤ 50] · 1 / (60 + rank_i(d))`；`rank_i` 从 1 起；**d 不在 L_i 的 top50 ⇒ 该项为 0（不贡献）**。
- 排序键：`(-s(d), min{rank_i(d) : d ∈ L_i}, chunk_id_0based)`；即 score 降序，平局取两表中较优名次更小者，再取 0-based chunk_id 升序。
- `top5 = 排序前 5`；`top10 = 前 10`；`candidate@50 = 前 50`。等权（两子查询各 1/2 系数）、**k=60 固定、不调参**；若并集去重后 <5（实际不可能：两表各 50）→ 按 D_B50 top5 顺序补。
- **交换不变性（构造性质）**：交换 L1/L2 只交换求和两项，`s(d)`、`min rank`、`chunk_id` 全不变 ⇒ `merge_rrf(L1,L2)` 与 `merge_rrf(L2,L1)` 的 top5/top10/top50 ids 与 score 字典必须**逐位相同**。这是自检，不是实证发现；24/24 不成立 → 实现 bug → Stop。
- **自检（已知答案，机制自证）**：(a) `L1=L2=D_B50` ⇒ `merge_rrf` 的 top5/top10/top50 必须等于 D_B50（24/24，D_dup）；(b) 构造 `L1=[a,b,c,d,e], L2=[e,d,c,b,a]`：naive 交替会随顺序给出 a 或 e 在首，RRF 必须在 orig 与 swap 下给出**同一**默认排序（按 score/min-rank/chunk_id）；(c) 负控：若把 `1/(k+r)` 误写成 `1/(k−r)` 或按 rank 升序、或 `L2` 空时仍要求两侧都在，自检必须变红。

### 4.2 参照 merge：`M_A2`（P2R-7 冻结规则，已修 E1）
- top5：`[S1r1,S2r1,S1r2,S2r2,S1r3]` 去重取 5，不足 D_B50 top5 补；top10：`[S1r1,S2r1,…,S1r5,S2r5]` 去重取 10，不足 D_B50 top10 补；candidate@50：`[S1r1,S2r1,…,S1r25,S2r25]` 去重取 50，不足 D_B50 top50 补。**各深度独立成表，不拼接**；断言唯一/长度。
- `M_A2` 只作冻结参照与复现（v1 的 primary 12/24 来自它）；**P2R-8 的主 merge 不是它**。

### 4.3 公平 merge 备选与取舍（预注册前就定，不跑后挑）

| 备选 | 顺序不变？ | 候选预算 | 判定 |
|---|---|---|---|
| `M_A2` 3/2 固定槽 | **否**（S1 3 槽 / S2 2 槽；swap 4 项翻转） | 同 200 raw（2×(50+50)） | 参照/复现，不作主 merge |
| **`M_RRF` 对称 RRF k=60（两表 top50 并集）** | **是（构造）** | 同 200 raw；top5 读并集 ≤100 项 | **唯一主 merge**（顾问指定；先冻结后跑） |
| 对称 score-greedy 交错（每槽取两侧下一候选的 per-subquery RRF 分高者，平局 chunk_id） | 是（按分+chunk_id，不按侧） | 同 200 | 不跑（多一个 arm、且跨表分数比较未校准）；若要报，只作 exploration-only，不入 gate、不选优 |
| “top1+top1 后交替” | **否**（5 槽奇数，末槽必偏一侧） | 同 200 | 拒绝（顾问明确不选；且仍忽略 r2–r5 的分数） |
| `A3_rrf`（每子查询 top5 min-max z + 强制 top1） | 是（若平局 chunk_id） | 同 200 | 拒绝（新增归一化/强制槽选择；Worker9 已建议不作决策臂） |
| 加权 RRF（w1≠w2）/ 调 k / rerank | 取决于 | — | 拒绝（调参；后验） |

**公平性口径**：`M_RRF`、`M_A2` 吃**同一对**子查询列表（同 dense50+BM25-50、同 RRF k=60）；同 raw candidate 预算 200 = D_B100 的 100 dense + 100 BM25；与 D_B100 的预算匹配口径同 P2R-7（query 侧 2× 成本照旧披露）。两 merge 的差别仅是**融合规则**（A2 读 5 个槽；RRF 对并集 ≤100 项打分取前 5），不是候选深度差异；报告里要写清这一点，不得把 RRF 的收益说成「更多候选」。`M_RRF` 的嵌套 RRF（对两个 RRF 列表再 RRF）k=60 是冻结选择，不调。

### 4.4 条件格（冻结后一次运行）

- 因子：`prompt {v1, v2} × merge {M_A2, M_RRF} × order {orig, swap}` = **8 格**。
  - v1 格：复用冻结 `p2r7_decomp.json`/`p2r7_subq_en.json`（不重生成）；`v1+M_A2+orig` 必须复现 12/24（primary）与 corrected 20/24、24/24；`v1+M_A2+swap` = 14/24（all@5，复现）。
  - v2 格：v2 分解只生成一次（2×12 batch），v2 子查询只译一次。
  - `M_RRF` 的 `orig` 与 `swap` 两格必须逐位相同（v1、v2 各 24/24）；不同 → Stop。
- **主关注格（唯一）**：`v2 + M_RRF + orig` 的 `all_required_units@5`。
- 其余 7 格：全部报告为机制/敏感性；**不选优、不替换 primary、不拿 `v1+M_RRF` 或 `v2+M_A2` 里更好的一格当结论**。另报描述性 2×2（prompt 效应 / merge 效应 / 交互，在 all@5 与 all@10 上，仅计数）。D_B50 / D_B100 同轮复现并全表报告（D_B100 作为同预算参照，G1 用其 11/24）。

---

## 5. 可执行预注册条款（paste-ready，P2R-8-a1）

> 建议作为 `p2r8_prereg.md` 正文/附件；**任何 decomp/translation/审计结果被消费之前**落盘，manifest 记 sha256 与时间。

**P1（定位）**
P2R-8 = 同 P2R-6B bank（`p2r6b_bank.json`，24 clean queries / 48 units / 46 unique docs / 2 doc 复用）上**一次性、冻结的探索性机制探针**（same-bank exploratory mechanism probe）；不是 held-out、不是 confirmatory、**不能替代 P2R-7 primary**；`confirmatory_supported=0`。v2 prompt 与 RRF 诊断的设计参考了 P2R-7 审计/结果，故 P2R-8 的**任何结果（正/负）都不能作为 v2 或 RRF 的验证性证据**；它只决定是否值得建新 held-out bank。

**P2（先决：P2R-7 E1 勘误 + 复现）**
运行前先落 `p2r7_erratum.md`：`eval_p2r7_decomp.py:197-200` 的 A2/swap 列表拼接（`t5 + t10[5:] + t50[10:]`）在 `t5≠t10[:5]` 时丢第 5 项并重复（HP03/HP07/HP10/HP25；A2 top50 16/24 含重复、swap top50 15/24 含重复）。**P2R-7 primary 12/24 vs D_B100 11/24 不变**；订正：A2 all@10 17→20、candidate_all@50 21→24、candidate_unit_recall@50 93.75%→100.0%、doc_coverage@B 23→24；swap all@10 19→20（重建 t10）；swap candidate@50 须修复代码重跑。erratum 不静默覆盖旧文件；不称「提升/重新分析」。
复现断言（v1、修正代码）：D_B50/D_B100 top5/top50 24/24 与 `p2r7_retrieval_results.json` 逐位一致；A2 v1 `top5_ids` 24/24 一致且 all@5=12/24；corrected all@10=20/24；corrected candidate_all@50=24/24；`D_dup`（含 candidate@50，且断言列表无重复、长度 5/10/50）True；0-based gold 48/48、1-based 负控 0/24。任一不符 → Stop。

**P3（冻结资产）**
冻结并记 sha256：`p2r6b_bank.json` `c82e84f9…`；DB `96d6a115…`；`p2r7_decomp.json` `5cd21b87…`；`p2r7_subq_en.json` `5118905a…`；`p2r7_queries_en.json` `649cd9cd…`；`definitions_v3`；MiniLM snapshot `e8f8c211…`；`p2r7_translation_prompt_subq.md` `01cf624a…`；`p2r8_decomp_prompt_1.md`/`_2.md`；audit rubric v2（fidelity/leak）；`eval_p2r8_probe.py`；`p2r8_manifest.json`（sha+时间）。只写 `p2r8_*`（及 `p2r7_erratum.md`），不改 `p2r6_*`/`p2r7_*`。

**P4（生成与 QA）**
Decomp generator = 同 P2R-7（Hy4.1 flash WorkBuddy，UI 标签核验；2×12 batch，同切分）；prompt = §3.1 v2 文本（无 bank 示例）；**只生成一次**；格式/传输/parse/schema/pid/非恰 2 → 同 prompt 同 hash 重发一次；仍失败 → fallback；content hard（Q3 关系一致性、Q5 形态/长度、Q6、Q7、Q8）→ 行 fallback（=D_B50 top5/top10/top50），ITT 24/24；fallback >4/24 → Stop。`relation_type/axis` 仅诊断，不进检索/不进 audit 输入。凡违反任一 Q1–Q8 且未按上述分类处理的 → Stop。

**P5（翻译与审计）**
- full-query 译文沿用 `p2r7_queries_en.json`；HP03 已知 translation fail 保留 ITT、不重译、不剔除、单列。
- v2 子查询 48 条用同一冻结 zero-entity 模板新译（sid `HPxx-S1/S2`）；确定性 QA 同 v1 + Q7；Hy4.1 审计 48；≥3/48 fail 或任何 leak → Stop。
- Decomp fidelity audit v2（DeepSeek，盲于生成器/无 gold/无检索；输入仅 `{pid,query,s1,s2}`，不传 `relation_type/axis`、不提示 v1/v2）：17 键（v1 16 键 + `relation_preserved`）；`sub1_side/sub2_side` 按主语/被问侧澄清；fail 清单 = `not faithful_split` / `added_entities` 非空 / `added_facts_or_external_knowledge` / `added_constraints` 非空 / `omitted_constraint` 非空 / `resolved_generic` / `order_matches_mention=false` / `complementary_cover=false` / **`relation_preserved=false`**；`≥3/24 → Stop`（检索前）。`near_duplicate` 只记录不入 fail 清单（披露：镜像式关系子查询可能被标 near_duplicate）。
- Leakage audit 用冻结 v1 prompt；任何 confirmed `answer_leak/quote_leak` → Stop。
- 可选第二家族盲审（同一 rubric；只看 `{pid,query,s1,s2}`）：任一 relation-family 项 second=false → `relation_unresolved`，M1 视为未过（fail-closed）。

**P6（检索与 merge）**
检索组件与 P2R-7 逐项一致；保存 L1/L2 完整 top50 + RRF 分数。`M_RRF` 公式/平局/补位如 §4.1（等权、k=60、缺失=0、`(-score, min_rank, chunk_id)`；top5/top10/candidate@50 = 前 5/10/50）。`M_A2` 为 §4.2 修正版（各深度独立，不拼接）。`D_dup` 对 M_A2 与 M_RRF 均断言（S1=S2=D_B50 → 等于 D_B50 top5/top10/top50，24/24）；RRF 交换不变性 24/24（v1、v2）；构造自检 (b)(c) 如 §4.1。任一失败 → Stop。不做 rerank、不调 k/权重、不新增臂（A3_rrf 不做）。

**P7（条件与主关注格）**
条件 = `prompt {v1,v2} × merge {M_A2, M_RRF} × order {orig, swap}`（8 格）；v1 复用冻结分解/译文；v2 只生成一次。**唯一主关注格 = `v2 + M_RRF + orig` 的 `all_required_units@5`**；其余 7 格全报，不选优、不替换。M_RRF 的 swap 格仅用于不变性断言（必须 == orig）。

**P8（指标与报告）**
`definitions_v3`；all@5/@10、unit recall micro/macro、any、doc_represented、candidate_all@50/100、candidate unit recall、doc_coverage@B、union_topK_oracle K=5/10/50、merge_loss、slot-origin（v2 的 REL 项记录两子查询 rank/来源）、per-item 24 行、paired 描述性差（vs D_B100、vs `v1+M_A2+orig`、vs `v2+M_A2+orig`、vs `v1+M_RRF+orig`）；报告**全部 24 条 gain/loss，不只净差**；ITT 24/24；HP03 单列。n=24 只报计数与逐条差异；不报 p/McNemar/显著性；CI 仅描述性标注；不把 48 units 当独立 n；不混 final24/旧 bank 基线；披露 46 docs/2 reuse 与旧 attempts doc/topic 复用；不称 held-out/confirmatory。

**P9（机制终点 M1–M5，全过才可进 P10）**
- **M1**：v2 **relation-omission failure = 0/24**：`count(relation_preserved=false ∨ complementary_cover=false ∨ omitted_constraint 非空 ∨ 该行 fallback) = 0` 且 fidelity audit `pass=24/24`。
- **M2**：v2 无新增 fidelity 失败（v1 的 22 个 pass 项在 v2 仍全 pass；无 added_entities/constraints/facts、无 omitted、无 resolved_generic、`order_matches_mention` 24/24 true）。
- **M3**：`M_RRF` 交换不变性 24/24（v1、v2 各 24；top5/top10/top50 ids 与 score 字典逐位相同）。
- **M4**：P2 的 v1 复现断言全部成立（primary 12/24；corrected 20/24、24/24、100%）。
- **M5**：v2 leakage 0/24；v2 子查询翻译 audit fail <3/48；v2 fallback ≤4/24。

**P10（资源闸 G1 与下一步）**
仅当 **M1–M5 全过**且 **G1：`all_required_units@5(v2 + M_RRF + orig) ≥ 12/24`**（不低于 A2 v1 原序 12/24，且严格高于 D_B100 11/24；整数即 ≥12）→ 允许建新 held-out bank（新预注册；与 final24 及 P2R-6B 的 docs/queries/quotes 去重；剩余 154 条不自动 clean；先定 power/样本量，必要时扩 corpus 到新主题/新 docs）。
否则（任一 M 或 G1 不过）→ **停止 decomposition 推广**，不在同 bank 再改 prompt/merge/条件迭代；转 (3) 扩 corpus/建更大 bank 或停止该线。
G1 只是**建新 bank 的资源闸**（描述性 go/no-go），**不是**显著性/推断检验；不称 v2+RRF「更好/有效」。

**P11（Stop 线）**
P2R-7 E1 未记录/复现失败；资产/hash 不符；gold/1-based 负控失败；任何审计 incomplete；任何 confirmed leak；v2 fidelity fail ≥3/24；v2 子查询翻译 fail ≥3/48；fallback >4/24；D_dup/RRF 自检失败；RRF 交换不变性失败；headroom（`union_top5_oracle_all ≤ D_B50 all@5` → 只报 oracle 停 merge 结论；`union_top50_oracle_all < D_B100 candidate_all@100` → 报未超同预算控制）；任何 post-freeze 偏离（prompt/模型/翻译/审计 rubric/RRF k/权重/平局/primary/stop）→ Stop/作废新预注册；Stop 后不改参数重跑。

**P12（Must-not-say）**
- 不能说 P2R-8 验证/证实了 prompt v2 或 RRF；不能说「消除了顺序偏置的一般问题」；不能说「14/24 显著」；不能把 swap 臂当主结果或说 A2 swap 优于 A2。
- 不能说 `v2+RRF ≥ 12/24` 是「显著更好/更优」；不能说 `24/24 union candidate` 证明方法有效（只是覆盖上限）；不能说 20/24 union-top5 oracle 是方法结果。
- 不能说 P2R-8 是 held-out / confirmatory / 可替代 P2R-7 primary；不能外推 560/总体；不称 SOTA/best；不报 p/McNemar/显著（3 vs 2 的 p=1.0 只能用于说明 n=24 检不出 +1，不是 P2R-7 推断）。
- 不称 v2 修复了 HP07/HP17 的检索（HP17 三臂本来就过；同 bank 审计只是机制观察）；不称 `relation_type/axis` 被验证；不称跨家族审计=独立/人工；不称 P2R-6B/P2R-8 与旧 attempts 完全独立、doc/topic 复用已消除。
- 不能剔除 HP03/HP07/HP17 或只把 audit-pass 子集当主结果（ITT 24/24，单列）。
- 不能说 P2R-7 erratum 改变了 primary 或「提升」了 P2R-7（只是算术订正；primary 12/11 不变）；不能把 corrected 的 20/24、24/24 说成新发现。
- 不能在 M/G1 失败后在同一 bank 再改 prompt/merge 迭代；不能看结果换主关注格/换 k/加权/选最好一格。

---

## 6. Stop 线与禁语（速查）

- **先决 Stop**：E1 未落/复现失败；资产不符；审计不全；任何 leak；v2 fidelity fail ≥3/24；v2 子查询翻译 fail ≥3/48；fallback >4/24；D_dup/RRF 自检或交换不变性失败；post-freeze 偏离。
- **Headroom Stop**：`union_top5_oracle_all ≤ D_B50 all@5`；`union_top50_oracle_all < D_B100 candidate_all@100`。
- **推进闸（非 Stop，但不过即止）**：M1–M5 全过 且 G1（`v2+RRF+orig all@5 ≥ 12/24`）；否则停止 decomposition 推广、不迭代。
- **禁语**：见 P12（不得称验证/confirmatory/显著/更好/SOTA/外推/修复了检索/独立审计/可剔除 HP03/HP07/HP17/erratum=提升）。

---

## 7. 新 held-out bank（仅当 P10 通过）

- 剩余 154 unjudged **不自动算 clean**：都触及 final24 docs，duplicate quote/释义风险高；必须按新 bank 预注册重筛或扩 corpus 到新主题/新 docs 造新候选池（试次 cap/clean 目标/去重规则/语义 clean gate 同 P2R-6B 流程，另行预注册）。
- 新 bank 必须：与 final24 及 P2R-6B 的 docs/queries/引文/ paraphrases 去重（并披露旧 attempts 的 doc/topic 复用）；预注册 power / N（n=24 的 +1 无信息）；把 **冻结的 v2 + M_RRF** 作为新预注册的主方法一次跑完；P2R-8 的任何数字不得与新 bank 混表。
- P2R-8 本身不需要先扩 corpus；扩 corpus 只服务 confirmatory P2。

---

## 8. 未做 / 限制（显式标注）

- 我**未跑**任何 GPU 检索/LLM 生成/翻译/审计；§1.4 的订正数字全部来自对冻结文件 `slot_audit` 的复算（重写 `merge_a2` 在 A2 的 top5/top10 上复现 24/24；swap top5 复现 24/24）。`swap candidate@50` 的订正值**未核**（需 S1/S2 top25，冻结文件未保存），列为 P2R-8 重跑项。
- §3.1 的 4 条镜像示例是**我构造的可行性证明**，不是 Hy4.1 输出，也**不要**写进 prompt；未实测 Hy4.1 在 v2 下的真实输出通过率。
- §3.3 的第二家族盲审取决于可得性；不可得则按限制披露。
- 我未重算旧 attempts 的 doc/topic 复用数字（转述 worker_p2r6b_audit / p2r7_prereg 披露，未核）。
- 我未改 `p2r7_*` 或任何既有文件；本文件只写 `worker_p2r8_design.md`。
