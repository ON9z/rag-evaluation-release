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
>   "jid": "J080",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "context": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nlly manages the fusion of new and historical knowledge through redundant knowledge pruning and key knowledge merging. These inner-outer loops iteratively perform multiple rounds of fusion, allowing Recurrent-KIF to leverage intermediate training information and adaptively adjust fusion strategies based on evolving importance distributions. Extensive experiments on two CL benchmarks with various model sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forge",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nRecurrent Knowledge Identification and Fusion for Language Model Continual Learning",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nContinual learning (CL) is crucial for deploying large language models (LLMs) in dynamic real-world environments without costly retraining. While recent model ensemble and model merging methods guided by parameter importance have gained popularity, they often struggle to balance knowledge transfer and forgetting, mainly due to the reliance on static importance estimates during sequential training. In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identificatio"
>   ],
>   "candidate_answer": "Recurrent-KIF依据动态估计且随内/外循环训练不断演化的参数重要性分布来融合新旧知识，并通过冗余知识剪枝和关键知识合并进行多轮迭代融合；参考信息未提及RegCL，无法确认其知识融合依据及二者的完整差异。"
>  },
>  {
>   "jid": "J041",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "context": [
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nsociated with mislabeled harmful content, prior work proposed Gradient Routing (Cloud et al., 2024) -- a technique that localizes target knowledge into a dedicated subset of model parameters so they can later be removed. We explore an improved variant of Gradient Routing, which we call Selective GradienT Masking (SGTM), with particular focus on evaluating its robustness to label noise. SGTM zero-masks selected gradients such that target domain examples only update their dedicated parameters. We",
>    "Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core\nism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerative Logic-Core Protocol (RLCP), a dual-stream training framework that renders specific factual dependencies linearly undecodable via deep-layer gradient reversal. Applying RLCP to Qwen2.5-0.5B, we observe a distinct phase transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%)"
>   ],
>   "candidate_answer": "SGTM 对选定梯度做零掩码，使目标领域样本只更新其专用参数，从而把目标知识定位到专用参数子集后移除。RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，以解耦逻辑与事实并实现再生式遗忘。"
>  },
>  {
>   "jid": "J046",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "context": [
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nHierarchical geometric deep learning enables scalable analysis of molecular dynamics",
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nMolecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established quantitative descriptors (features). Graph neural networks (GNNs) in which messages are passed between nodes that represent atoms that are spatial neighbors promise to obviate manual feature engineering, but the use of GNNs with biomolecular systems of more than a few hundred residues has been limited in the context of",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nrgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT) methods, such as LoRA, enable efficient adaptation to new knowledge. However, they still face challenges in scaling to dynamic learning scenarios and long sequences of tasks, as maintaining one adapter per task introduces complexity and increases the potential for interference. In this paper, we introduce Hierarchical",
>    "From Memorization to Reasoning in the Spectrum of Loss Curvature\ncratic, narrowly-used structures involved in solving tasks like math and fact retrieval."
>   ],
>   "candidate_answer": "GeoGraph 以粗粒化分子动力学模拟为信息源，把模拟特征化为残基级和序列级图描述符，训练代理模型直接从序列预测残基接触图拓扑的系综平均统计，侧重内在无序蛋白的构象统计；分层几何深度学习侧重用图神经网络在空间邻接的原子节点间传递消息，避免手工特征并面向分子动力学轨迹的可扩展分析。前者侧重模拟信息驱动的序列到接触图统计预测，后者侧重原子级空间图消息传递与可扩展分子动力学分析。"
>  },
>  {
>   "jid": "J064",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "context": [
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nct association-conditioned parameter subspace. It then reduces support for the designated target at task outputs and counterfactually rebinds the affected reasoning behavior by discouraging target-bearing or unsupported continuations while favoring valid non-sensitive alternatives. We further introduce CLEAR-R and MLLMU-R to evaluate target leakage, hallucinated reassociation, reasoning preservation, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditione",
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nck-box models, the decoder is trained on a proxy model and transferred to target models. We provide a theoretical analysis of cross-model generalization and demonstrate that our method achieves effective unlearning while preserving general model performance. Experimental results demonstrate that R2F offers a scalable and lightweight alternative for unlearning in pretrained LLMs without requiring full retraining or access to internal parameters.",
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nUnlearning in large foundation models (e.g., LLMs) is essential for enabling dynamic knowledge updates, enforcing data deletion rights, and correcting model behavior. However, existing unlearning methods often require full-model fine-tuning or access to the original training data, which limits their scalability and practicality. In this work, we introduce Recover-to-Forget (R2F), a novel framework for efficient unlearning in LLMs based on reconstructing full-model gradient directions from low-ra",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\non, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous task formulations, while preserving non-sensitive visual reasoning and permitted text-only knowledge."
>   ],
>   "candidate_answer": "R2F 通过从 LoRA 重建全模型梯度方向来实现参数高效遗忘，并可用代理模型训练解码器再迁移到目标模型，面向无需全量重训或访问内部参数的 LLM 遗忘；VKCR 则先定位到紧凑的、关联条件化的参数子空间，再降低指定目标在任务输出中的支持，并通过反事实重绑定抑制目标性或无支持续写、偏向有效非敏感替代，侧重多模态推理模型中的视觉—知识关联编辑。"
>  },
>  {
>   "jid": "J022",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "context": [
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nSeed-Prover: Deep and Broad Reasoning for Automated Theorem Proving",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nEconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nresents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning.",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nlate only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically compare the efficiency of different test-time scaling strategies for ATP models and demonstrate the inefficiency of the current state-of-the-art (SOTA) open-source approaches. We then investigate approaches to significantly reduce token usage and sample passes while maintaining the original performance. Specifically,"
>   ],
>   "candidate_answer": "Seed-Prover 设计了三种测试时推理策略以支持深度和广度推理，并结合 Lean 反馈、已证明引理和自总结迭代精炼证明；EconProver 更关注测试时扩展的经济性，系统比较不同策略效率，目标是在保持原性能的同时减少 token 用量和采样次数。EconProver 的具体策略设计细节我无法确认。"
>  },
>  {
>   "jid": "J077",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "context": [],
>   "candidate_answer": "DSVD 更偏解码期的动态自验证/对比校正，用模型自身验证信号干预生成以降低幻觉；HaluNet 更偏训练一个检测网络，从隐藏表示或不确定性判别幻觉，主要用于检测而非直接解码修正。核心差异是“生成时干预”与“表示/输出判别”。"
>  },
>  {
>   "jid": "J042",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "context": [
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nkey concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, r",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nResponse Attack: Exploiting Contextual Priming to Jailbreak Large Language Models",
>    "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style"
>   ],
>   "candidate_answer": "Response Attack以对话上下文启动为核心组织攻击：先用辅助LLM针对改写后的恶意查询生成轻度有害回答，利用上一轮回答影响后续行为；HILL则把恶意意图改写为学习式、类似普通教育问题的查询，采用确定且模型无关的框架，由关键概念、探索性转换、细节导向询问及可选假设性组成。"
>  },
>  {
>   "jid": "J031",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "context": [],
>   "candidate_answer": "AttentionGS 更侧重用注意力机制引导高斯优化、致密化或可靠性加权，降低对理想视角与干净初始化的依赖；Sparse-View 3D Gaussian Splatting in the Wild 更侧重在稀疏视角和野外条件下结合鲁棒外观建模、不确定性/掩码及几何先验来抑制干扰。核心差异是注意力引导的高斯优化与面向稀疏野外场景的外观—几何鲁棒化。"
>  },
>  {
>   "jid": "J008",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "context": [
>    "Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces\namework designed to resolve conflicts by aligning updates within the optimization subspace. Our approach employs a dual-regularization objective that penalizes conflicting directions and constrains magnitude deviations to ensure consistency with prior knowledge. Additionally, we implement a magnitude-based merging strategy to consolidate sequential adapters into a robust representation without retraining. Experiments on NLP and Vision benchmarks show that PS-LoRA outperforms state-of-the-art met",
>    "CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nE). For each incoming task, CoPre-MoE first learns task-specific MoE to capture specialized capabilities. To eliminate redundancy and reduce parameter growth across tasks, we design a shared-and-private expert architecture. Specifically, we first evaluate functional overlap to selectively consolidate overlapping experts across tasks into a fixed-capacity generic expert pool. We then factorize the remaining task-specific experts into shared projection bases and compact task-specific cores within"
>   ],
>   "candidate_answer": "PS-LoRA通过在优化子空间内对齐更新，并用双重正则惩罚冲突方向、约束幅度偏差，再以基于幅度的合并策略把顺序适配器整合，无需重训练；CoPre-MoE先为每个任务学习专用MoE，再按功能重叠把重叠专家选择性合并进固定容量通用专家池，并把剩余任务专用专家分解为共享投影基和紧凑任务专用核心。"
>  },
>  {
>   "jid": "J029",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "context": [
>    "Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\nUnderstanding the internal organization of neural networks remains a fundamental challenge in deep learning interpretability. We address this challenge by exploring a novel Sparse Mixture of Experts Variational Autoencoder (SMoE-VAE) architecture. We test our model on the QuickDraw dataset, comparing unsupervised expert routing against a supervised baseline guided by ground-truth labels. Surprisingly, we find that unsupervised routing consistently achieves superior reconstruction performance. Th",
>    "Eigenvectors of Experts are Training-free Non-collapsing Routers\nSparse Mixture of Experts (SMoE) architectures improve the training efficiency of Large Language Models (LLMs) by routing input tokens to a selected subset of specialized experts. Despite their remarkable success, both training and inference in SMoE models suffer from the expert collapse issue (Chi et al., 2022), which degrades model performance. Prior studies primarily focus on improving the router; however, such methods rely on training from scratch or fine-tuning, which requires high computat",
>    "Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\nly, the regularization encourages the routing weights of each sample to be close to those of its successful neighbors (whose routing weights lead to correct answers) in a task embedding space. Consequently, samples targeting similar tasks will share similar expert choices across layers. Building such bindings between tasks and experts over different samples is essential to achieve better generalization. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding mo",
>    "Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad",
>    "Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\ns paper, we show that aligning the manifold of routing weights with that of task embedding can effectively reduce the gap and improve MoE LLMs' generalization performance. Our method, \"Routing Manifold Alignment (RoMA)\", introduces an additional manifold regularization term in the post-training objective and only requires lightweight finetuning of routers (with other parameters frozen). Specifically, the regularization encourages the routing weights of each sample to be close to those of its suc"
>   ],
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖真实标签，而是通过无监督训练/重建目标让专家自行识别数据内在的子类别结构；RoMA的路由训练依赖任务嵌入空间中的信息，通过正则化使每个样本的路由权重接近其“成功邻居”（路由权重能导致正确答案的邻居）的路由权重，从而让相似任务样本跨层共享相似的专家选择，且只轻量微调路由器。"
>  },
>  {
>   "jid": "J057",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "context": [],
>   "candidate_answer": "SEMPO中的energy-aware spectral decomposition是模型内的表示处理模块，按频带能量把时序拆成可分别建模的分量；spectral predictability Ω是描述序列谱结构可预测程度的度量/信号，用于评估、筛选或指导预测，并不直接承担分量分解。"
>  },
>  {
>   "jid": "J085",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "context": [
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nrgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT) methods, such as LoRA, enable efficient adaptation to new knowledge. However, they still face challenges in scaling to dynamic learning scenarios and long sequences of tasks, as maintaining one adapter per task introduces complexity and increases the potential for interference. In this paper, we introduce Hierarchical",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nHAM: Hierarchical Adapter Merging for Scalable Continual Learning",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases.",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nt methods, particularly as the number of tasks increases."
>   ],
>   "candidate_answer": "HAM为每个任务训练低秩适配器并配重要性标量，按适配器相似度动态分组，在组内剪枝、缩放并合并适配器，以层级化方式整合任务知识并促进相关任务迁移；参考信息未提及采用closed-form drift compensation的单适配器方案，无法确认其组织任务知识的方式及二者差异。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J080",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "RegCL合并不同领域的SAM适配模块",
      "通过权重优化最小化合并模型与各领域模型预测差异"
    ],
    "reason": "仅覆盖Recurrent-KIF；未说明RegCL的SAM适配模块合并及预测差异最小化引导。"
  },
  {
    "jid": "J041",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明SGTM零掩蔽梯度与RLCP双流深层梯度反转的核心差异。"
  },
  {
    "jid": "J046",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖GeoGraph模拟启发的图描述符与接触统计预测，以及层次方法的原子图消息传递和可扩展分析。"
  },
  {
    "jid": "J064",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖R2F梯度重建与代理迁移，以及VKCR关联子空间定位和反事实重绑定。"
  },
  {
    "jid": "J022",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EconProver的动态Chain-of-Thought切换机制",
      "带可训练前缀的多样并行扩展强化学习"
    ],
    "reason": "Seed-Prover覆盖完整；EconProver仅述经济性目标，遗漏动态CoT切换与可训练前缀并行扩展等策略。"
  },
  {
    "jid": "J077",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分DSVD生成时自验证干预与HaluNet基于隐藏表示和不确定性的检测。"
  },
  {
    "jid": "J042",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖Response Attack的轻度有害回答与上下文启动，以及HILL学习式查询的四个组件。"
  },
  {
    "jid": "J031",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "AttentionGS早期几何注意力与后期纹理注意力的分工",
      "不透明度加权梯度引导高斯致密化",
      "扩散模型结合瞬态掩膜与参考图像细化视图",
      "伪视图生成和稀疏感知高斯复制"
    ],
    "reason": "两侧表述偏泛；遗漏AttentionGS几何/纹理注意力分工及Sparse-View扩散细化、伪视图和稀疏感知复制。"
  },
  {
    "jid": "J008",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖PS-LoRA子空间双重正则与幅度合并，以及CoPre-MoE重叠专家整合和共享私有分解。"
  },
  {
    "jid": "J029",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明SMoE-VAE无标签子类别路由与RoMA基于成功邻居任务嵌入正则的路由选择。"
  },
  {
    "jid": "J057",
    "score": 1,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SEMPO模块建模高能及低能但有信息的频率信号以提升预训练数据利用效率",
      "Ω分层刻画模型族表现并快速初筛大模型或更简单模型"
    ],
    "reason": "覆盖两类对象，但SEMPO用途和Ω的模型族初筛用途表述不完整且有所偏移。"
  },
  {
    "jid": "J085",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "closed-form drift compensation修正分类器过时的单适配器方案",
      "单适配器可超过多适配器及隔离适配器的适用条件"
    ],
    "reason": "HAM机制覆盖完整；未给出closed-form drift compensation单适配器方案及其与HAM的差异。"
  }
]
