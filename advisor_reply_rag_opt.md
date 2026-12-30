# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请严格审下面这个“先优化、再扩”的计划，不要泛夸。重点是：有没有错误、妄下断言、漏掉维度/因素/前因后果，以及知识不足的地方。
> 
> 当前小实验：
> - 语料 55 篇文档，3504 chunks（按 Markdown 标题 + 约 1000 字符切块）
> - 向量：SQLite BLOB + paraphrase-multilingual-MiniLM-L12-v2（384 维），cosine top-50
> - 稀疏：jieba + BM25，top-50
> - 混合：RRF（k=60，等权 top-50）
> - Rerank：cross-encoder/mmarco-mMiniLMv2-L12-H384-v1，CPU，hybrid top-50 重排
> - 27/28 条手写查询，含 gold_doc 与 gold_keyword；指标 doc_hit@k、MRR@10、evidence@1/5（关键词 substring）、一个贪心抽取式 reader
> - 结果：dense doc_hit@5 71.43% / MRR .5257 / evidence@5 39.29%；BM25 96.43% / .7646 / 78.57%；hybrid RRF 89.29% / .7438 / 71.43%；hybrid+rerank 96.43% / .7908 / 89.29%；rerank CPU 约 2s/query；extractive reader 35.71%。
> 
> 已发现的疑点（请判断是否成立，还有哪些没发现）：
> 1. reranker tokenizer max_length=512；3504 chunks 中 706 个 >512 tokens（中位 295、p90 596、max 820）⇒ 长 chunk 的 rerank 结果被截断，之前 rerank 提升不干净。
> 2. gold_doc 只有一个；关键词不唯一（如 137 在 65 chunks/8 docs，230 38 chunks/8 docs）；关键词命中可能来自标题或别的文档；没有随机基线 / prevalence / bootstrap CI。
> 3. 28 条查询手写、和文档词面重叠；BM25 强可能只是这批问题偏词面匹配。
> 4. dense 弱可能是 MiniLM/无指令/长 chunk/截断，不宜归为“dense 路线弱”。
> 5. RRF 等权、固定 top-50，未调权重/深度，不能下“hybrid 不如 BM25”的结论。
> 6. toy extractive reader 35.71% 不能叫 answer accuracy 或“reader 是瓶颈”。
> 7. latency 是单查询 CPU，不含加载/索引构建/批处理，不能当生产延迟。
> 8. 55 篇精选语料不是全量 docs；chunking 按标题可能切断表格/行。
> 
> 拟定优化计划：
> - A0：28 条查询拆 dev 14/test 14；补 gold span/chunk id、关键词 prevalence、随机基线、bootstrap CI、错误归因；区分 doc/chunk/正文 evidence。
> - A1：先修 reranker 截断（缩 chunk 到 <=384-512 tokens 或 max_length 对照）；复跑 rerank。
> - A2：单变量消融：chunk 256/384/512 tokens 或 600/1000/1400 字；MiniLM vs bge-small/base-zh-v1.5（query 指令）；RRF 权重/深度；rerank 20/30/50；current mmarco vs bge-reranker-base（镜像可用才做）。
> - A3：reader 只作 extractive 下限；不称 answer accuracy。
> - B：dev/test 冻结后再扩到 100–300 查询、300–500 文档，加 LLM generator、引用、拒答、answer/citation accuracy。
> - 停止条件：dev 上提升不超过 1 条且 CI 重叠就写“未分辨”。
> 
> 请具体回答：
> 1) 上述检错里哪些判断可能仍然错/过度？有哪些我们没考虑的关键变量（比如 chunk overlap、query 改写、表格、embedding max tokens、rerank 输入构造、doc dedup、BM25 分词、测试集污染）？
> 2) 这套优化顺序和 dev/test 14/14 是否合理？样本太小该怎么处理才不假装有结论？
> 3) 哪些实验值得做，哪些是浪费？如果只能做 3 个，选哪 3 个？
> 4) 是否有把“检索指标”和“答案质量”混为一谈的地方？
> 5) 扩样阶段最小可行方案是什么？需要多少查询/文档才有意义？

