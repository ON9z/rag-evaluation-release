# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及新语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于审计新语料是否泄漏旧结论，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 文本能完整回答旧 query 的核心问题，且答案与 gold_answer 的关键结论一致（不需要外部知识）；
> Partial：top10 文本包含与 gold_answer 相关的具体信息，但不足以完整回答/未覆盖关键结论；
> Not：top10 文本不能回答旧 query；
> 注意：不要仅因同主题/同术语就给 Partial；只有确实包含相关具体信息但不足时才 Partial。
> 只输出一个 ```json 代码块，数组，每项恰好 4 键：{"idx":0,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "idx": 45,
>   "query": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",
>   "gold_answer": "基于基因表达知识图谱的方法把多个基因表达数据集与领域知识通过知识图谱整合，再用知识图谱嵌入向量输入图神经网络和多层感知机，在三类设置下改善患者诊断。KEEP先从知识图谱生成嵌入，再用患者记录的带正则化训练自适应融入经验模式并保留本体关系，最终嵌入无需任务特定辅助训练或端到端训练，可服务多个下游应用。差异在于前者把跨数据集知识嵌入直接送入GNN或MLP完成患者诊断，后者在KG嵌入后用临床记录正则化适配并生成通用临床代码嵌入。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.01533",
>     "text": "A Diffusion-Based Method for Learning the Multi-Outcome Distribution of Medical Treatments"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2608.25773",
>     "text": "Drift-Aware Multimodal User Representation Learning via Multi-Scale Temporal Modeling and Sparse Mixture-of-Experts"
>    },
>    {
>     "doc_id": "arxiv:2506.01533",
>     "text": "To the best of our knowledge, DIME is the first neural method tailored to learn the joint, multi-outcome distribution of medical treatments. Across various experiments, we demonstr"
>    },
>    {
>     "doc_id": "arxiv:2506.01533",
>     "text": "single-outcome settings, despite the fact that medical data often include multiple, interdependent outcomes. To address this limitation, we propose a novel diffusion-based method c"
>    },
>    {
>     "doc_id": "arxiv:2512.06520",
>     "text": "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics"
>    },
>    {
>     "doc_id": "arxiv:2612.41086",
>     "text": "DAIMON: label-free transfer learning for interatomic potentials and electronic couplings across chemical spaces"
>    },
>    {
>     "doc_id": "arxiv:2509.16101",
>     "text": "Personalized Federated Learning with Heat-Kernel Enhanced Tensorized Multi-View Clustering"
>    },
>    {
>     "doc_id": "arxiv:2509.16101",
>     "text": "ration of heat-kernel methods with tensor decomposition in a federated setting offers a novel approach for effective multi-view data analysis while ensuring data privacy."
>    }
>   ]
>  },
>  {
>   "idx": 46,
>   "query": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？",
>   "gold_answer": "UniRec让预排序与排序两个融合代理共享部分输入嵌入并在同一计算图中传递梯度，再以双轴偏好对齐和属性组相对正则协调两阶段；UniMixer-V2通过nUniMixer-Seq在单一模块内共同缩放特征交互与序列建模，并以UI-nUniMixer-Seq共享用户侧计算。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "se to propose ModHiFi, an algorithm for model modification that requires no training data or loss function access. ModHiFi-P, for structured pruning, achieves an 11% speedup over t"
>    },
>    {
>     "doc_id": "arxiv:2509.23190",
>     "text": "er-client game admits a unique equilibrium, and analyze how clients' multi-dimensional attributes - such as non-IID degrees and privacy budgets - jointly affect system efficiency. "
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "NextFlow: Unified Sequential Modeling Activates Multimodal Understanding and Generation"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "the distinct nature of modalities - where text is strictly sequential and images are inherently hierarchical - we retain next-token prediction for text but adopt next-scale predict"
>    },
>    {
>     "doc_id": "arxiv:2512.01358",
>     "text": "This paper presents a modality-augmented fine-tuning framework designed to adapt foundation robot policies to diverse humanoid embodiments. We validate our approach across two dist"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "Uni-Hema: Unified Model for Digital Hematopathology"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth"
>    },
>    {
>     "doc_id": "arxiv:2503.06900",
>     "text": "high-quality 3D object geometry and rendering results in the text-to-3D task."
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "ties of multi-scale generation through a robust training recipe. Furthermore, we introduce a prefix-tuning strategy for reinforcement learning. Experiments demonstrate that NextFlo"
>    }
>   ]
>  },
>  {
>   "idx": 47,
>   "query": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
>   "gold_answer": "Demystifying Long Chain-of-Thought Reasoning in LLMs强调可验证奖励信号与奖励塑造，并显示对含噪网页抽取答案施加过滤机制在OOD STEM等任务上有潜力；CoT-Evo从多个LLM thinkers构建推理轨迹池，加入自动检索的领域知识，并用新颖性驱动选择、反思重组和变异迭代精炼，以答案正确性、连贯性和知识利用度作适应度筛选。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "LLMs have demonstrated strong mathematical reasoning abilities by leveraging reinforcement learning with long chain-of-thought, yet they continue to struggle with theorem proving d"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "Large Language Models (LLMs) with extended context windows promise direct reasoning over long documents, reducing the need for chunking or retrieval. Constructing annotated resourc"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "In embodied artificial intelligence, enabling heterogeneous robot teams to execute long-horizon tasks from high-level instructions remains a critical challenge. While large languag"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2511.18463",
>     "text": "Sufficient visual perception is the foundation of video reasoning. Nevertheless, existing Video Reasoning LLMs suffer from perception shortcuts, relying on a flawed single-step per"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "tural Language (NL) with Formal Language (FL) verification feedback. To solve these issues, we propose MA-LoT: Multi-Agent Lean-based Long Chain-of-Thought framework, (to the best "
>    }
>   ]
>  },
>  {
>   "idx": 48,
>   "query": "推理规模对链式思维压缩效果与扰动稳健性的制约方式有何不同？",
>   "gold_answer": "两项研究都把链式思维的规模作为关键变量，但落点不同：一项发现压缩指令下推理长度与准确率存在普遍权衡，且每题存在决定成功所需的最小词元复杂度，提示压缩策略远未达到理论极限；另一项给出在输出波动可接受时输入扰动的上界，并证明该上界随链式思维推理步数增加而提高，但即使无限长也不能消除扰动影响。因此，推理规模一方面关联解题所需的最小词元阈值与压缩空间，另一方面关联对输入扰动的容许范围，却无法把扰动影响归零。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "GateTS: Versatile and Efficient Forecasting via Attention-Inspired routed Mixture-of-Experts"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "uided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain "
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "Mixture of Experts (MoE) models scale capacity but often suffer from representation collapse and gradient instability. We propose Dynamic Subspace Composition (DSC), a framework th"
>    },
>    {
>     "doc_id": "arxiv:2512.03915",
>     "text": "A Theoretical Framework for Auxiliary-Loss-Free Load Balancing of Sparse Mixture-of-Experts in Large-Scale AI Models"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "t inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent"
>    }
>   ]
>  },
>  {
>   "idx": 49,
>   "query": "长短推理链的自适应切换为何可能比统一采用链式思维更可取？",
>   "gold_answer": "链式思维的效果随任务和模型而变，对已有显式推理能力的模型，额外提示链式思维往往只带来很少甚至没有准确率收益，却显著增加时间和词元消耗；而按题目复杂度自适应选择长链或短链推理，可以在保持性能基本不损的情况下按需使用长推理。两者结合说明，与其一律请求逐步推理，不如把长链留给更需要的问题，从而减少低收益的额外开销。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "tural Language (NL) with Formal Language (FL) verification feedback. To solve these issues, we propose MA-LoT: Multi-Agent Lean-based Long Chain-of-Thought framework, (to the best "
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2501.17901",
>     "text": "nd transformer-based approaches. Control experiments with sequence shuffling and amino acid counts confirm that fingerprints, though inherently local, suffice for robust peptide pr"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "To address the performance limitations of the Segment Anything Model (SAM) in specific domains, existing works primarily adopt adapter-based one-step adaptation paradigms. However,"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, w"
>    }
>   ]
>  },
>  {
>   "idx": 50,
>   "query": "XIFBench与LexInstructEval在细粒度指令约束的建模和判定机制上有何差异？",
>   "gold_answer": "XIFBench围绕多语言指令设置内容、风格、情境、格式和数值等附加约束，并用英语需求作为跨语言语义锚点，辅以文化可及性标注和约束级翻译校验来实现一致判定；LexInstructEval则以形式化规则语法把复杂词汇指令还原为“过程—关系—值”三元组，并通过透明的程序化引擎自动核验，从而系统生成和客观检查细粒度组合约束。二者分别侧重量化跨语言约束条件与形式化验证词汇组合。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "t inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent"
>    },
>    {
>     "doc_id": "arxiv:2608.06246",
>     "text": "ifficult to compare methods or describe how a trained model has been modified. This survey synthesizes the post-training adaptation literature and introduces a six-dimensional taxo"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "IMProofBench: Benchmarking AI on Research-Level Mathematical Proof Generation"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "cratic, narrowly-used structures involved in solving tasks like math and fact retrieval."
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "Equation discovery from data is a core challenge in machine learning for science, requiring the recovery of concise symbolic expressions that govern complex physical and geometric "
>    },
>    {
>     "doc_id": "arxiv:2510.01185",
>     "text": "a novel router regularization technique that directly shapes routing probability distributions by matching expert assignments to a target Dirichlet prior. DPSL offers fine-grained "
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "te this limitation: they focus on scalar functions, ignore domain grounding, and rely on brittle string-matching based metrics that fail to capture scientific equivalence. We intro"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "tation forms. Each task includes ground-truth equations, variable semantics, and synthetically sampled three dimensional data. Unlike prior SR datasets, our tasks reflect surface-l"
>    }
>   ]
>  },
>  {
>   "idx": 51,
>   "query": "在检索结果不可靠的RAG中，CompSelect与Finetune-RAG的作用侧重有何不同？",
>   "gold_answer": "CompSelect先提取并重排可能线索，再截断至足以回答的最小线索集，从而降低推理延迟并提升问答表现，同时显示对不可靠检索较稳健；Finetune-RAG则用模拟真实检索缺陷的数据训练模型，使模型在混入无关内容时更能抵抗幻觉，提高事实准确率。前者侧重筛选和组织送入模型的证据以降低推理成本，后者侧重增强模型面对无关检索内容时的输出忠实性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "s CNNs and well-trained Transformers (which, contrary to existing literature, we find exhibit Lipschitz continuity). This motivates using the locally reconstructive behavior of com"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, w"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "e-Gated Simplex Interpolation to ensure continuity at the identity. Unlike standard Mixture-of-LoRAs, which incurs O(M rd) parameter complexity by retrieving independent rank-r mat"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "QLoRA effectively combines low-bit quantization and LoRA to achieve memory-friendly fine-tuning for large language models (LLM). Recently, methods based on SVD for continuous updat"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    }
>   ]
>  },
>  {
>   "idx": 52,
>   "query": "GODE与GOProteinGNN在融合结构与知识图谱信息的方式上有何不同？",
>   "gold_answer": "GODE把分子同时视为自身图结构和更大分子知识图谱中的节点，预训练两个作用于不同图结构的GNN，并以对比学习融合分子图与对应知识图谱子结构，从而提升分子性质预测；GOProteinGNN则把蛋白质知识图谱信息融入蛋白质语言模型生成氨基酸级表示的过程，并进一步在训练中学习整个蛋白质知识图谱，以捕获超越三元组的关系依赖。前者强调分子局部图与知识图谱子结构的双层对比对齐，后者强调从氨基酸到整蛋白并利用完整知识图谱的跨层次整合。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "Recent studies suggest that Visual Language Models (VLMs) hold great potential for tasks such as automated medical diagnosis. However, processing complex three-dimensional (3D) mul"
>    },
>    {
>     "doc_id": "arxiv:2511.09827",
>     "text": "out the need for paired human-scene data. Central to our method is a Gaussian-aligned motion module that synthesizes motion without explicit scene geometry, using opacity-based cue"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2510.00774",
>     "text": "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins"
>    },
>    {
>     "doc_id": "arxiv:2510.22008",
>     "text": "Computationally predicting protein-protein interactions (PPIs) is challenging due to the lack of integrated, multimodal protein representations. DPEB is a curated collection of 22,"
>    },
>    {
>     "doc_id": "arxiv:2504.21336",
>     "text": "mizing AI-assisted biomedical image analysis."
>    },
>    {
>     "doc_id": "arxiv:2601.07415",
>     "text": "Drug discovery represents a time-consuming and financially intensive process, and virtual screening can accelerate it. Scoring functions, as one of the tools guiding virtual screen"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "driving signals and the actual human subject, resulting in multi-view and temporal inconsistencies. Our approach bridges this gap by combining the reconstruction power of regressio"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "GAS: Generative Avatar Synthesis from a Single Image"
>    },
>    {
>     "doc_id": "arxiv:2509.03800",
>     "text": "MedVista3D: Vision-Language Modeling for Reducing Diagnostic Errors in 3D CT Disease Detection, Understanding and Reporting"
>    }
>   ]
>  },
>  {
>   "idx": 53,
>   "query": "TyDi QA-WANA与CUS-QA对翻译的依赖程度有何不同？",
>   "gold_answer": "TyDi QA-WANA直接以各语言变体收集数据而不使用翻译；CUS-QA则先由母语者创作题目与答案，并附有英语翻译。因此前者对翻译没有依赖，后者包含英语翻译版本。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness"
>    },
>    {
>     "doc_id": "arxiv:2509.25241",
>     "text": "s, offering an efficient pathway for adapting LLMs to specialized domains. Our work highlights the potential of low-rank fine-tuning strategies to bridge the gap between general-pu"
>    },
>    {
>     "doc_id": "arxiv:2509.25080",
>     "text": "Towards a Certificate of Trust: Task-Aware OOD Detection for Scientific AI"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "Faithful and Robust LLM-Driven Theorem Proving for NLI Explanations"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "HalluClean: A Unified Framework to Combat Hallucinations in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "dels for challenging fluid dynamics problems. We also demonstrate that PiT-PO empowers small-scale models to outperform closed-source giants, democratizing access to high-performan"
>    }
>   ]
>  },
>  {
>   "idx": 54,
>   "query": "多语言视觉语言模型在文化差异上的实际对齐表现与现有跨语言评测的取向之间呈现怎样的关系？",
>   "gold_answer": "多语言视觉语言模型在实际标注对齐上更贴近美国文化而非其他文化；现有跨语言评测则多以语义一致性为先的翻译式路径为主。两者共同表明模型的跨文化表现与评测取向之间存在文化意识缺口。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.16541",
>     "text": "of LLMs such as ChatGPT and the LLaMA series. Our analysis reveals how topic distribution and web resource availability influence hallucination frequency, uncovering language-speci"
>    },
>    {
>     "doc_id": "arxiv:2503.16541",
>     "text": "Hallucinations in generative AI, particularly in Large Language Models (LLMs), pose a significant challenge to the reliability of multilingual applications. Existing benchmarks for"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "With the emergence of strong vision language capabilities, multimodal large language models (MLLMs) have demonstrated tremendous potential for real-world applications. However, the"
>    },
>    {
>     "doc_id": "arxiv:2605.04515",
>     "text": "Video Large Language Models (Video-LLMs) excel in general video understanding but often base physical judgments on event expectations rather than observations. We find that they no"
>    },
>    {
>     "doc_id": "arxiv:2509.15389",
>     "text": "Large Audio Language Models (LALMs) have emerged as powerful tools for speech-related tasks but remain underexplored for fine-tuning, especially with limited speech data. To bridge"
>    },
>    {
>     "doc_id": "arxiv:2509.03800",
>     "text": "with precise localized detection, global volume-level reasoning, and semantically consistent natural language reporting. However, existing 3D vision-language models are unable to m"
>    },
>    {
>     "doc_id": "arxiv:2502.19982",
>     "text": "In this paper, we investigate knowledge forgetting in large language models with a focus on its generalisation--ensuring that models forget not only specific training samples but a"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "Natural language explanations play a fundamental role in Natural Language Inference (NLI) by revealing how premises logically entail hypotheses. Recent work has shown that the inte"
>    }
>   ]
>  },
>  {
>   "idx": 55,
>   "query": "多语神经机器翻译解决新语言接入和其他语言零样本翻译问题所用的核心机制有何不同？",
>   "gold_answer": "新语言接入把任务视为模仿学习，借助专家模型生成伪平行语料并模仿数据分布和翻译行为以减轻遗忘；其他语言零样本翻译则从表征转移切入，使用语言特定的低秩嵌入和对比学习提升转移。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "Natural language explanations play a fundamental role in Natural Language Inference (NLI) by revealing how premises logically entail hypotheses. Recent work has shown that the inte"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "While safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning ca"
>    },
>    {
>     "doc_id": "arxiv:2508.03365",
>     "text": "Audio language models (ALMs) increasingly mediate human-AI interaction, yet safety mechanisms that rely on text or transcribed speech may overlook vulnerabilities specific to acous"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "luations across 50 languages emphasize GLAP's advanced multilingual capabilities. Finally, multilingual sound and music understanding is evaluated across four languages. Checkpoint"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "Large language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermi"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "1K question-answer pairs, and is built upon Hema-Former, a multimodal module that bridges visual and textual representations at the hierarchy level for the different tasks (detecti"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "GLAP: General contrastive audio-text pretraining across domains and languages"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning"
>    }
>   ]
>  },
>  {
>   "idx": 56,
>   "query": "链式推理中单个标记所承担的推理功能会如何影响长链推理压缩对信息保留单位的选择？",
>   "gold_answer": "对链式推理标记作用的研究表明，仅保留存放中间结果的标记即可取得相近表现，说明关键中间信息可由少数标记承担；而长链压缩发现标记级做法会损失反思等局部推理信号或造成不连贯，因此采用块内压缩与块间搜索来兼顾局部信息与连贯性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "t inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "upport long sequences, we propose a hybrid KV cache compression strategy combining early-layer truncation with chunk-level selective retention, reducing the KV cache size by over 9"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "Long-context large language model (LLM) inference has become the norm for today's AI applications. However, it is severely bottlenecked by the increasing memory demands of its KV c"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    }
>   ]
>  },
>  {
>   "idx": 57,
>   "query": "LLM裁判在模型对齐评估和测试时扩展中筛选或改进回答的有效性有何差异？",
>   "gold_answer": "LLM裁判在模型对齐评估中受提示模板显著影响且与人类评价仅呈中等一致；在测试时扩展中则在重排阶段可与结果奖励模型竞争，但在束搜索中持续逊于过程奖励模型，其自然语言批评也难以有效引导改进。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "summarization, math word problems, and contradiction detection. Experimental results show that HalluClean significantly improves factual consistency and outperforms competitive bas"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Recent advances in large language models (LLMs) have shown promise in formal theorem proving, yet evaluating semantic correctness remains challenging. Existing evaluations rely on "
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2510.26027",
>     "text": "mporal reasoning and outperforms existing models in video question answering tasks, specifically in action recognition. We improve on benchmarks including VITATECS, MVBench, and Vi"
>    },
>    {
>     "doc_id": "arxiv:2510.26027",
>     "text": "is work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    }
>   ]
>  },
>  {
>   "idx": 58,
>   "query": "强化学习在个性化对话与临床问诊中改进多轮交互策略的机制有何不同？",
>   "gold_answer": "个性化对话将基于用户模型的内在奖励用于促使代理主动推断用户特质并提升用户模型精度；临床问诊则由医生代理在多轮医患互动中依据咨询评估器奖励持续优化提问策略。两者一个侧重推断个体特质，一个侧重动态采集临床信息。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.02912",
>     "text": "Robust coordination is critical for effective decision-making in multi-agent systems, especially under partial observability. A central question in Multi-Agent Reinforcement Learni"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2507.12652",
>     "text": "unique co-adaptive dynamics of sequential-user neural decoding."
>    },
>    {
>     "doc_id": "arxiv:2608.25773",
>     "text": "amically selects and aggregates a sparse subset of relevant experts for each user. To enable stable and effective optimization, we further introduce a three-stage training strategy"
>    },
>    {
>     "doc_id": "arxiv:2608.25773",
>     "text": "interest prediction and interaction prediction tasks."
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "ificing practical deployability."
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2603.14271",
>     "text": "ine how adaptation choices interact with validation protocols, calibration stability, multi-institutional deployment, and regulatory oversight. By reframing adaptation as a process"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "Efficient and Sharp Off-Policy Learning under Unobserved Confounding"
>    },
>    {
>     "doc_id": "arxiv:2506.01533",
>     "text": "To the best of our knowledge, DIME is the first neural method tailored to learn the joint, multi-outcome distribution of medical treatments. Across various experiments, we demonstr"
>    }
>   ]
>  },
>  {
>   "idx": 59,
>   "query": "长文档摘要的规划式生成与输出位置分析共同揭示了哪些忠实性失效环节？",
>   "gold_answer": "规划引导式摘要中计划本身与摘要一样可能产生幻觉，因而不能保证摘要是忠实的；位置分析则发现长回答中的幻觉偏向后段集中。两者共同指出忠实性失效可出现在计划层和输出后段。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "nes and evaluate it across six tasks, including text-to-image generation, text/image-to-video generation, image/video editing, and in-context video generation, each requiring preci"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "ration. We probe the planning capabilities of the agent, and find in its memory evidence for somewhat precise plans over a limited horizon. Furthermore, we show in a post-hoc analy"
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2509.22720",
>     "text": "Designing realistic multi-object scenes requires not only generating images, but also planning spatial layouts that respect semantic relations and physical plausibility. On one han"
>    },
>    {
>     "doc_id": "arxiv:2609.03565",
>     "text": "Reacher. Our ablation further shows that adding state alignment consistently improves planning success over IDM alone across all four tasks. Although LeWorldModel, our primary base"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "y reduction across various DiT-based image and video generation models, while incurring negligible quality degradation."
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ct association-conditioned parameter subspace. It then reduces support for the designated target at task outputs and counterfactually rebinds the affected reasoning behavior by dis"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":45,"label":"Not","evidence":"候选均未涉及KEEP、基因表达知识图谱或患者数据融合机制。","doc_ids":[]},
  {"idx":46,"label":"Not","evidence":"候选未出现UniRec、UniMixer-V2或其联合优化结构。","doc_ids":[]},
  {"idx":47,"label":"Not","evidence":"候选未说明两方法获取长链推理轨迹的具体处理流程。","doc_ids":[]},
  {"idx":48,"label":"Not","evidence":"候选多为推测解码、MoE等，未涉及CoT压缩与扰动稳健性。","doc_ids":[]},
  {"idx":49,"label":"Not","evidence":"候选未涉及长短推理链自适应切换与统一CoT的收益比较。","doc_ids":[]},
  {"idx":50,"label":"Not","evidence":"候选未出现XIFBench、LexInstructEval或细粒度指令约束判定。","doc_ids":[]},
  {"idx":51,"label":"Not","evidence":"候选未说明CompSelect或Finetune-RAG在不可靠检索RAG中的作用。","doc_ids":[]},
  {"idx":52,"label":"Not","evidence":"候选未出现GODE、GOProteinGNN或二者融合结构与知识图谱的差异。","doc_ids":[]},
  {"idx":53,"label":"Not","evidence":"候选未涉及TyDi QA-WANA、CUS-QA或其翻译依赖程度。","doc_ids":[]},
  {"idx":54,"label":"Not","evidence":"候选未涉及多语言视觉语言模型的文化对齐或跨语言评测取向。","doc_ids":[]},
  {"idx":55,"label":"Not","evidence":"候选未涉及多语神经机器翻译的新语言接入与零样本翻译机制。","doc_ids":[]},
  {"idx":56,"label":"Not","evidence":"候选多为KV缓存与推测解码，未涉及CoT标记功能及压缩单位选择。","doc_ids":[]},
  {"idx":57,"label":"Not","evidence":"候选未涉及LLM裁判在模型对齐评估和测试时扩展中的有效性差异。","doc_ids":[]},
  {"idx":58,"label":"Not","evidence":"候选未涉及个性化对话或临床问诊中多轮交互策略的强化学习机制。","doc_ids":[]},
  {"idx":59,"label":"Not","evidence":"候选未涉及长文档摘要规划生成或输出位置与忠实性失效分析。","doc_ids":[]}
]
```
