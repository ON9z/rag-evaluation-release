# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
> 判分标准（三档）：
> - score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含有 given context 支持且不与 gold_answer 矛盾的额外细节；没有实质性编造或矛盾。
> - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；没有实质性矛盾。
> - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
> 判定细则：
> - hallucinated_or_unsupported：仅当包含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；given context 支持的细节即使 gold_answer 未提及也不计为幻觉；同义改写或合理概括不算。
> - 若 candidate 的细节被 given context 支持但不见于或不同于 gold_answer，不记为 hallucination；score 以核心结论是否与 gold_answer 等价为主，并在 reason 注明该冲突。
> - missing_key_points：只列 gold_answer 中缺失的关键点，不列 gold_answer 之外的细节。
> - D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold_answer/context 对照。
> 若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：按上述细则判定；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "L036",
>   "question": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",
>   "gold_answer": "ApolloPFN是时间感知的PFN，通过面向时间序列失效模式的合成数据生成和时间感知架构原生纳入外生协变量；面向多变量预测的TabPFN-TS框架则把多变量时间序列预测重铸为一系列可由表格基础模型零样本求解的标量回归问题。",
>   "context": [
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nkes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama) ignore exogenous covariates and make forecasts solely from the numerical time series history, thereby limiting their performance. In this paper, we develop ApolloPFN, a prior-data fitted network (PFN) that is time-aware (unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate fo",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nmodels. We achieve this by recasting the multivariate time series forecasting problem as a series of scalar regression problems which can then be solved zero-shot by any tabular foundation model with regression capabilities. We present results of our method using the TabPFN-TS backbone and compare performance with the current state of the art tabular methods."
>   ],
>   "candidate_answer": "ApolloPFN是时间感知的PFN，并原生纳入外生协变量；TabPFN-TS则把多变量时间序列预测重铸为一系列标量回归问题，交给具备回归能力的表格基础模型（以TabPFN-TS为骨干）零样本求解。区别在于ApolloPFN直接构建时间感知且含外生变量的PFN，TabPFN-TS通过问题重铸为标量回归来适配表格PFN。"
>  },
>  {
>   "jid": "L016",
>   "question": "SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？",
>   "gold_answer": "Chain-of-Thought通过把复杂的联合音频理解任务分解为更简单的推理步骤来改善LALMs表现；TCD则在推理阶段构造被时间模糊的慢路径视图，并将其下一词元logits与原视图对比后选择性更新候选logits，以缓解时间平滑偏差。二者的作用环节不同：前者分解任务推理，后者调整解码时的logit分布。",
>   "context": [
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\neech and non-speech audio, with both independent and joint understanding settings for speech, scene, and events. Furthermore, we demonstrate that some LALMs tend to underperform on certain tasks in a joint understanding setting. To address this issue, we introduce Chain-of-Thought, which effectively improves LALMs' joint audio understanding performance by decomposing complex tasks into simpler reasoning steps.",
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\nRecently, Large Audio Language Models (LALMs) have progressed rapidly, demonstrating their strong efficacy in universal audio understanding through cross-modal integration. To evaluate LALMs' audio understanding performance, researchers have proposed different benchmarks. However, key aspects for real-world interactions are underexplored in existing benchmarks, i.e., audio signals typically contain both speech and non-speech components, and energy levels of these components can vary significantl",
>    "Temporal Contrastive Decoding: A Training-Free Method for Large Audio-Language Models\nLarge audio-language models (LALMs) generalize across speech, sound, and music, but unified decoders can exhibit a \\emph{temporal smoothing bias}: transient acoustic cues may be underutilized in favor of temporally smooth context that is better supported by language priors, leading to less specific audio-grounded outputs. We propose \\emph{Temporal Contrastive Decoding} (TCD), a training-free decoding method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporal",
>    "Exploring Fine-Tuning of Large Audio Language Models for Spoken Language Understanding under Limited Speech Data\nLarge Audio Language Models (LALMs) have emerged as powerful tools for speech-related tasks but remain underexplored for fine-tuning, especially with limited speech data. To bridge this gap, we systematically examine how different fine-tuning schemes including text-only, direct mixing, and curriculum learning affect spoken language understanding (SLU), focusing on scenarios where text-label pairs are abundant while paired speech-label data are limited. Results show that LALMs already achieve com",
>    "Audio Interaction Model\nAudio is an inherently interactive modality, yet today's Large Audio Language Models (LALMs) are offline, and streaming audio models each handle only a single task such as streaming ASR or voice chatting. It is time to unify them into one online LALM: a model that, through an always-on perceive-decide-respond loop, listens to sound, environment, and instructions in real time and reacts on the fly. We formalize this regime as the Audio Interaction Model, and realize it with Audio-Interaction, a u"
>   ],
>   "candidate_answer": "Chain-of-Thought针对联合音频理解中部分任务表现下降的问题，通过把复杂任务分解为更简单的推理步骤来提升联合音频理解；TCD是一种无需训练的推理时解码方法，通过时间对比解码缓解时间平滑偏差，使瞬态声学线索得到更充分利用。两者分别作用于任务推理分解环节与推理时解码环节。"
>  },
>  {
>   "jid": "L008",
>   "question": "SFPF与HILL在生成越狱输入时所利用的信息有何不同？",
>   "gold_answer": "SFPF利用稀疏自编码器重建隐藏层表示，并按高激活特征进行聚类和定向扰动来生成对抗文本；HILL则通过关键概念、探索性转换、细化提问和可选假设性等概念组件，把恶意请求重构成类似学习式提问的查询，且该框架是确定性的、模型无关的。",
>   "context": [
>    "Layer-Wise Perturbations via Sparse Autoencoders for Adversarial Text Generation\nWith the rapid proliferation of Natural Language Processing (NLP), especially Large Language Models (LLMs), generating adversarial examples to jailbreak LLMs remains a key challenge for understanding model vulnerabilities and improving robustness. In this context, we propose a new black-box attack method that leverages the interpretability of large models. We introduce the Sparse Feature Perturbation Framework (SFPF), a novel approach for adversarial text generation that utilizes sparse autoenco",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nkey concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, r",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nencoding harmful textual semantics directly into visual inputs. However, in these approaches, the visual modality primarily serves as a trigger for unsafe behavior, often exhibiting semantic ambiguity and lacking grounding in realistic scenarios. In this work, we define a novel setting: vision-centric jailbreak, where visual information serves as a necessary component in constructing a complete and realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) At"
>   ],
>   "candidate_answer": "SFPF利用模型可解释性，具体借助稀疏自编码器所揭示的特征来生成对抗文本；HILL不依赖这类模型内部可解释特征，而是采用确定性的、模型无关的学习风格查询重构，把恶意意图隐藏在类似普通教育提问中，并由关键概念、探索性转换、细节询问及可选假设等组件构成。"
>  },
>  {
>   "jid": "L034",
>   "question": "AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？",
>   "gold_answer": "AME-TS先用轻量级regime预测器估计序列的可预测性、季节性、趋势和稀疏性等描述符，形成专家软结构先验以引导训练时的token级路由；稀疏MoE奖励模型则在二值偏好数据训练中直接鼓励稀疏路由与专家多样性。",
>   "context": [
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nies-level prior guides token-level routing during training, encouraging structure-aligned specialization. On the GIFT-Eval benchmark, AME-TS delivers a strong accuracy-efficiency tradeoff across model scales: it substantially outperforms existing time series foundation models at small model scales and remains competitive with the strongest models at larger scales, while activating substantially fewer parameters through sparse routing. We further show that AME-TS learns more interpretable routing",
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nwer parameters through sparse routing. We further show that AME-TS learns more interpretable routing geometry and substantially more stable expert specialization than standard MoE during fine-tuning on the M5 dataset. These results suggest that structure-aware routing is an effective and reliable way to realize the benefits of sparse expert models for time series forecasting.",
>    "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable routing patterns and specialized experts. It also improves test-time personalization, and post-adaptation shifts in expert weights provide a qualitative lens for analyzing how the model adapts to personalized preferences.",
>    "Dense Backpropagation Improves Training for Sparse Mixture-of-Experts\nhile continuing to sparsely activate its parameters. Our method, which we refer to as Default MoE, substitutes missing expert activations with default outputs consisting of an exponential moving average of expert outputs previously seen over the course of training. This allows the router to receive signals from every expert for each token, leading to significant improvements in training performance. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring sign",
>    "Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad"
>   ],
>   "candidate_answer": "AME-TS在训练中明确用序列级先验引导token级路由，以促进结构对齐的专家专门化；对于稀疏MoE奖励模型，所给内容只说明其能学习可解释的路由模式和专门化专家，并借专家权重变化分析个性化偏好适应，未说明是否或如何用先验引导路由训练，因此无法确认其训练引导方式与AME-TS的具体差异。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "L036",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "同时覆盖ApolloPFN原生时间感知与协变量、TabPFN-TS重铸为标量回归，并正确比较适配路径。"
  },
  {
    "jid": "L016",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖CoT任务推理分解与TCD推理时解码，作用环节差异正确。"
  },
  {
    "jid": "L008",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖SFPF借助稀疏自编码器特征与HILL模型无关学习式查询重构，信息利用差异正确。"
  },
  {
    "jid": "L034",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "AME-TS用轻量级regime预测器估计可预测性、季节性、趋势和稀疏性等描述符，形成专家软结构先验",
      "稀疏MoE奖励模型在二值偏好数据训练中直接鼓励稀疏路由与专家多样性"
    ],
    "reason": "仅说明AME-TS用序列级先验引导路由，未给出稀疏MoE奖励模型的训练引导方式，未完成比较。"
  }
]
