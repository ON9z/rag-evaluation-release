# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果 passages 信息不足以完整回答，明确说明“给定材料不足以确认…”，可给出基于材料的有限结论。若 passages 为空（未提供材料）：依据你已有的知识尽力作答，并明确这是无材料回答。
> 3) 不要提及“检索/passages 编号/系统提示/模型”；不要输出无关内容。
> 4) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ01",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "passages": [
>    "[1] DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models\namic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability through real-time hallucination detection and efficient error correction. DSVD integrates two key components: (1) parallel self-verification architecture for continuous quality assessment, (2) dynamic rollback mechanism for targeted error recovery. Extensive experiments across five benchmarks demonstrate DSVD's effectiveness, achieving significant improvement in truthfulness (Quesetion-Answering) an",
>    "[2] HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering\nom one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-state information, allowing probabilistic, distributional, and semantic evidence to inform an answer-level risk score. It is trained with LLM-as-a-Judge labels as scalable weak supervision and evaluated with independent human and multi-judge assessments. Experiments on SQuAD, TriviaQA, and Natural Questions show that HaluNet improves answer-level risk ranking across in-domain and out-of-domain settin"
>   ]
>  },
>  {
>   "pid": "HQ02",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "passages": [
>    "[1] Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "[2] EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconRL pipeline for amplified benefits: (1) a dynamic Chain-of-Thought (CoT) switching mechanism designed to mitigate unnecessary token consumption, and (2) Diverse parallel-scaled reinforcement learning (RL) with trainable prefixes to enhance pass rates under constrained sampling passes. Experiments on miniF2F and ProofNet"
>   ]
>  },
>  {
>   "pid": "HQ03",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "passages": [
>    "[1] GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "[2] Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nNNs with biomolecular systems of more than a few hundred residues has been limited in the context of analyzing dynamics by both difficulties in capturing the details of long-range interactions with message passing and the memory and runtime requirements associated with large graphs. Here, we show how local information can be aggregated to reduce memory and runtime requirements without sacrificing atomic detail. We demonstrate that this approach opens the door to analyzing simulations of protein-"
>   ]
>  },
>  {
>   "pid": "HQ04",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "passages": [
>    "[1] Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nfor efficient unlearning in LLMs based on reconstructing full-model gradient directions from low-rank LoRA adapter updates. Rather than performing backpropagation through the full model, we compute gradients with respect to LoRA parameters using multiple paraphrased prompts and train a gradient decoder to approximate the corresponding full-model gradients. To ensure applicability to larger or black-box models, the decoder is trained on a proxy model and transferred to target models. We provide",
>    "[2] Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at"
>   ]
>  },
>  {
>   "pid": "HQ06",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "passages": [
>    "[1] Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nsociated with mislabeled harmful content, prior work proposed Gradient Routing (Cloud et al., 2024) -- a technique that localizes target knowledge into a dedicated subset of model parameters so they can later be removed. We explore an improved variant of Gradient Routing, which we call Selective GradienT Masking (SGTM), with particular focus on evaluating its robustness to label noise. SGTM zero-masks selected gradients such that target domain examples only update their dedicated parameters. We",
>    "[2] Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core\nism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerative Logic-Core Protocol (RLCP), a dual-stream training framework that renders specific factual dependencies linearly undecodable via deep-layer gradient reversal. Applying RLCP to Qwen2.5-0.5B, we observe a distinct phase transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%)"
>   ]
>  },
>  {
>   "pid": "HQ07",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "passages": [
>    "[1] AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui",
>    "[2] Sparse-View 3D Gaussian Splatting in the Wild\narse unconstrained image collections, but also shows high-quality 3D rendering results. To do this, we introduce reference-guided view refinement with a diffusion model using a transient mask and a reference image to enhance the 3D representation and mitigate artifacts in rendered views. Furthermore, we address sparse regions in the Gaussian field via pseudo-view generation along with a sparsity-aware Gaussian replication strategy to amplify Gaussians in the sparse regions. Extensive experiments"
>   ]
>  },
>  {
>   "pid": "HQ09",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "passages": [
>    "[1] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "[2] RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nthis issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifically, RegCL incorporates the model merging algorithm into the continual learning paradigm by merging the parameters of SAM's adaptation modules (e.g., LoRA modules) trained on different domains. The merging process is guided by weight optimization, which minimizes prediction discrepancies between the merged model and"
>   ]
>  },
>  {
>   "pid": "HQ10",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "passages": [
>    "[1] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "[2] A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic"
>   ]
>  },
>  {
>   "pid": "HQ11",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "passages": [
>    "[1] Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad",
>    "[2] Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\nly, the regularization encourages the routing weights of each sample to be close to those of its successful neighbors (whose routing weights lead to correct answers) in a task embedding space. Consequently, samples targeting similar tasks will share similar expert choices across layers. Building such bindings between tasks and experts over different samples is essential to achieve better generalization. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding mo"
>   ]
>  },
>  {
>   "pid": "HQ12",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "passages": [
>    "[1] Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces\namework designed to resolve conflicts by aligning updates within the optimization subspace. Our approach employs a dual-regularization objective that penalizes conflicting directions and constrains magnitude deviations to ensure consistency with prior knowledge. Additionally, we implement a magnitude-based merging strategy to consolidate sequential adapters into a robust representation without retraining. Experiments on NLP and Vision benchmarks show that PS-LoRA outperforms state-of-the-art met",
>    "[2] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nE). For each incoming task, CoPre-MoE first learns task-specific MoE to capture specialized capabilities. To eliminate redundancy and reduce parameter growth across tasks, we design a shared-and-private expert architecture. Specifically, we first evaluate functional overlap to selectively consolidate overlapping experts across tasks into a fixed-capacity generic expert pool. We then factorize the remaining task-specific experts into shared projection bases and compact task-specific cores within"
>   ]
>  },
>  {
>   "pid": "HQ13",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "passages": [
>    "[1] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nof pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mixture-of-PrOmpts enabled Transformer, that learns heterogeneous temporal patterns through small dataset-specific prompts and adaptively routes time series tokens to prompt-based experts for parameter-efficient model adaptation across different datasets and domains. Equipped with these modules, SEMPO significantly redu",
>    "[2] Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nPractitioners deploying time series forecasting models face a dilemma: exhaustively validating dozens of models is computationally prohibitive, yet choosing the wrong model risks poor performance. We show that spectral predictability~\\Omega\n-- a simple signal processing metric -- systematically stratifies model family performance, enabling fast model selection. We conduct controlled experiments in four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT"
>   ]
>  },
>  {
>   "pid": "HQ14",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "passages": [
>    "[1] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases.",
>    "[2] One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?\nIn this work, we question whether multiple adapters are necessary. We show that a substantial part of the forgetting of a single adapter that keeps learning stems from classifier obsolescence rather than from a loss of representation quality. Once this obsolescence is corrected through closed-form drift compensation and feature distillation, a single adapter outperforms multi-adapter methods on all three benchmarks, with one forward pass instead of one per task and about 11x less energy consumpt"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ01","answer":"DSVD 的核心是在解码过程中进行实时幻觉检测与纠错：通过并行自验证持续评估生成质量，并用动态回滚机制针对出错部分恢复。HaluNet 则从一次生成的内部信号联合建模 token 似然、预测熵和隐藏状态，形成答案级幻觉风险分数，并用 LLM-as-a-Judge 标签作为弱监督；它侧重风险估计与排序，材料未表明其具备回滚纠错机制。"},
  {"pid":"HQ02","answer":"Seed-Prover 面向深度与广度推理设计三种测试时推理策略，并让引理式整体证明模型依据 Lean 反馈、已证引理和自我总结迭代修正证明。EconProver 更侧重降低测试时成本：用动态 Chain-of-Thought 切换减少不必要 token 消耗，并用带可训练前缀的多样化并行扩展强化学习在限定采样次数下提高通过率。简言之，前者强调证明深度/广度的搜索与精化，后者强调省 token、省采样次数的经济性扩展。"},
  {"pid":"HQ03","answer":"GeoGraph 将粗粒化分子动力学模拟特征化为残基级和序列级图描述符，训练由序列直接预测残基接触图拓扑的集合平均统计，侧重为 intrinsically disordered proteins 建立模拟信息驱动的替代预测目标。层级几何深度学习则通过聚合局部信息降低大图的显存和运行开销，同时不牺牲原子细节，侧重对蛋白质分子动力学模拟进行可扩展分析并处理长程相互作用的消息传递困难。"},
  {"pid":"HQ04","answer":"R2F 从低秩 LoRA 适配器更新中重建全模型梯度方向：用多个改写提示计算 LoRA 参数梯度，训练梯度解码器近似全模型梯度，并可先在代理模型训练再迁移到目标模型，实现参数高效遗忘。VKCR 针对多模态推理中的视觉到知识关联进行编辑：先把修改定位于紧凑的、由关联条件限定的参数子空间，再在指定视觉情境下削弱目标关联，同时保留允许情境中的同一知识。"},
  {"pid":"HQ06","answer":"SGTM 是梯度路由的改进变体，通过零掩码选定梯度，使目标领域样本只更新其专用参数，从而隔离后移除目标知识，并关注对标签噪声的鲁棒性。RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖变为线性不可解码，从而在目标事实关联上实现近零保留；其梯度操作方式是反转深层梯度，而不是 SGTM 式的选择性梯度掩码和专用参数隔离。"},
  {"pid":"HQ07","answer":"AttentionGS 致力于消除对高质量初始点云的依赖，从随机初始化直接重建：早期用几何注意力快速恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导。Sparse-View 3D Gaussian Splatting in the Wild 面向稀疏、非约束图像集合：用带瞬态掩码和参考图像的扩散模型细化视图、减少渲染伪影，并通过伪视图生成和稀疏感知的高斯复制增强稀疏区域的高斯。"},
  {"pid":"HQ09","answer":"Recurrent-KIF 依据动态估计的参数重要性分布融合知识：内循环在适应新任务时识别重要参数，外循环通过冗余知识剪枝和关键知识管理来全局融合新旧知识。RegCL 采用非回放式模型合并，将 SAM 在不同领域训练的适配模块（如 LoRA）参数合并，合并过程由权重优化引导，以最小化合并模型与各域模型之间的预测差异。"},
  {"pid":"HQ10","answer":"Response Attack 利用上下文启动效应，用辅助 LLM 对原始恶意查询的改写版本生成一个轻度有害回复，再借助该先前回复影响后续回答，从而诱导策略违规内容。HILL 则把恶意意图隐藏在类似学习问题的查询中，采用确定性的、模型无关的再框架化方法，由关键概念、探索性转换、细节导向询问以及可选假设性组件组织输入。"},
  {"pid":"HQ11","answer":"SMoE-VAE 的无监督路由不依赖预定义类别标签，而由重建目标驱动专家发现超越人工类别界限的子类别结构。RoMA 的训练利用任务嵌入空间中的“成功邻居”信息：正则化使每个样本的路由权重接近那些能导致正确答案的邻居样本的路由权重，从而让相似任务跨层共享相似的专家选择。"},
  {"pid":"HQ12","answer":"PS-LoRA 先通过双正则化使更新在优化子空间内对齐，惩罚冲突方向并约束幅度偏差以保持与旧知识一致，再用基于幅度的合并策略把顺序训练的多适配器合并为单一表示，且无需重训练。CoPre-MoE 为每个任务学习任务特定 MoE，并通过共享—私有专家架构评估功能重叠，将重叠专家选择性地合并到固定容量的通用专家池，再把其余任务特定专家分解为共享投影基和紧凑任务核心。"},
  {"pid":"HQ13","answer":"给定材料对 SEMPO 的频率建模说明是：在预训练数据中不仅建模高能量频率信号，也保留低能量但具信息量的频率信号，并配合提示混合 Transformer 实现参数高效适配；它属于预测模型内部的特征/适配机制。谱可预测性 Ω 是一个简单的信号处理指标，用于系统性区分不同模型族的表现，从而快速选择时间序列预测模型；它是模型选择与可靠性指示工具，不是 SEMPO 式的预测建模组件。"},
  {"pid":"HQ14","answer":"HAM 为每个任务训练低秩适配器和重要性标量，按适配器相似性动态分组任务，并在组内剪枝、缩放和合并适配器，通过层级合并实现相关任务间的迁移。采用闭式漂移补偿的单适配器方案则认为持续学习中的大量遗忘源自分类器过时而非表示质量下降，因此不再维护多适配器层次，而是在单一持续学习适配器上用闭式漂移补偿和特征蒸馏修正分类器过时。"}
]
