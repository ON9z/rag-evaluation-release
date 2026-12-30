# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两篇**同一研究主题**的相关论文摘要全文（文本1、文本2）。请为每条写**一个自然、自包含的简体中文问题**，必须同时依赖两篇摘要中的具体事实才能完整回答。
> 
> 严格规则：
> 1) 只依据给出的两篇摘要，不引入外部知识。
> 2) 问题必须是**一个单一的自然问句**：只能有一个问号、问一件事；禁止写成两个独立问题用“并/另外/此外/以及/同时/and”等机械并列，禁止两个子问拼在一起，禁止逐条罗列两篇各自的问题。
> 3) 问题要真正同时需要两篇摘要的事实（比较、综合、条件关联或共同推断）；若某条两篇主题仍无法自然联合，设 usable=false 并在 note 说明，不要硬造。
> 4) 问题不得出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/论文/摘要/原文等指代。
> 5) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写、补标点或跨多句拼凑；必须来自摘要主要事实。
> 6) 问题不要整段包含 quote；用自然语言重述，必要数字/实体可保留；与任一原文连续重合尽量不超过 15 字符。
> 7) 只输出一个 ```json 代码块，数组含本批对象：{"pid":"PP22","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}。不要输出任何解释、审阅或代码块外文字。
> 
> 下面是本批源文本：
> 
> ===== PP22 =====
> [文本1]
> Towards Graph Foundation Models: Training on Knowledge Graphs Enables Transferability to General Graphs
> 
> Inspired by the success of large language models, there is a trend toward developing graph foundation models to conduct diverse downstream tasks in various domains. However, current models often require extra fine-tuning to apply their learned structural and semantic representations to new graphs, which limits their versatility. Recent breakthroughs in zero-shot inductive reasoning on knowledge graphs (KGs), offer us a new perspective on extending KG reasoning to general graph applications. In this paper, we introduce SCR, a unified graph reasoning framework designed to train on knowledge graphs and effectively generalize across a wide range of graph tasks and domains. We begin by designing the task-specific KG structures to establish a unified topology for different task formats. Then we propose semantic-conditioned message passing, a novel mechanism addressing the inherent semantic isolation in traditional KG reasoning, by jointly modeling structural and semantic invariance patterns in graph representations. To demonstrate the effectiveness, we evaluate the inductive reasoning capability of SCR using 38 diverse graph datasets, covering node-level, link-level, and graph-level tasks across multiple domains. Our results show substantial performance gains over existing foundation models and supervised baselines, highlighting the efficacy and adaptability of our approach.
> [文本2]
> KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings
> 
> Machine learning in healthcare requires effective representation of structured medical codes, but current methods face a trade off: knowledge graph based approaches capture formal relationships but miss real world patterns, while data driven methods learn empirical associations but often overlook structured knowledge in medical terminologies. We present KEEP (Knowledge preserving and Empirically refined Embedding Process), an efficient framework that bridges this gap by combining knowledge graph embeddings with adaptive learning from clinical data. KEEP first generates embeddings from knowledge graphs, then employs regularized training on patient records to adaptively integrate empirical patterns while preserving ontological relationships. Importantly, KEEP produces final embeddings without task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures. Evaluations on structured EHR from UK Biobank and MIMIC IV demonstrate that KEEP outperforms both traditional and Language Model based approaches in capturing semantic relationships and predicting clinical outcomes. Moreover, KEEP's minimal computational requirements make it particularly suitable for resource constrained environments.
> 
> ===== PP23 =====
> [文本1]
> Optimal Transport-Guided Safety in Temporal Difference Reinforcement Learning
> 
> The primary goal of reinforcement learning is to develop decision-making policies that prioritize optimal performance, frequently without considering safety. In contrast, safe reinforcement learning seeks to reduce or avoid unsafe behavior. This paper views safety as taking actions with more predictable consequences under environment stochasticity and introduces a temporal difference algorithm that uses optimal transport theory to quantify the uncertainty associated with actions. By integrating this uncertainty score into the decision-making objective, the agent is encouraged to favor actions with more predictable outcomes. We theoretically prove that our algorithm leads to a reduction in the probability of visiting unsafe states. We evaluate the proposed algorithm on several case studies in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \href{this https URL}{this https URL}.
> [文本2]
> Unifying Model Predictive Path Integral Control, Reinforcement Learning, and Diffusion Models for Optimal Control and Planning
> 
> Model Predictive Path Integral (MPPI) control, Reinforcement Learning (RL), and Diffusion Models have each demonstrated strong performance in trajectory optimization, decision-making, and motion planning. However, these approaches have traditionally been treated as distinct methodologies with separate optimization frameworks. In this work, we establish a unified perspective that connects MPPI, RL, and Diffusion Models through gradient-based optimization on the Gibbs measure. We first show that MPPI can be interpreted as performing gradient ascent on a smoothed energy function. We then demonstrate that Policy Gradient methods reduce to MPPI by applying an exponential transformation to the objective function. Additionally, we establish that the reverse sampling process in diffusion models follows the same update rule as MPPI.
> 
> ===== PP24 =====
> [文本1]
> TANQ: An open domain dataset of table answered questions
> 
> Language models, potentially augmented with tool usage such as retrieval are becoming the go-to means of answering questions. Understanding and answering questions in real-world settings often requires retrieving information from different sources, processing and aggregating data to extract insights, and presenting complex findings in form of structured artifacts such as novel tables, charts, or infographics. In this paper, we introduce TANQ, the first open domain question answering dataset where the answers require building tables from information across multiple sources. We release the full source attribution for every cell in the resulting table and benchmark state-of-the-art language models in open, oracle, and closed book setups. Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead.
> [文本2]
> Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering
> 
> Evaluating answers from state-of-the-art large language models (LLMs) is challenging: lexical metrics miss semantic nuances, whereas "LLM-as-Judge" scoring is computationally expensive. We re-evaluate a lightweight alternative -- off-the-shelf Natural Language Inference (NLI) scoring augmented by a simple lexical-match flag and find that this decades-old technique matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters. To test human alignment of these metrics rigorously, we introduce DIVER-QA, a new 3000-sample human-annotated benchmark spanning five QA datasets and five candidate LLMs. Our results highlight that inexpensive NLI-based evaluation remains competitive and offer DIVER-QA as an open resource for future metric research.

---

## 顾问答复

```json
[{"pid":"PP22","usable":true,"query":"SCR与KEEP如何使知识图谱所承载的信息减少对新图场景或多种下游应用的额外适配？","answer":"SCR构建统一图推理框架，以任务特定的知识图谱结构形成统一拓扑，并借助语义条件消息传递联合建模结构与语义不变模式，从而推广到广泛的图任务和领域；KEEP则先由知识图谱生成嵌入，再通过患者记录上的正则化训练自适应融入经验模式并保留本体关系，其最终嵌入不需要任务特定辅助训练或端到端训练，可支持多个下游应用和模型架构。","quote1":"train on knowledge graphs and effectively generalize across a wide range of graph tasks and domains.","quote2":"without task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures.","quote2":"without task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures"}]```
