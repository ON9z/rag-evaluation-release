# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ09",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "ref": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nthis issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifically, RegCL incorporates the model merging algorithm into the continual learning paradigm by merging the parameters of SAM's adaptation modules (e.g., LoRA modules) trained on different domains. The merging process is guided by weight optimization, which minimizes prediction discrepancies between the merged model and"
>   ]
>  },
>  {
>   "pid": "HQ10",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "ref": [
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic"
>   ]
>  },
>  {
>   "pid": "HQ11",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "ref": [
>    "Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad",
>    "Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\nly, the regularization encourages the routing weights of each sample to be close to those of its successful neighbors (whose routing weights lead to correct answers) in a task embedding space. Consequently, samples targeting similar tasks will share similar expert choices across layers. Building such bindings between tasks and experts over different samples is essential to achieve better generalization. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding mo"
>   ]
>  },
>  {
>   "pid": "HQ12",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "ref": [
>    "Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces\namework designed to resolve conflicts by aligning updates within the optimization subspace. Our approach employs a dual-regularization objective that penalizes conflicting directions and constrains magnitude deviations to ensure consistency with prior knowledge. Additionally, we implement a magnitude-based merging strategy to consolidate sequential adapters into a robust representation without retraining. Experiments on NLP and Vision benchmarks show that PS-LoRA outperforms state-of-the-art met",
>    "CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nE). For each incoming task, CoPre-MoE first learns task-specific MoE to capture specialized capabilities. To eliminate redundancy and reduce parameter growth across tasks, we design a shared-and-private expert architecture. Specifically, we first evaluate functional overlap to selectively consolidate overlapping experts across tasks into a fixed-capacity generic expert pool. We then factorize the remaining task-specific experts into shared projection bases and compact task-specific cores within"
>   ]
>  },
>  {
>   "pid": "HQ13",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "ref": [
>    "SEMPO: Lightweight Foundation Models for Time Series Forecasting\nof pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mixture-of-PrOmpts enabled Transformer, that learns heterogeneous temporal patterns through small dataset-specific prompts and adaptively routes time series tokens to prompt-based experts for parameter-efficient model adaptation across different datasets and domains. Equipped with these modules, SEMPO significantly redu",
>    "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nPractitioners deploying time series forecasting models face a dilemma: exhaustively validating dozens of models is computationally prohibitive, yet choosing the wrong model risks poor performance. We show that spectral predictability~\\Omega\n-- a simple signal processing metric -- systematically stratifies model family performance, enabling fast model selection. We conduct controlled experiments in four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT"
>   ]
>  },
>  {
>   "pid": "HQ14",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "ref": [
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases.",
>    "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?\nIn this work, we question whether multiple adapters are necessary. We show that a substantial part of the forgetting of a single adapter that keeps learning stems from classifier obsolescence rather than from a loss of representation quality. Once this obsolescence is corrected through closed-form drift compensation and feature distillation, a single adapter outperforms multi-adapter methods on all three benchmarks, with one forward pass instead of one per task and about 11x less energy consumpt"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ09",
    "answer": "Recurrent-KIF依据动态估计的参数重要性分布识别重要参数，并在外循环中通过冗余知识剪枝等方式全局管理新旧知识融合；RegCL则把在不同领域训练得到的SAM适配模块（如LoRA）参数进行模型合并，合并由权重优化引导，以减小预测差异。"
  },
  {
    "pid": "HQ10",
    "answer": "Response Attack先由辅助LLM针对原恶意查询的改写版本生成较温和的有害回答，并以该前文回答作为对话上下文启动线索来组织后续输入；HILL则把意图隐藏在学习式查询中，用确定、模型无关的重构框架按关键概念、探索性转换、细节询问及可选的假设性组件来组织攻击输入。"
  },
  {
    "pid": "HQ11",
    "answer": "SMoE-VAE的无监督路由不依赖预设类别标签，通过无监督训练与重建表现让专家识别人工类别边界之外的数据子结构；RoMA则利用任务嵌入空间中“成功邻居”（其路由导致正确答案的样本）的路由权重进行正则化，使每个样本的路由接近这些邻居，从而让相似任务共享跨层专家选择。"
  },
  {
    "pid": "HQ12",
    "answer": "PS-LoRA通过在优化子空间内对齐更新，并用双重正则惩罚冲突方向、约束幅度偏差，再以基于幅度的合并策略把顺序适配器整合，无需重训练；CoPre-MoE先为每个任务学习专用MoE，再按功能重叠把重叠专家选择性合并进固定容量通用专家池，并把剩余任务专用专家分解为共享投影基和紧凑任务专用核心。"
  },
  {
    "pid": "HQ13",
    "answer": "SEMPO的能量感知谱分解模块用于预训练数据建模，既建模高能量频率信号，也保留低能量但有信息的频率信号；spectral predictability Ω是信号处理指标，用于系统性区分不同模型家族的表现，作为快速可靠性指示来辅助时间序列预测模型选择。"
  },
  {
    "pid": "HQ14",
    "answer": "HAM为每个任务训练低秩适配器和重要性标量，再按适配器相似度动态分组，组内剪枝、缩放并合并，以层次化方式组织任务知识并促进相关任务迁移；采用闭式漂移补偿的单适配器方案不按任务分组维护多个适配器，而是让一个适配器持续学习，并用闭式漂移补偿纠正分类器过时、结合特征蒸馏保留知识。"
  }
]
