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
> ===== P2R10C0181 =====
> [TITLE1] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models
> [TEXT1]
> Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models
> 
> Contextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby priming the target model to generate harmful content. Across eight open-source and proprietary LLMs, RA consistently outperforms seven state-of-the-art jailbreak techniques, achieving higher attack success rates. To mitigate this threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code and data are available at this https URL.
> 
> [TITLE2] A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness
> [TEXT2]
> A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness
> 
> This study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency and harmfulness of jailbreak methods. Experiments on the AdvBench dataset across a wide range of models demonstrate HILL's strong generalizability. It achieves top attack success rates on the majority of models and across malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style elicitation, highlighting a critical challenge of fulfilling both helpfulness and safety alignments.
> 
> ===== P2R10C0182 =====
> [TITLE1] RegCL: Continual Adaptation of Segment Anything Model via Model Merging
> [TEXT1]
> RegCL: Continual Adaptation of Segment Anything Model via Model Merging
> 
> To address the performance limitations of the Segment Anything Model (SAM) in specific domains, existing works primarily adopt adapter-based one-step adaptation paradigms. However, some of these methods are specific developed for specific domains. If used on other domains may lead to performance degradation. This issue of catastrophic forgetting severely limits the model's scalability. To address this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifically, RegCL incorporates the model merging algorithm into the continual learning paradigm by merging the parameters of SAM's adaptation modules (e.g., LoRA modules) trained on different domains. The merging process is guided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain knowledge while maintaining parameter efficiency, i.e., the model size remains constant regardless of the number of tasks, and no historical data storage is required. Experimental results demonstrate that RegCL achieves favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios.
> 
> [TITLE2] Continual Knowledge Consolidation LORA for Domain Incremental Learning
> [TEXT2]
> Continual Knowledge Consolidation LORA for Domain Incremental Learning
> 
> Domain Incremental Learning (DIL) is a continual learning sub-branch that aims to address never-ending arrivals of new domains without catastrophic forgetting problems. Despite the advent of parameter-efficient fine-tuning (PEFT) approaches, existing works create task-specific LoRAs overlooking shared knowledge across tasks. Inaccurate selection of task-specific LORAs during inference results in significant drops in accuracy, while existing works rely on linear or prototype-based classifiers, which have suboptimal generalization powers. Our paper proposes continual knowledge consolidation low rank adaptation (CONEC-LoRA) addressing the DIL problems. CONEC-LoRA is developed from consolidations between task-shared LORA to extract common knowledge and task-specific LORA to embrace domain-specific knowledge. Unlike existing approaches, CONEC-LoRA integrates the concept of a stochastic classifier whose parameters are sampled from a distribution, thus enhancing the likelihood of correct classifications. Last but not least, an auxiliary network is deployed to optimally predict the task-specific LoRAs for inferences and implements the concept of a different-depth network structure in which every layer is connected with a local classifier to take advantage of intermediate representations. This module integrates the ball-generator loss and transformation module to address the synthetic sample bias problem. Our rigorous experiments demonstrate the advantage of CONEC-LoRA over prior arts in 4 popular benchmark problems with over 5% margins.
> 
> ===== P2R10C0183 =====
> [TITLE1] Targeted Deep Architectures: A TMLE-Based Framework for Robust Causal Inference in Neural Networks
> [TEXT1]
> Targeted Deep Architectures: A TMLE-Based Framework for Robust Causal Inference in Neural Networks
> 
> Modern deep neural networks are powerful predictive tools yet often lack valid inference for causal parameters, such as treatment effects or entire survival curves. While frameworks like Double Machine Learning (DML) and Targeted Maximum Likelihood Estimation (TMLE) can debias machine-learning fits, existing neural implementations either rely on "targeted losses" that do not guarantee solving the efficient influence function equation or computationally expensive post-hoc "fluctuations" for multi-parameter settings. We propose Targeted Deep Architectures (TDA), a new framework that embeds TMLE directly into the network's parameter space with no restrictions on the backbone architecture. Specifically, TDA partitions model parameters - freezing all but a small "targeting" subset - and iteratively updates them along a targeting gradient, derived from projecting the influence functions onto the span of the gradients of the loss with respect to weights. This procedure yields plug-in estimates that remove first-order bias and produce asymptotically valid confidence intervals. Crucially, TDA easily extends to multi-dimensional causal estimands (e.g., entire survival curves) by merging separate targeting gradients into a single universal targeting update. Theoretically, TDA inherits classical TMLE properties, including double robustness and semiparametric efficiency. Empirically, on the benchmark IHDP dataset (average treatment effects) and simulated survival data with informative censoring, TDA reduces bias and improves coverage relative to both standard neural-network estimators and prior post-hoc approaches. In doing so, TDA establishes a direct, scalable pathway toward rigorous causal inference within modern deep architectures for complex multi-parameter targets.
> 
> [TITLE2] Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference
> [TEXT2]
> Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference
> 
> High-dimensional causal inference is often complicated by nuisance estimation errors that propagate into first-order bias in the target estimator. Density ratio estimation is central to many weighting-based causal and semiparametric procedures, but is typically optimized on its own, without accounting for how its estimation error affects the downstream inferential target.
> We propose Augmented Projection Pursuit Density Ratio Estimation (APPDRE), an outcome-augmented density-ratio learning framework tailored to causal inference. APPDRE adopts an additive projection-pursuit representation and jointly uses density-ratio and outcome information to select projection directions and basis functions relevant to downstream causal estimation. Its orthogonal greedy learning strategy with global density-ratio refitting yields exact empirical balancing over the learned basis space.
> We establish non-asymptotic convergence guarantees for density ratio estimation, with convergence exponents governed by the effective coordinate dimension rather than the ambient dimension and bounded away from zero. Under suitable conditions, outcome-guided score approximation and exact empirical balancing jointly enable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap inference for both mean- and quantile-based causal targets.
> 
> ===== P2R10C0184 =====
> [TITLE1] Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> [TEXT1]
> Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> 
> Neural interfaces offer a pathway to intuitive, high-bandwidth interaction, but the sensitive nature of neural data creates significant privacy hurdles for large-scale model training. Federated learning (FL) has emerged as a promising privacy-preserving solution, yet its efficacy in real-time, online neural interfaces remains unexplored. In this study, we 1) propose a conceptual framework for applying FL to the distinct constraints of neural interface application and 2) provide a systematic evaluation of FL-based neural decoding using high-dimensional electromyography (EMG) across both offline simulations and a real-time, online user study. While offline results suggest that FL can simultaneously enhance performance and privacy, our online experiments reveal a more complex landscape. We found that standard FL assumptions struggle to translate to real-time, sequential interactions with human-decoder co-adaptation. Our results show that while FL retains privacy advantages, it introduces performance tensions not predicted by offline simulations. These findings identify a critical gap in current FL methodologies and highlight the need for specialized algorithms designed to navigate the unique co-adaptive dynamics of sequential-user neural decoding.
> 
> [TITLE2] FLOSS: Federated Learning with Opt-Out and Straggler Support
> [TEXT2]
> FLOSS: Federated Learning with Opt-Out and Straggler Support
> 
> Previous work on data privacy in federated learning systems focuses on privacy-preserving operations for data from users who have agreed to share their data for training. However, modern data privacy agreements also empower users to use the system while opting out of sharing their data as desired. When combined with stragglers that arise from heterogeneous device capabilities, the result is missing data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on federated learning in the presence of stragglers and user opt-out, and empirically demonstrate its performance in simulations.
> 
> ===== P2R10C0185 =====
> [TITLE1] Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> [TEXT1]
> Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> 
> Neural interfaces offer a pathway to intuitive, high-bandwidth interaction, but the sensitive nature of neural data creates significant privacy hurdles for large-scale model training. Federated learning (FL) has emerged as a promising privacy-preserving solution, yet its efficacy in real-time, online neural interfaces remains unexplored. In this study, we 1) propose a conceptual framework for applying FL to the distinct constraints of neural interface application and 2) provide a systematic evaluation of FL-based neural decoding using high-dimensional electromyography (EMG) across both offline simulations and a real-time, online user study. While offline results suggest that FL can simultaneously enhance performance and privacy, our online experiments reveal a more complex landscape. We found that standard FL assumptions struggle to translate to real-time, sequential interactions with human-decoder co-adaptation. Our results show that while FL retains privacy advantages, it introduces performance tensions not predicted by offline simulations. These findings identify a critical gap in current FL methodologies and highlight the need for specialized algorithms designed to navigate the unique co-adaptive dynamics of sequential-user neural decoding.
> 
> [TITLE2] Personalized Federated Learning with Heat-Kernel Enhanced Tensorized Multi-View Clustering
> [TEXT2]
> Personalized Federated Learning with Heat-Kernel Enhanced Tensorized Multi-View Clustering
> 
> This paper proposes a personalized federated learning framework integrating heat-kernel enhanced tensorized multi-view fuzzy c-means clustering with tensor decomposition techniques. The approach combines heat-kernel coefficients adapted from quantum field theory with PARAFAC2 and Tucker decomposition to transform distance metrics and efficiently represent high-dimensional multi-view structures. Two main algorithms, FedHK-PARAFAC2 and FedHK-Tucker, are developed to extract shared and view-specific features while preserving inter-view relationships. The framework addresses data heterogeneity, privacy preservation, and communication efficiency challenges in federated learning environments. Theoretical analysis provides convergence guarantees, privacy bounds, and complexity analysis. The integration of heat-kernel methods with tensor decomposition in a federated setting offers a novel approach for effective multi-view data analysis while ensuring data privacy.
> 
> ===== P2R10C0186 =====
> [TITLE1] Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> [TEXT1]
> Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> 
> Neural interfaces offer a pathway to intuitive, high-bandwidth interaction, but the sensitive nature of neural data creates significant privacy hurdles for large-scale model training. Federated learning (FL) has emerged as a promising privacy-preserving solution, yet its efficacy in real-time, online neural interfaces remains unexplored. In this study, we 1) propose a conceptual framework for applying FL to the distinct constraints of neural interface application and 2) provide a systematic evaluation of FL-based neural decoding using high-dimensional electromyography (EMG) across both offline simulations and a real-time, online user study. While offline results suggest that FL can simultaneously enhance performance and privacy, our online experiments reveal a more complex landscape. We found that standard FL assumptions struggle to translate to real-time, sequential interactions with human-decoder co-adaptation. Our results show that while FL retains privacy advantages, it introduces performance tensions not predicted by offline simulations. These findings identify a critical gap in current FL methodologies and highlight the need for specialized algorithms designed to navigate the unique co-adaptive dynamics of sequential-user neural decoding.
> 
> [TITLE2] CoSIFL: Collaborative Secure and Incentivized Federated Learning with Differential Privacy
> [TEXT2]
> CoSIFL: Collaborative Secure and Incentivized Federated Learning with Differential Privacy
> 
> Federated learning (FL) has emerged as a promising paradigm for collaborative model training while preserving data locality. However, it still faces challenges from malicious or compromised clients, as well as difficulties in incentivizing participants to contribute high-quality data under strict privacy requirements. Motivated by these considerations, we propose CoSIFL, a novel framework that integrates proactive alarming for robust security and local differential privacy (LDP) for inference attacks, together with a Stackelberg-based incentive scheme to encourage client participation and data sharing. Specifically, CoSIFL uses an active alarming mechanism and robust aggregation to defend against Byzantine and inference attacks, while a Tullock contest-inspired incentive module rewards honest clients for both data contributions and reliable alarm triggers. We formulate the interplay between the server and clients as a two-stage game: in the first stage, the server determines total rewards, selects participants, and fixes global iteration settings, whereas in the second stage, each client decides its mini-batch size, privacy noise scale, and alerting strategy. We prove that the server-client game admits a unique equilibrium, and analyze how clients' multi-dimensional attributes - such as non-IID degrees and privacy budgets - jointly affect system efficiency. Experimental results on standard benchmarks demonstrate that CoSIFL outperforms state-of-the-art solutions in improving model robustness and reducing total server costs, highlighting the effectiveness of our integrated design.
> 
> ===== P2R10C0187 =====
> [TITLE1] Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> [TEXT1]
> Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> 
> Neural interfaces offer a pathway to intuitive, high-bandwidth interaction, but the sensitive nature of neural data creates significant privacy hurdles for large-scale model training. Federated learning (FL) has emerged as a promising privacy-preserving solution, yet its efficacy in real-time, online neural interfaces remains unexplored. In this study, we 1) propose a conceptual framework for applying FL to the distinct constraints of neural interface application and 2) provide a systematic evaluation of FL-based neural decoding using high-dimensional electromyography (EMG) across both offline simulations and a real-time, online user study. While offline results suggest that FL can simultaneously enhance performance and privacy, our online experiments reveal a more complex landscape. We found that standard FL assumptions struggle to translate to real-time, sequential interactions with human-decoder co-adaptation. Our results show that while FL retains privacy advantages, it introduces performance tensions not predicted by offline simulations. These findings identify a critical gap in current FL methodologies and highlight the need for specialized algorithms designed to navigate the unique co-adaptive dynamics of sequential-user neural decoding.
> 
> [TITLE2] FedDAPL: Toward Client-Private Generalization in Federated Learning
> [TEXT2]
> FedDAPL: Toward Client-Private Generalization in Federated Learning
> 
> Federated Learning (FL) trains models locally at each research center or clinic and aggregates only model updates, making it a natural fit for medical imaging, where strict privacy laws forbid raw data sharing. A major obstacle is scanner-induced domain shift: non-biological variations in hardware or acquisition protocols can cause models to fail on external sites. Most harmonization methods correct this shift by directly comparing data across sites, conflicting with FL's privacy constraints. Domain Generalization (DG) offers a privacy-friendly alternative - learning site-invariant representations without sharing raw data - but standard DG pipelines still assume centralized access to multi-site data, again violating FL's guarantees. This paper meets these difficulties with a straightforward integration of a Domain-Adversarial Neural Network (DANN) within the FL process. After demonstrating that a naive federated DANN fails to converge, we propose a proximal regularization method that stabilizes adversarial training among clients. Experiments on T1-weighted 3-D brain MRIs from the OpenBHB dataset, performing brain-age prediction on participants aged 6-64 y (mean 22+/-6 y; 45 percent male) in training and 6-79 y (mean 19+/-13 y; 55 percent male) in validation, show that training on 15 sites and testing on 19 unseen sites yields superior cross-site generalization over FedAvg and ERM while preserving data privacy.
> 
> ===== P2R10C0188 =====
> [TITLE1] Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> [TEXT1]
> Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> 
> Neural interfaces offer a pathway to intuitive, high-bandwidth interaction, but the sensitive nature of neural data creates significant privacy hurdles for large-scale model training. Federated learning (FL) has emerged as a promising privacy-preserving solution, yet its efficacy in real-time, online neural interfaces remains unexplored. In this study, we 1) propose a conceptual framework for applying FL to the distinct constraints of neural interface application and 2) provide a systematic evaluation of FL-based neural decoding using high-dimensional electromyography (EMG) across both offline simulations and a real-time, online user study. While offline results suggest that FL can simultaneously enhance performance and privacy, our online experiments reveal a more complex landscape. We found that standard FL assumptions struggle to translate to real-time, sequential interactions with human-decoder co-adaptation. Our results show that while FL retains privacy advantages, it introduces performance tensions not predicted by offline simulations. These findings identify a critical gap in current FL methodologies and highlight the need for specialized algorithms designed to navigate the unique co-adaptive dynamics of sequential-user neural decoding.
> 
> [TITLE2] A Lightweight Federated Learning Approach for Privacy-Preserving Botnet Detection in IoT
> [TEXT2]
> A Lightweight Federated Learning Approach for Privacy-Preserving Botnet Detection in IoT
> 
> The rapid growth of the Internet of Things (IoT) has expanded opportunities for innovation but also increased exposure to botnet-driven cyberattacks. Conventional detection methods often struggle with scalability, privacy, and adaptability in resource-constrained IoT environments. To address these challenges, we present a lightweight and privacy-preserving botnet detection framework based on federated learning. This approach enables distributed devices to collaboratively train models without exchanging raw data, thus maintaining user privacy while preserving detection accuracy. A communication-efficient aggregation strategy is introduced to reduce overhead, ensuring suitability for constrained IoT networks. Experiments on benchmark IoT botnet datasets demonstrate that the framework achieves high detection accuracy while substantially reducing communication costs. These findings highlight federated learning as a practical path toward scalable, secure, and privacy-aware intrusion detection for IoT ecosystems.
> 
> ===== P2R10C0189 =====
> [TITLE1] Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> [TEXT1]
> Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective
> 
> Neural interfaces offer a pathway to intuitive, high-bandwidth interaction, but the sensitive nature of neural data creates significant privacy hurdles for large-scale model training. Federated learning (FL) has emerged as a promising privacy-preserving solution, yet its efficacy in real-time, online neural interfaces remains unexplored. In this study, we 1) propose a conceptual framework for applying FL to the distinct constraints of neural interface application and 2) provide a systematic evaluation of FL-based neural decoding using high-dimensional electromyography (EMG) across both offline simulations and a real-time, online user study. While offline results suggest that FL can simultaneously enhance performance and privacy, our online experiments reveal a more complex landscape. We found that standard FL assumptions struggle to translate to real-time, sequential interactions with human-decoder co-adaptation. Our results show that while FL retains privacy advantages, it introduces performance tensions not predicted by offline simulations. These findings identify a critical gap in current FL methodologies and highlight the need for specialized algorithms designed to navigate the unique co-adaptive dynamics of sequential-user neural decoding.
> 
> [TITLE2] Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization
> [TEXT2]
> Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization
> 
> Decentralized Learning (DL) enables users to collaboratively train models without sharing raw data by iteratively averaging local updates with neighbors in a network graph. This setting is increasingly popular for its scalability and its ability to keep data local under user control. Strong privacy guarantees in DL are typically achieved through Differential Privacy (DP), with results showing that DL can even amplify privacy by disseminating noise across peer-to-peer communications. Yet in practice, the observed privacy-utility trade-off often appears worse than in centralized training, which may be due to limitations in current DP accounting methods for DL. In this paper, we show that recent advances in centralized DP accounting based on Matrix Factorization (MF) for analyzing temporal noise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.
> 
> ===== P2R10C0190 =====
> [TITLE1] Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey
> [TEXT1]
> Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey
> 
> 3D reconstruction and view synthesis are foundational problems in computer vision, graphics, and immersive technologies such as augmented reality (AR), virtual reality (VR), and digital twins. Traditional methods rely on computationally intensive iterative optimization in a complex chain, limiting their applicability in real-world scenarios. Recent advances in feed-forward approaches, driven by deep learning, have revolutionized this field by enabling fast and generalizable 3D reconstruction and view synthesis. This survey offers a comprehensive review of feed-forward techniques for 3D reconstruction and view synthesis, with a taxonomy according to the underlying representation architectures including point cloud, 3D Gaussian Splatting (3DGS), Neural Radiance Fields (NeRF), etc. We examine key tasks such as pose-free reconstruction, dynamic 3D reconstruction, and 3D-aware image and video synthesis, highlighting their applications in digital humans, SLAM, robotics, and beyond. In addition, we review commonly used datasets with detailed statistics, along with evaluation protocols for various downstream tasks. We conclude by discussing open research challenges and promising directions for future work, emphasizing the potential of feed-forward approaches to advance the state of the art in 3D vision.
> 
> [TITLE2] Sparse-View 3D Reconstruction: Recent Advances and Open Challenges
> [TEXT2]
> Sparse-View 3D Reconstruction: Recent Advances and Open Challenges
> 
> Sparse-view 3D reconstruction is essential for applications in which dense image acquisition is impractical, such as robotics, augmented/virtual reality (AR/VR), and autonomous systems. In these settings, minimal image overlap prevents reliable correspondence matching, causing traditional methods, such as structure-from-motion (SfM) and multiview stereo (MVS), to fail. This survey reviews the latest advances in neural implicit models (e.g., NeRF and its regularized versions), explicit point-cloud-based approaches (e.g., 3D Gaussian Splatting), and hybrid frameworks that leverage priors from diffusion and vision foundation models (VFMs).We analyze how geometric regularization, explicit shape modeling, and generative inference are used to mitigate artifacts such as floaters and pose ambiguities in sparse-view settings. Comparative results on standard benchmarks reveal key trade-offs between the reconstruction accuracy, efficiency, and generalization. Unlike previous reviews, our survey provides a unified perspective on geometry-based, neural implicit, and generative (diffusion-based) methods. We highlight the persistent challenges in domain generalization and pose-free reconstruction and outline future directions for developing 3D-native generative priors and achieving real-time, unconstrained sparse-view reconstruction.
> 
> ===== P2R10C0191 =====
> [TITLE1] Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey
> [TEXT1]
> Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey
> 
> 3D reconstruction and view synthesis are foundational problems in computer vision, graphics, and immersive technologies such as augmented reality (AR), virtual reality (VR), and digital twins. Traditional methods rely on computationally intensive iterative optimization in a complex chain, limiting their applicability in real-world scenarios. Recent advances in feed-forward approaches, driven by deep learning, have revolutionized this field by enabling fast and generalizable 3D reconstruction and view synthesis. This survey offers a comprehensive review of feed-forward techniques for 3D reconstruction and view synthesis, with a taxonomy according to the underlying representation architectures including point cloud, 3D Gaussian Splatting (3DGS), Neural Radiance Fields (NeRF), etc. We examine key tasks such as pose-free reconstruction, dynamic 3D reconstruction, and 3D-aware image and video synthesis, highlighting their applications in digital humans, SLAM, robotics, and beyond. In addition, we review commonly used datasets with detailed statistics, along with evaluation protocols for various downstream tasks. We conclude by discussing open research challenges and promising directions for future work, emphasizing the potential of feed-forward approaches to advance the state of the art in 3D vision.
> 
> [TITLE2] From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations
> [TEXT2]
> From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations
> 
> Neural scene representations such as Neural Radiance Fields (NeRF) and 3D Gaussian Splatting (3DGS) have transformed how 3D environments are modeled, rendered, and interpreted. NeRF introduced view-consistent photorealism via volumetric rendering; 3DGS has rapidly emerged as an explicit, efficient alternative that supports high-quality rendering, faster optimization, and integration into hybrid pipelines for enhanced photorealism and task-driven scene understanding. This survey examines how 3DGS is being adopted across SLAM, telepresence and teleoperation, robotic manipulation, and 3D content generation. Despite their differences, these domains share common goals: photorealistic rendering, meaningful 3D structure, and accurate downstream tasks. We organize the review around unified research questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities and domain-specific constraints? What limitations remain? By systematically comparing domain-specific pipelines, we show that 3DGS balances photorealism, geometric fidelity, and computational efficiency. The survey offers a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments.
> 
> ===== P2R10C0192 =====
> [TITLE1] Sparse-View 3D Reconstruction: Recent Advances and Open Challenges
> [TEXT1]
> Sparse-View 3D Reconstruction: Recent Advances and Open Challenges
> 
> Sparse-view 3D reconstruction is essential for applications in which dense image acquisition is impractical, such as robotics, augmented/virtual reality (AR/VR), and autonomous systems. In these settings, minimal image overlap prevents reliable correspondence matching, causing traditional methods, such as structure-from-motion (SfM) and multiview stereo (MVS), to fail. This survey reviews the latest advances in neural implicit models (e.g., NeRF and its regularized versions), explicit point-cloud-based approaches (e.g., 3D Gaussian Splatting), and hybrid frameworks that leverage priors from diffusion and vision foundation models (VFMs).We analyze how geometric regularization, explicit shape modeling, and generative inference are used to mitigate artifacts such as floaters and pose ambiguities in sparse-view settings. Comparative results on standard benchmarks reveal key trade-offs between the reconstruction accuracy, efficiency, and generalization. Unlike previous reviews, our survey provides a unified perspective on geometry-based, neural implicit, and generative (diffusion-based) methods. We highlight the persistent challenges in domain generalization and pose-free reconstruction and outline future directions for developing 3D-native generative priors and achieving real-time, unconstrained sparse-view reconstruction.
> 
> [TITLE2] Sparse-View 3D Gaussian Splatting in the Wild
> [TEXT2]
> Sparse-View 3D Gaussian Splatting in the Wild
> 
> We propose a 3D novel sparse-view synthesis framework for unconstrained real-world scenarios that contain distractors. Unlike existing methods that primarily perform novel-view synthesis from a sparse set of constrained images without transient elements or leverage unconstrained dense image collections to enhance 3D representation in real-world scenarios, our method not only effectively tackles sparse unconstrained image collections, but also shows high-quality 3D rendering results. To do this, we introduce reference-guided view refinement with a diffusion model using a transient mask and a reference image to enhance the 3D representation and mitigate artifacts in rendered views. Furthermore, we address sparse regions in the Gaussian field via pseudo-view generation along with a sparsity-aware Gaussian replication strategy to amplify Gaussians in the sparse regions. Extensive experiments on publicly available datasets demonstrate that our methodology consistently outperforms existing methods (e.g., PSNR - 17.2%, SSIM - 10.8%, LPIPS - 4.0%) and provides high-fidelity 3D rendering results. This advancement paves the way for realizing unconstrained real-world scenarios without labor-intensive data acquisition. Our project page is available at $\href{this https URL}{here}$
> 
> ===== P2R10C0193 =====
> [TITLE1] Continual Learning with Synthetic Boundary Experience Blending
> [TEXT1]
> Continual Learning with Synthetic Boundary Experience Blending
> 
> Continual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars but only sparsely approximates the data distribution, yielding fragile and oversimplified decision boundaries. We address this limitation by introducing synthetic boundary data (SBD), generated via differential privacy: inspired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending (EB), a framework that jointly trains on exemplars and SBD through a dual-model aggregation strategy. EB has two components: (1) latent-space noise injection to synthesize boundary data, and (2) end-to-end training that jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learning. Extensive experiments on CIFAR-10, CIFAR-100, and Tiny ImageNet demonstrate consistent accuracy improvements of 10%, 6%, and 13%, respectively, over strong baselines.
> 
> [TITLE2] Continual Knowledge Consolidation LORA for Domain Incremental Learning
> [TEXT2]
> Continual Knowledge Consolidation LORA for Domain Incremental Learning
> 
> Domain Incremental Learning (DIL) is a continual learning sub-branch that aims to address never-ending arrivals of new domains without catastrophic forgetting problems. Despite the advent of parameter-efficient fine-tuning (PEFT) approaches, existing works create task-specific LoRAs overlooking shared knowledge across tasks. Inaccurate selection of task-specific LORAs during inference results in significant drops in accuracy, while existing works rely on linear or prototype-based classifiers, which have suboptimal generalization powers. Our paper proposes continual knowledge consolidation low rank adaptation (CONEC-LoRA) addressing the DIL problems. CONEC-LoRA is developed from consolidations between task-shared LORA to extract common knowledge and task-specific LORA to embrace domain-specific knowledge. Unlike existing approaches, CONEC-LoRA integrates the concept of a stochastic classifier whose parameters are sampled from a distribution, thus enhancing the likelihood of correct classifications. Last but not least, an auxiliary network is deployed to optimally predict the task-specific LoRAs for inferences and implements the concept of a different-depth network structure in which every layer is connected with a local classifier to take advantage of intermediate representations. This module integrates the ball-generator loss and transformation module to address the synthetic sample bias problem. Our rigorous experiments demonstrate the advantage of CONEC-LoRA over prior arts in 4 popular benchmark problems with over 5% margins.
> 
> ===== P2R10C0194 =====
> [TITLE1] Continual Learning with Synthetic Boundary Experience Blending
> [TEXT1]
> Continual Learning with Synthetic Boundary Experience Blending
> 
> Continual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars but only sparsely approximates the data distribution, yielding fragile and oversimplified decision boundaries. We address this limitation by introducing synthetic boundary data (SBD), generated via differential privacy: inspired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending (EB), a framework that jointly trains on exemplars and SBD through a dual-model aggregation strategy. EB has two components: (1) latent-space noise injection to synthesize boundary data, and (2) end-to-end training that jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learning. Extensive experiments on CIFAR-10, CIFAR-100, and Tiny ImageNet demonstrate consistent accuracy improvements of 10%, 6%, and 13%, respectively, over strong baselines.
> 
> [TITLE2] Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces
> [TEXT2]
> Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces
> 
> Low-Rank Adaptation (LoRA) enables efficient Continual Learning but often suffers from catastrophic forgetting due to destructive interference between tasks. Our analysis reveals that this degradation is primarily driven by antagonistic directional updates where new task gradients directly oppose the historical weight trajectory. To address this, we propose PS-LoRA (Parameter Stability LoRA), a framework designed to resolve conflicts by aligning updates within the optimization subspace. Our approach employs a dual-regularization objective that penalizes conflicting directions and constrains magnitude deviations to ensure consistency with prior knowledge. Additionally, we implement a magnitude-based merging strategy to consolidate sequential adapters into a robust representation without retraining. Experiments on NLP and Vision benchmarks show that PS-LoRA outperforms state-of-the-art methods by preserving the stability of learned representations while efficiently adapting to new domains.
> 
> ===== P2R10C0195 =====
> [TITLE1] Continual Learning with Synthetic Boundary Experience Blending
> [TEXT1]
> Continual Learning with Synthetic Boundary Experience Blending
> 
> Continual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars but only sparsely approximates the data distribution, yielding fragile and oversimplified decision boundaries. We address this limitation by introducing synthetic boundary data (SBD), generated via differential privacy: inspired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending (EB), a framework that jointly trains on exemplars and SBD through a dual-model aggregation strategy. EB has two components: (1) latent-space noise injection to synthesize boundary data, and (2) end-to-end training that jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learning. Extensive experiments on CIFAR-10, CIFAR-100, and Tiny ImageNet demonstrate consistent accuracy improvements of 10%, 6%, and 13%, respectively, over strong baselines.
> 
> [TITLE2] Dynamic LoRA-Experts and Prototype-Ensemble Matching for Class-Incremental Learning
> [TEXT2]
> Dynamic LoRA-Experts and Prototype-Ensemble Matching for Class-Incremental Learning
> 
> Class-Incremental Learning (CIL) aims to continuously learn new classes without forgetting previously acquired knowledge. Parameter-efficient fine-tuning with pre-trained models reduces parameter overhead but can suffer from cumulative interference and suboptimal alignment between inference samples and specialized modules. We propose Dynamic LoRA-Experts and Prototype-Ensemble Matching (DLEPEM), a two-stage rehearsal-free framework. DLEPEM allocates a task-specific LoRA-Expert for each incremental task to reduce cross-task interference, then combines frozen pre-trained-model prototypes with task-adaptive LoRA-Expert prototypes for reliable task-level discrimination. Experiments on standard CIL and Few-Shot CIL benchmarks demonstrate strong performance under the evaluated protocols.

