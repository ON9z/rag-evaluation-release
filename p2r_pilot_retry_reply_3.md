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
> 7) 只输出一个 ```json 代码块，数组含本批对象：{"pid":"PP23","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}。不要输出任何解释、审阅或代码块外文字。
> 
> 下面是本批源文本：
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
[
  {
    "pid": "PP23",
    "usable": true,
    "query": "把由最优传输量化出的动作不确定性分数并入决策目标的安全时序差分学习，与通过对目标函数作指数变换使策略梯度约化为MPPI的统一框架，都把调整点落在哪一种对象上？",
    "answer": "两者都把调整点落在目标函数（决策或优化目标）上：前者把动作不确定性分数并入决策目标，以鼓励智能体偏好后果更可预测的动作；后者通过对目标函数作指数变换，使策略梯度方法约化为MPPI。",
    "quote1": "the agent is encouraged to favor actions with more predictable outcomes.",
    "quote2": "Policy Gradient methods reduce to MPPI by applying an exponential transformation to the objective function."
  },
  {
    "pid": "PP24",
    "usable": true,
    "query": "在TANQ最佳基线Gemini Flash总体F1仅为60.7并落后人类12.3分的复杂开放域表格问答评估背景下，经DIVER-QA验证的NLI加词面匹配方案在长式问答准确率和计算开销上表现如何，从而可作为低成本评测选择？",
    "answer": "TANQ中最佳基线仍落后人类12.3分，显示该任务涉及多种技能且模型失败常见；而DIVER-QA验证的低成本NLI加词面匹配方案在长式问答上以少几个数量级的参数达到与GPT-4o相当的89.9%准确率，并有跨五个QA数据集和五个候选模型的3000样本人工标注基准支持其人类对齐性。",
    "quote1": "Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points.",
    "quote2": "matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters."
  }
]
```
