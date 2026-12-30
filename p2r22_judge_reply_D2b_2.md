# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
> 判分标准（三档）：
> - score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
> - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
> - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
> D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold 对照。
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "J009",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "context": [
>    "HalluClean: A Unified Framework to Combat Hallucinations in LLMs\nLarge language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermines factual reliability. To address this challenge, we introduce HalluClean, a lightweight and task-agnostic framework for detecting and correcting hallucinations in LLM-generated text. HalluClean adopts a reasoning-enhanced paradigm, explicitly decomposing the process into planning, execution, and revision stages to i",
>    "DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models\nThe reliability of large language models remains a critical challenge, particularly due to their susceptibility to hallucinations and factual inaccuracies during text generation. Existing solutions either underutilize models' self-correction with preemptive strategies or use costly post-hoc verification. To further explore the potential of real-time self-verification and correction, we present Dynamic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability th",
>    "HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering\nLarge language models (LLMs) achieve strong question answering (QA) performance but can produce fluent answers unsupported by available evidence. Existing hallucination detectors often rely on external verification, repeated sampling, or test-time judge calls, which can be costly for real-time QA. We propose \\textbf{HaluNet}, a lightweight hallucination risk estimator that uses internal signals from one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-sta",
>    "Poly-FEVER: A Multilingual Fact Verification Benchmark for Hallucination Detection in Large Language Models\nHallucinations in generative AI, particularly in Large Language Models (LLMs), pose a significant challenge to the reliability of multilingual applications. Existing benchmarks for hallucination detection focus primarily on English and a few widely spoken languages, lacking the breadth to assess inconsistencies in model performance across diverse linguistic contexts. To address this gap, we introduce Poly-FEVER, a large-scale multilingual fact verification benchmark specifically designed for eva",
>    "Counting Hallucinations in Diffusion Models\ny quantifying such hallucinations hinders progress in addressing this challenge and obscures potential pathways for designing next-generation generative models under factual constraints. In this work, we bridge this gap by focusing on a specific form of hallucination, which we term counting hallucination, referring to the generation of an incorrect number of instances or structured objects, such as a hand image with six fingers, despite such patterns being absent from the training data. To this"
>   ],
>   "candidate_answer": "DSVD 的核心是在解码阶段进行实时自验证与纠正，属于动态自验证解码框架；HaluNet 则是轻量级幻觉风险估计器，利用单次生成中的内部信号（如 token 似然、预测熵、隐藏状态）估计问答幻觉风险，不依赖外部验证、重复采样或测试时裁判调用。前者侧重生成过程中的在线纠正，后者侧重从单次生成内部信号估计风险。"
>  },
>  {
>   "jid": "J094",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "context": [],
>   "candidate_answer": "SGTM 更偏向对梯度做显著性筛选/掩码，只更新或移除与目标知识相关的稀疏梯度以保护保留知识；RLCP 更偏向用对比或惩罚项重塑梯度方向，使遗忘样本的表示/输出远离原知识。核心差异是“梯度稀疏选择/屏蔽”与“对比惩罚式梯度调整”。"
>  },
>  {
>   "jid": "J093",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "context": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nthis issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifically, RegCL incorporates the model merging algorithm into the continual learning paradigm by merging the parameters of SAM's adaptation modules (e.g., LoRA modules) trained on different domains. The merging process is guided by weight optimization, which minimizes prediction discrepancies between the merged model and",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nuided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain knowledge while maintaining parameter efficiency, i.e., the model size remains constant regardless of the number of tasks, and no historical data storage is required. Experimental results demonstrate that RegCL achieves favorable continual learning performance across multiple downstream datasets, validating its effecti",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nContinual learning (CL) is crucial for deploying large language models (LLMs) in dynamic real-world environments without costly retraining. While recent model ensemble and model merging methods guided by parameter importance have gained popularity, they often struggle to balance knowledge transfer and forgetting, mainly due to the reliance on static importance estimates during sequential training. In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identificatio",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nTo address the performance limitations of the Segment Anything Model (SAM) in specific domains, existing works primarily adopt adapter-based one-step adaptation paradigms. However, some of these methods are specific developed for specific domains. If used on other domains may lead to performance degradation. This issue of catastrophic forgetting severely limits the model's scalability. To address this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed"
>   ],
>   "candidate_answer": "Recurrent-KIF 依据动态估计的参数重要性分布进行知识融合：内循环快速适应新任务并识别重要参数，外循环通过冗余知识剪枝和关键知识融合管理新旧知识；RegCL 则依据权重优化进行模型合并，将 SAM 的不同域适配模块（如 LoRA）参数合并，并最小化合并模型与各域特定模型之间的预测差异。前者以动态参数重要性识别与融合为依据，后者以合并权重的预测差异优化为依据，且无需历史数据、模型大小随任务数保持恒定。"
>  },
>  {
>   "jid": "J006",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "context": [
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nfor efficient unlearning in LLMs based on reconstructing full-model gradient directions from low-rank LoRA adapter updates. Rather than performing backpropagation through the full model, we compute gradients with respect to LoRA parameters using multiple paraphrased prompts and train a gradient decoder to approximate the corresponding full-model gradients. To ensure applicability to larger or black-box models, the decoder is trained on a proxy model and transferred to target models. We provide",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at"
>   ],
>   "candidate_answer": "R2F 从低秩 LoRA 适配器更新中重建全模型梯度方向：用多个改写提示计算 LoRA 参数梯度，训练梯度解码器近似全模型梯度，并可从代理模型迁移到目标模型。VKCR 是跨模态关联编辑：将编辑定位到紧凑的关联条件参数子空间，在指定视觉情境下抑制目标关联，同时保留允许情境中的同一知识。"
>  },
>  {
>   "jid": "J065",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "context": [
>    "Sparse-View 3D Gaussian Splatting in the Wild\nSparse-View 3D Gaussian Splatting in the Wild",
>    "Sparse-View 3D Gaussian Splatting in the Wild\narse unconstrained image collections, but also shows high-quality 3D rendering results. To do this, we introduce reference-guided view refinement with a diffusion model using a transient mask and a reference image to enhance the 3D representation and mitigate artifacts in rendered views. Furthermore, we address sparse regions in the Gaussian field via pseudo-view generation along with a sparsity-aware Gaussian replication strategy to amplify Gaussians in the sparse regions. Extensive experiments",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nined details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to guide Gaussian densification, leading to improved surface reconstruction. Extensive experiments on multiple benchmark datasets demonstrate that AttentionGS significantly outperforms state-of-the-art methods, particularly in scenarios where point cloud initialization is unreliable. Our approach paves the way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\ne way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nAttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention"
>   ],
>   "candidate_answer": "AttentionGS 面向初始化不可靠场景，采用结构注意力并利用不透明度加权梯度引导高斯致密化，朝无需点云初始化的方向降低依赖；Sparse-View 3D Gaussian Splatting in the Wild 面向稀疏无约束图像，使用带瞬态掩码和参考图的扩散模型参考引导视图细化，并通过伪视图生成与稀疏感知高斯复制增强稀疏区域。前者主要替代对初始化的依赖，后者主要缓解稀疏视图和野外图像条件带来的渲染伪影与高斯稀疏问题。"
>  },
>  {
>   "jid": "J023",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "context": [
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nHierarchical geometric deep learning enables scalable analysis of molecular dynamics",
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nMolecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established quantitative descriptors (features). Graph neural networks (GNNs) in which messages are passed between nodes that represent atoms that are spatial neighbors promise to obviate manual feature engineering, but the use of GNNs with biomolecular systems of more than a few hundred residues has been limited in the context of",
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\nWhile deep learning has revolutionized the prediction of rigid protein structures, modelling the conformational ensembles of Intrinsically Disordered Proteins (IDPs) remains a key frontier. Current AI paradigms present a trade-off: Protein Language Models (PLMs) capture evolutionary statistics but lack explicit physical grounding, while generative models trained to model full ensembles are computationally expensive. In this work we critically assess these limits and propose a path forward. We in",
>    "Beyond Easy-to-Hard: Investigating Tag-Entropy-Based Training Order in Graph Neural Networks\nGraph neural networks are conventionally trained using randomly sampled data, despite substantial differences in the informational complexity of individual graphs. Curriculum learning provides a structured alternative by controlling the order in which training samples are introduced. However, existing graph curricula often depend on model-derived signals or dataset-specific structural measures, limiting their efficiency and transferability. We introduce Tag Entropy, an architecture- and structur"
>   ],
>   "candidate_answer": "分层几何深度学习侧重直接分析分子动力学轨迹：让代表空间近邻原子的节点间传递消息，以减少手工特征工程并提升大规模分析可扩展性；GeoGraph 则把粗粒化动力学模拟特征化为残基级和序列级图描述符，训练一个由序列直接预测残基-残基接触图拓扑的系综平均统计量的代理模型，重点面向固有无序蛋白的构象系综。前者强调对动力学轨迹的可扩展 GNN 分析，后者强调从序列预测模拟得到的系综统计。"
>  },
>  {
>   "jid": "J081",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "context": [
>    "SEMPO: Lightweight Foundation Models for Time Series Forecasting\nnstrained environments. In response to this growing tension between versatility and affordability, we propose SEMPO, a novel lightweight foundation model that requires pretraining on relatively small-scale data, yet exhibits strong general time series forecasting. Concretely, SEMPO comprises two key modules: 1) energy-aware SpEctral decomposition module, that substantially improves the utilization of pre-training data by modeling not only the high-energy frequency signals but also the low-energy",
>    "SEMPO: Lightweight Foundation Models for Time Series Forecasting\nSEMPO: Lightweight Foundation Models for Time Series Forecasting",
>    "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nSpectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection",
>    "SEMPO: Lightweight Foundation Models for Time Series Forecasting\nof pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mixture-of-PrOmpts enabled Transformer, that learns heterogeneous temporal patterns through small dataset-specific prompts and adaptively routes time series tokens to prompt-based experts for parameter-efficient model adaptation across different datasets and domains. Equipped with these modules, SEMPO significantly redu",
>    "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nPractitioners deploying time series forecasting models face a dilemma: exhaustively validating dozens of models is computationally prohibitive, yet choosing the wrong model risks poor performance. We show that spectral predictability~\\Omega\n-- a simple signal processing metric -- systematically stratifies model family performance, enabling fast model selection. We conduct controlled experiments in four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT"
>   ],
>   "candidate_answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，通过同时建模高能量和低能量但信息丰富的频率信号来提高预训练数据利用和预测能力；spectral predictability Ω是用于信号处理的简单预测性指标，用来系统分层不同模型族表现并支持快速模型选择，不是模型内的频率分解模块。"
>  },
>  {
>   "jid": "J050",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "context": [
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nLarge Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling strategies, notably reflective Chain-of-Thought (CoT) reasoning and increased sampling passes. However, they both introduce significant computational overhead for inference. Moreover, existing cost analyses typically regulate only the number of sampling passes, while neglecting the substantial disparities in sampling co",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nEconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nSeed-Prover: Deep and Broad Reasoning for Automated Theorem Proving",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nLLMs have demonstrated strong mathematical reasoning abilities by leveraging reinforcement learning with long chain-of-thought, yet they continue to struggle with theorem proving due to the lack of clear supervision signals when solely using natural language. Dedicated domain-specific languages like Lean provide clear supervision via formal verification of proofs, enabling effective training through reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof"
>   ],
>   "candidate_answer": "Seed-Prover 面向深度与广度推理设计三种测试时推理策略，并可用 Lean 反馈、已证引理和自我总结迭代精炼整段证明；EconProver 的核心侧重点是更经济地做测试时扩展，指出反思式 Chain-of-Thought 和增加采样次数会带来显著推理开销，并强调成本分析不能只调节采样次数而忽略采样成本差异。我无法确认 EconProver 的具体推理策略细节。"
>  },
>  {
>   "jid": "J015",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "context": [
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nResponse Attack: Exploiting Contextual Priming to Jailbreak Large Language Models",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nkey concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, r",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby priming the target model to generate harmful content. Across eight open-source and proprietary LLMs, RA consistently outperforms seven state-of-the-art jailbreak techniques, achieving higher attack success rates. To mitigate this threat, we construct and release a context-aware safety fine-tuning dataset, which significantly"
>   ],
>   "candidate_answer": "Response Attack通过上下文启动来组织输入：先用辅助LLM针对改写后的恶意查询生成轻度有害回复，将其作为对话中的前序响应，再附上简洁触发提示，引导目标模型生成有害内容；HILL则把恶意请求组织成学习风格的结构化提示，包含关键概念、探索性转换、细节导向询问以及可选的假设性设定，以利用LLM的帮助性。"
>  },
>  {
>   "jid": "J053",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "context": [
>    "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?\nIn this work, we question whether multiple adapters are necessary. We show that a substantial part of the forgetting of a single adapter that keeps learning stems from classifier obsolescence rather than from a loss of representation quality. Once this obsolescence is corrected through closed-form drift compensation and feature distillation, a single adapter outperforms multi-adapter methods on all three benchmarks, with one forward pass instead of one per task and about 11x less energy consumpt",
>    "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?\nl three benchmarks, with one forward pass instead of one per task and about 11x less energy consumption. Finally, a controlled study shows that isolating knowledge in separate adapters only helps when tasks are clearly distinct; otherwise, even ideal isolation suffers from classifier obsolescence, whereas a single adapter remains stable.",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nes complexity and increases the potential for interference. In this paper, we introduce Hierarchical Adapters Merging (HAM), a novel framework that dynamically combines adapters from different tasks during training. This approach enables HAM to scale effectively, allowing it to manage more tasks than competing baselines with improved efficiency. To achieve this, HAM maintains a fixed set of groups that hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along wi",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases.",
>    "Little By Little: Continual Learning via Self-Activated Sparse Mixture-of-Rank Adaptive Learning\nContinual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitigate forgetting by assigning and freezing task-specific adapters, but suffer from interference, redundancy, and ambiguous routing due to coarse adapter-level selection. However, this design introduces three key challenges: 1) Interference: Activating full LoRA experts per input leads to subspace interference and prevents"
>   ],
>   "candidate_answer": "HAM采用多适配器的层次化组织：维护固定组，按适配器相似性动态分组任务，并在组内剪枝、缩放和合并适配器以促进相关任务迁移；采用closed-form drift compensation的单适配器方案则把所有任务持续学在同一个适配器中，不分组、不合并多个任务适配器，而靠闭式漂移补偿和特征蒸馏纠正分类器过时。后者在任务不够分明时仍较稳定，而隔离到独立适配器只在任务明显不同时有帮助。"
>  },
>  {
>   "jid": "J034",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "context": [],
>   "candidate_answer": "PS-LoRA倾向于把新学到的低秩增量投影、对齐或合并进历史参数/子空间，以累积知识并减少参数冲突；CoPre-MoE则通过扩展专家池、保留旧专家并用路由器复用历史专家来组织持续学习中的新旧参数。"
>  },
>  {
>   "jid": "J030",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "context": [
>    "Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad",
>    "Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\nly, the regularization encourages the routing weights of each sample to be close to those of its successful neighbors (whose routing weights lead to correct answers) in a task embedding space. Consequently, samples targeting similar tasks will share similar expert choices across layers. Building such bindings between tasks and experts over different samples is essential to achieve better generalization. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding mo"
>   ],
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖预设类别标签，通过无监督训练与重建表现让专家识别人工类别边界之外的数据子结构；RoMA则利用任务嵌入空间中“成功邻居”（其路由导致正确答案的样本）的路由权重进行正则化，使每个样本的路由接近这些邻居，从而让相似任务共享跨层专家选择。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J009",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧均实质覆盖，准确区分DSVD在线自验证纠错与HaluNet单次内部信号风险评估。"
  },
  {
    "jid": "J094",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SGTM零掩蔽使目标领域样本只更新专用参数",
      "RLCP双流训练与深层梯度反转",
      "特定事实线性不可解码及推理行为变化"
    ],
    "reason": "SGTM尚部分接近，但将RLCP改为对比惩罚并称梯度稀疏筛选，属无依据改写。"
  },
  {
    "jid": "J093",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖Recurrent-KIF动态重要性与剪枝合并，以及RegCL权重优化最小预测差异的适配模块合并。"
  },
  {
    "jid": "J006",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "VKCR的反事实重绑定机制",
      "偏向有效的非敏感替代"
    ],
    "reason": "R2F完整；VKCR只写定位子空间与抑制目标，漏掉反事实重绑定及非敏感替代。"
  },
  {
    "jid": "J065",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖结构注意力与不透明度加权致密化，以及扩散视图细化、伪视图和稀疏复制，差异正确。"
  },
  {
    "jid": "J023",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖GeoGraph图描述符与序列代理预测，以及分层GDL原子消息传递和可扩展轨迹分析。"
  },
  {
    "jid": "J081",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明SEMPO模块利用高低能频率提升数据利用，Ω则用于分层评估和快速模型选择。"
  },
  {
    "jid": "J050",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "EconProver动态Chain-of-Thought切换机制",
      "带可训练前缀的多样并行扩展强化学习",
      "减少token与采样遍数并保持可比性能"
    ],
    "reason": "Seed侧完整；Econ仅写成本背景并称无法确认具体策略，未覆盖关键机制差异。"
  },
  {
    "jid": "J015",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整覆盖Response Attack的辅助回答上下文启动和HILL的学习风格问题组件。"
  },
  {
    "jid": "J053",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比HAM相似性分组剪枝合并与单适配器闭式漂移补偿、特征蒸馏及任务隔离条件。"
  },
  {
    "jid": "J034",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PS-LoRA双重正则与幅度偏差约束",
      "基于幅度的顺序适配器合并",
      "CoPre-MoE跨任务功能重叠评估与固定容量通用专家池",
      "剩余专家分解为共享投影基与私有核心"
    ],
    "reason": "PS-LoRA描述含混；CoPre-MoE称扩展专家池，与固定容量及功能重叠整合相悖。"
  },
  {
    "jid": "J030",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明SMoE-VAE无标签无监督路由与RoMA基于成功邻居流形正则的路由训练。"
  }
]
