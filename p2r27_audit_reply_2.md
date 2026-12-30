# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R27C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R27C007",
>   "文本1": "Editing as Unlearning: Are Knowledge Editing Methods Strong Baselines for Large Language Model Unlearning?\n\nLarge language Model (LLM) unlearning, i.e., selectively removing information from LLMs, is vital for responsible model deployment. Differently, LLM knowledge editing aims to modify LLM knowledge instead of removing it. Though editing and unlearning seem to be two distinct tasks, we find there is a tight connection between them. In this paper, we conceptualize unlearning as a special case of editing where information is modified to a refusal or \"empty set\" $\\emptyset$ response, signifying its removal. This paper thus investigates if knowledge editing techniques are strong baselines for LLM unlearning. We evaluate state-of-the-art (SOTA) editing methods (e.g., ROME, MEMIT, GRACE, WISE, and AlphaEdit) against existing unlearning approaches on pretrained and finetuned knowledge. Results show certain editing methods, notably WISE and AlphaEdit, are effective unlearning baselines, especially for pretrained knowledge, and excel in generating human-aligned refusal answers. To better adapt editing methods for unlearning applications, we propose practical recipes including self-improvement and query merging. The former leverages the LLM's own in-context learning ability to craft a more human-aligned unlearning target, and the latter enables ROME and MEMIT to perform well in unlearning longer sample sequences. We advocate for the unlearning community to adopt SOTA editing methods as baselines and explore unlearning from an editing perspective for more holistic LLM memory control.",
>   "文本2": "Probing then Editing: A Push-Pull Framework for Retain-Free Machine Unlearning in Industrial IoT\n\nIn dynamic Industrial Internet of Things (IIoT) environments, models need the ability to selectively forget outdated or erroneous knowledge. However, existing methods typically rely on retain data to constrain model behavior, which increases computational and energy burdens and conflicts with industrial data silos and privacy compliance requirements. To address this, we propose a novel retain-free unlearning framework, referred to as Probing then Editing (PTE). PTE frames unlearning as a probe-edit process: first, it probes the decision boundary neighborhood of the model on the to-be-forgotten class via gradient ascent and generates corresponding editing instructions using the model's own predictions. Subsequently, a push-pull collaborative optimization is performed: the push branch actively dismantles the decision region of the target class using the editing instructions, while the pull branch applies masked knowledge distillation to anchor the model's knowledge on retained classes to their original states. Benefiting from this mechanism, PTE achieves efficient and balanced knowledge editing using only the to-be-forgotten data and the original model. Experimental results demonstrate that PTE achieves an excellent balance between unlearning effectiveness and model utility across multiple general and industrial benchmarks such as CWRU and SCUT-FD.",
>   "query": "WISE与PTE在遗忘任务中所要达成的目标状态有何不同？",
>   "answer": "LLM知识编辑方法把遗忘定义为把信息改为拒绝或空集响应，其中WISE等在预训练知识上表现有效并擅长生成符合人类偏好的拒绝回答；PTE则先探测待遗忘类别的决策边界邻域，再由push分支拆解目标类别决策区域、由pull分支以掩码知识蒸馏把保留类别锚定到原状态。",
>   "quote1": "information is modified to a refusal or \"empty set\"",
>   "quote2": "push branch actively dismantles the decision region of the target class"
>  },
>  {
>   "pid": "P2R27C009",
>   "文本1": "A Lightweight Federated Learning Approach for Privacy-Preserving Botnet Detection in IoT\n\nThe rapid growth of the Internet of Things (IoT) has expanded opportunities for innovation but also increased exposure to botnet-driven cyberattacks. Conventional detection methods often struggle with scalability, privacy, and adaptability in resource-constrained IoT environments. To address these challenges, we present a lightweight and privacy-preserving botnet detection framework based on federated learning. This approach enables distributed devices to collaboratively train models without exchanging raw data, thus maintaining user privacy while preserving detection accuracy. A communication-efficient aggregation strategy is introduced to reduce overhead, ensuring suitability for constrained IoT networks. Experiments on benchmark IoT botnet datasets demonstrate that the framework achieves high detection accuracy while substantially reducing communication costs. These findings highlight federated learning as a practical path toward scalable, secure, and privacy-aware intrusion detection for IoT ecosystems.",
>   "文本2": "FIRMA: FIbonacci Ring Model Aggregation for Privacy-preserving Federated Learning\n\nFederated learning protocols face a structural trilemma: canonical server-based aggregation~\\cite{mcmahan2017} creates a single point of failure and gradient inversion risk; decentralised ring-gossip alternatives~\\cite{hu2019segmented} expose classification heads to semi-honest peers via uninformed uniform weights; and personalised methods~\\cite{collins2021exploiting} reintroduce central aggregation. No existing protocol simultaneously achieves server-free operation, permanently private heads, ring topology, and principled asymmetric neighbour weighting. We propose FIRMA (\\textbf{FI}bonacci \\textbf{R}ing \\textbf{M}odel \\textbf{A}ggregation), a family of three progressively enhanced federated learning protocols: 1) \\fibfl\\ establishes the foundation: server-free ring aggregation with Fibonacci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly-converged peers while preserving the Fibonacci directional bias. 3) \\fibflpp, the full system, completes the family with a 2-opt ring permutation that maximises adjacent-client class diversity, global ring coverage via K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisation, coverage, retention, and diversity optimality. Systematic experiments across 28 configurations -- four benchmarks crossed with seven heterogeneity regimes -- demonstrate that \\fibflpp\\ surpasses \\fedavg\\ in all 12 label-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protocols, achieving the highest accuracy in 17 of 28 configurations.",
>   "query": "用于IoT僵尸网络检测的轻量联邦学习方案与FIRMA在联邦聚合的隐私保护机制上有何不同？",
>   "answer": "IoT僵尸网络检测方案让分布式设备在不交换原始数据的情况下协同训练，以联邦学习方式聚合模型；FIRMA采用无服务器环聚合，并通过Fibonacci加权邻居混合和永久私有的分类头，在去中心化条件下保护分类头信息。",
>   "quote1": "distributed devices to collaboratively train models without exchanging raw data",
>   "quote2": "Fibonacci-weighted neighbour blending and permanently private classification heads"
>  },
>  {
>   "pid": "P2R27C012",
>   "文本1": "MoE-Spec: Expert Budgeting for Efficient Speculative Decoding\n\nSpeculative decoding accelerates Large Language Model (LLM) inference by verifying multiple drafted tokens in parallel. However, for Mixture-of-Experts (MoE) models, this parallelism introduces a severe bottleneck: large draft trees activate many unique experts, significantly increasing memory pressure and diminishing speedups from speculative decoding relative to autoregressive decoding. Prior methods reduce speculation depth when MoE verification becomes expensive. We propose MoE-Spec, a training-free verification-time expert budgeting method that decouples speculation depth from memory cost by enforcing a fixed expert capacity limit at each layer, loading only the experts that contribute most to verification and dropping the long tail of rarely used experts that drive bandwidth overhead. Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at comparable quality, with flexibility to trade accuracy for further latency reductions through tighter budgets.",
>   "文本2": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding\n\nSpeculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model for verification. For dense models this cost is accurately linear in the number of draft tokens; we show it \\emph{breaks} for Mixture-of-Experts (MoE) targets, where verify cost is governed by the tree's \\emph{expert-activation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore mis-prices width and mis-ranks tree shapes under load. Measuring the footprint directly inside a production stack (SGLang), a single footprint term lifts within-operating-point cost-model \\Rsq from \nto  and collapses the fitted width cost by a median of ; the footprint is itself load-dependent through verify-batch coalescing. A cost-model-driven tree-shape picker, evaluated across multiple MoE targets and hardware against static and adaptive baselines (including the stack's built-in adaptive speculation), improves goodput under load by up to  over a static default and  over an architecture-blind budget, while doing no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three.",
>   "query": "MoE-Spec与基于验证成本模型选择推测树形状的方法在控制MoE推测解码的验证开销时有何不同？",
>   "answer": "MoE-Spec在验证阶段于每层强制固定专家容量上限，只加载对验证贡献最大的专家并丢弃长尾专家，以将推测深度与内存开销解耦；专家激活足迹方法则依据推测树激活的不同专家数而非草稿token数刻画验证成本，并用包含足迹项的成本模型选择树形。",
>   "quote1": "enforcing a fixed expert capacity limit at each layer",
>   "quote2": "because the grouped expert GEMM pays for every activated expert, not per token"
>  },
>  {
>   "pid": "P2R27C014",
>   "文本1": "Physically Aware 360$^\\circ$ View Generation from a Single Image using Disentangled Scene Embeddings\n\nWe introduce Disentangled360, an innovative 3D-aware technology that integrates the advantages of direction disentangled volume rendering with single-image 360° unique view synthesis for applications in medical imaging and natural scene reconstruction. In contrast to current techniques that either oversimplify anisotropic light behavior or lack generalizability across various contexts, our framework distinctly differentiates between isotropic and anisotropic contributions inside a Gaussian Splatting backbone. We implement a dual-branch conditioning framework, one optimized for CT intensity driven scattering in volumetric data and the other for real-world RGB scenes through normalized camera embeddings. To address scale ambiguity and maintain structural realism, we present a hybrid pose agnostic anchoring method that adaptively samples scene depth and material transitions, functioning as stable pivots during scene distillation. Our design integrates preoperative radiography simulation and consumer-grade 360° rendering into a singular inference pipeline, facilitating rapid, photorealistic view synthesis with inherent directionality. Evaluations on the Mip-NeRF 360, RealEstate10K, and DeepDRR datasets indicate superior SSIM and LPIPS performance, while runtime assessments confirm its viability for interactive applications. Disentangled360 facilitates mixed-reality medical supervision, robotic perception, and immersive content creation, eliminating the necessity for scene-specific finetuning or expensive photon simulations.",
>   "文本2": "360-GeoGS: Geometrically Consistent Feed-Forward 3D Gaussian Splatting Reconstruction for 360 Images\n\n3D scene reconstruction is fundamental for spatial intelligence applications such as AR, robotics, and digital twins. Traditional multi-view stereo struggles with sparse viewpoints or low-texture regions, while neural rendering approaches, though capable of producing high-quality results, require per-scene optimization and lack real-time efficiency. Explicit 3D Gaussian Splatting (3DGS) enables efficient rendering, but most feed-forward variants focus on visual quality rather than geometric consistency, limiting accurate surface reconstruction and overall reliability in spatial perception tasks. This paper presents a novel feed-forward 3DGS framework for 360 images, capable of generating geometrically consistent Gaussian primitives while maintaining high rendering quality. A Depth-Normal geometric regularization is introduced to couple rendered depth gradients with normal information, supervising Gaussian rotation, scale, and position to improve point cloud and surface accuracy. Experimental results show that the proposed method maintains high rendering quality while significantly improving geometric consistency, providing an effective solution for 3D reconstruction in spatial perception tasks.",
>   "query": "Disentangled360 与 360-GeoGS 对 360 度场景质量的关注重点有何不同？",
>   "answer": "Disentangled360 在 Gaussian Splatting 主干中区分各向同性与各向异性贡献，侧重具有方向性的照片级 360 度视图合成；360-GeoGS 通过深度—法线几何正则化耦合渲染深度梯度与法线信息，重点提高几何一致性和表面精度，同时保持渲染质量。",
>   "quote1": "distinctly differentiates between isotropic and anisotropic contributions",
>   "quote2": "regularization is introduced to couple rendered depth gradients with normal information"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R27C007",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较WISE与PTE在遗忘任务中的目标状态，必须结合两篇文本；未泄漏答案；两文均涉及LLM遗忘与知识编辑，具有真实可比性；两句quote逐字来自对应文本并支撑各自目标状态的回答。"
  },
  {
    "pid": "P2R27C009",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较IoT僵尸网络检测联邦学习方案与FIRMA的聚合隐私机制，两篇均必需；未泄漏答案；两文均涉及联邦学习与隐私保护聚合，具有可比性；quote1和quote2逐字来自对应文本并支撑回答。"
  },
  {
    "pid": "P2R27C012",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较MoE-Spec与验证成本模型选树方法控制MoE推测解码验证开销的差异，两篇均必需；未泄漏答案；两文均针对MoE推测解码的验证成本问题，关系真实；两句quote逐字来自文本并支撑回答核心。"
  },
  {
    "pid": "P2R27C014",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较Disentangled360与360-GeoGS对360度场景质量的关注重点，两篇均必需；未泄漏答案；两文均涉及360度场景重建或视图生成，关系真实；两句quote逐字来自对应文本并支撑各自关注重点。"
  }
]
