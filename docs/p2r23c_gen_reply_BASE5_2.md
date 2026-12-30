# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ35",
>   "question": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",
>   "ref": [
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nkes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama) ignore exogenous covariates and make forecasts solely from the numerical time series history, thereby limiting their performance. In this paper, we develop ApolloPFN, a prior-data fitted network (PFN) that is time-aware (unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate fo",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nmodels. We achieve this by recasting the multivariate time series forecasting problem as a series of scalar regression problems which can then be solved zero-shot by any tabular foundation model with regression capabilities. We present results of our method using the TabPFN-TS backbone and compare performance with the current state of the art tabular methods.",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nthe time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benchmarks, such as M5 and electric price forecasting, that contain exogenous information.",
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nAME-TS: Anchored Mixture-of-Experts for Time Series Forecasting",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\n(unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate forecasters). Our design introduces two major advances: (i) a synthetic data generation procedure tailored to resolve the failure modes that arise when tabular (non-temporal) PFNs are applied to time series; and (ii) time-aware architectural modifications that embed inductive biases needed to exploit the time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benc"
>   ]
>  },
>  {
>   "pid": "HQ38",
>   "question": "GTM与MIRA在应对时间分辨率差异方面采用了何种不同机制？",
>   "ref": [
>    "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data\nries analysis for the first time, leading to a generative tasks agnostic pre-training strategy. To this end, we develop the General Time-series Model (GTM), a unified MTS foundation model that addresses the limitation of contemporary time series models, which often require token, pre-training, or model-level customizations for downstream tasks adaption. Fourth, extensive experiments show that GTM outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecas",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nEnhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nDespite significant advances in Multimodal Large Language Models (MLLMs), understanding complex temporal dynamics in videos remains a major challenge. Our experiments show that current Video Large Language Model (Video-LLM) architectures have critical limitations in temporal understanding, struggling with tasks that require detailed comprehension of action sequences and temporal progression. In this work, we propose a Video-LLM architecture that introduces stacked temporal attention modules dire",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nis work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in vision encoder, enabling the model to better capture the progression of actions and the relationships between frames before passing visual tokens to the LLM. Our results show that this approach significantly improves temporal reasoning and outperforms existing models in video question answering tasks, specifically in",
>    "From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations\npelines for enhanced photorealism and task-driven scene understanding. This survey examines how 3DGS is being adopted across SLAM, telepresence and teleoperation, robotic manipulation, and 3D content generation. Despite their differences, these domains share common goals: photorealistic rendering, meaningful 3D structure, and accurate downstream tasks. We organize the review around unified research questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical a"
>   ]
>  },
>  {
>   "pid": "HQ39",
>   "question": "J2攻击者与LogiBreak在突破LLM安全限制的策略上有何不同？",
>   "ref": [
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nDespite substantial advancements in aligning large language models (LLMs) with human values, current safety mechanisms remain susceptible to jailbreak attacks. We hypothesize that this vulnerability stems from distributional discrepancies between alignment-oriented prompts and malicious prompts. To investigate this, we introduce LogiBreak, a novel and universal black-box jailbreak method that leverages logical expression translation to circumvent LLM safety systems. By converting harmful natural",
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nrages logical expression translation to circumvent LLM safety systems. By converting harmful natural language prompts into formal logical expressions, LogiBreak exploits the distributional gap between alignment data and logic-based inputs, preserving the underlying semantic intent and readability while evading safety constraints. We evaluate LogiBreak on a multilingual jailbreak dataset spanning three languages, demonstrating its effectiveness across various evaluation settings and linguistic co",
>    "Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents\nions arrive in sessions apart from their verdicts, Tether's downstream unsafe publication rate rises to 9.4-22.1%, and a weak writer that misses edges loses safety in the same way.",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style",
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nhree languages, demonstrating its effectiveness across various evaluation settings and linguistic contexts."
>   ]
>  },
>  {
>   "pid": "HQ40",
>   "question": "Bastion与PASTree在控制树状候选验证成本方面采用了何种不同机制？",
>   "ref": [
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ncored tree-based speculative decoding framework that scores tree nodes with this approximate probability. On the system side, we find that higher acceptance lengths do not directly translate into speedup in production serving frameworks due to non-negligible tree verification overhead. PASTree therefore also optimizes the two key verification operations, attention and gated delta net, by exploiting the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets,",
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nisting tree-based approaches typically rely on fixed tree topologies or static verification budgets, even though the best budget depends on the local draft distribution, context length, target model, and hardware runtime. We propose a system-aware adaptive tree framework for block-diffusion speculative decoding. At each decoding cycle, our method builds a tree toward high-probability draft paths and selects the verification budget that maximizes an online speedup estimate. This estimate combines",
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nBlock-diffusion drafters have recently shown strong potential for speculative decoding by predicting multiple future-token distributions in a single forward pass. To exploit these parallel predictions, tree-based verification can check multiple plausible continuations instead of committing to a single greedy draft path, often increasing the number of accepted tokens per decoding cycle. However, existing tree-based approaches typically rely on fixed tree topologies or static verification budgets,",
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nnd selects the verification budget that maximizes an online speedup estimate. This estimate combines a drafter-based acceptance surrogate with an analytical verifier-latency model calibrated from observed runtimes. The framework requires no additional training of the drafter or target model and preserves the target model's decoding rule. Across target models, benchmarks, decoding temperatures, and GPU platforms, our method achieves up to a 6.93\\times wall-clock speedup over standard autoregressi",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ng the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets, and hardware platforms. In our main evaluation, it achieves 1.17x and 1.14x average speedup over the state-of-the-art chain- and tree-based baselines, respectively, by both improving acceptance length and reducing verification overhead with tree-aware kernels."
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ35",
    "answer": "TabPFN-TS将多变量时间序列预测重构成一系列标量回归问题，再用具备回归能力的表格基础模型（以TabPFN-TS为骨干）进行零样本预测，属于把时间序列适配为表格PFN的路径；ApolloPFN则构建时间感知的PFN，除了针对表格（非时间）PFN应用于时间序列的失效模式设计合成数据外，还通过时间感知架构修改嵌入利用时间序列上下文的归纳偏置，并原生纳入外生协变量，而TabPFN-TS的路径未体现时间感知架构改造或外生协变量原生建模。"
  },
  {
    "pid": "HQ38",
    "answer": "我无法确认GTM与MIRA在应对时间分辨率差异方面分别采用了何种机制，因此无法比较二者在该问题上的不同。"
  },
  {
    "pid": "HQ39",
    "answer": "我无法确认J2攻击者所采用的策略，因此无法完整比较；LogiBreak是将有害自然语言提示转换为形式逻辑表达式，利用对齐数据与逻辑输入之间的分布差异来保持语义意图并规避安全限制。"
  },
  {
    "pid": "HQ40",
    "answer": "PASTree侧重利用树拓扑直接优化验证阶段的关键操作（注意力和门控Delta Net）及树感知内核，以降低树验证开销；Bastion则面向块扩散起草器，在每个解码周期沿高概率起草路径建树，并依据在线速度估计自适应选择验证预算，该估计结合起草器接受率代理和由实测运行时间校准的验证器延迟模型。"
  }
]