---

## 顾问答复

```json
[
  {
    "pair_id": "P2R10C0181",
    "related": true,
    "connection": "两者均为LLM越狱攻击，分别利用上下文启动与助人式重述诱导有害输出，可作机制对比。",
    "reason": "同属越狱任务但机制不同，具直接可比性"
  },
  {
    "pair_id": "P2R10C0182",
    "related": true,
    "connection": "两者均面向域增量持续学习，采用LoRA参数合并/整合以减轻灾难性遗忘，可比较。",
    "reason": "同属域增量LoRA持续学习，均处理遗忘"
  },
  {
    "pair_id": "P2R10C0183",
    "related": true,
    "connection": "两者均针对干扰估计引发的一阶偏差，提出去偏的因果推断估计并追求半参数效率。",
    "reason": "同为因果推断去偏方法，可比较偏差控制"
  },
  {
    "pair_id": "P2R10C0184",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享联邦学习，EMG在线解码与opt-out/掉队者处理无具体关联"
  },
  {
    "pair_id": "P2R10C0185",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享联邦学习；EMG解码与多视图聚类/张量分解无具体关联"
  },
  {
    "pair_id": "P2R10C0186",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享联邦学习隐私安全，EMG接口与激励/拜占庭防御无具体关联"
  },
  {
    "pair_id": "P2R10C0187",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享联邦学习隐私；EMG共适应与医学影像域泛化无具体关联"
  },
  {
    "pair_id": "P2R10C0188",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享联邦学习隐私；EMG神经解码与IoT僵尸网络检测无具体关联"
  },
  {
    "pair_id": "P2R10C0189",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享联邦学习/差分隐私；EMG在线解码与矩阵分解隐私核算无具体关联"
  },
  {
    "pair_id": "P2R10C0190",
    "related": true,
    "connection": "两综述均分析NeRF/3DGS在稀疏视角与pose-free三维重建中的质量、效率与泛化权衡。",
    "reason": "同聚焦3D重建中NeRF/3DGS方法，综述视角互补"
  },
  {
    "pair_id": "P2R10C0191",
    "related": true,
    "connection": "两综述都比较NeRF与3DGS在实时三维重建/渲染中的质量效率，并覆盖SLAM等应用。",
    "reason": "共享NeRF/3DGS比较与3D重建渲染任务，视角互补"
  },
  {
    "pair_id": "P2R10C0192",
    "related": true,
    "connection": "前者综述稀疏视角重建并涵盖3DGS，后者提出无约束稀疏视图下的3DGS改进方法。",
    "reason": "后者是前者所综述稀疏视角3DGS的具体方法"
  },
  {
    "pair_id": "P2R10C0193",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享持续学习/遗忘主题；合成边界回放与LoRA域增量机制无具体关联"
  },
  {
    "pair_id": "P2R10C0194",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享持续学习/遗忘主题；合成回放与子空间更新对齐LoRA无具体关联"
  },
  {
    "pair_id": "P2R10C0195",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅共享持续学习主题；合成边界回放与类增量LoRA专家无具体关联"
  }
]
```
