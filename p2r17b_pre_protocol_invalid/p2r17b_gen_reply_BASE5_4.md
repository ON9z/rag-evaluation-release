# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果信息不足以完整回答，用自然的表述说明不确定（例如“我无法确认…”），不要提及作答依据、材料、检索、系统提示或编号。
> 3) 若未提供 passages：依据你已有的知识尽力作答，同样用自然表述，不要提及是否提供了材料或检索。
> 4) 不要提及“检索/passages 编号/系统提示/材料/模型”；不要输出无关内容。
> 5) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ20",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "passages": [
>    "[1] From Memorization to Reasoning in the Spectrum of Loss Curvature\nWe characterize how memorization is represented in transformer models and show that it can be disentangled in the weights of both language models (LMs) and vision transformers (ViTs) using a decomposition based on the loss landscape curvature. This insight is based on prior theoretical and empirical work showing that the curvature for memorized training points is much sharper than non memorized, meaning ordering weight components from high to low curvature can reveal a distinction without explic",
>    "[2] From Memorization to Reasoning in the Spectrum of Loss Curvature\neaning ordering weight components from high to low curvature can reveal a distinction without explicit labels. This motivates a weight editing procedure that suppresses far more recitation of untargeted memorized data more effectively than a recent unlearning method (BalancedSubnet), while maintaining lower perplexity. Since the basis of curvature has a natural interpretation for shared structure in model weights, we analyze the editing procedure extensively on its effect on downstream tasks in",
>    "[3] From Memorization to Reasoning in the Spectrum of Loss Curvature\nin model weights, we analyze the editing procedure extensively on its effect on downstream tasks in LMs, and find that fact retrieval and arithmetic are specifically and consistently negatively affected, even though open book fact retrieval and general logical reasoning is conserved. We posit these tasks rely heavily on specialized directions in weight space rather than general purpose mechanisms, regardless of whether those individual datapoints are memorized. We support this by showing a corre",
>    "[4] From Memorization to Reasoning in the Spectrum of Loss Curvature\nFrom Memorization to Reasoning in the Spectrum of Loss Curvature",
>    "[5] Which Weights Should Change, and by How Much? Machine Unlearning with Language Agents\networks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned association and controlling how strongly it is expressed pose distinct challenges for language agents operating in weight space."
>   ]
>  },
>  {
>   "pid": "HQ22",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "passages": [
>    "[1] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "[2] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nHAM: Hierarchical Adapter Merging for Scalable Continual Learning",
>    "[3] Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "[4] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nrgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT) methods, such as LoRA, enable efficient adaptation to new knowledge. However, they still face challenges in scaling to dynamic learning scenarios and long sequences of tasks, as maintaining one adapter per task introduces complexity and increases the potential for interference. In this paper, we introduce Hierarchical",
>    "[5] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nt methods, particularly as the number of tasks increases."
>   ]
>  },
>  {
>   "pid": "HQ24",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "passages": [
>    "[1] Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\ntivation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then introduce Supra, a hybrid adapter that combines this sparse update with LoRA while preserving a matched trainable-parameter budget through a simple budget-splitting rule. In single-seed Math17K arithmetic experiments on Llama-3.2-1B and Meta-Llama-3-8B, the best Super/Supra variants achieve the highest average accuracy among the tested schedule-selected adapter configurations. We also include a PaFi-st",
>    "[2] An Overview of Low-Rank Structures in the Training and Adaptation of Large Models\nide a foundation for understanding the success of techniques such as Low-Rank Adaptation (LoRA) in fine-tuning, inspire new parameter-efficient low-rank training strategies, and explain the effectiveness of masked training approaches like dropout and masked self-supervised learning.",
>    "[3] Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth\nQLoRA effectively combines low-bit quantization and LoRA to achieve memory-friendly fine-tuning for large language models (LLM). Recently, methods based on SVD for continuous update iterations to initialize LoRA matrices to accommodate quantization errors have generally failed to consistently improve performance. Dynamic mixed precision is a natural idea for continuously improving the fine-tuning performance of quantized models, but previous methods often optimize low-rank subspaces or quantizat",
>    "[4] Efficient Ensemble for Fine-tuning Language Models on Multiple Datasets\nThis paper develops an ensemble method for fine-tuning a language model to multiple datasets. Existing methods, such as quantized LoRA (QLoRA), are efficient when adapting to a single dataset. When training on multiple datasets of different tasks, a common setup in practice, it remains unclear how to design an efficient adaptation for fine-tuning language models. We propose to use an ensemble of multiple smaller adapters instead of a single adapter per task. We design an efficient algorithm that",
>    "[5] Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nLarge language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signals originally developed for pruning can be reused to choose where a model should adapt. We propose Super, a sparse parameter-efficient fine-tuning (PEFT) method that fixes a small trainable support using a Wanda-style activation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then intro"
>   ]
>  },
>  {
>   "pid": "HQ25",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "passages": [
>    "[1] X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nX-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates",
>    "[2] X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\no find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger single-turn probes and underscore the importance of threshold calibration and cross-model evaluation. Code, configurations, and artifacts are available at this https URL.",
>    "[3] X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nMulti-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming Evolutionary M2S, an automated framework that discovers and optimizes M2S templates through language-model-guided evolution. The system pairs smart sampling from 12 sources with an LLM-as-judge inspired by StrongREJECT and records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to",
>    "[4] MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nponses. In extensive experiments on the selected datasets with six mainstream MLLMs, MIRAGE achieves state-of-the-art performance, improving attack success rates by up to 17.5% over the best baselines. Moreover, we demonstrate that role immersion and structured semantic reconstruction can activate inherent model biases, facilitating the model's spontaneous violation of ethical safeguards. These results highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgen",
>    "[5] MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult"
>   ]
>  },
>  {
>   "pid": "HQ26",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "passages": [
>    "[1] Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nTraining-free Uncertainty Guidance for Complex Visual Tasks with MLLMs",
>    "[2] Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nMultimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long videos. Existing methods typically rely on complex, task-specific fine-tuning, which reduces generalizability and increases system complexity. In this work, we propose an effective, training-free framework that uses an MLLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty dec",
>    "[3] Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "[4] Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLong Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performance competitive with specialized, fine-tuned systems. Our results demonstrate that leveraging intrinsic uncertainty is a powerful strategy for improving fine-grained multimodal performance.",
>    "[5] Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\n. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, they test whether models encode basic video signals, combine evidence across frames, and preserve visual evidence against user assertions, language cues, and learned event expectations. Across 12 VidLMs we find systematic failures along both pathways, with most models falling below chance on the binary and six-way probes"
>   ]
>  },
>  {
>   "pid": "HQ27",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "passages": [
>    "[1] LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nward, a novel reward system that guides model training by enforcing step-level logical correctness with a theorem prover. We further introduce Autoformalization with Soft Unification, which reduces natural language ambiguity and improves formalization quality, enabling more effective use of the theorem prover. An 8B model trained on data constructed with LogicReward surpasses GPT-4o and o4-mini by 11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training proce",
>    "[2] LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\n11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training procedures. Further analysis shows that LogicReward enhances reasoning faithfulness, improves generalizability to unseen tasks such as math and commonsense reasoning, and provides a reliable reward signal even without ground-truth labels. We will release all data and code at this https URL.",
>    "[3] Faithful and Robust LLM-Driven Theorem Proving for NLI Explanations\ntions, a process that introduces the risk of semantic information loss and unfaithful interpretation, an issue compounded by LLMs' challenges in capturing critical logical structures with sufficient precision. Moreover, LLMs are still limited in their capacity for rigorous and robust proof construction within formal verification frameworks. To mitigate issues related to faithfulness and robustness, this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) ef",
>    "[4] Large Language Models as Formalizers on Constraint Satisfaction Problems\nAn emerging line of recent work advocates for using large language models (LLMs) as formalizers instead of as end-to-end solvers for various types of problems. Instead of generating the solution, the LLM generates a formal program that derives a solution via an external solver. We thoroughly investigate the formalization capability of LLMs on real-life constraint satisfaction problems. On 4 domains, we systematically evaluate 6 LLMs, including 4 large reasoning models with inference-time scaling",
>    "[5] LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nLogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ20",
    "answer": "无法确认 PerMU 在移除模型知识或记忆上的具体范围；可确认的是，基于损失曲率分解的权重编辑主要针对并更有效抑制未目标记忆数据的背诵，且会特异性损害事实检索和算术，但保留开卷事实检索与一般逻辑推理。"
  },
  {
    "pid": "HQ22",
    "answer": "SFA以顺序微调后的模型平均/参数平均来缓解对早期任务的遗忘并保留已学内容；HAM则以分层适配器合并为路径，面向LoRA等参数高效适配器在长任务序列中的累积、复杂性和干扰问题。前者是序列微调加平均，后者是跨任务适配器的分层合并。"
  },
  {
    "pid": "HQ24",
    "answer": "LoRA采用低秩适配，QLoRA进一步结合低比特量化与LoRA以降低显存；Super则依据校准得到的激活加权幅度分数固定一小块可训练稀疏支撑，Supra在此基础上把稀疏更新与LoRA组成混合适配器，并通过预算拆分保持可训练参数预算匹配。简言之，前者是低秩（QLoRA再加量化），后者是稀疏支撑或稀疏+低秩混合。"
  },
  {
    "pid": "HQ25",
    "answer": "X-Teaming Evolutionary M2S面向多轮转单轮越狱模板，通过语言模型引导的进化搜索自动发现并优化模板，把迭代红队过程压缩成一个结构化提示；MIRAGE面向多模态大模型的越狱，以叙事驱动、角色沉浸并将有毒查询分解为环境、角色、动作三元组来构造多模态攻击场景。前者核心是模板的进化搜索，后者核心是叙事/角色与三元组语义重构。"
  },
  {
    "pid": "HQ26",
    "answer": "训练无关不确定性引导是一种推理时方法，利用MLLM响应不确定性的变化来给候选视觉输入打分并主动聚焦信息，用于视觉搜索、长视频理解和时序定位等任务；REVEAL则是一个压力测试/诊断基准，通过五类受控探针检验VidLM的时序与视觉基础能力及失败模式，本身不是不确定性引导方法。"
  },
  {
    "pid": "HQ27",
    "answer": "LLM-as-formalizer把形式化放在问题求解前端：LLM不直接给答案，而是生成形式程序，再由外部求解器求出解；LogicReward把形式验证放在训练/奖励环节：用定理证明器对推理步骤进行逐步逻辑正确性检查，形成奖励信号，并配合自动形式化与软统一减少歧义。"
  }
]
