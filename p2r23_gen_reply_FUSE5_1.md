# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ32",
>   "question": "AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？",
>   "ref": [
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nwer parameters through sparse routing. We further show that AME-TS learns more interpretable routing geometry and substantially more stable expert specialization than standard MoE during fine-tuning on the M5 dataset. These results suggest that structure-aware routing is an effective and reliable way to realize the benefits of sparse expert models for time series forecasting.",
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nies-level prior guides token-level routing during training, encouraging structure-aligned specialization. On the GIFT-Eval benchmark, AME-TS delivers a strong accuracy-efficiency tradeoff across model scales: it substantially outperforms existing time series foundation models at small model scales and remains competitive with the strongest models at larger scales, while activating substantially fewer parameters through sparse routing. We further show that AME-TS learns more interpretable routing",
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nand often unstable during downstream adaptation. We propose AME-TS, a structure-guided sparse time series foundation model that aligns expert routing with interpretable temporal structure. AME-TS first uses a lightweight regime predictor to estimate series-level descriptors, including forecastability, seasonality, trend, and sparsity, and maps them to a soft structural prior over experts. This series-level prior guides token-level routing during training, encouraging structure-aligned specializa",
>    "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable routing patterns and specialized experts. It also improves test-time personalization, and post-adaptation shifts in expert weights provide a qualitative lens for analyzing how the model adapts to personalized preferences.",
>    "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nle preference components from binary data and combining them to model individual preferences. Nevertheless, these components often fail to capture coherent and disentangled patterns, limiting their interpretability and effectiveness for personalization. In this work, we propose a sparse Mixture-of-Experts (MoE) reward model that encourages sparse routing and expert diversity during training on binary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable r"
>   ]
>  },
>  {
>   "pid": "HQ33",
>   "question": "SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？",
>   "ref": [
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\neech and non-speech audio, with both independent and joint understanding settings for speech, scene, and events. Furthermore, we demonstrate that some LALMs tend to underperform on certain tasks in a joint understanding setting. To address this issue, we introduce Chain-of-Thought, which effectively improves LALMs' joint audio understanding performance by decomposing complex tasks into simpler reasoning steps.",
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\nRecently, Large Audio Language Models (LALMs) have progressed rapidly, demonstrating their strong efficacy in universal audio understanding through cross-modal integration. To evaluate LALMs' audio understanding performance, researchers have proposed different benchmarks. However, key aspects for real-world interactions are underexplored in existing benchmarks, i.e., audio signals typically contain both speech and non-speech components, and energy levels of these components can vary significantl",
>    "Temporal Contrastive Decoding: A Training-Free Method for Large Audio-Language Models\nLarge audio-language models (LALMs) generalize across speech, sound, and music, but unified decoders can exhibit a \\emph{temporal smoothing bias}: transient acoustic cues may be underutilized in favor of temporally smooth context that is better supported by language priors, leading to less specific audio-grounded outputs. We propose \\emph{Temporal Contrastive Decoding} (TCD), a training-free decoding method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporal",
>    "Temporal Contrastive Decoding: A Training-Free Method for Large Audio-Language Models\nindow and update scale, and a step-wise gate based on uncertainty and audio reliance activates the update only when needed. Experiments on MMAU and AIR-Bench show consistent improvements on strong unified LALMs. We further conduct ablations and an architectural applicability study to analyze the contributions of key components and how TCD behaves across large audio-language model designs.",
>    "Exploring Fine-Tuning of Large Audio Language Models for Spoken Language Understanding under Limited Speech Data\nLarge Audio Language Models (LALMs) have emerged as powerful tools for speech-related tasks but remain underexplored for fine-tuning, especially with limited speech data. To bridge this gap, we systematically examine how different fine-tuning schemes including text-only, direct mixing, and curriculum learning affect spoken language understanding (SLU), focusing on scenarios where text-label pairs are abundant while paired speech-label data are limited. Results show that LALMs already achieve com"
>   ]
>  },
>  {
>   "pid": "HQ34",
>   "question": "SFPF与HILL在生成越狱输入时所利用的信息有何不同？",
>   "ref": [
>    "Layer-Wise Perturbations via Sparse Autoencoders for Adversarial Text Generation\nWith the rapid proliferation of Natural Language Processing (NLP), especially Large Language Models (LLMs), generating adversarial examples to jailbreak LLMs remains a key challenge for understanding model vulnerabilities and improving robustness. In this context, we propose a new black-box attack method that leverages the interpretability of large models. We introduce the Sparse Feature Perturbation Framework (SFPF), a novel approach for adversarial text generation that utilizes sparse autoenco",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nkey concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, r",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nencoding harmful textual semantics directly into visual inputs. However, in these approaches, the visual modality primarily serves as a trigger for unsafe behavior, often exhibiting semantic ambiguity and lacking grounding in realistic scenarios. In this work, we define a novel setting: vision-centric jailbreak, where visual information serves as a necessary component in constructing a complete and realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) At"
>   ]
>  },
>  {
>   "pid": "HQ35",
>   "question": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",
>   "ref": [
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nkes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama) ignore exogenous covariates and make forecasts solely from the numerical time series history, thereby limiting their performance. In this paper, we develop ApolloPFN, a prior-data fitted network (PFN) that is time-aware (unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate fo",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nmodels. We achieve this by recasting the multivariate time series forecasting problem as a series of scalar regression problems which can then be solved zero-shot by any tabular foundation model with regression capabilities. We present results of our method using the TabPFN-TS backbone and compare performance with the current state of the art tabular methods.",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nthe time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benchmarks, such as M5 and electric price forecasting, that contain exogenous information.",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\n(unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate forecasters). Our design introduces two major advances: (i) a synthetic data generation procedure tailored to resolve the failure modes that arise when tabular (non-temporal) PFNs are applied to time series; and (ii) time-aware architectural modifications that embed inductive biases needed to exploit the time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benc",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nTabular foundation models, particularly Prior-data Fitted Networks like TabPFN have emerged as the leading contender in a myriad of tasks ranging from data imputation to label prediction on the tabular data format surpassing the historical successes of tree-based models. This has led to investigations on their applicability to forecasting time series data which can be formulated as a tabular problem. While recent work to this end has displayed positive results, most works have limited their trea"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ32","answer":"AME-TS在训练中先由轻量级状态预测器估计序列级描述符（可预测性、季节性、趋势、稀疏性），形成专家上的软结构先验，再用该序列级先验引导token级路由，促使专家按时间结构专门化；稀疏MoE奖励模型则是在二元偏好数据训练中鼓励稀疏路由与专家多样性，从而学到可解释的路由模式和专门化专家，参考信息未描述其使用序列级结构先验来引导路由。"},
  {"pid":"HQ33","answer":"Chain-of-Thought主要作用于任务推理环节：针对联合音频理解中模型表现不足，把复杂任务分解为更简单的推理步骤，以提升联合音频理解；TCD作用于推理阶段的解码环节，是一种免训练的解码方法，通过缓解时间平滑偏置、在需要时利用不确定性及对音频依赖的门控进行更新，使模型更利用瞬态声学线索，而非依赖平滑上下文。"},
  {"pid":"HQ34","answer":"SFPF利用大模型的可解释性，具体通过稀疏自编码器相关特征进行扰动来生成对抗文本；HILL则不依赖这种模型内部可解释特征，而是利用LLM的助人倾向，以模型无关的“学习式”查询重构框架（关键概念、探索性转换、细节追问及可选假设化）隐藏恶意意图来构造越狱输入。"},
  {"pid":"HQ35","answer":"ApolloPFN采用时间感知PFN设计，原生纳入外生协变量，并通过面向时间序列的合成数据生成来缓解把表格PFN直接用于时间序列时的失效模式，同时加入时间感知架构修改以嵌入利用时间上下文的归纳偏置；TabPFN-TS则把多变量时间序列预测重构成一系列可由表格基础模型零样本求解的标量回归问题，并以TabPFN-TS为骨干解决这些表格回归问题，参考信息未描述其采用ApolloPFN式的时间感知架构或原生外生协变量机制。"}
]
