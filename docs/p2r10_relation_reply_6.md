# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是论文配对关联审查员。下面每条给出同一检索主题下的两篇论文标题与摘要。请判断这两篇论文之间是否存在**具体的、可核验的研究关联**，足以自然地提出一个必须同时使用两篇摘要事实才能完整回答的单一问题。
> 判定 standard：
> - related=true 仅当两篇共享同一具体任务/问题/方法机制/评价对象，且能说清一个实质性连接（例如：解决同一问题的不同机制、同一任务上的互补方法、同一评测对象的不同诊断、彼此直接比较/对比）。
> - related=false 若只是同属一个大领域/宽泛主题（如都关于多模态、RAG、长文本、LLM评估），或仅共享通用术语/模型名，或只能机械并列成“两篇各自做了什么”，或一篇文章只是另一篇的背景/动机。
> - 不要因为都使用大模型、都做评测、都提同一模型名就判 true；必须有具体技术连接。
> - connection 用一句话（<=80中文）说明实质连接；related=false 时写“无具体连接”。
> 只输出一个 ```json 代码块，数组对象：{"pair_id":"P2R2C0001","related":true/false,"connection":"...","reason":"<=50字"}。不要输出解释或代码块外文字。
> 
> 下面是被审 pair：
> ===== P2R10C0076 =====
> [TITLE1] An Overview of Low-Rank Structures in the Training and Adaptation of Large Models
> [TEXT1]
> An Overview of Low-Rank Structures in the Training and Adaptation of Large Models
> 
> The substantial computational demands of modern large-scale deep learning present significant challenges for efficient training and deployment. Recent research has revealed a widespread phenomenon wherein deep networks inherently learn low-rank structures in their weights and representations during training. This tutorial paper provides a comprehensive review of advances in identifying and exploiting these low-rank structures, bridging mathematical foundations with practical applications. We present two complementary theoretical perspectives on the emergence of low-rankness: viewing it through the optimization dynamics of gradient descent throughout training, and understanding it as a result of implicit regularization effects at convergence. Practically, these theoretical perspectives provide a foundation for understanding the success of techniques such as Low-Rank Adaptation (LoRA) in fine-tuning, inspire new parameter-efficient low-rank training strategies, and explain the effectiveness of masked training approaches like dropout and masked self-supervised learning.
> 
> [TITLE2] Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth
> [TEXT2]
> Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth
> 
> QLoRA effectively combines low-bit quantization and LoRA to achieve memory-friendly fine-tuning for large language models (LLM). Recently, methods based on SVD for continuous update iterations to initialize LoRA matrices to accommodate quantization errors have generally failed to consistently improve performance. Dynamic mixed precision is a natural idea for continuously improving the fine-tuning performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, we propose \textbf{QR-Adaptor}, a unified, gradient-free strategy that uses partial calibration data to jointly search the quantization components and the rank of low-rank spaces for each layer, thereby continuously improving model performance. QR-Adaptor does not minimize quantization error but treats precision and rank allocation as a discrete optimization problem guided by actual downstream performance and memory usage. Compared to state-of-the-art (SOTA) quantized LoRA fine-tuning methods, our approach achieves a 4.89\% accuracy improvement on GSM8K, and in some cases even outperforms the 16-bit fine-tuned model while maintaining the memory footprint of the 4-bit setting.
> 
> ===== P2R10C0077 =====
> [TITLE1] An Overview of Low-Rank Structures in the Training and Adaptation of Large Models
> [TEXT1]
> An Overview of Low-Rank Structures in the Training and Adaptation of Large Models
> 
> The substantial computational demands of modern large-scale deep learning present significant challenges for efficient training and deployment. Recent research has revealed a widespread phenomenon wherein deep networks inherently learn low-rank structures in their weights and representations during training. This tutorial paper provides a comprehensive review of advances in identifying and exploiting these low-rank structures, bridging mathematical foundations with practical applications. We present two complementary theoretical perspectives on the emergence of low-rankness: viewing it through the optimization dynamics of gradient descent throughout training, and understanding it as a result of implicit regularization effects at convergence. Practically, these theoretical perspectives provide a foundation for understanding the success of techniques such as Low-Rank Adaptation (LoRA) in fine-tuning, inspire new parameter-efficient low-rank training strategies, and explain the effectiveness of masked training approaches like dropout and masked self-supervised learning.
> 
> [TITLE2] Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge
> [TEXT2]
> Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge
> 
> Recent advancements in training paradigms for Large Language Models (LLMs) have unlocked their remarkable capabilities in natural language processing and cross-domain generalization. While LLMs excel in tasks like programming and mathematical problem-solving, their zero-shot performance in specialized domains requiring expert knowledge, such as cybersecurity, is often suboptimal. This limitation arises because foundational LLMs are designed for general-purpose applications, constraining their ability to encapsulate domain-specific expertise within their parameter space. To address this, we explore fine-tuning strategies to embed cybersecurity knowledge into LLMs, enhancing their performance in cybersecurity question-answering (Q\&A) tasks while prioritizing computational efficiency. Specifically, we investigate Supervised Fine-Tuning (SFT), Low-Rank Adaptation (LoRA), and Quantized Low-Rank Adaptation (QLoRA) using a cybersecurity Q\&A dataset. Our results demonstrate that these fine-tuning approaches significantly outperform the foundational model in cybersecurity Q\&A tasks. Moreover, LoRA and QLoRA achieve comparable performance to SFT with substantially lower computational costs, offering an efficient pathway for adapting LLMs to specialized domains. Our work highlights the potential of low-rank fine-tuning strategies to bridge the gap between general-purpose LLMs and domain-specific applications.
> 
> ===== P2R10C0078 =====
> [TITLE1] Lorentzian Graph Isomorphic Network
> [TEXT1]
> Lorentzian Graph Isomorphic Network
> 
> We introduce the Lorentzian Graph Isomorphic Network (LGIN), a novel graph neural network (GNN) designed to operate in hyperbolic spaces, leveraging the Lorentzian model to enhance graph representation learning. Existing GNNs primarily operate in Euclidean spaces, which can limit their ability to capture hierarchical and multi-relational structures inherent to complex graphs. LGIN addresses this by incorporating curvature-aware aggregation functions that preserve the Lorentzian metric tensor, ensuring embeddings remain constrained within the hyperbolic space by proposing a new update rule that effectively captures both local neighborhood interactions and global structural properties, enabling LGIN to distinguish non-isomorphic graphs with expressiveness at least as powerful as the Weisfeiler-Lehman test. Through extensive evaluation across nine benchmark datasets, including molecular and protein structures, LGIN consistently outperforms or matches state-of-the-art GNNs, demonstrating its robustness and efficacy in modeling complex graph structures. To the best of our knowledge, this is the first study to extend the concept of a powerful graph neural network to Riemannian manifolds, paving the way for future advancements in hyperbolic graph learning. The code for our paper can be found at this https URL.
> 
> [TITLE2] Hierarchical geometric deep learning enables scalable analysis of molecular dynamics
> [TEXT2]
> Hierarchical geometric deep learning enables scalable analysis of molecular dynamics
> 
> Molecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established quantitative descriptors (features). Graph neural networks (GNNs) in which messages are passed between nodes that represent atoms that are spatial neighbors promise to obviate manual feature engineering, but the use of GNNs with biomolecular systems of more than a few hundred residues has been limited in the context of analyzing dynamics by both difficulties in capturing the details of long-range interactions with message passing and the memory and runtime requirements associated with large graphs. Here, we show how local information can be aggregated to reduce memory and runtime requirements without sacrificing atomic detail. We demonstrate that this approach opens the door to analyzing simulations of protein-nucleic acid complexes with thousands of residues on single GPUs within minutes. For systems with hundreds of residues, for which there are sufficient data to make quantitative comparisons, we show that the approach improves performance and interpretability.
> 
> ===== P2R10C0079 =====
> [TITLE1] Lorentzian Graph Isomorphic Network
> [TEXT1]
> Lorentzian Graph Isomorphic Network
> 
> We introduce the Lorentzian Graph Isomorphic Network (LGIN), a novel graph neural network (GNN) designed to operate in hyperbolic spaces, leveraging the Lorentzian model to enhance graph representation learning. Existing GNNs primarily operate in Euclidean spaces, which can limit their ability to capture hierarchical and multi-relational structures inherent to complex graphs. LGIN addresses this by incorporating curvature-aware aggregation functions that preserve the Lorentzian metric tensor, ensuring embeddings remain constrained within the hyperbolic space by proposing a new update rule that effectively captures both local neighborhood interactions and global structural properties, enabling LGIN to distinguish non-isomorphic graphs with expressiveness at least as powerful as the Weisfeiler-Lehman test. Through extensive evaluation across nine benchmark datasets, including molecular and protein structures, LGIN consistently outperforms or matches state-of-the-art GNNs, demonstrating its robustness and efficacy in modeling complex graph structures. To the best of our knowledge, this is the first study to extend the concept of a powerful graph neural network to Riemannian manifolds, paving the way for future advancements in hyperbolic graph learning. The code for our paper can be found at this https URL.
> 
> [TITLE2] PLANET v2.0: A comprehensive Protein-Ligand Affinity Prediction Model Based on Mixture Density Network
> [TEXT2]
> PLANET v2.0: A comprehensive Protein-Ligand Affinity Prediction Model Based on Mixture Density Network
> 
> Drug discovery represents a time-consuming and financially intensive process, and virtual screening can accelerate it. Scoring functions, as one of the tools guiding virtual screening, have their precision closely tied to screening efficiency. In our previous study, we developed a graph neural network model called PLANET (Protein-Ligand Affinity prediction NETwork), but it suffers from the defect in representing protein-ligand contact maps. Incorrect binding modes inevitably lead to poor affinity predictions, so accurate prediction of the protein-ligand contact map is desired to improve PLANET. In this study, we have proposed PLANET v2.0 as an upgraded version. The model is trained via multi-objective training strategy and incorporates the Mixture Density Network to predict binding modes. Except for the probability density distributions of non-covalent interactions, we innovatively employ another Gaussian mixture model to describe the relationship between distance and energy of each interaction pair and predict protein-ligand affinity like calculating the mathematical expectation. As on the CASF-2016 benchmark, PLANET v2.0 demonstrates excellent scoring power, ranking power, and docking power. The screening power of PLANET v2.0 gets notably improved compared to PLANET and Glide SP and it demonstrates robust validation on a commercial ultra-large-scale dataset. Given its efficiency and accuracy, PLANET v2.0 can hopefully become one of the practical tools for virtual screening workflows. PLANET v2.0 is freely available at this https URL.
> 
> ===== P2R10C0080 =====
> [TITLE1] Lorentzian Graph Isomorphic Network
> [TEXT1]
> Lorentzian Graph Isomorphic Network
> 
> We introduce the Lorentzian Graph Isomorphic Network (LGIN), a novel graph neural network (GNN) designed to operate in hyperbolic spaces, leveraging the Lorentzian model to enhance graph representation learning. Existing GNNs primarily operate in Euclidean spaces, which can limit their ability to capture hierarchical and multi-relational structures inherent to complex graphs. LGIN addresses this by incorporating curvature-aware aggregation functions that preserve the Lorentzian metric tensor, ensuring embeddings remain constrained within the hyperbolic space by proposing a new update rule that effectively captures both local neighborhood interactions and global structural properties, enabling LGIN to distinguish non-isomorphic graphs with expressiveness at least as powerful as the Weisfeiler-Lehman test. Through extensive evaluation across nine benchmark datasets, including molecular and protein structures, LGIN consistently outperforms or matches state-of-the-art GNNs, demonstrating its robustness and efficacy in modeling complex graph structures. To the best of our knowledge, this is the first study to extend the concept of a powerful graph neural network to Riemannian manifolds, paving the way for future advancements in hyperbolic graph learning. The code for our paper can be found at this https URL.
> 
> [TITLE2] FlashSchNet: Fast and Accurate Coarse-Grained Neural Network Molecular Dynamics
> [TEXT2]
> FlashSchNet: Fast and Accurate Coarse-Grained Neural Network Molecular Dynamics
> 
> Graph neural network (GNN) potentials such as SchNet improve the accuracy and transferability of molecular dynamics (MD) simulation by learning many-body interactions, but remain slower than classical force fields due to fragmented kernels and memory-bound pipelines that underutilize GPUs. We show that a missing principle is making GNN-MD IO-aware, carefully accounting for reads and writes between GPU high-bandwidth memory (HBM) and on-chip SRAM. We present FlashSchNet, an efficient and accurate IO-aware SchNet-style GNN-MD framework built on four techniques: (1) flash radial basis, which fuses pairwise distance computation, Gaussian basis expansion, and cosine envelope into a single tiled pass, computing each distance once and reusing it across all basis functions; (2) flash message passing, which fuses cutoff, neighbor gather, filter multiplication, and reduction to avoid materializing edge tensors in HBM; (3) flash aggregation, which reformulates scatter-add via CSR segment reduce, reducing atomic writes by a factor of feature dimension and enabling contention-free accumulation in both forward and backward passes; (4) channel-wise 16-bit quantization that exploits the low per-channel dynamic range in SchNet MLP weights to further improve throughput with negligible accuracy loss. On a single NVIDIA RTX PRO 6000, FlashSchNet achieves 1000 ns/day aggregate simulation throughput over 64 parallel replicas on coarse-grained (CG) protein containing 269 beads (6.5x faster than CGSchNet baseline with 80% reduction of peak memory), surpassing classical force fields (e.g. MARTINI) while retaining SchNet-level accuracy and transferability.
> 
> ===== P2R10C0081 =====
> [TITLE1] Lorentzian Graph Isomorphic Network
> [TEXT1]
> Lorentzian Graph Isomorphic Network
> 
> We introduce the Lorentzian Graph Isomorphic Network (LGIN), a novel graph neural network (GNN) designed to operate in hyperbolic spaces, leveraging the Lorentzian model to enhance graph representation learning. Existing GNNs primarily operate in Euclidean spaces, which can limit their ability to capture hierarchical and multi-relational structures inherent to complex graphs. LGIN addresses this by incorporating curvature-aware aggregation functions that preserve the Lorentzian metric tensor, ensuring embeddings remain constrained within the hyperbolic space by proposing a new update rule that effectively captures both local neighborhood interactions and global structural properties, enabling LGIN to distinguish non-isomorphic graphs with expressiveness at least as powerful as the Weisfeiler-Lehman test. Through extensive evaluation across nine benchmark datasets, including molecular and protein structures, LGIN consistently outperforms or matches state-of-the-art GNNs, demonstrating its robustness and efficacy in modeling complex graph structures. To the best of our knowledge, this is the first study to extend the concept of a powerful graph neural network to Riemannian manifolds, paving the way for future advancements in hyperbolic graph learning. The code for our paper can be found at this https URL.
> 
> [TITLE2] Beyond Easy-to-Hard: Investigating Tag-Entropy-Based Training Order in Graph Neural Networks
> [TEXT2]
> Beyond Easy-to-Hard: Investigating Tag-Entropy-Based Training Order in Graph Neural Networks
> 
> Graph neural networks are conventionally trained using randomly sampled data, despite substantial differences in the informational complexity of individual graphs. Curriculum learning provides a structured alternative by controlling the order in which training samples are introduced. However, existing graph curricula often depend on model-derived signals or dataset-specific structural measures, limiting their efficiency and transferability. We introduce Tag Entropy, an architecture- and structure-agnostic graph difficulty measure derived from the normalized Shannon entropy of node attributes. It supports discrete node tags and high-dimensional categorical features through a lossless encoding that preserves joint attribute states. We evaluate easy-to-hard Tag Entropy CL against random training on MUTAG, PROTEINS, NCI1, and OGBG-MOLHIV, and conduct an additional hard-to-easy Anti-CL analysis on the three TU datasets. Easy-to-hard ordering improves GIN accuracy on PROTEINS from 74.11% to 77.86% and GAT accuracy on MUTAG from 69.47% to 73.68%. Conversely, hard-to-easy ordering achieves the best GCN result on MUTAG, reaching 76.84% compared with 73.68% under random training. These findings demonstrate the value of graph difficulty-based ordering while showing that easy-to-hard progression is not universally optimal.
> 
> ===== P2R10C0082 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference
> [TEXT2]
> CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference
> 
> Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great power for LLM inference acceleration. However, existing SD methods must adhere to the 'draft-then-verify' paradigm, which forces drafting and verification processes to execute sequentially during SD, resulting in inefficient inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent candidate tokens must be discarded, leading to inefficient drafting. To address these challenges, we propose a cache-based parallel speculative decoding framework employing a 'query-and-correct' paradigm. Specifically, CARD decouples drafting and verification: the draft model generates candidate tokens to populate a shared cache, while the target model concurrently rectifies the draft model's generation direction. This effectively enables the target model to perform inference at speed approaching that of the draft model. Our approach achieves up to 4.83 speedup over vanilla decoding without requiring fine-tuning of either the draft or target models. Our code is available at this https URL.
> 
> ===== P2R10C0083 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction
> [TEXT2]
> FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction
> 
> As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practical deployment. While Multi-Token Prediction (MTP) has demonstrated remarkable benefits for model training efficiency and performance, its inherent potential for inference acceleration remains largely unexplored. This paper introduces FastMTP, a simple yet effective method that improves multi-step draft quality by aligning MTP training with its inference pattern, significantly enhancing speculative decoding performance. Our approach fine-tunes a single MTP head with position-shared weights on self-distilled data, enabling it to capture dependencies among consecutive future tokens and maintain high acceptance rates across multiple recursive draft steps. By integrating language-aware dynamic vocabulary compression into the MTP head, we further reduce computational overhead in the drafting process. Experimental results across seven diverse benchmarks demonstrate that FastMTP achieves an average of 2.03x speedup compared to standard next token prediction with lossless output quality, outperforming vanilla MTP by 82%. FastMTP requires only lightweight training and seamlessly integrates with existing inference frameworks, offering a practical and rapidly deployable solution for accelerating LLM inference.
> 
> ===== P2R10C0084 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] Collaborative Large Language Model Inference via Resource-Aware Parallel Speculative Decoding
> [TEXT2]
> Collaborative Large Language Model Inference via Resource-Aware Parallel Speculative Decoding
> 
> The growing demand for on-device large language model (LLM) inference highlights the need for efficient mobile edge computing (MEC) solutions, especially in resource-constrained settings. Speculative decoding offers a promising solution by partitioning token generation between a lightweight draft model on mobile devices and a powerful target model on edge servers, but suffers from communication overhead and asynchronous delays. This paper is the first to propose a unified framework that jointly optimizes user association and resource allocation (UARA) to support efficient parallel speculative decoding. We solve the UARA problem using a multi-agent deep reinforcement learning algorithm. To evaluate our approach under realistic conditions, we conduct experiments using the Sionna simulator. Results show that our method achieves up to 28.0% and an average of 23.7% reduction in end-to-end latency without compromising inference accuracy, enabling scalable and low-latency LLM services in MEC systems.
> 
> ===== P2R10C0085 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] Vegas: Self-Speculative Decoding with Verification-Guided Sparse Attention
> [TEXT2]
> Vegas: Self-Speculative Decoding with Verification-Guided Sparse Attention
> 
> Long-context large language model (LLM) inference has become the norm for today's AI applications. However, it is severely bottlenecked by the increasing memory demands of its KV cache. Previous works have shown that self-speculative decoding with sparse attention, where tokens are drafted using a subset of the KV cache and verified in parallel against the full KV cache, speeds up inference in a lossless manner. However, they rely on a standalone KV selection algorithm to select the KV entries used for drafting and overlook the fact that the criticality of each KV entry is inherently computed during verification. In this paper, we propose Vegas, a self-speculative decoding method with verification-guided sparse attention. Vegas identifies critical KV cache entries as a byproduct of verification and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhead, thereby improving decoding throughput. Vegas achieves a 1.25\times-2.81\times speedup in decoding throughput over default vLLM and a 1.15\times-1.29\times speedup over state-of-the-art sparse attention-based self-speculative decoding methods. Our code is available at this https URL.
> 
> ===== P2R10C0086 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] Benchmarking the Energy Savings with Speculative Decoding Strategies
> [TEXT2]
> Benchmarking the Energy Savings with Speculative Decoding Strategies
> 
> Speculative decoding has emerged as an effective method to reduce latency and inference cost of LLM inferences. However, there has been inadequate attention towards the energy requirements of these models. To address this gap, this paper presents a comprehensive survey of energy requirements of speculative decoding strategies, with detailed analysis on how various factors -- model size and family, speculative decoding strategies, and dataset characteristics -- influence the energy optimizations.
> 
> ===== P2R10C0087 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] SP$^2$ec: Adaptive Self-Speculative Decoding for Vision-Language Models
> [TEXT2]
> SP$^2$ec: Adaptive Self-Speculative Decoding for Vision-Language Models
> 
> Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it difficult for a small trained drafter to achieve consistently high throughput. Self-speculative decoding reuses parts of the target model as a drafter which retains the multi-modal capability of the VLMs, yet its efficiency depends on choosing a suitable draft configuration for each prompt. We propose Single-Peak SPeculative decoding (SP^2ec), a training-free bandit algorithm that adapts the draft configuration during generation. SP^2ec exploits the single-peak throughput pattern observed in existing self-speculative methods, including SWIFT, KnapSpec, SpecVLM, and our simple cosSim. Our algorithmic design explicitly minimizes a novel notion of wall-time regret for each given query, corresponding to the empirical wall-time latency. Theoretical guarantees on the wall-time regret show that SP^2ec can exploit the optimal draft configuration, with negligible exploration cost. Extensive experiments on Qwen2.5-VL-7B-Instruct and LLaVA-NeXT-Mistral-7B across visual and textual tasks show consistent improvements of up to 11\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm.
> 
> ===== P2R10C0088 =====
> [TITLE1] SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> [TEXT1]
> SPIRe: Boosting LLM Inference Throughput with Speculative Decoding
> 
> Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing the cost per token requires decoding with large batch sizes. Recent work shows that SD can accelerate decoding with large batch sizes too if the context is sufficiently long and the draft model's KV cache is sparse. We introduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 100% compared to speculation with a much smaller draft model and by over 35% compared to the strong baseline of sparse self-speculation. Our approach is particularly effective when context lengths vary significantly across requests.
> 
> [TITLE2] SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding
> [TEXT2]
> SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding
> 
> Edge-cloud speculative decoding moves autoregressive drafting to an edge device while a larger cloud model verifies draft tokens in parallel, so that edge drafting and cloud verification overlap under a synchronous draft-verify schedule. Beyond low-latency local networks, however, the next verification request of that schedule can be sent only after the previous reply arrives, so every round still waits out a full round trip, and throughput falls as the network RTT grows. To recover this loss, we present SpecRelay, an edge-cloud LLM inference system that addresses this cost at two levels: it amortizes round trips when cloud verification is necessary and avoids them when local reasoning suffices. For cloud-bound queries, an asynchronous verification pipeline keeps fixed-budget draft trees in flight while earlier replies are still outstanding, and the cloud rejects stale requests before the target-model forward pass (the asynchronous schedule). At the query level, an RTT-conditioned router (the Latency-Aware Router) estimates quality and completion latency for three on-device modes (direct generation, Chain-of-Draft, and full reasoning) and cloud speculative decoding, selecting among them under a configurable accuracy-latency objective without adding latency during inference, since the router runs concurrently with the draft-model prefill. The asynchronous schedule alone improves decoding throughput by up to 50% over a reproduced synchronous baseline across multiple benchmarks. At matched target-model accuracy and 250 ms of added round-trip latency, the full system with the router delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud.
> 
> ===== P2R10C0089 =====
> [TITLE1] DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation
> [TEXT1]
> DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation
> 
> Diffusion Transformer (DiT), an emerging diffusion model for visual generation, has demonstrated superior performance but suffers from substantial computational costs. Our investigations reveal that these costs primarily stem from the \emph{static} inference paradigm, which inevitably introduces redundant computation in certain \emph{diffusion timesteps} and \emph{spatial regions}. To overcome this inefficiency, we propose \textbf{Dy}namic \textbf{Di}ffusion \textbf{T}ransformer (DyDiT), an architecture that \emph{dynamically} adjusts its computation along both \emph{timestep} and \emph{spatial} dimensions. Specifically, we introduce a \emph{Timestep-wise Dynamic Width} (TDW) approach that adapts model width conditioned on the generation timesteps. In addition, we design a \emph{Spatial-wise Dynamic Token} (SDT) strategy to avoid redundant computation at unnecessary spatial locations. TDW and SDT can be seamlessly integrated into DiT and significantly accelerates the generation process. Building on these designs, we further enhance DyDiT in three key aspects. First, DyDiT is integrated seamlessly with flow matching-based generation, enhancing its versatility. Furthermore, we enhance DyDiT to tackle more complex visual generation tasks, including video generation and text-to-image generation, thereby broadening its real-world applications. Finally, to address the high cost of full fine-tuning and democratize technology access, we investigate the feasibility of training DyDiT in a parameter-efficient manner and introduce timestep-based dynamic LoRA (TD-LoRA). Extensive experiments on diverse visual generation models, including DiT, SiT, Latte, and FLUX, demonstrate the effectiveness of DyDiT.
> 
> [TITLE2] Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers
> [TEXT2]
> Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers
> 
> Diffusion Transformers (DiT) have emerged as a widely adopted backbone for high-fidelity image and video generation, yet their iterative denoising process incurs high computational costs. Existing training-free acceleration methods rely on feature caching and reuse under the assumption of temporal stability. However, reusing features for multiple steps may lead to latent drift and visual degradation. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose \textbf{PrediT}, a training-free acceleration framework that formulates feature prediction as a linear multistep problem. We employ classical linear multistep methods to forecast future model outputs from historical information, combined with a corrector that activates in high-dynamics regions to prevent error accumulation. A dynamic step modulation mechanism adaptively adjusts the prediction horizon by monitoring the feature change rate. Together, these components enable substantial acceleration while preserving generation fidelity. Extensive experiments validate that our method achieves up to 5.54\times latency reduction across various DiT-based image and video generation models, while incurring negligible quality degradation.
> 
> ===== P2R10C0090 =====
> [TITLE1] Task-conditioned Ensemble of Expert Models for Continuous Learning
> [TEXT1]
> Task-conditioned Ensemble of Expert Models for Continuous Learning
> 
> One of the major challenges in machine learning is maintaining the accuracy of the deployed model (e.g., a classifier) in a non-stationary environment. The non-stationary environment results in distribution shifts and, consequently, a degradation in accuracy. Continuous learning of the deployed model with new data could be one remedy. However, the question arises as to how we should update the model with new training data so that it retains its accuracy on the old data while adapting to the new data. In this work, we propose a task-conditioned ensemble of models to maintain the performance of the existing model. The method involves an ensemble of expert models based on task membership information. The in-domain models-based on the local outlier concept (different from the expert models) provide task membership information dynamically at run-time to each probe sample. To evaluate the proposed method, we experiment with three setups: the first represents distribution shift between tasks (LivDet-Iris-2017), the second represents distribution shift both between and within tasks (LivDet-Iris-2020), and the third represents disjoint distribution between tasks (Split MNIST). The experiments highlight the benefits of the proposed method. The source code is available at this https URL.
> 
> [TITLE2] Task-Agnostic Experts Composition for Continual Learning
> [TEXT2]
> Task-Agnostic Experts Composition for Continual Learning
> 
> Compositionality is one of the fundamental abilities of the human reasoning process, that allows to decompose a complex problem into simpler elements. Such property is crucial also for neural networks, especially when aiming for a more efficient and sustainable AI framework. We propose a compositional approach by ensembling zero-shot a set of expert models, assessing our methodology using a challenging benchmark, designed to test compositionality capabilities. We show that our Expert Composition method is able to achieve a much higher accuracy than baseline algorithms while requiring less computational resources, hence being more efficient.

---

## 顾问答复

```json
[
  {
    "pair_id": "P2R10C0076",
    "related": true,
    "connection": "两文均围绕低秩适应/LoRA：综述讨论低秩结构原理，QR-Adaptor联合搜索量化组件与低秩空间秩以提升量化LoRA微调。",
    "reason": "共享低秩适应与LoRA秩机制，具理论-方法连接"
  },
  {
    "pair_id": "P2R10C0077",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享LoRA/QLoRA术语，综述为背景，另一为领域应用"
  },
  {
    "pair_id": "P2R10C0078",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅同属分子/蛋白图上的GNN，任务与机制不同"
  },
  {
    "pair_id": "P2R10C0079",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享GNN和蛋白/分子图，任务是图表达与亲和力预测"
  },
  {
    "pair_id": "P2R10C0080",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享GNN与分子/蛋白建模，分别图表达和分子动力学加速"
  },
  {
    "pair_id": "P2R10C0081",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅同属GNN图分类评测，架构与课程训练无直接连接"
  },
  {
    "pair_id": "P2R10C0082",
    "related": true,
    "connection": "两文都研究LLM投机解码加速：SPIRe优化稀疏KV草稿模型吞吐，CARD以缓存并行解耦草稿与验证。",
    "reason": "同为投机解码加速，机制互补可比"
  },
  {
    "pair_id": "P2R10C0083",
    "related": true,
    "connection": "两文都面向LLM投机解码加速：SPIRe改进草稿模型稀疏注意力，FastMTP提升多令牌草稿质量。",
    "reason": "共享投机解码与草稿质量/吞吐问题"
  },
  {
    "pair_id": "P2R10C0084",
    "related": true,
    "connection": "两文均以投机解码降低LLM推理开销：SPIRe做稀疏草稿模型吞吐，另一文做边缘资源感知并行调度。",
    "reason": "同为投机解码加速，模型层与系统层互补"
  },
  {
    "pair_id": "P2R10C0085",
    "related": true,
    "connection": "两文均用稀疏注意力改进投机解码：SPIRe用静态稀疏草稿KV，Vegas以验证引导选择关键KV。",
    "reason": "同为稀疏注意力投机解码，直接可比"
  },
  {
    "pair_id": "P2R10C0086",
    "related": true,
    "connection": "两文均评估投机解码的推理效率：SPIRe报告吞吐提升，该文基准分析不同投机解码策略的能耗节省。",
    "reason": "同为投机解码效率，吞吐与能耗互补诊断"
  },
  {
    "pair_id": "P2R10C0087",
    "related": true,
    "connection": "两文都研究投机解码加速：SPIRe用静态稀疏注意力草稿模型，SP2ec为VLM自适应选择自投机草稿配置。",
    "reason": "同属投机解码加速，草稿配置互补"
  },
  {
    "pair_id": "P2R10C0088",
    "related": true,
    "connection": "两文均针对投机解码的草稿-验证流程：SPIRe提升草稿模型吞吐，SpecRelay在边缘-云异步流水与路由降低往返开销。",
    "reason": "同为投机解码加速，模型与系统机制互补"
  },
  {
    "pair_id": "P2R10C0089",
    "related": true,
    "connection": "两文都旨在降低扩散Transformer视觉生成的计算成本：DyDiT动态宽度/令牌，PrediT用多步特征预测跳过冗余计算。",
    "reason": "共享DiT加速问题，机制互补"
  },
  {
    "pair_id": "P2R10C0090",
    "related": true,
    "connection": "两文都研究持续学习中的专家模型集成：一文用任务条件成员信息，另一文零样本任务无关专家组合。",
    "reason": "共享持续学习专家集成问题，方法互补"
  }
]
```