---

## 顾问答复

**总判断：8 条疑点多数成立，但第 1、2、4、5 条需要降级表述；计划方向对，但 A1 把“修 reranker 截断”和“改 chunk”混在一起，是设计错误；14/14 只能当流程防火墙，不能当统计依据。** 另外，百分比反推是 N=28（96.43%=27/28，71.43%=20/28），文中“27/28 条”应统一，否则分母混乱。

---

## 1) 检错判断哪些成立、哪些过度；漏了什么

### 逐条判断
1. **reranker 截断：成立，但“之前 rerank 提升不干净”不等于“提升无效”。**  
   706/3504 >512 tokens 是下界，因为 cross-encoder 的 512 包含 query、special tokens，文档预算更小；且 token 数必须用 reranker tokenizer 重算。还要看被截断的 chunk 是否承载 gold evidence。正确说法是“未控制截断，提升幅度不可解释”，不是“提升是假的”。  
   另外，A1 直接“缩 chunk 到 <=384–512 tokens”错误：这会同时改变 BM25 长度归一、dense 检索和 chunk 数，不能当成 reranker 修复。应先固定 chunk，比较 head truncation、query-aware window、passage 分窗 max/mean 聚合；再单独做 chunk 实验。

2. **gold_doc 单一/关键词不唯一：成立，但“单 gold_doc”本身不一定是错。**  
   如果任务定义就是单 gold doc，可以；问题是它可能漏掉其他相关文档，且 doc_hit 不能代表 chunk/evidence。关键词 substring 才是更严重的：`137` 在 65 chunks/8 docs，随机抽 5 chunks 的命中率约 9%，不是零；`230` 约 5%。必须按 query 算 prevalence 基线，并要求精确 span/词边界，不能只做 substring。CI 重叠也不能证明“无差异”，后面再说。

3. **手写查询偏词面：成立，但不能直接证明 BM25 有偏。**  
   应计算 query-gold 词面重叠并分层；还要查查询来源是否看过文档/gold、是否由同一人写、是否共享同一 doc/keyword。BM25 强也可能是这批领域查询本来就该强。结论应是“当前查询集不能外推到改写/同义/低词面查询”，不是“BM25 虚高”。

4. **dense 弱不能归为路线弱：成立，但“无指令”可能不是主因。**  
   更关键的是 embedding 模型 max tokens。`paraphrase-multilingual-MiniLM-L12-v2` 常见配置 max_seq_length=128（以本地 config 为准）；若属实，1000 字符中文 chunk 被严重截断，比 reranker 截断更致命。还要查是否 L2 normalize、query/passage 是否同塔、标题是否拼入、chunk 是否过长。

5. **RRF 未调不能下“hybrid 不如 BM25”：成立。**  
   但也不能反过来下“BM25 普遍优于 hybrid”。应加 BM25+rerank、dense+rerank、加权 RRF、不同 depth，且只在 dev 上调。当前 BM25 doc_hit@5 已 96.43%，接近 ceiling，比较要看 evidence/chunk 和配对差异。

6. **extractive reader 35.71% 不能叫 answer accuracy/reader 瓶颈：成立。**  
   而且它也不一定是“下限”，只是特定启发式基线，可能低于合理下限。必须拆成“检索是否给到 evidence”与“给到 evidence 后 reader 是否抽对”的条件准确率，并加 oracle evidence 上限。

7. **latency：成立。**  
   2s/query 只是 warm single-query CPU rerank top50，不含模型加载、索引构建、并发、批处理、dense/BM25 检索、reader。现在不用展开生产延迟，但不要写生产结论。

8. **55 篇精选语料：成立。**  
   还要加：chunk 边界切断表格/代码块/跨行实体；标题拼接导致关键词命中标题；doc 长度/chunk 数不均导致长文档主导 top-k；近重复文档使单 gold_doc 不公平。

