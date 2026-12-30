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
>   "pid": "HQ09",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "passages": [
>    "[1] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "[2] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nlly manages the fusion of new and historical knowledge through redundant knowledge pruning and key knowledge merging. These inner-outer loops iteratively perform multiple rounds of fusion, allowing Recurrent-KIF to leverage intermediate training information and adaptively adjust fusion strategies based on evolving importance distributions. Extensive experiments on two CL benchmarks with various model sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forge",
>    "[3] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "[4] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nRecurrent Knowledge Identification and Fusion for Language Model Continual Learning",
>    "[5] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nContinual learning (CL) is crucial for deploying large language models (LLMs) in dynamic real-world environments without costly retraining. While recent model ensemble and model merging methods guided by parameter importance have gained popularity, they often struggle to balance knowledge transfer and forgetting, mainly due to the reliance on static importance estimates during sequential training. In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identificatio"
>   ]
>  },
>  {
>   "pid": "HQ10",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "passages": [
>    "[1] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nhis threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code and data are available at this https URL.",
>    "[2] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "[3] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nResponse Attack: Exploiting Contextual Priming to Jailbreak Large Language Models",
>    "[4] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby priming the target model to generate harmful content. Across eight open-source and proprietary LLMs, RA consistently outperforms seven state-of-the-art jailbreak techniques, achieving higher attack success rates. To mitigate this threat, we construct and release a context-aware safety fine-tuning dataset, which significantly",
>    "[5] A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style"
>   ]
>  },
>  {
>   "pid": "HQ11",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "passages": [
>    "[1] Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\nUnderstanding the internal organization of neural networks remains a fundamental challenge in deep learning interpretability. We address this challenge by exploring a novel Sparse Mixture of Experts Variational Autoencoder (SMoE-VAE) architecture. We test our model on the QuickDraw dataset, comparing unsupervised expert routing against a supervised baseline guided by ground-truth labels. Surprisingly, we find that unsupervised routing consistently achieves superior reconstruction performance. Th",
>    "[2] Eigenvectors of Experts are Training-free Non-collapsing Routers\nSparse Mixture of Experts (SMoE) architectures improve the training efficiency of Large Language Models (LLMs) by routing input tokens to a selected subset of specialized experts. Despite their remarkable success, both training and inference in SMoE models suffer from the expert collapse issue (Chi et al., 2022), which degrades model performance. Prior studies primarily focus on improving the router; however, such methods rely on training from scratch or fine-tuning, which requires high computat",
>    "[3] Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad",
>    "[4] Eigenvectors of Experts are Training-free Non-collapsing Routers\nexpert weight matrices encode rich semantic information, pointing to an effective alternative to conventional routing strategies. Building on this insight, we propose Singular Value Decomposition SMoE (SSMoE), a novel and training-free framework that leverages spectral properties of the expert weights to address the collapse issue and enhance model performance. Extensive experiments across diverse language and vision tasks, under both clean and corrupt data settings, demonstrate the strong gener",
>    "[5] Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\nation. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding models) with solution generation (by MoE LLMs). In experiments, we finetune routers in OLMoE, DeepSeekMoE, and Qwen3-MoE using RoMA. Evaluations on diverse benchmarks and extensive comparisons with baselines show the substantial improvement brought by RoMA."
>   ]
>  },
>  {
>   "pid": "HQ12",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "passages": [
>    "[1] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nremaining task-specific experts into shared projection bases and compact task-specific cores within a private expert pool. To mitigate forgetting, we construct the router by pairing each expert with learnable retrieval keys, where historical keys remain frozen during continual updates while newly added keys are regularized with an orthogonality penalty. At inference, input-dependent routing dynamically combines both pools without test-time task labels. Extensive experiments demonstrate that CoPr",
>    "[2] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nMultimodal continual instruction tuning requires multimodal large language models to sequentially acquire new capabilities without catastrophic forgetting. Mixture-of-experts (MoE) architectures offer a promising way to mitigate task interference through expert specialization and combination. However, while existing MoE-based methods avoid overwriting shared parameters by allocating separate experts for each task, this progressive expansion incurs severe cross-task redundancy and linear paramete",
>    "[3] Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces\nraining. Experiments on NLP and Vision benchmarks show that PS-LoRA outperforms state-of-the-art methods by preserving the stability of learned representations while efficiently adapting to new domains.",
>    "[4] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nCoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning",
>    "[5] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\ncally combines both pools without test-time task labels. Extensive experiments demonstrate that CoPre-MoE achieves superior performance while substantially reducing parameter overhead."
>   ]
>  },
>  {
>   "pid": "HQ13",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "passages": [
>    "[1] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nnstrained environments. In response to this growing tension between versatility and affordability, we propose SEMPO, a novel lightweight foundation model that requires pretraining on relatively small-scale data, yet exhibits strong general time series forecasting. Concretely, SEMPO comprises two key modules: 1) energy-aware SpEctral decomposition module, that substantially improves the utilization of pre-training data by modeling not only the high-energy frequency signals but also the low-energy",
>    "[2] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nSEMPO: Lightweight Foundation Models for Time Series Forecasting",
>    "[3] Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nSpectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection",
>    "[4] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nof pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mixture-of-PrOmpts enabled Transformer, that learns heterogeneous temporal patterns through small dataset-specific prompts and adaptively routes time series tokens to prompt-based experts for parameter-efficient model adaptation across different datasets and domains. Equipped with these modules, SEMPO significantly redu",
>    "[5] Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nPractitioners deploying time series forecasting models face a dilemma: exhaustively validating dozens of models is computationally prohibitive, yet choosing the wrong model risks poor performance. We show that spectral predictability~\\Omega\n-- a simple signal processing metric -- systematically stratifies model family performance, enabling fast model selection. We conduct controlled experiments in four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT"
>   ]
>  },
>  {
>   "pid": "HQ14",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "passages": [
>    "[1] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nrgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT) methods, such as LoRA, enable efficient adaptation to new knowledge. However, they still face challenges in scaling to dynamic learning scenarios and long sequences of tasks, as maintaining one adapter per task introduces complexity and increases the potential for interference. In this paper, we introduce Hierarchical",
>    "[2] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "[3] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nHAM: Hierarchical Adapter Merging for Scalable Continual Learning",
>    "[4] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases.",
>    "[5] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nt methods, particularly as the number of tasks increases."
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ09",
    "answer": "Recurrent-KIF 的知识融合依据是动态估计的参数重要性分布：内循环在适应新任务时识别重要参数，外循环据此进行冗余知识剪枝和关键知识合并，并随重要性分布演化迭代调整融合策略。关于 RegCL，我无法确认其在持续学习中依赖何种知识融合依据，因此不能完整比较两者差异。"
  },
  {
    "pid": "HQ10",
    "answer": "Response Attack 将攻击输入组织为上下文 priming 对话：先由辅助模型针对改写后的恶意查询生成轻度有害回复，再将其格式化进对话并在末尾加入简洁触发提示，以诱导目标模型生成有害内容。关于 HILL，只能确认其强调简洁提示、高效率并利用模型的有用性；我无法确认其构造越狱输入时的核心组织方式，故不能就这一点完成对比。"
  },
  {
    "pid": "HQ11",
    "answer": "SMoE-VAE 的无监督路由不依赖真实类别标签，而是在无监督训练和重建目标下让专家识别超越人工类别边界的子类结构；其专家分配由无标签数据学习得到。RoMA 则通过微调路由器，把嵌入模型的任务理解与 MoE LLM 的解答生成进行对齐；其路由训练依赖任务理解嵌入与解答生成之间的对齐信息。具体分配公式无法确认。"
  },
  {
    "pid": "HQ12",
    "answer": "CoPre-MoE 把剩余的任务专属专家整合为私有专家池中的共享投影基和紧凑任务专属核心，并用可学习检索键配对专家：历史键保持冻结、新键受正交惩罚，推理时动态组合相应专家。PS-LoRA 只表明其通过子空间中对齐更新来保持已学表示稳定性并适配新领域；我无法确认它具体如何整合历史参数，因而不能完整比较。"
  },
  {
    "pid": "HQ13",
    "answer": "SEMPO 的 energy-aware spectral decomposition 模块是模型内部组件，通过同时建模高能量频率信号和低能量但有信息的频率信号，提高预训练数据利用并服务于时间序列预测。spectral predictability Ω 是信号处理指标，用于系统区分不同模型族的表现、作为快速可靠性指标并辅助模型选择。前者用于增强模型预测，后者用于选择或评估模型，而非同一环节。"
  },
  {
    "pid": "HQ14",
    "answer": "HAM 为每个任务训练低秩适配器及重要性标量，再按适配器相似度动态分组；组内对适配器进行剪枝、缩放和合并，以层级方式整合新适配器并促进相关任务间迁移。关于采用 closed-form drift compensation 的单适配器方案，我无法确认其组织任务知识的具体方式，因此不能完整比较。"
  }
]
