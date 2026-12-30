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
>   "idx": 30,
>   "query": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？",
>   "gold_answer": "MULTITAT从3个主流TATQA数据集中采样数据；m3TQA则先整理50张中英文真实世界表格作为源数据。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": "Pathology reports serve as the definitive record for breast cancer staging, yet their unstructured format impedes large-scale data curation. While Large Language Models (LLMs) offe"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2505.21930",
>     "text": "Efficient Ensemble for Fine-tuning Language Models on Multiple Datasets"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "1K question-answer pairs, and is built upon Hema-Former, a multimodal module that bridges visual and textual representations at the hierarchy level for the different tasks (detecti"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "Large Language Models (LLMs) with extended context windows promise direct reasoning over long documents, reducing the need for chunking or retrieval. Constructing annotated resourc"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "Multimodal large reasoning models (MLRMs) integrate visual inputs with textual and parametric knowledge, allowing sensitive information to be accessed through cross-modal associati"
>    },
>    {
>     "doc_id": "arxiv:2505.21930",
>     "text": "This paper develops an ensemble method for fine-tuning a language model to multiple datasets. Existing methods, such as quantized LoRA (QLoRA), are efficient when adapting to a sin"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "Large language models have transformed many applications but remain expensive to train. Sparse Mixture of Experts (MoE) addresses this through conditional computation, with Expert "
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    }
>   ]
>  },
>  {
>   "idx": 31,
>   "query": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
>   "gold_answer": "GRIT训练一个大语言模型，通过指令区分并同时处理生成与嵌入任务；面向BERT的表示塑造方法则针对预训练模型测试token聚合和表示后处理等技术来提取句子嵌入。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2609.39839",
>     "text": "Class-Incremental Learning (CIL) aims to continuously learn new classes without forgetting previously acquired knowledge. Parameter-efficient fine-tuning with pre-trained models re"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "ng methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that merges currently training models with earlier checkpoints during the course of "
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "Pre-trained visual models have become fundamental in computer vision, but they face challenges in continual learning scenarios where data and tasks evolve over time. Low-Rank Adapt"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "Mixture of Experts (MoE) pretraining is more scalable than dense Transformer pretraining, because MoEs learn to route inputs to a sparse set of their feedforward parameters. Howeve"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "Soup to go: mitigating forgetting during continual learning with model averaging"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "ies of parameters for each gradient step. Furthermore, our method outperforms common merging techniques such as Task Arithmetic, TIES Merging, and WiSE-FT, as well as other penalty"
>    },
>    {
>     "doc_id": "arxiv:2605.25166",
>     "text": "and often unstable during downstream adaptation. We propose AME-TS, a structure-guided sparse time series foundation model that aligns expert routing with interpretable temporal st"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    }
>   ]
>  },
>  {
>   "idx": 32,
>   "query": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？",
>   "gold_answer": "Think When You Need通过长度与质量比较构造奖励来约束推理链，使模型在保持正确性的同时生成更简洁解释；多位乘法和动态规划任务上的分析则发现只保留存储中间结果的token即可获得相当性能，且中间结果以潜在形式保存也不影响表现。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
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
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "nd long-term coherence in proof generation, with which past methods struggle. We do this by leveraging emergent formal reasoning ability in Long CoT using our novel LoT-Transfer Le"
>    },
>    {
>     "doc_id": "arxiv:2511.01695",
>     "text": "The growing demand for on-device large language model (LLM) inference highlights the need for efficient mobile edge computing (MEC) solutions, especially in resource-constrained se"
>    }
>   ]
>  },
>  {
>   "idx": 33,
>   "query": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？",
>   "gold_answer": "Imit-MNMT借助专家模型生成伪平行语料，并用语言特定加权和翻译行为模仿来扩展新语言且减轻遗忘；灾难性遗忘条件研究发现模型与数据规模的相对比例是主要决定因素，指令遵循能力比架构更关键，跨语言对齐也可缓解遗忘。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2509.22263",
>     "text": "Large language models trained on web-scale data can memorize private or sensitive knowledge, raising significant privacy risks. Although some unlearning methods mitigate these risk"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "sults highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgent need for more robust defences against cross-modal threats."
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "While safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning ca"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "Speculative decoding accelerates Large Language Model (LLM) inference by verifying multiple drafted tokens in parallel. However, for Mixture-of-Experts (MoE) models, this paralleli"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2607.09287",
>     "text": "Large language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signa"
>    }
>   ]
>  },
>  {
>   "idx": 34,
>   "query": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？",
>   "gold_answer": "零样本长度可控摘要策略通过长度近似、目标调整、样本过滤和自动修订等推理期方法改善长度遵循，无需微调模型或改动架构；PRE则把与三角不耐烦信号相连的连续进度比例嵌入集成进标准Transformer架构来实现稳定的长度控制。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.10293",
>     "text": "Physically Aware 360$^\\circ$ View Generation from a Single Image using Disentangled Scene Embeddings"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "ptation across different datasets and domains. Equipped with these modules, SEMPO significantly reduces both pre-training data scale and model size, while achieving strong generali"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "ion has emerged as a central bottleneck. Existing approaches fall into two categories. One exposes the agent's reasoning to the entire skill collection; the other performs skill re"
>    },
>    {
>     "doc_id": "arxiv:2504.00142",
>     "text": "y incorporating curvature-aware aggregation functions that preserve the Lorentzian metric tensor, ensuring embeddings remain constrained within the hyperbolic space by proposing a "
>    },
>    {
>     "doc_id": "arxiv:2512.10293",
>     "text": "rk distinctly differentiates between isotropic and anisotropic contributions inside a Gaussian Splatting backbone. We implement a dual-branch conditioning framework, one optimized "
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "ty-ratio refitting yields exact empirical balancing over the learned basis space.\nWe establish non-asymptotic convergence guarantees for density ratio estimation, with convergence "
>    },
>    {
>     "doc_id": "arxiv:2511.02826",
>     "text": "amily: a compact and efficient PLUTO-4S model optimized for multi-scale deployment using a FlexiViT setup with 2D-RoPE embeddings, and a frontier-scale PLUTO-4G model trained with "
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "Progress in Embodied AI has made it possible for end-to-end-trained agents to navigate in photo-realistic environments with high-level reasoning and zero-shot or language-condition"
>    }
>   ]
>  },
>  {
>   "idx": 35,
>   "query": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？",
>   "gold_answer": "TREC Deep Learning 2019 的重标注显示，判断者分歧未改变系统排名，但新相关性判断会使部分模型明显退化，因此测试集需经受重复使用后的有效性检验；NeuCLIRBench 则以大规模判断、单语/跨语言/多语言场景和强神经检索融合基线来增强区分力并减少对 BM25 的依赖。二者分别从失效风险与覆盖和基线设计两方面互补。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "st to the most sophisticated. We design an Omni-Knowledge Indexing module that extracts and organizes multi-modal information into three databases: (1) a text base built from clip "
>    },
>    {
>     "doc_id": "arxiv:2608.06246",
>     "text": "s how adaptation strategies evolve from traditional machine learning through deep learning, foundation models, large language models, and multimodal large language models. It also "
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "Inverse design is a central goal in much of science and engineering, including frequency-selective surfaces (FSS) that are critical to microelectronics for telecommunications and o"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "3D reconstruction and view synthesis are foundational problems in computer vision, graphics, and immersive technologies such as augmented reality (AR), virtual reality (VR), and di"
>    },
>    {
>     "doc_id": "arxiv:2510.00774",
>     "text": "While deep learning has revolutionized the prediction of rigid protein structures, modelling the conformational ensembles of Intrinsically Disordered Proteins (IDPs) remains a key "
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "Continual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can "
>    },
>    {
>     "doc_id": "arxiv:2512.06520",
>     "text": "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "Modern security analytics are increasingly powered by deep learning models, but their performance often degrades as threat landscapes evolve and data representations shift. While c"
>    }
>   ]
>  },
>  {
>   "idx": 36,
>   "query": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
>   "gold_answer": "MMOA-RAG 把查询重写、文档检索、文档过滤和答案生成等模块视作多智能体，以多智能体强化学习围绕最终答案的 F1 等统一奖励协调各模块；Finetune-RAG 则微调语言模型，并用模拟真实检索缺陷的 RAG 训练数据增强其抗幻觉能力。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "AdaVideoRAG: Omni-Contextual Adaptive Retrieval-Augmented Efficient Long Video Understanding"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "licated training with both the main forecasting loss and auxiliary load-balancing losses, along with careful routing/temperature tuning, which hinders practical adoption. In this p"
>    },
>    {
>     "doc_id": "arxiv:2605.13247",
>     "text": "EMO: Frustratingly Easy Progressive Training of Extendable MoE"
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "ation. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding models) with solution generation (by MoE LLMs). In experiments, we finetune router"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "d reasoning ability. To evaluate deep understanding, we further construct the HiVU benchmark. Experiments show that AdaVideoRAG significantly improves both efficiency and accuracy "
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "sults highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgent need for more robust defences against cross-modal threats."
>    },
>    {
>     "doc_id": "arxiv:2605.30992",
>     "text": "er; however, such methods rely on training from scratch or fine-tuning, which requires high computational and data-processing costs. Furthermore, we demonstrate that, despite these"
>    }
>   ]
>  },
>  {
>   "idx": 37,
>   "query": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？",
>   "gold_answer": "ZIP 在词级零样本指令提示中发现任务相关词的重要性层级，名词常占显著词多数，且词重要性与模型表现反向；心理学构念识别的提示策略实验则发现构念定义、任务框架和示例比 persona、思维链等更能影响分类效果。两者都表明提示的具体构成会影响 LLM，但前者聚焦单个词跨任务规律，后者聚焦分类提示要素和策略选择。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, w"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "Open weight models, which are ubiquitous, rarely provide access to their training data or loss function. This makes modifying such models for tasks such as pruning or unlearning co"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "his threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code a"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "ving model performance. QR-Adaptor does not minimize quantization error but treats precision and rank allocation as a discrete optimization problem guided by actual downstream perf"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "se to propose ModHiFi, an algorithm for model modification that requires no training data or loss function access. ModHiFi-P, for structured pruning, achieves an 11% speedup over t"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    }
>   ]
>  },
>  {
>   "idx": 38,
>   "query": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",
>   "gold_answer": "查询级扰动分析表明，常用检索器在轻微查询变化下也可能显著退化，需在通用和领域数据及端到端问答中检查各模块鲁棒性；关于检索作用的分析则指出，随着 LLM 规模与能力提升，传统 RAG 的相对优势会减弱，但在信息快速演化或领域特定而 LLM 单独不足时 RAG 仍能带来明显提升。因此判断适用性要同时权衡查询端可靠性与 LLM 自身能力缺口。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "Recursive Semantic Divergence for LLM Agent Consistency"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "Generative Skill Composition for LLM Agents"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    }
>   ]
>  },
>  {
>   "idx": 39,
>   "query": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",
>   "gold_answer": "长上下文窗口能改善输入整合，却不稳定增强临床推理，RAG 只在部分情形改善幻觉且不能完全解决局限，模型在时间进展和罕见病预测上仍困难；长文档摘要则显示幻觉更集中于生成回应后段。改善长回应忠实性因此既要强化时间推理与检索使用，也要针对结尾段设计缓解和评估机制。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.08078",
>     "text": "AugSeg consistently outperforms existing methods under limited-sample conditions. The results highlight the effectiveness of incorporating wavelet-domain augmentation and contextua"
>    },
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "ential to improve the accuracy and reliability of medical VLM-based analysis."
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2509.20271",
>     "text": "respectively. These results demonstrate its superior generalization and clinical utility, offering a substantial advancement toward reliable and scalable breast cancer screening an"
>    },
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "rst, learnable anomaly-aware tokens (<Ano>) encourage the model to focus on abnormal regions and build more discriminative lesion centered representations. Second, inter image diff"
>    },
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "onding textual attributes into an information-dense prompt to support VLM inference. Extensive experiments were conducted to validate the effectiveness of the Hilbert-VLM model. On"
>    },
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": "Pathology reports serve as the definitive record for breast cancer staging, yet their unstructured format impedes large-scale data curation. While Large Language Models (LLMs) offe"
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "licated training with both the main forecasting loss and auxiliary load-balancing losses, along with careful routing/temperature tuning, which hinders practical adoption. In this p"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    }
>   ]
>  },
>  {
>   "idx": 40,
>   "query": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
>   "gold_answer": "GLoSS 先用基于 4-bit 量化并采用 LoRA 微调的 LLaMA-3 生成查询，再以语义搜索检索超出词面匹配的相关物品；IntuRec 先从用户历史生成候选集合作为推荐直觉，再经自注意力和交叉注意力转化为偏好对齐的直觉嵌入，用作潜在推理起点。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "ng with problem complexity, which demonstrates that even the state-of-the-art LLMs have limited ability to generate solutions or formal programs. We present our detailed analysis a"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2504.16918",
>     "text": "OptimAI: Optimization from Natural Language Using LLM-Powered AI Agents"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "chieving competitive performance on standard audio-text retrieval benchmarks like Clotho and AudioCaps, while significantly surpassing existing methods in speech retrieval and clas"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "Large language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermi"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "summarization, math word problems, and contradiction detection. Experimental results show that HalluClean significantly improves factual consistency and outperforms competitive bas"
>    }
>   ]
>  },
>  {
>   "idx": 41,
>   "query": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
>   "gold_answer": "DualSpec在压缩前学习有向物品关系，并用一个线性教师同时预测下一物品和重建原始语言嵌入，再把教师分数蒸馏给能依据上下文调整物品影响的神经学生。CVGR^2则保留多个独立构造的SID视图并加入稠密表示，以补回量化损失，同时用LBF先建立互补预测能力再引入更易利用的信号，避免联合训练偏向单一路径。因此关键差异是前者在压缩前建模关系并蒸馏，后者以多视图、稠密细化和分阶段融合来保留互补信息。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "MoE-Spec: Expert Budgeting for Efficient Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2504.10331",
>     "text": "ian. Compared to state-of-the-art NeRF-based methods, LL-Gaussian achieves up to 2,000 times faster inference and reduces training time to just 2%, while delivering superior recons"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "tions, a process that introduces the risk of semantic information loss and unfaithful interpretation, an issue compounded by LLMs' challenges in capturing critical logical structur"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2602.08607",
>     "text": "ned on a limited scale of only 6K hours of speech data, VocalNet-MDM achieves a 3.7$\\times$--10$\\times$ decoding speedup and reduces first-chunk latency by 34\\% compared to AR base"
>    }
>   ]
>  },
>  {
>   "idx": 42,
>   "query": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",
>   "gold_answer": "Argument-Based Comparative Question Answering Evaluation Benchmark围绕比较型问答答案建立15项评价标准，用人工标注与6个LLM标注并在多种设置下检验若干LLM和人工评价，报告两种评价具有一致性，还发现Llama-3 70B Instruct在摘要评价最好、GPT-4在回答比较问题最好。CUS-QA则用人工正确性判断检验自动指标，发现LLM-based评价指标与人工判断强相关，而传统字符串重叠指标因答案中命名实体多也表现意外地好。二者的共同点是都对照人工判断检验自动评价，差异在于前者聚焦比较型问答摘要及不同LLM的评价分工，后者覆盖文本和视觉开放问答并比较传统与LLM指标。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Recent advances in large language models (LLMs) have shown promise in formal theorem proving, yet evaluating semantic correctness remains challenging. Existing evaluations rely on "
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "Large Language Model (LLM) agents with tool use can behave inconsistently across independent runs from identical states. They may call different tools, produce contradictory output"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "As the mathematical capabilities of large language models (LLMs) improve, it becomes increasingly important to evaluate their performance on research-level tasks at the frontier of"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "tions, a process that introduces the risk of semantic information loss and unfaithful interpretation, an issue compounded by LLMs' challenges in capturing critical logical structur"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "The release of open-weight large language models (LLMs) creates a tension between advancing accessible research and preventing misuse, such as malicious fine-tuning to elicit harmf"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "rages logical expression translation to circumvent LLM safety systems. By converting harmful natural language prompts into formal logical expressions, LogiBreak exploits the distri"
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "Large language models (LLMs) achieve strong question answering (QA) performance but can produce fluent answers unsupported by available evidence. Existing hallucination detectors o"
>    }
>   ]
>  },
>  {
>   "idx": 43,
>   "query": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",
>   "gold_answer": "TaciTree把对话历史组织成多层级摘要树，不穷举全部数据，而是让模型逐层筛选相关细节来检索。Memory-T1先用时间和相关性过滤把长历史剪成候选集，再由强化学习代理选择精确证据会话，并以答案准确性、证据支撑和时间一致性多层奖励训练。两者都做由粗到细的历史筛选，差异在于TaciTree依赖层级摘要式检索，Memory-T1依赖过滤加RL证据选择并显式优化时间一致性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "s in the frequency domain. This implies a crucial aspect of learning universal knowledge, one that has been overlooked by previous studies. Second, a novel Fourier knowledge attent"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "idates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdic"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "Large language models have transformed many applications but remain expensive to train. Sparse Mixture of Experts (MoE) addresses this through conditional computation, with Expert "
>    },
>    {
>     "doc_id": "arxiv:2505.19855",
>     "text": "n-aligned unlearning target, and the latter enables ROME and MEMIT to perform well in unlearning longer sample sequences. We advocate for the unlearning community to adopt SOTA edi"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memor"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "Large language models (LLMs) currently suffer from parameter entanglement, where general reasoning capabilities (logic) and specific factual knowledge (facts) exist in a superposit"
>    },
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": "Pathology reports serve as the definitive record for breast cancer staging, yet their unstructured format impedes large-scale data curation. While Large Language Models (LLMs) offe"
>    }
>   ]
>  },
>  {
>   "idx": 44,
>   "query": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",
>   "gold_answer": "DocBlocks侧重整理高质量文档级数据并对LLM做定向微调，还把带或不带周边上下文的指令用于直接文档到文档和分块翻译等多种范式，以抓住跨句依赖并保持句级翻译表现。You Are What You Train则用不同比例的上下文相关样本构造训练数据，验证上下文样本稀疏是瓶颈，并提出两种利用现有数据的训练策略来改善上下文利用。两者都从训练数据或训练范式入手，差异是前者提供文档级语料与多范式指令微调，后者通过数据构成控制和训练策略提升上下文利用。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "and model merging without prescribing a replay allocation in advance. Replay concentrates on sources that are more vulnerable to forgetting and dynamically increases and redistribu"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "ConfQA: Answer Only If You Are Confident"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "ics. RoD jointly prioritizes adaptation samples by their remaining learning potential and replay samples by their observed forgetting. Their competition for a shared training budge"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2605.30992",
>     "text": "Eigenvectors of Experts are Training-free Non-collapsing Routers"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "unlearning offers a natural setting for studying this question, since removing the influence of some training examples may require preserving an association supported by others. By"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":30,"label":"Not","evidence":"top10均未提及MULTITAT、m3TQA或两者数据来源差异。","doc_ids":[]},
  {"idx":31,"label":"Not","evidence":"top10均未提及GRIT或面向BERT的句子嵌入表示塑造方法。","doc_ids":[]},
  {"idx":32,"label":"Not","evidence":"top10未涉及Think When You Need及多位乘法、动态规划CoT分析。","doc_ids":[]},
  {"idx":33,"label":"Not","evidence":"top10未提及Imit-MNMT或多语言翻译灾难性遗忘条件研究。","doc_ids":[]},
  {"idx":34,"label":"Not","evidence":"top10未涉及零样本长度可控摘要或Progress Ratio Embeddings。","doc_ids":[]},
  {"idx":35,"label":"Not","evidence":"top10未提及TREC Deep Learning 2019重标注或NeuCLIRBench。","doc_ids":[]},
  {"idx":36,"label":"Not","evidence":"top10未提及MMOA-RAG或Finetune-RAG的训练机制。","doc_ids":[]},
  {"idx":37,"label":"Not","evidence":"top10未涉及ZIP或心理学构念识别的五项提示策略评估。","doc_ids":[]},
  {"idx":38,"label":"Not","evidence":"top10未涉及RAG查询级扰动实验或LLM能力与检索贡献分析。","doc_ids":[]},
  {"idx":39,"label":"Not","evidence":"top10未涉及长临床记录摘要、RAG表现或长文档幻觉位置分布。","doc_ids":[]},
  {"idx":40,"label":"Not","evidence":"top10未提及GLoSS或IntuRec及其历史利用机制。","doc_ids":[]},
  {"idx":41,"label":"Not","evidence":"top10未提及DualSpec或CVGR^2及物品表示压缩弥补机制。","doc_ids":[]},
  {"idx":42,"label":"Not","evidence":"top10未提及Argument-Based比较型问答基准或CUS-QA。","doc_ids":[]},
  {"idx":43,"label":"Not","evidence":"top10未提及TaciTree或Memory-T1的多会话历史定位机制。","doc_ids":[]},
  {"idx":44,"label":"Not","evidence":"top10未提及DocBlocks或You Are What You Train的文档翻译训练路径。","doc_ids":[]}
]
```