### 没考虑或写得不够的关键变量
- **doc/chunk 聚合口径**：doc_hit@5 是按 chunk 去重后算，还是直接 top5 chunks？3504 chunks/55 docs≈64 chunks/doc，若不去重，top5 可能全是同一 doc；两种口径结论不同。必须同时报 chunk recall、doc dedup hit、evidence span recall。
- **候选召回上限**：rerank 只在 top50 内重排，必须先报 BM25/hybrid 的 evidence recall@50 和 oracle rerank 上限；否则不知道 rerank 的 89.29% 是接近上限还是还有空间。
- **chunk overlap**：当前约 1000 字符按标题切，是否 0 overlap？边界切断证据会直接影响 evidence@5。至少测 0/10–20% overlap，或 parent-child/title+body。
- **表格/代码块/列表**：Markdown 表格按行切会破坏表头；应保留表头或按表线性化。
- **rerank 输入构造**：query+标题+正文的拼接顺序、是否加标题、query token 占预算、长 chunk 分窗聚合、批大小。标题若总在正文前，截断会系统性偏向标题。
- **BM25 细节**：jieba 词典/停用词、数字和实体切分、大小写/标点、标题加权、`k1/b`、chunk 长度归一。中文 BM25 强可能部分来自这些默认设置。
- **doc dedup/近重复**：同一实体出现在 8 docs 时，单 gold 会误罚正确检索；需标所有相关 doc 或去重。
- **query 改写/扩展**：未考虑同义改写、低词面查询、口语查询；但改写必须作为独立系统比较，不能混入“检索修复”。
- **测试集污染/选择偏差**：手写查询是否看过 gold；模型预训练是否见过公开文档；B 阶段 LLM 生成查询不能把 gold keyword 塞进 query。
- **统计**：N=28，一条 query=3.57pp；dev 14 一条=7.14pp。要配对 bootstrap/McNemar，报告原始命中数，控制多重比较；不能只看百分比。

---

## 2) 优化顺序和 14/14 是否合理

**A0 必须先做，但 14/14 只能当“锁 test”的流程，不是统计设计。** 14 条 test 一条差 7.1pp，CI 极宽；A2 又要在 14 条 dev 上跑 chunk×模型×RRF×rerank 网格，几乎必然过拟合。  
更合理：
- 28 条全部先作为 **pilot/探索集**，用配对 per-query 差异、bootstrap CI、错误归因；不要急着把 14 条当最终 test 报结论。
- 若必须留 test，锁 14 条只做最后 sanity check，不用于选型；但最终结论必须等扩样。
- A1 先做“不改 chunk 的截断审计和 rerank 输入修复”；把“缩 chunk”移到 A2 单独做。
- A2 不要一次跑完整网格；先固定 2–3 个主假设，其他作为诊断。模型 zoo 放到截断和 chunk 修好之后。
- 停止条件“提升不超过 1 条且 CI 重叠就写未分辨”不成立：CI 重叠不是等价检验，样本小也很容易重叠；反之也可能有真实差异。应预设 practical margin + 非劣/等价检验，或直接报告“pilot 未分辨，需扩样”。N=14 时“1 条”是 7.1pp，不是小差异。
- B 扩样后 corpus 分布、BM25 统计、prevalence 都变，当前 28 条拆出的 test 不能直接当扩样后的最终 test；必须重新采样/标注并锁新 test。

---

## 3) 哪些实验值得做，哪些浪费；只能做 3 个选哪 3 个

**值得做：**
- A0 的 qrels/span/prevalence/随机基线/配对 CI；这是前提，不算实验。
- 用 embedding 和 reranker 的真实 tokenizer 做截断审计；对长 chunk 做分窗 rerank/query-aware truncation；报 recall@50 和 oracle 上限。
- 受控 chunk/overlap/标题/表格实验，且与 embedding max tokens 对齐；同时看 doc/chunk/evidence。
- 受控融合与 rerank：BM25+rerank、hybrid+rerank、加权 RRF、rerank depth 20/30/50；配对统计。
- 条件 reader：给定 gold evidence 的抽取率 vs 给定检索 evidence 的抽取率。

