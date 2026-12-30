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
>   "jid": "L026",
>   "question": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",
>   "gold_answer": "ApolloPFN是时间感知的PFN，通过面向时间序列失效模式的合成数据生成和时间感知架构原生纳入外生协变量；面向多变量预测的TabPFN-TS框架则把多变量时间序列预测重铸为一系列可由表格基础模型零样本求解的标量回归问题。",
>   "context": [
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nkes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama) ignore exogenous covariates and make forecasts solely from the numerical time series history, thereby limiting their performance. In this paper, we develop ApolloPFN, a prior-data fitted network (PFN) that is time-aware (unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate fo",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nmodels. We achieve this by recasting the multivariate time series forecasting problem as a series of scalar regression problems which can then be solved zero-shot by any tabular foundation model with regression capabilities. We present results of our method using the TabPFN-TS backbone and compare performance with the current state of the art tabular methods.",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nthe time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benchmarks, such as M5 and electric price forecasting, that contain exogenous information.",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\n(unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate forecasters). Our design introduces two major advances: (i) a synthetic data generation procedure tailored to resolve the failure modes that arise when tabular (non-temporal) PFNs are applied to time series; and (ii) time-aware architectural modifications that embed inductive biases needed to exploit the time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benc",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nTabular foundation models, particularly Prior-data Fitted Networks like TabPFN have emerged as the leading contender in a myriad of tasks ranging from data imputation to label prediction on the tabular data format surpassing the historical successes of tree-based models. This has led to investigations on their applicability to forecasting time series data which can be formulated as a tabular problem. While recent work to this end has displayed positive results, most works have limited their trea"
>   ],
>   "candidate_answer": "ApolloPFN是时间感知的PFN，原生纳入外生协变量，并通过面向时间序列的合成数据生成和时间感知架构修改来嵌入时间序列归纳偏置；TabPFN-TS则把多变量时间序列预测重铸为一系列标量回归问题，利用具备回归能力的表格基础模型零样本求解，并以TabPFN-TS为骨干进行评估。"
>  },
>  {
>   "jid": "L004",
>   "question": "AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？",
>   "gold_answer": "AME-TS先用轻量级regime预测器估计序列的可预测性、季节性、趋势和稀疏性等描述符，形成专家软结构先验以引导训练时的token级路由；稀疏MoE奖励模型则在二值偏好数据训练中直接鼓励稀疏路由与专家多样性。",
>   "context": [],
>   "candidate_answer": "AME-TS 更强调用任务/领域先验或任务条件来引导专家分配，常表现为分任务、分阶段地确定或约束路由；稀疏 MoE 奖励模型则通常让 top-k 可学习门控在奖励建模损失下端到端学习路由，并辅以负载均衡或稀疏正则稳定专家使用。简言之，前者偏“先验/任务引导”，后者偏“数据与奖励信号端到端引导”。"
>  },
>  {
>   "jid": "L030",
>   "question": "SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？",
>   "gold_answer": "Chain-of-Thought通过把复杂的联合音频理解任务分解为更简单的推理步骤来改善LALMs表现；TCD则在推理阶段构造被时间模糊的慢路径视图，并将其下一词元logits与原视图对比后选择性更新候选logits，以缓解时间平滑偏差。二者的作用环节不同：前者分解任务推理，后者调整解码时的logit分布。",
>   "context": [
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\neech and non-speech audio, with both independent and joint understanding settings for speech, scene, and events. Furthermore, we demonstrate that some LALMs tend to underperform on certain tasks in a joint understanding setting. To address this issue, we introduce Chain-of-Thought, which effectively improves LALMs' joint audio understanding performance by decomposing complex tasks into simpler reasoning steps.",
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\nn both speech and non-speech components, and energy levels of these components can vary significantly across different scenarios. Moreover, most benchmarks do not consider the joint understanding of speech, scene, and events within the same audio clip. In this work, we introduce SSEU-Bench, the first versatile audio understanding benchmark that explicitly accounts for energy differences between speech and non-speech audio, with both independent and joint understanding settings for speech, scene,",
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\nRecently, Large Audio Language Models (LALMs) have progressed rapidly, demonstrating their strong efficacy in universal audio understanding through cross-modal integration. To evaluate LALMs' audio understanding performance, researchers have proposed different benchmarks. However, key aspects for real-world interactions are underexplored in existing benchmarks, i.e., audio signals typically contain both speech and non-speech components, and energy levels of these components can vary significantl",
>    "Temporal Contrastive Decoding: A Training-Free Method for Large Audio-Language Models\nindow and update scale, and a step-wise gate based on uncertainty and audio reliance activates the update only when needed. Experiments on MMAU and AIR-Bench show consistent improvements on strong unified LALMs. We further conduct ablations and an architectural applicability study to analyze the contributions of key components and how TCD behaves across large audio-language model designs.",
>    "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\nsoning steps."
>   ],
>   "candidate_answer": "Chain-of-Thought主要作用于联合音频理解的任务推理环节，通过把复杂任务分解为更简单的推理步骤来改善LALMs的联合音频理解；TCD是免训练的对比解码方法，作用于推理/解码环节，并依据不确定性和音频依赖设置逐步门控，只在需要时激活更新，从而提升强统一LALMs的表现。"
>  },
>  {
>   "jid": "L010",
>   "question": "SFPF与HILL在生成越狱输入时所利用的信息有何不同？",
>   "gold_answer": "SFPF利用稀疏自编码器重建隐藏层表示，并按高激活特征进行聚类和定向扰动来生成对抗文本；HILL则通过关键概念、探索性转换、细化提问和可选假设性等概念组件，把恶意请求重构成类似学习式提问的查询，且该框架是确定性的、模型无关的。",
>   "context": [
>    "Layer-Wise Perturbations via Sparse Autoencoders for Adversarial Text Generation\nWith the rapid proliferation of Natural Language Processing (NLP), especially Large Language Models (LLMs), generating adversarial examples to jailbreak LLMs remains a key challenge for understanding model vulnerabilities and improving robustness. In this context, we propose a new black-box attack method that leverages the interpretability of large models. We introduce the Sparse Feature Perturbation Framework (SFPF), a novel approach for adversarial text generation that utilizes sparse autoenco",
>    "Layer-Wise Perturbations via Sparse Autoencoders for Adversarial Text Generation\nion Framework (SFPF), a novel approach for adversarial text generation that utilizes sparse autoencoders to identify and manipulate critical features in text. After using the SAE model to reconstruct hidden layer representations, we perform feature clustering on the successfully attacked texts to identify features with higher activations. These highly activated features are then perturbed to generate new adversarial texts. This selective perturbation preserves the malicious intent while amplifyi",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nkey concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, r",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style"
>   ],
>   "candidate_answer": "SFPF利用稀疏自编码器识别和操纵文本中的关键特征：先重构隐藏层表示，再对成功攻击文本做特征聚类以找出高激活特征并扰动它们；HILL不利用模型内部隐藏层特征，而是采用模型无关的确定性重述框架，把恶意意图隐藏为学习式查询，依据关键概念、探索性转换、细节导向询问及可选假设性等概念组件构造越狱输入。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "L026",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧核心机制均准确覆盖，与参考答案等价。"
  },
  {
    "jid": "L004",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "AME-TS用轻量级regime预测器估计可预测性、季节性、趋势和稀疏性等描述符",
      "AME-TS据此形成专家软结构先验并引导训练时的token级路由",
      "稀疏MoE奖励模型在二值偏好数据训练中直接鼓励稀疏路由与专家多样性"
    ],
    "reason": "未命中两者具体机制，且添加任务先验、top-k门控、负载均衡等无依据说法。"
  },
  {
    "jid": "L030",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "TCD构造被时间模糊的慢路径视图",
      "TCD将慢路径下一词元logits与原视图对比并选择性更新候选logits",
      "TCD用于缓解时间平滑偏差"
    ],
    "reason": "CoT与TCD的作用环节区分正确，但遗漏TCD慢路径logits对比及时间平滑偏差机制。"
  },
  {
    "jid": "L010",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖SFPF的稀疏自编码器扰动与HILL的学习式重述组件及模型无关性。"
  }
]
