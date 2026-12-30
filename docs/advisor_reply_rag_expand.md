# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请审下面这个“扩样 pilot”结果和下一步建议，重点找定义错误、逻辑跳跃、错误归因和知识不足。
> 
> 已完成：
> - 原 55 篇/3504 chunks 的 500 字重切 + BGE-small 等实验；现有定义审计 definitions_audit.md / definitions_spec.md，明确 doc_hit 不是 recall、keyword_in_top5 不是 accuracy、单 gold/keyword 不是充要条件、28+28 改写非独立样本。
> - 扩到 77 篇 / 7251 chunks，新增 22 篇文档和 22 条来自新文档的手写查询（非盲测）；同一配置 500 字 chunk + BGE-small + BM25 top50 + RRF(k=60) + mmarco rerank。
> 结果：
> A) 旧 28 条在 77 篇上：dense doc5 67.86/keyword5 67.86；BM25 85.71/75.0；hybrid RRF 89.29/71.43；hybrid+rerank 92.86/89.29，chunk5 82.14、MRR .801。旧 55 篇同 28 条 hybrid+rerank：96.43/89.29、chunk5 85.71、MRR .820。
> B) 22 条新文档查询：dense 90.91/54.55；BM25 95.45/68.18；hybrid RRF 90.91/72.73；hybrid+rerank 95.45/86.36，chunk5 77.27、MRR .749。
> 结论草稿：增加 22 篇后旧 28 条略降但同量级；新 22 条上 hybrid+rerank keyword 更高；仍为 pilot，下一步扩到 100-300 查询/300-500 文档 + LLM generator。
> 
> 请回答：1) 这个扩样结果能说明什么、不能说明什么？2) 有无统计/标签/选择偏差问题（例如新查询来自新文档、新旧查询难度不同、文档 distractors）？3) 下一步是继续扩样、先补 LLM answer eval，还是先修标签/切块？给一个排序和停止条件。4) 还有哪些定义/充要条件没写清或可能错？

---

## 顾问答复

**审稿结论：**这批扩样结果只能作为“工程 sanity check”，不能作为“扩样有效/新查询更容易/方法更优”的证据。当前第一优先级不是继续扩到 300–500 篇，而是**冻结并修正标签/切块/指标定义**；随后做小规模盲测和 answer eval 校准；最后再扩样。下面分四点。

---

## 1) 这个扩样结果能说明什么、不能说明什么

### 能说明的
- 旧 28 条在 77 篇上，hybrid+rerank 的代理指标没有明显崩：  
  - doc_hit@5：26/28=92.86% vs 55 篇时 27/28=96.43%，只差 **1 条查询**；  
  - keyword_in_top5：25/28=89.29%，与 55 篇时相同；  
  - chunk_hit@5：23/28=82.14% vs 24/28=85.71%，差 **1 条**；  
  - MRR：.801 vs .820，差 .019。  
  因此可以说“加 distractors 后旧查询仍同量级”，但不能说“略降”有实质意义。
- 新 22 条上，rerank 对 keyword 代理指标有提升：RRF 16/22=72.73% → rerank 19/22=86.36%，差 3 条查询；doc_hit 从 20/22 到 21/22。方向合理，但样本太小，不能当显著结论。
- 新 22 条 doc_hit 95.45% 但 chunk_hit 77.27%、MRR .749，说明**文档级召回不是主要瓶颈，证据定位/chunk级命中才是**。这是目前最有价值的方向性信号。

### 不能说明的
- 不能说“新 22 条上 hybrid+rerank keyword 更高”作为跨查询集结论：新 22 的 86.36% **低于**旧 28 的 89.29%。如果是在新 22 内部比较 rerank vs RRF，也必须做同查询配对检验，不能只看百分点。
- 不能说明答案正确率、faithfulness、引用正确性。doc_hit、keyword_in_top5、chunk5 都只是检索/词面代理，不是 answer accuracy。
- 不能说明“增加 22 篇导致旧查询下降”。55→77 篇时 chunk 池从 3504 增到 7251，新增 22 篇贡献了 3747 chunks，平均约 170 chunks/篇；旧 55 篇平均约 64 chunks/篇。**新增文档长度/chunk 数严重不均衡**，旧查询面对的是不成比例增大的 chunk distractors，不是单纯“多 22 篇文档”。
- 不能把新旧查询直接比较：新查询来自新文档且非盲写，旧查询和新查询的难度、词面重叠、目标文档长度都不同。新查询 doc-level 明显更容易（dense doc 90.91% vs 旧 67.86%；BM25 doc 95.45% vs 85.71%），但 chunk5/MRR 反而更低（77.27%/.749 vs 82.14%/.801），说明“新查询更容易”只在文档级成立，在证据定位级不成立。
- 不能支持下一步直接扩到 300–500 文档并加 LLM generator；当前标签、切块、查询抽样和 answer gold 都未稳定。