**浪费/过早：**
- 在 28 条上同时扫 bge-small/base、mmarco/bge-reranker、RRF 权重和大量 chunk 网格；多重比较+过拟合。
- 在截断没修前做模型 zoo。
- 现在就做生产延迟/并发/索引构建 benchmark。
- 小样本阶段做 LLM generator、引用准确率、拒答全链路。
- 把 extractive reader 当主要优化对象。

**如果只能做 3 个实验（A0 是前提，不占名额）：**
1. **截断与 rerank 输入修复实验**：固定 chunk，比较 head truncation、query-aware window、分窗聚合；按“含 >512 token gold chunk”子集看 rerank 差异；同时报 recall@50/oracle。
2. **chunk/overlap/embedding max tokens 受控实验**：3–4 个 token 长度（按真实 tokenizer），0/10–20% overlap，标题/表格保留策略；dense 和 BM25 分开看。
3. **融合与 rerank 受控比较**：BM25+rerank vs hybrid+rerank vs 加权 RRF；rerank depth 20/30/50；只看 dev，用配对 CI。不要同时上全部模型。

---

## 4) 检索指标和答案质量混在一起的地方

有，而且不少：
- `evidence@5` 是“关键词 substring 是否出现在 top5”，不是答案正确率；关键词 prevalence 高时会虚高，也会被标题/其他文档误命中。
- `doc_hit@5` 只说明 gold doc 是否进 top5，不说明证据 chunk/span 是否进 top5；BM25 doc 96.43% 但 evidence 78.57% 就是例子。
- `MRR@10` 是排序指标，不是答案质量，也不等于 evidence 排序质量。
- `hybrid+rerank evidence@5=89.29%` 不能叫 answer accuracy；没有 answer/citation qrels。
- `reader 35.71%` 不能叫 answer accuracy，也不能直接叫 reader 瓶颈；它是检索+抽取启发式的联合结果。必须报“检索给到 evidence 时 reader 的条件命中率”和 oracle evidence 上限。
- A3 说“reader 只作 extractive 下限”也不严谨：它是基线，不保证是所有方法的理论下限。
- B 阶段的 answer/citation/refusal accuracy 必须与检索 recall 分开评；引用要 span-level，拒答要单独 unanswerable 集。

---

## 5) 扩样阶段最小可行方案与数量

**最小可行不是只加数字，而是先定标注协议和采样框架。** 建议：
- **文档**：300–500 篇只在封闭领域/与当前 55 篇同分布时算最小可行；要按类型、长度、表格、重复文档分层，含硬负例；开放域或文档类型复杂则需更多。扩样后重建索引并重算 BM25 统计和 prevalence。
- **查询**：  
  - 100–150：只能做 pilot/错误归因，不能做确认性比较；  
  - 200–300：可做初步比较，报告配对 CI；  
  - 300–500+：才比较稳，尤其要分“词面重叠/改写/低词面/不可答”子组。  
  低于 100 条不要报“哪个系统更好”。
- **每条查询**：允许多个 gold doc、gold chunk、gold span；记录 query 类型、词面重叠、是否可答、来源；至少 2 人标注+仲裁，20% 复核。
- **查询构造**：至少 20–30% 低词面/改写查询，10–20% 不可答；不要用 gold keyword 生成 query；test 一次锁定，不能反复调参。
- **统计**：报原始命中数、配对 bootstrap CI、McNemar；随机/prevalence 基线；doc/chunk/evidence 分开；不要用“CI 重叠=无差异”。

**最小可行包可写成：300–500 篇分层文档 + 200 条分层查询 + 多 gold doc/chunk/span + 双人标注 + 锁定 test + 只比较 2 个最终系统。** 这比“55 篇 + 28 条拆 14/14 + 大网格”有意义得多。
