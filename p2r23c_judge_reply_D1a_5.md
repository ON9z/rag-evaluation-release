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
>   "jid": "L021",
>   "question": "SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？",
>   "gold_answer": "Chain-of-Thought通过把复杂的联合音频理解任务分解为更简单的推理步骤来改善LALMs表现；TCD则在推理阶段构造被时间模糊的慢路径视图，并将其下一词元logits与原视图对比后选择性更新候选logits，以缓解时间平滑偏差。二者的作用环节不同：前者分解任务推理，后者调整解码时的logit分布。",
>   "context": [],
>   "candidate_answer": "CoT 主要作用于推理生成环节：让 LALMs 先产生中间推理步骤再组织答案，提升多步音频推理与解释性；TCD 更偏解码/条件利用环节，通过对比或条件引导强化音频证据、抑制仅凭语言先验作答，从而减少音频幻觉。简言之，CoT 改“怎么推理”，TCD 改“解码时更依赖什么证据”。"
>  },
>  {
>   "jid": "L023",
>   "question": "AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？",
>   "gold_answer": "AME-TS先用轻量级regime预测器估计序列的可预测性、季节性、趋势和稀疏性等描述符，形成专家软结构先验以引导训练时的token级路由；稀疏MoE奖励模型则在二值偏好数据训练中直接鼓励稀疏路由与专家多样性。",
>   "context": [
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nand often unstable during downstream adaptation. We propose AME-TS, a structure-guided sparse time series foundation model that aligns expert routing with interpretable temporal structure. AME-TS first uses a lightweight regime predictor to estimate series-level descriptors, including forecastability, seasonality, trend, and sparsity, and maps them to a soft structural prior over experts. This series-level prior guides token-level routing during training, encouraging structure-aligned specializa",
>    "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nle preference components from binary data and combining them to model individual preferences. Nevertheless, these components often fail to capture coherent and disentangled patterns, limiting their interpretability and effectiveness for personalization. In this work, we propose a sparse Mixture-of-Experts (MoE) reward model that encourages sparse routing and expert diversity during training on binary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable r"
>   ],
>   "candidate_answer": "AME-TS先用轻量级regime predictor估计序列级描述符（可预测性、季节性、趋势、稀疏性），映射为专家上的软结构先验，再用该序列级先验在训练中引导token级路由，促使专家按时间结构对齐；稀疏MoE奖励模型则是在二元偏好数据训练中鼓励稀疏路由和专家多样性。"
>  },
>  {
>   "jid": "L028",
>   "question": "SFPF与HILL在生成越狱输入时所利用的信息有何不同？",
>   "gold_answer": "SFPF利用稀疏自编码器重建隐藏层表示，并按高激活特征进行聚类和定向扰动来生成对抗文本；HILL则通过关键概念、探索性转换、细化提问和可选假设性等概念组件，把恶意请求重构成类似学习式提问的查询，且该框架是确定性的、模型无关的。",
>   "context": [
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nkey concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, r",
>    "Layer-Wise Perturbations via Sparse Autoencoders for Adversarial Text Generation\nWith the rapid proliferation of Natural Language Processing (NLP), especially Large Language Models (LLMs), generating adversarial examples to jailbreak LLMs remains a key challenge for understanding model vulnerabilities and improving robustness. In this context, we propose a new black-box attack method that leverages the interpretability of large models. We introduce the Sparse Feature Perturbation Framework (SFPF), a novel approach for adversarial text generation that utilizes sparse autoenco",
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby priming the target model to generate harmful content. Across eight open-source and proprietary LLMs, RA consistently outperforms seven state-of-the-art jailbreak techniques, achieving higher attack success rates. To mitigate this threat, we construct and release a context-aware safety fine-tuning dataset, which significantly"
>   ],
>   "candidate_answer": "SFPF利用大模型的可解释性，借助稀疏自编码器对稀疏特征进行逐层扰动来生成对抗文本；HILL则利用LLMs的帮助性，围绕恶意查询的关键概念，采用探索式转换、细节导向询问及可选假设化等学习式结构来构造越狱提示。前者侧重模型内部的稀疏特征信息，后者侧重对查询概念的多步教学式重组。"
>  },
>  {
>   "jid": "L020",
>   "question": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",
>   "gold_answer": "ApolloPFN是时间感知的PFN，通过面向时间序列失效模式的合成数据生成和时间感知架构原生纳入外生协变量；面向多变量预测的TabPFN-TS框架则把多变量时间序列预测重铸为一系列可由表格基础模型零样本求解的标量回归问题。",
>   "context": [
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nkes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama) ignore exogenous covariates and make forecasts solely from the numerical time series history, thereby limiting their performance. In this paper, we develop ApolloPFN, a prior-data fitted network (PFN) that is time-aware (unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate fo",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\n(unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate forecasters). Our design introduces two major advances: (i) a synthetic data generation procedure tailored to resolve the failure modes that arise when tabular (non-temporal) PFNs are applied to time series; and (ii) time-aware architectural modifications that embed inductive biases needed to exploit the time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benc",
>    "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nthe time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benchmarks, such as M5 and electric price forecasting, that contain exogenous information.",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nmodels. We achieve this by recasting the multivariate time series forecasting problem as a series of scalar regression problems which can then be solved zero-shot by any tabular foundation model with regression capabilities. We present results of our method using the TabPFN-TS backbone and compare performance with the current state of the art tabular methods.",
>    "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nTabular foundation models, particularly Prior-data Fitted Networks like TabPFN have emerged as the leading contender in a myriad of tasks ranging from data imputation to label prediction on the tabular data format surpassing the historical successes of tree-based models. This has led to investigations on their applicability to forecasting time series data which can be formulated as a tabular problem. While recent work to this end has displayed positive results, most works have limited their trea"
>   ],
>   "candidate_answer": "ApolloPFN是时间感知的PFN，原生纳入外生协变量，并通过两项改动适配时间序列：一是针对表格型非时间PFN用于时间序列时的失效模式设计合成数据生成过程，二是加入时间感知架构修改以嵌入利用时间序列上下文所需的归纳偏置；TabPFN-TS则把多变量时间序列预测重铸为一系列标量回归问题，再用具备回归能力的表格基础模型进行零样本求解。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "L021",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "TCD通过构造时间模糊慢路径视图并与原视图下一词元logits对比，选择性更新候选logits以缓解时间平滑偏差"
    ],
    "reason": "两侧及推理/解码环节差异正确，但TCD机制被泛化，且“解释性”“减少音频幻觉”等无依据。"
  },
  {
    "jid": "L023",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖AME-TS以软结构先验引导token级路由，以及稀疏MoE训练中鼓励稀疏路由和专家多样性。"
  },
  {
    "jid": "L028",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分SFPF的稀疏特征逐层扰动与HILL的关键概念、探索转换等学习式重组路径。"
  },
  {
    "jid": "L020",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比ApolloPFN的时间感知合成数据与外生协变量适配，以及TabPFN-TS的标量回归重铸。"
  }
]