---

## 2) 统计/标签/选择偏差

### 统计问题
- 样本太小：旧 28 条中 1 条=3.57pp，新 22 条中 1 条=4.55pp。26/28 的 Wilson 95% CI 大约 77%–98%，19/22 大约 67%–95%，重叠很大；1–3 条查询的差异不能当结论。
- 28+28 改写不是独立样本，应按 base query 聚类或配对分析；不能把 56 条当独立 n。需要 McNemar/paired bootstrap，按 query/doc 聚类，报告 CI；现在没有看到显著性检验。
- 多指标多配置比较未校正，容易把随机波动当趋势。

### 标签/选择偏差
- 新 22 条是“来自新文档的手写查询”，且非盲测：写查询的人知道目标文档，可能倾向使用文档中出现的词，导致 doc_hit 和 keyword 代理偏高，keyword 标签有循环性。
- 单 gold doc / 单 gold chunk / 单 keyword 标签不充分：可能漏掉其他相关文档、其他可接受证据段、同义表达；keyword 可能出现在无关 distractor 中，也可能因改写而不出现。
- 没有明确 unanswerable/负查询；没有多证据、多跳、跨文档查询；没有 pooling 或全量判定，未检索到的相关文档可能根本没被标注。
- 新查询若只在 22 篇新文档内评测，而不是在全 77 篇上评测，则与旧查询不可比；若在全 77 篇上评测，也要说明旧 55 篇作为 distractors 的作用。

### 难度/distractor 偏差
- 新旧查询难度不可交换：旧查询 dense doc 只有 67.86%，新查询 90.91%；但新查询 chunk5 更低。说明不能用一个“难度”概括，必须按 query type、目标文档长度、关键词重叠、答案跨度分层。
- 新文档 chunk 数远高于旧文档，distractor 分布改变；旧查询的下降更可能是 chunk 池/distractor 效应，不是文档数本身的因果效应。
- reranker 的 top50 候选池随 chunk 数变化，旧 55 与 77 篇的候选分布不同；“同一配置”不等于“同一实验条件”。

---

## 3) 下一步排序与停止条件

**排序：修标签/切块/定义 → 小规模盲测与 answer eval 校准 → 再扩样。**  
不要现在直接扩到 300–500 篇并上 LLM generator。

### P0：先修标签、切块、定义（最高优先级）
- 冻结 `definitions_spec.md`：明确 primary endpoint 到底是 doc recall、evidence/chunk recall，还是 answer correctness；doc_hit/keyword/chunk5 只能作辅助。
- 对现有 50 条查询逐条补：gold doc 集合、gold evidence span、可接受 chunk 集合、answerability、是否多证据、keyword 是否只是辅助词。
- 双人标注/仲裁，报告 Cohen κ；模糊查询删除或单独分层。
- 检查 500 字切块是否切断证据；明确 overlap、中文按字还是 token、句子边界、父子 chunk 映射；做 300/500/800 字敏感性分析。
- 停止条件：≥95% 查询有明确证据 span 和可接受 chunk；doc/chunk/evidence 标签仲裁后 κ≥0.8；切块尺寸变化导致主指标变化 <5pp；定义冻结后才继续。

### P1：建立独立盲测查询集，而不是继续用同作者新文档查询
- 新查询作者不见系统输出、不围绕某检索模型写词；预先登记采样框架和 query type。
- 分层至少包括：旧文档/新文档、单证据/多证据、answerable/unanswerable、不同文档长度/chunk 数、关键词重叠高低。
- 改写不能当独立样本；按 base query 聚类。先做到 100–150 条独立 base queries，关键分层各 ≥50；若要 ±5pp 主指标精度，约需 200 条左右（p≈.85 时 n=100 约 ±7pp，n=200 约 ±5pp）。
- 所有方法在同一完整 corpus（77 篇或后续 corpus）同一查询集上配对比较；报告 paired bootstrap/McNemar 和 CI。
- 停止条件：主指标 95% CI 半宽 ≤±7pp（pilot）或 ≤±5pp（决策）；关键方法对比的配对 CI 不含 0 / bootstrap 胜率稳定；分层结论不反转。否则不扩文档。

