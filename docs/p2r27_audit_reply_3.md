# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R27C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R27C016",
>   "文本1": "TreeFlash: Parallel AR-Approximation for Faster Speculative Decoding\n\nOne-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, they predict each draft token conditioned only on the prefix context, with no dependence on previously drafted tokens. This non-autoregressive conditioning causes the drafter's distribution to diverge from the verifier's true autoregressive distribution as draft depth grows. This problem becomes more severe in tree-based drafting, where distinct branches are forced to share the same marginal distribution for subsequent tokens. We propose TreeFlash, which addresses this by incorporating an MLP layer conditioned on the drafter's hidden state and the previous token to approximate an autoregressive distribution. TreeFlash retains the \\mathcal{O}(1)\ndecoding time complexity of one-shot drafters by employing a two-stage approximation mechanism. TreeFlash achieves state-of-the-art performance across a variety of tasks and models, improving over marginal tree drafting by 12\\% higher block efficiency and 9\\% higher speedup.",
>   "文本2": "AdaTree: Serving-Aware Adaptive Tree Construction for Speculative Decoding\n\nSpeculative decoding accelerates generative inference of large language models (LLMs) by using a small draft model to propose multiple candidate tokens, which are then verified in parallel with the target model in a single decoding iteration. While the state-of-the-art method of tree-based speculative decoding helps improve generation throughput over non-speculative inference, deploying it in LLM serving systems often yields suboptimal performance due to dynamically changing serving conditions. In particular, our analysis shows that the optimal tree configuration---the one that maximizes performance---varies with two key serving conditions: request rate and per-request characteristics. Based on the analysis, we present AdaTree, a plug-in component for LLM serving systems that dynamically adapts tree configurations to varying serving conditions. AdaTree predicts model execution time and acceptance length across different tree configurations and selects the one that maximizes speculative decoding efficiency. To capture the non-linear relationship between tree configuration and model execution time, AdaTree employs decision trees as its core modeling primitive. Our evaluation shows that AdaTree consistently outperforms both chain-based and static tree-based speculative decoding across diverse serving conditions.",
>   "query": "TreeFlash与AdaTree在提升树状推测解码效率时分别采用了什么机制？",
>   "answer": "TreeFlash用基于草稿器隐藏状态和前一个token的MLP层近似自回归分布，并以两阶段近似机制保留单次草稿器的O(1)时间复杂度；AdaTree预测不同树配置下的模型执行时间与接受长度，并依据请求速率和单请求特征动态选择树配置，从而适应变化的服务条件。",
>   "quote1": "an MLP layer conditioned on the drafter's hidden state and the previous token",
>   "quote2": "predicts model execution time and acceptance length across different tree configurations"
>  },
>  {
>   "pid": "P2R27C018",
>   "文本1": "Multi-Agent Collaborative Filtering: Orchestrating Users and Items for Agentic Recommendations\n\nAgentic recommendations cast recommenders as large language model (LLM) agents that can plan, reason, use tools, and interact with users of varying preferences in web applications. However, most existing agentic recommender systems focus on generic single-agent plan-execute workflows or multi-agent task decomposition pipelines. Without recommendation-oriented design, they often underuse the collaborative signals in the user-item interaction history, leading to unsatisfying recommendation results. To address this, we propose the Multi-Agent Collaborative Filtering (MACF) framework for agentic recommendations, drawing an analogy between traditional collaborative filtering algorithms and LLM-based multi-agent collaboration. Specifically, given a target user and query, we instantiate similar users and relevant items as LLM agents with unique profiles. Each agent is able to call retrieval tools, suggest candidate items, and interact with other agents. Different from the static preference aggregation in traditional collaborative filtering, MACF employs a central orchestrator agent to adaptively manage the collaboration between user and item agents via dynamic agent recruitment and personalized collaboration instruction. Experimental results on datasets from three different domains show the advantages of our MACF framework compared to strong agentic recommendation baselines.",
>   "文本2": "CollabSim: A CSCW-Grounded Methodology for Investigating Collaborative Competence of LLM Agents through Controlled Multi-Agent Experiments\n\nMulti-agent systems (MAS) built on large language models have shown growing promise, with their effectiveness resting on agents' ability to coordinate through text-based channels much as human teams do. Yet recent study suggests that MAS often falter not because agents lack individual task-solving ability, but because they lack collaborative competence: the capacity to establish common ground, maintain shared task understanding, balance individual and collective incentives, and repair misalignment as interaction unfolds. Decades of research in Computer-Supported Cooperative Work have characterized these requirements for human teams coordinating under constrained communication, yet existing MAS evaluations focus mainly on task outcomes or single-agent proficiency in reasoning, planning, and tool use. To enable a systematic analysis of agents' collaborative competence in MAS, we introduce CollabSim, a configurable simulation framework that combines a theory-grounded definition of collaborative capabilities, controlled manipulation of interaction conditions, and action-level probing of agents' internal states. Experiments across four LLMs show that CollabSim can capture condition effects, separate model performance patterns, and reveal task-dependent effects of agent design.",
>   "query": "MACF与CollabSim围绕LLM多智能体协作的核心设计有何不同？",
>   "answer": "MACF把相似用户和相关物品实例化为具有独特画像的LLM智能体，并由中心协调智能体动态招募和给出个性化协作指令来组织推荐协作；CollabSim是可控多智能体仿真框架，结合协作能力的理论化定义、交互条件控制以及对智能体内部状态的动作级探测来分析协作能力。",
>   "quote1": "orchestrator agent to adaptively manage the collaboration between user and item agents",
>   "quote2": "combines a theory-grounded definition of collaborative capabilities"
>  },
>  {
>   "pid": "P2R27C019",
>   "文本1": "MIRAGE: Multimodal foundation model and benchmark for comprehensive retinal OCT image analysis\n\nArtificial intelligence (AI) has become a fundamental tool for assisting clinicians in analyzing ophthalmic images, such as optical coherence tomography (OCT). However, developing AI models often requires extensive annotation, and existing models tend to underperform on independent, unseen data. Foundation models (FMs), large AI models trained on vast unlabeled datasets, have shown promise in overcoming these challenges. Nonetheless, available FMs for ophthalmology lack extensive validation, especially for segmentation tasks, and focus on a single imaging modality. In this context, we propose MIRAGE, a novel multimodal FM for the analysis of OCT and scanning laser ophthalmoscopy (SLO) images. Additionally, we propose a new evaluation benchmark with OCT/SLO classification and segmentation tasks. The comparison with general and specialized FMs and segmentation methods shows the superiority of MIRAGE in both types of tasks, highlighting its suitability as a basis for the development of robust AI systems for retinal OCT image analysis. Both MIRAGE and the evaluation benchmark are publicly available: this https URL.",
>   "文本2": "A Versatile Foundation Model for AI-enabled Mammogram Interpretation\n\nBreast cancer is the most commonly diagnosed cancer and the leading cause of cancer-related mortality in women globally. Mammography is essential for the early detection and diagnosis of breast lesions. Despite recent progress in foundation models (FMs) for mammogram analysis, their clinical translation remains constrained by several fundamental limitations, including insufficient diversity in training data, limited model generalizability, and a lack of comprehensive evaluation across clinically relevant tasks. Here, we introduce VersaMammo, a versatile foundation model for mammograms, designed to overcome these limitations. We curated the largest multi-institutional mammogram dataset to date, comprising 706,239 images from 21 sources. To improve generalization, we propose a two-stage pre-training strategy to develop VersaMammo, a mammogram foundation model. First, a teacher model is trained via self-supervised learning to extract transferable features from unlabeled mammograms. Then, supervised learning combined with knowledge distillation transfers both features and clinical knowledge into VersaMammo. To ensure a comprehensive evaluation, we established a benchmark comprising 92 specific tasks, including 68 internal tasks and 24 external validation tasks, spanning 5 major clinical task categories: lesion detection, segmentation, classification, image retrieval, and visual question answering. VersaMammo achieves state-of-the-art performance, ranking first in 50 out of 68 specific internal tasks and 20 out of 24 external validation tasks, with average ranks of 1.5 and 1.2, respectively. These results demonstrate its superior generalization and clinical utility, offering a substantial advancement toward reliable and scalable breast cancer screening and diagnosis.",
>   "query": "MIRAGE 与 VersaMammo 在评测任务覆盖范围上有何不同？",
>   "answer": "MIRAGE 的评测基准覆盖 OCT/SLO 分类与分割任务；VersaMammo 的评测包含 92 项具体任务，其中有 68 项内部任务和 24 项外部验证任务，横跨病灶检测、分割、分类、图像检索和视觉问答五类临床任务。",
>   "quote1": "a new evaluation benchmark with OCT/SLO classification and segmentation tasks",
>   "quote2": "a benchmark comprising 92 specific tasks, including 68 internal tasks"
>  },
>  {
>   "pid": "P2R27C020",
>   "文本1": "MINGLE: Mixtures of Null-Space Gated Low-Rank Experts for Test-Time Continual Model Merging\n\nContinual model merging integrates independently fine-tuned models sequentially without access to original training data, providing a scalable and efficient solution to continual learning. However, current methods still face critical challenges, notably parameter interference among tasks and limited adaptability to evolving test distributions. The former causes catastrophic forgetting of integrated tasks, while the latter hinders effective adaptation to new tasks. To address these, we propose MINGLE, a novel framework for test-time continual model merging, which leverages test-time adaptation using a small set of unlabeled test samples from the current task to dynamically guide the merging process. MINGLE employs a mixture-of-experts architecture composed of parameter-efficient, low-rank experts, enabling efficient adaptation and improving robustness to distribution shifts. To mitigate catastrophic forgetting, we propose Null-Space Constrained Gating, which restricts gating updates to subspaces orthogonal to prior task representations. This suppresses activations on old task inputs and preserves model behavior on past tasks. To further balance stability and adaptability, we design an Adaptive Relaxation Strategy, which dynamically adjusts the constraint strength based on interference signals captured during test-time adaptation. Extensive experiments on standard continual merging benchmarks demonstrate that MINGLE achieves robust generalization, reduces forgetting significantly, and consistently surpasses previous state-of-the-art methods by 7-9\\% on average across diverse task orders.",
>   "文本2": "Null-Space Filtering for Data-Free Continual Model Merging: Preserving Stability, Promoting Plasticity\n\nData-free continual model merging (DFCMM) aims to fuse independently fine-tuned models into a single backbone that evolves with incoming tasks without accessing task data. This paper revisits two fundamental desiderata for DFCMM: stability, avoiding interference with earlier tasks, and plasticity, adapting faithfully to each new task. This poses a challenge that existing approaches fail to address: how to bridge data-level desiderata with parameter-space optimization to ensure stability and plasticity in the absence of task data. To this end, we propose NUFILT (NUll-space FILTering), a data-free framework that directly links these desiderata into parameter-space optimization. Our key observation is that task vectors approximately align with representation subspaces, providing structural surrogates for enforcing stability and plasticity. Accordingly, we design a null-space projector that preserves prior responses by filtering overlapping components of new task vectors, ensuring stability. We further introduce a lightweight LoRA adapter that injects complementary task-specific signals to enable plasticity. The adapter is trained with a projection-based surrogate loss that preserves consistency with prior knowledge while introducing novel directions. This joint filtering-adaptation process enables the backbone to absorb new knowledge while retaining existing behaviors, with updates fused back in a layer-wise linear fashion without extra parameters or inference cost. Theoretically, we establish approximate subspace alignment guarantees that justify null-space filtering. Empirically, NUFILT achieves state-of-the-art performance with minimal forgetting on both vision and NLP benchmarks, improving average accuracy by 4-7% over OPCM and WUDI-Merging, while narrowing the gap to fine-tuning and reducing computation overhead. The code is available at: this https URL",
>   "query": "MINGLE和NUFILT在持续模型合并中利用零空间机制平衡旧任务与新任务时有何不同？",
>   "answer": "MINGLE利用当前任务的少量无标签样本进行测试时适应，在低秩专家混合结构中以零空间约束门控把门控更新限制在与旧任务表示正交的子空间，并按干扰信号动态调整约束强度；NUFILT不访问任务数据，用零空间投影器过滤新任务向量中的重叠分量以保留旧响应，再通过轻量LoRA适配器和投影替代损失注入任务特有信号。",
>   "quote1": "which restricts gating updates to subspaces orthogonal to prior task representations",
>   "quote2": "preserves prior responses by filtering overlapping components of new task vectors"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R27C016",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，要求分别说明TreeFlash与AdaTree的机制，两篇均必需；未泄漏答案或引文；二者均面向树状推测解码效率提升，具有真实可比性；两条引文均逐字出自对应文本并支撑答案。"
  },
  {
    "pid": "P2R27C018",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query是单一自然问句，比较MACF与CollabSim围绕LLM多智能体协作的核心设计，需两篇共同回答；未泄漏答案或引文；二者确有围绕LLM多智能体协作设计的可比性；引文逐字来自对应文本并支撑答案。"
  },
  {
    "pid": "P2R27C019",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，询问两模型评测任务覆盖范围差异，两篇均必需；未泄漏答案或引文；二者均为医学影像基础模型且提供评测基准，具有真实可比性；两条引文均逐字来自对应文本并支撑答案。"
  },
  {
    "pid": "P2R27C020",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query是单一自然问句，要求比较MINGLE与NUFILT利用零空间机制平衡新旧任务的差异，两篇均必需；未泄漏答案或引文；二者均研究持续模型合并且使用零空间机制，关系真实；引文逐字出自对应文本并支撑答案。"
  }
]