### P2：LLM answer eval 校准，而不是直接上 generator
- 先在固定标签和固定检索配置上做小规模 answer eval：gold answer、证据引用、正确性、faithfulness、abstention、引用正确性 rubric。
- LLM judge 必须与人工盲评校准；30–50 条人工样本上 κ≥0.8，随机化顺序，避免位置/自我偏好；LLM judge 不能当 ground truth。
- 停止条件：judge-human 一致性达标；answer correctness/faithfulness 的 CI 可接受；若检索代理指标与 answer eval 结论冲突，先查标签/证据，不要用 generator 掩盖检索问题。
- 之后再考虑 LLM generator；generator 需要固定 prompt、上下文数、引用格式、模型版本，并与检索消融分离。

### P3：最后才扩到 300–500 文档
- 按文档长度、chunk 数、领域、query type 分层抽样，不要只加长文档。
- 停止条件：最后新增 20 篇对 held-out 主指标影响 <2–3pp，且无新错误模式；否则继续修抽样/distractor，而不是盲目扩。

---

## 4) 还没写清或可能错的定义/充要条件

1. **doc_hit 与 recall**：应写成 `doc_hit@k = 1[top-k 文档中至少一个 gold doc]`；`recall@k = |top-k∩G|/|G|`。单 gold 时逐查询 doc_hit@k 数值上等于 recall@k，但跨多 gold、unanswerable、部分命中时不能叫 recall；应叫 hit rate。
2. **keyword_in_top5**：必须定义是 top5 chunk 还是 top5 doc、任意关键词还是全部、精确串还是分词、是否要求与证据同 chunk。它只能作词面诊断，不是 accuracy；关键词出现既不必要（同义/改写可答）也不充分（关键词在无关 chunk 或关系错误）。
3. **chunk5 / MRR**：要定义 gold chunk 集合、可接受 chunk、重叠 chunk 是否去重、答案跨 chunk 时如何标、unanswerable 是否计入分母。MRR 是第一个相关 chunk 的倒数排名，还是第一个 gold doc？多 gold 时取哪个？分母是否排除 unanswerable？
4. **answer correctness 的充要条件**：目前缺 gold answer 和证据约束。正确回答应满足“答案事实正确 + 被检索证据支持 + 引用可定位 + 无 unsupported claim”；keyword 不是必要条件也不是充分条件。需要单独定义 paraphrase、否定、关系错误、多跳、部分正确。
5. **unanswerable/abstention**：没有定义无 gold 查询如何计分、误答如何惩罚、拒答是否正确。没有负查询，doc_hit/keyword 会系统性高估。
6. **检索配置定义**：BGE-small 是中文还是英文 checkpoint、BM25 中文分词器、dense/BM25 各取 top 多少、RRF 在 doc 还是 chunk 级、rerank 输入 top50 chunk 还是 doc、rerank 后取 top5 的规则、去重/父子 chunk 映射、mmarco reranker 具体 checkpoint 和中文域适配，都要写清。否则“同一配置”不可复现。
7. **查询独立性**：28+28 改写必须按 base query 聚类；新 22 条是谁写的、是否看过目标文档、是否看过系统结果、是否预注册、是否与旧查询同作者，都要声明。否则不是独立盲测。
8. **LLM generator 与 LLM judge 不是一回事**：generator 模型、prompt、上下文 chunk 数、解码参数要定义；judge 模型、rubric、人工校准、偏差控制要定义。LLM answer eval 不能替代 gold evidence 标签。
9. **“doc_hit 不是 recall、keyword 不是 accuracy、单 gold/keyword 不是充要条件”已经写了，但还需把替代指标落地**：建议主指标改为 `evidence_span_hit@k` / `chunk_recall@k`，keyword 仅作辅助；同时报告 doc-level 与 chunk/evidence-level 的差距（当前 95.45% vs 77.27% 正是证据定位瓶颈）。

**一句话总结：**当前结果说明“旧查询加 distractors 后没崩、rerank 对词面/证据代理指标有方向性帮助、chunk 定位是瓶颈”；不能说明扩样有效或新查询更优。下一步应先修标签/切块和冻结定义，再做独立盲测与小规模 answer eval 校准，最后才扩到 300–500 文档和 LLM generator。
