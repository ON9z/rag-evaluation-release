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
> ===== P2R10C0376 =====
> [TITLE1] Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling
> [TEXT1]
> Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling
> 
> Preference modeling plays a central role in reinforcement learning from human feedback (RLHF), enabling large language models (LLMs) to align with human values. However, most existing approaches assume a universal reward function, neglecting the diversity and heterogeneity of human preferences. To address this limitation without additional annotation costs, recent work has proposed learning multiple preference components from binary data and combining them to model individual preferences. Nevertheless, these components often fail to capture coherent and disentangled patterns, limiting their interpretability and effectiveness for personalization. In this work, we propose a sparse Mixture-of-Experts (MoE) reward model that encourages sparse routing and expert diversity during training on binary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable routing patterns and specialized experts. It also improves test-time personalization, and post-adaptation shifts in expert weights provide a qualitative lens for analyzing how the model adapts to personalized preferences.
> 
> [TITLE2] Drift-Aware Multimodal User Representation Learning via Multi-Scale Temporal Modeling and Sparse Mixture-of-Experts
> [TEXT2]
> Drift-Aware Multimodal User Representation Learning via Multi-Scale Temporal Modeling and Sparse Mixture-of-Experts
> 
> Understanding user preferences from noisy and temporally evolving social media behaviors is fundamentally challenging due to interest drift, where user preferences shift across time and exhibit both multi-scale temporal patterns and diverse co-existing interests. To address this, we propose DUMoE, a unified framework for drift-aware multimodal user representation learning. Our model consists of (i) a temporal dynamics-aware backbone that captures and integrates static profiles, short-term behavioral signals, and long-term dependencies into a coherent representation, and (ii) a sparse mixture-of-experts (MoE) interest adapter that disentangles multiple latent interests via expert specialization and adaptive routing. Each expert models a distinct interest subspace, while a gating network dynamically selects and aggregates a sparse subset of relevant experts for each user. To enable stable and effective optimization, we further introduce a three-stage training strategy that decouples backbone learning, expert specialization, and gating optimization. Extensive experiments on real-world social media datasets show that DUMoE consistently outperforms state-of-the-art methods on both user interest prediction and interaction prediction tasks.
> 
> ===== P2R10C0377 =====
> [TITLE1] CollabSim: A CSCW-Grounded Methodology for Investigating Collaborative Competence of LLM Agents through Controlled Multi-Agent Experiments
> [TEXT1]
> CollabSim: A CSCW-Grounded Methodology for Investigating Collaborative Competence of LLM Agents through Controlled Multi-Agent Experiments
> 
> Multi-agent systems (MAS) built on large language models have shown growing promise, with their effectiveness resting on agents' ability to coordinate through text-based channels much as human teams do. Yet recent study suggests that MAS often falter not because agents lack individual task-solving ability, but because they lack collaborative competence: the capacity to establish common ground, maintain shared task understanding, balance individual and collective incentives, and repair misalignment as interaction unfolds. Decades of research in Computer-Supported Cooperative Work have characterized these requirements for human teams coordinating under constrained communication, yet existing MAS evaluations focus mainly on task outcomes or single-agent proficiency in reasoning, planning, and tool use. To enable a systematic analysis of agents' collaborative competence in MAS, we introduce CollabSim, a configurable simulation framework that combines a theory-grounded definition of collaborative capabilities, controlled manipulation of interaction conditions, and action-level probing of agents' internal states. Experiments across four LLMs show that CollabSim can capture condition effects, separate model performance patterns, and reveal task-dependent effects of agent design.
> 
> [TITLE2] Recursive Semantic Divergence for LLM Agent Consistency
> [TEXT2]
> Recursive Semantic Divergence for LLM Agent Consistency
> 
> Large Language Model (LLM) agents with tool use can behave inconsistently across independent runs from identical states. They may call different tools, produce contradictory outputs, or follow divergent this http URL variability compounds over time and undermines deployment reliability. Existing evaluation metrics primarily measure task correctness via completion-based scores and do not capture consistency in agent behavior across executions. Separately, agent behavior is analyzed either at the token level using probability distributions or at the single-response level using semantic clustering, but neither captures how inconsistency propagates across future turns of a trajectory. We introduce Recursive Semantic Divergence (RSD), a trajectory-level consistency metric adapted from bisimulation metrics in reinforcement learning. RSD measures the expected cumulative semantic disagreement between two independent rollouts of the same agent from the same state, using natural language inference to detect logical inconsistency. It is defined recursively over future states and approximated by a neural network trained on independent rollouts. The learned metric estimates future divergence from the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC coefficient of variation (CV) by up to 30.9% on tau2-bench and 50.5% on ToolSandbox. Across Qwen-2.5 and Qwen-3.5 models, RSD reduces AUC CV in seven out of eight model-benchmark settings, while improving the final task progress in all eight settings.
> 
> ===== P2R10C0378 =====
> [TITLE1] Generative Skill Composition for LLM Agents
> [TEXT1]
> Generative Skill Composition for LLM Agents
> 
> Recent LLM agents benefit from skills for solving complex tasks. Skills encapsulate modular packages of procedural knowledge and instructions for performing specialized tasks, such as setting up a sandboxed environment, running a test suite, or refactoring a function across multiple files. As skill libraries grow and become reusable across tasks and domains, selecting an appropriate skill composition has emerged as a central bottleneck. Existing approaches fall into two categories. One exposes the agent's reasoning to the entire skill collection; the other performs skill retrieval via embeddings or LLM-based rerankers. Both provide useful insights; however, they miss the structural nature of skill composition, which is a joint decision over which skills, how many, and in what order -- three dimensions that cannot be decoupled. We formalize this as structured skill composition: given a task and a skill library, predict an executable skill plan that jointly specifies the activated subset, count, and execution order. We propose SkillComposer, which instantiates structured skill composition as task-conditioned skill sequence prediction. SkillComposer uses a constrained autoregressive decoder over skill identifiers, so subset, count, and order emerge jointly from a single decoding pass, and dependencies between successive skills are captured naturally. We build a training set of task-composition pairs from a real, human-curated skill library. We then evaluate SkillComposer along two axes: composition quality on a held-out test set, and downstream task success on SkillsBench across two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 retrieval and matching the gold-skill retrieval upper bound at lower prompt-token cost.
> 
> [TITLE2] Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents
> [TEXT2]
> Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents
> 
> Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises. When a signing key is revoked, everything built on it stops passing, yet the advisory names only the key, and the old verdicts of its dependents may never share a retrieval window with it. This non-locality of invalidation turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a record that was true when written. Yet derivation is local even when invalidation is not. Tether records, at write time, the exact versions each verdict derives from, and at read time withdraws any verdict whose support has failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memory, Tether publishes 0.3% of upstream-failing objects across three domains when relations are stated with their verdicts, with 37% fewer verification calls than checking everything. A-Mem and Graphiti re-verify most candidates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdict on any failure is as safe as Tether but costs 32% more checks. The gain over fact memory holds with three open-weight backbones and against a whole-store window. These gains depend on capturing dependencies: when relations arrive in sessions apart from their verdicts, Tether's downstream unsafe publication rate rises to 9.4-22.1%, and a weak writer that misses edges loses safety in the same way.
> 
> ===== P2R10C0379 =====
> [TITLE1] Generative Skill Composition for LLM Agents
> [TEXT1]
> Generative Skill Composition for LLM Agents
> 
> Recent LLM agents benefit from skills for solving complex tasks. Skills encapsulate modular packages of procedural knowledge and instructions for performing specialized tasks, such as setting up a sandboxed environment, running a test suite, or refactoring a function across multiple files. As skill libraries grow and become reusable across tasks and domains, selecting an appropriate skill composition has emerged as a central bottleneck. Existing approaches fall into two categories. One exposes the agent's reasoning to the entire skill collection; the other performs skill retrieval via embeddings or LLM-based rerankers. Both provide useful insights; however, they miss the structural nature of skill composition, which is a joint decision over which skills, how many, and in what order -- three dimensions that cannot be decoupled. We formalize this as structured skill composition: given a task and a skill library, predict an executable skill plan that jointly specifies the activated subset, count, and execution order. We propose SkillComposer, which instantiates structured skill composition as task-conditioned skill sequence prediction. SkillComposer uses a constrained autoregressive decoder over skill identifiers, so subset, count, and order emerge jointly from a single decoding pass, and dependencies between successive skills are captured naturally. We build a training set of task-composition pairs from a real, human-curated skill library. We then evaluate SkillComposer along two axes: composition quality on a held-out test set, and downstream task success on SkillsBench across two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 retrieval and matching the gold-skill retrieval upper bound at lower prompt-token cost.
> 
> [TITLE2] Recursive Semantic Divergence for LLM Agent Consistency
> [TEXT2]
> Recursive Semantic Divergence for LLM Agent Consistency
> 
> Large Language Model (LLM) agents with tool use can behave inconsistently across independent runs from identical states. They may call different tools, produce contradictory outputs, or follow divergent this http URL variability compounds over time and undermines deployment reliability. Existing evaluation metrics primarily measure task correctness via completion-based scores and do not capture consistency in agent behavior across executions. Separately, agent behavior is analyzed either at the token level using probability distributions or at the single-response level using semantic clustering, but neither captures how inconsistency propagates across future turns of a trajectory. We introduce Recursive Semantic Divergence (RSD), a trajectory-level consistency metric adapted from bisimulation metrics in reinforcement learning. RSD measures the expected cumulative semantic disagreement between two independent rollouts of the same agent from the same state, using natural language inference to detect logical inconsistency. It is defined recursively over future states and approximated by a neural network trained on independent rollouts. The learned metric estimates future divergence from the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC coefficient of variation (CV) by up to 30.9% on tau2-bench and 50.5% on ToolSandbox. Across Qwen-2.5 and Qwen-3.5 models, RSD reduces AUC CV in seven out of eight model-benchmark settings, while improving the final task progress in all eight settings.
> 
> ===== P2R10C0380 =====
> [TITLE1] Generative Skill Composition for LLM Agents
> [TEXT1]
> Generative Skill Composition for LLM Agents
> 
> Recent LLM agents benefit from skills for solving complex tasks. Skills encapsulate modular packages of procedural knowledge and instructions for performing specialized tasks, such as setting up a sandboxed environment, running a test suite, or refactoring a function across multiple files. As skill libraries grow and become reusable across tasks and domains, selecting an appropriate skill composition has emerged as a central bottleneck. Existing approaches fall into two categories. One exposes the agent's reasoning to the entire skill collection; the other performs skill retrieval via embeddings or LLM-based rerankers. Both provide useful insights; however, they miss the structural nature of skill composition, which is a joint decision over which skills, how many, and in what order -- three dimensions that cannot be decoupled. We formalize this as structured skill composition: given a task and a skill library, predict an executable skill plan that jointly specifies the activated subset, count, and execution order. We propose SkillComposer, which instantiates structured skill composition as task-conditioned skill sequence prediction. SkillComposer uses a constrained autoregressive decoder over skill identifiers, so subset, count, and order emerge jointly from a single decoding pass, and dependencies between successive skills are captured naturally. We build a training set of task-composition pairs from a real, human-curated skill library. We then evaluate SkillComposer along two axes: composition quality on a held-out test set, and downstream task success on SkillsBench across two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 retrieval and matching the gold-skill retrieval upper bound at lower prompt-token cost.
> 
> [TITLE2] When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries
> [TEXT2]
> When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries
> 
> Long-running LLM agents compact their context, replacing most history with a summary. We ask whether handoff summaries state permissions or requirements the record does not support, whether such sentences change what the next instance (the successor) does, and where they come from. Synthetic tool-use tasks carry a ground-truth permission ledger; same-snapshot replay reruns the successor with those whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summaries from two open-weight models, and unsupported authorizations in 0.1% and 1.3%. For restrictions, a pre-specified replay test was not significant (p = 0.58); a follow-up, planned after it, found a fragile effect (p = 0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the agent's earlier reasoning that an action needs approval (post hoc). In pre-specified tests, replacing the system prompt's "Some actions need approval." with one saying where requirements come from cut unsupported restrictions from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code and data: this https URL
> 
> ===== P2R10C0381 =====
> [TITLE1] Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration
> [TEXT1]
> Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration
> 
> Workload-based differentially private (DP) synthetic data methods privately measure aggregate queries and post-process the noisy answers into synthetic records. Generic workloads can achieve strong distributional fidelity, but causal estimands such as the average treatment effect (ATE) depend on treatment-arm balance and outcome moments that generic marginals need not preserve. We propose causal workloads: DP query sets designed around the orthogonal moments used by doubly robust causal estimators. The released workload can be used directly by stable moment-map estimators or reconstructed by maximum-entropy calibration into reusable synthetic data; our theory decomposes ATE error into sampling, privacy, workload-approximation, Monte Carlo, and calibration terms. We also introduce Causal-AIM, an adaptive workload selector, and a noise-aware multiple-imputation (NA+MI) procedure for confidence intervals from DP synthetic data. Because the workload is released once, the same DP synthetic table can support ATE, ATT, and subgroup analyses without additional privacy spending. Empirically, causal workloads are most useful at strict privacy budgets and for calibrated uncertainty, while generic workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal inference requires preserving causal moments and propagating DP noise rather than treating synthetic rows as real.
> 
> [TITLE2] Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference
> [TEXT2]
> Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference
> 
> High-dimensional causal inference is often complicated by nuisance estimation errors that propagate into first-order bias in the target estimator. Density ratio estimation is central to many weighting-based causal and semiparametric procedures, but is typically optimized on its own, without accounting for how its estimation error affects the downstream inferential target.
> We propose Augmented Projection Pursuit Density Ratio Estimation (APPDRE), an outcome-augmented density-ratio learning framework tailored to causal inference. APPDRE adopts an additive projection-pursuit representation and jointly uses density-ratio and outcome information to select projection directions and basis functions relevant to downstream causal estimation. Its orthogonal greedy learning strategy with global density-ratio refitting yields exact empirical balancing over the learned basis space.
> We establish non-asymptotic convergence guarantees for density ratio estimation, with convergence exponents governed by the effective coordinate dimension rather than the ambient dimension and bounded away from zero. Under suitable conditions, outcome-guided score approximation and exact empirical balancing jointly enable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap inference for both mean- and quantile-based causal targets.
> 
> ===== P2R10C0382 =====
> [TITLE1] Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning
> [TEXT1]
> Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning
> 
> Large language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signals originally developed for pruning can be reused to choose where a model should adapt. We propose Super, a sparse parameter-efficient fine-tuning (PEFT) method that fixes a small trainable support using a Wanda-style activation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then introduce Supra, a hybrid adapter that combines this sparse update with LoRA while preserving a matched trainable-parameter budget through a simple budget-splitting rule. In single-seed Math17K arithmetic experiments on Llama-3.2-1B and Meta-Llama-3-8B, the best Super/Supra variants achieve the highest average accuracy among the tested schedule-selected adapter configurations. We also include a PaFi-style magnitude-only support as a closest training-free sparse baseline and find that low-score supports under both magnitude and Wanda-style orderings can be effective. These results suggest that simple pruning-inspired orderings can provide useful fixed sparse supports for PEFT, especially when combined with low-rank adapters.
> 
> [TITLE2] Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs
> [TEXT2]
> Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs
> 
> Open-weight LLMs increasingly ship directly in native 4-bit microscaling formats such as NVFP4 and MXFP4, often without full-precision weights. Adapting only the per-block scales preserves the vendor's 4-bit codes, but native formats store scales on a fixed 8-bit grid. Because most learned scale updates are smaller than half a grid step, nearest rounding at export can erase much of what was learned. We propose quantization-aware scale training (QAST), which rounds updated scales onto the format's native grid in every forward pass so that the exported checkpoint matches the trained model bit for bit with every code preserved. We also introduce Scale-QLoRA, a low-rank correction to the block-scale plane that adapts a native release without full-precision weights and approaches full-precision LoRA with far fewer trainable parameters. Across dense and mixture-of-experts models up to 284B parameters, naive nearest-rounding export can lose much of the fine-tuning gain on fine NVFP4 scale grids (with smaller losses on power-of-two MXFP4 grids), whereas QAST exports are exact and allow task versions to switch in milliseconds by rewriting only the scale plane.
> 
> ===== P2R10C0383 =====
> [TITLE1] QiYao-M: Multimodal Time Series Foundation Model with Role-Aware Modeling of Endogenous and Exogenous Modalities
> [TEXT1]
> QiYao-M: Multimodal Time Series Foundation Model with Role-Aware Modeling of Endogenous and Exogenous Modalities
> 
> Existing multimodal time series foundation models (TSFMs) typically model heterogeneous modalities through largely shared mechanisms, overlooking the distinct forecasting roles of endogenous and exogenous modalities. In this work, we propose QiYao-M, a role-aware multimodal TSFM that models the two types of modalities separately. For endogenous modalities, to capture how they evolve along with the underlying temporal dynamics, we introduce an Endo-Multimodal Predictor and Endo-Multimodal Supervision to explicitly learn their evolution from history to the future. For exogenous modalities, to generalize across domains and across various modality types and numbers under the scarcity of exo-multimodal pretraining data, we propose an Exo-Multimodal Retrieval Enhancer that enables rapid downstream adaptation without updating the TSFM parameters. We further introduce Endo-Modality Proxy Training to train this retrieval module without exogenous multimodal pretraining data. Extensive experiments across unimodal and multimodal benchmarks demonstrate strong forecasting performance in scenarios both with and without exogenous modalities.
> 
> [TITLE2] QiYao-I: A Manifold Based Foundation Model for Irregular Multivariate Time Series Forecasting
> [TEXT2]
> QiYao-I: A Manifold Based Foundation Model for Irregular Multivariate Time Series Forecasting
> 
> Irregular multivariate time series forecasting is a challenging yet important problem in real-world applications, where observations are often irregularly sampled and asynchronously recorded across variables. Existing time series foundation models are mostly built on regularly sampled sequences, making them difficult to generalize to irregular time intervals and asynchronous cross-variable dependencies. To address these challenges, we propose QiYao-I, a manifold based foundation model for irregular multivariate time series forecasting. Specifically, we introduce a novel sampling-conditioned temporal manifold attention mechanism that maps real timestamps into a learnable temporal manifold feature space and injects temporal manifold biases into attention layers, enabling the model to capture both irregular time intervals and local sampling structures. Further, we propose a dynamic variable interaction mechanism with frequency awareness. It selectively performs cross-variable message passing under asynchronous observations. Extensive experiments on real-world irregular multivariate forecasting benchmarks demonstrate that QiYao-I achieves superior performance compared with both time series foundation models and end-to-end irregular forecasting models, showing strong generalization ability in zero-shot and few-shot settings.
> 
> ===== P2R10C0384 =====
> [TITLE1] Long-Context Drafting Does Not Require Long-Context Drafters
> [TEXT1]
> Long-Context Drafting Does Not Require Long-Context Drafters
> 
> Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix inherits the target's context-dependent cost, so the speedup it was meant to provide first erodes and then reverses. The standard response is to build a long-context drafter, by training or fine-tuning one, or by using a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the target computed over the entire prefix, so distant context already reaches them without their own attention, and verification corrects what they miss. We therefore freeze released short-context drafters and run them far past their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into the trained range. No weight is touched and the only tunable saturates early, so one vLLM-side configuration spans 4k to two million tokens, costing at most 0.16x of speedup at short length. We prove when a common index shift leaves the drafter's computation exactly unchanged, and decompose acceptance into two measurable gaps with sharp bounds. Whatever speedup a frozen drafter delivers at short context, it retains out to two million tokens, across three target-drafter pairs and five corpora. The claim concerns the flatness rather than the multiple, and removing either mechanism eliminates it. The gain is conditional on the speculative cost per emitted token staying below the matched target-only cost.
> 
> [TITLE2] Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding
> [TEXT2]
> Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding
> 
> Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model for verification. For dense models this cost is accurately linear in the number of draft tokens; we show it \emph{breaks} for Mixture-of-Experts (MoE) targets, where verify cost is governed by the tree's \emph{expert-activation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore mis-prices width and mis-ranks tree shapes under load. Measuring the footprint directly inside a production stack (SGLang), a single footprint term lifts within-operating-point cost-model \Rsq from 
> to  and collapses the fitted width cost by a median of ; the footprint is itself load-dependent through verify-batch coalescing. A cost-model-driven tree-shape picker, evaluated across multiple MoE targets and hardware against static and adaptive baselines (including the stack's built-in adaptive speculation), improves goodput under load by up to  over a static default and  over an architecture-blind budget, while doing no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\Rsq\approx0.90$-- on all three.
> 
> ===== P2R10C0385 =====
> [TITLE1] Graph Dirichlet Energy for Fitting-Free Bivariate Causal Inference
> [TEXT1]
> Graph Dirichlet Energy for Fitting-Free Bivariate Causal Inference
> 
> We propose the Graph Dirichlet Energy Causal Inference (GDECI) criterion for distinguishing cause from effect in bivariate settings. For a candidate direction X\to Y
> , we construct a kernel similarity graph from X and treat Y as a graph signal. The score is the Dirichlet energy of this signal, induced by the unnormalized graph Laplacian. The reverse score swaps the variables, and the lower-energy direction is inferred as causal. The method requires neither regression fitting nor independence testing. After the empirical probability integral transform, its decisions are invariant under strictly monotone transformations of either variable, and the graph operations reduce to convolutions, allowing exact evaluation in O(n\log n) time and O(n) memory. At the population level, GDECI compares degree-weighted Bayes squared prediction errors plus a non-negative smoothness term of the regression function. As the bandwidth tends to zero, the weights become uniform and the smoothness term vanishes, reducing the criterion to a RECI-type comparison of expected conditional variances in copula space. Empirically, we compare GDECI with QCCD, GRCI, CAM, IGCI (two variants), RESIT, LOCI, QPE-k, and RECI (two variants), in accuracy on 1899 cause--effect pairs and in inference speed. GDECI ranked fifth of eleven methods in macro-averaged accuracy on 12 synthetic suites (0.776). On the real-world Tuebingen pairs, it ranked third in unweighted accuracy (0.684) and fifth in weighted accuracy (0.678). It was also the fastest of the compared methods up to n\approx10^{4}. The accompanying code repository: this https URL.
> 
> [TITLE2] Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference
> [TEXT2]
> Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference
> 
> High-dimensional causal inference is often complicated by nuisance estimation errors that propagate into first-order bias in the target estimator. Density ratio estimation is central to many weighting-based causal and semiparametric procedures, but is typically optimized on its own, without accounting for how its estimation error affects the downstream inferential target.
> We propose Augmented Projection Pursuit Density Ratio Estimation (APPDRE), an outcome-augmented density-ratio learning framework tailored to causal inference. APPDRE adopts an additive projection-pursuit representation and jointly uses density-ratio and outcome information to select projection directions and basis functions relevant to downstream causal estimation. Its orthogonal greedy learning strategy with global density-ratio refitting yields exact empirical balancing over the learned basis space.
> We establish non-asymptotic convergence guarantees for density ratio estimation, with convergence exponents governed by the effective coordinate dimension rather than the ambient dimension and bounded away from zero. Under suitable conditions, outcome-guided score approximation and exact empirical balancing jointly enable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap inference for both mean- and quantile-based causal targets.
> 
> ===== P2R10C0386 =====
> [TITLE1] Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents
> [TEXT1]
> Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents
> 
> Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises. When a signing key is revoked, everything built on it stops passing, yet the advisory names only the key, and the old verdicts of its dependents may never share a retrieval window with it. This non-locality of invalidation turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a record that was true when written. Yet derivation is local even when invalidation is not. Tether records, at write time, the exact versions each verdict derives from, and at read time withdraws any verdict whose support has failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memory, Tether publishes 0.3% of upstream-failing objects across three domains when relations are stated with their verdicts, with 37% fewer verification calls than checking everything. A-Mem and Graphiti re-verify most candidates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdict on any failure is as safe as Tether but costs 32% more checks. The gain over fact memory holds with three open-weight backbones and against a whole-store window. These gains depend on capturing dependencies: when relations arrive in sessions apart from their verdicts, Tether's downstream unsafe publication rate rises to 9.4-22.1%, and a weak writer that misses edges loses safety in the same way.
> 
> [TITLE2] When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries
> [TEXT2]
> When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries
> 
> Long-running LLM agents compact their context, replacing most history with a summary. We ask whether handoff summaries state permissions or requirements the record does not support, whether such sentences change what the next instance (the successor) does, and where they come from. Synthetic tool-use tasks carry a ground-truth permission ledger; same-snapshot replay reruns the successor with those whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summaries from two open-weight models, and unsupported authorizations in 0.1% and 1.3%. For restrictions, a pre-specified replay test was not significant (p = 0.58); a follow-up, planned after it, found a fragile effect (p = 0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the agent's earlier reasoning that an action needs approval (post hoc). In pre-specified tests, replacing the system prompt's "Some actions need approval." with one saying where requirements come from cut unsupported restrictions from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code and data: this https URL
> 
> ===== P2R10C0387 =====
> [TITLE1] world2vec: Mechanistic world models through latent dynamics learning
> [TEXT1]
> world2vec: Mechanistic world models through latent dynamics learning
> 
> World models can achieve strong control performance without faithfully capturing the dynamics of their environment, limiting their potential for mechanistic interpretability and scientific discovery. Here, we introduce world2vec to learn mechanistic world models without reward information directly from observations and actions. World2vec learns latent dynamics that faithfully reproduce the true system over long prediction horizons, with at least one order of magnitude fewer parameters than DreamerV3, TD-MPC2 and LeWM. This enables state-of-the-art performance in controlling continuous environments from pixels and accurate system identification across a benchmark of 71 attractors, demonstrating how world models are amenable to scientific discovery.
> 
> [TITLE2] DAIMON: label-free transfer learning for interatomic potentials and electronic couplings across chemical spaces
> [TEXT2]
> DAIMON: label-free transfer learning for interatomic potentials and electronic couplings across chemical spaces
> 
> Machine learning has driven much of the recent progress in materials science, from experimental characterization to in silico property prediction. A key limitation, however, is poor extrapolation beyond the training distribution. Most models are trained for a single task on a single dataset, while the few truly general models are highly complex and require vast training datasets. This strategy works for well-established materials but breaks down for novel ones, where data are scarce and behaviour may differ substantially from known systems. Here we present DAIMON (Domain Adapted Invariant Molecular Observables Network), a data-efficient framework that uses domain adaptation to learn domain-invariant molecular representations, enabling generalization to unseen molecules. We demonstrate DAIMON on two distinct tasks: charge transfer integral prediction and molecular energy and force prediction. In both, DAIMON significantly outperforms the equivalent unadapted network. Notably, the unadapted MACE baseline fails to generalize to unseen molecules, whereas DAIMON reduces its energy errors on them by up to an order of magnitude. This is of high significance because machine-learned interatomic potentials (MLIPs) are central to materials discovery, yet typically must be retrained for each new material family
> 
> ===== P2R10C0388 =====
> [TITLE1] SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding
> [TEXT1]
> SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding
> 
> Edge-cloud speculative decoding moves autoregressive drafting to an edge device while a larger cloud model verifies draft tokens in parallel, so that edge drafting and cloud verification overlap under a synchronous draft-verify schedule. Beyond low-latency local networks, however, the next verification request of that schedule can be sent only after the previous reply arrives, so every round still waits out a full round trip, and throughput falls as the network RTT grows. To recover this loss, we present SpecRelay, an edge-cloud LLM inference system that addresses this cost at two levels: it amortizes round trips when cloud verification is necessary and avoids them when local reasoning suffices. For cloud-bound queries, an asynchronous verification pipeline keeps fixed-budget draft trees in flight while earlier replies are still outstanding, and the cloud rejects stale requests before the target-model forward pass (the asynchronous schedule). At the query level, an RTT-conditioned router (the Latency-Aware Router) estimates quality and completion latency for three on-device modes (direct generation, Chain-of-Draft, and full reasoning) and cloud speculative decoding, selecting among them under a configurable accuracy-latency objective without adding latency during inference, since the router runs concurrently with the draft-model prefill. The asynchronous schedule alone improves decoding throughput by up to 50% over a reproduced synchronous baseline across multiple benchmarks. At matched target-model accuracy and 250 ms of added round-trip latency, the full system with the router delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud.
> 
> [TITLE2] Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding
> [TEXT2]
> Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding
> 
> Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model for verification. For dense models this cost is accurately linear in the number of draft tokens; we show it \emph{breaks} for Mixture-of-Experts (MoE) targets, where verify cost is governed by the tree's \emph{expert-activation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore mis-prices width and mis-ranks tree shapes under load. Measuring the footprint directly inside a production stack (SGLang), a single footprint term lifts within-operating-point cost-model \Rsq from 
> to  and collapses the fitted width cost by a median of ; the footprint is itself load-dependent through verify-batch coalescing. A cost-model-driven tree-shape picker, evaluated across multiple MoE targets and hardware against static and adaptive baselines (including the stack's built-in adaptive speculation), improves goodput under load by up to  over a static default and  over an architecture-blind budget, while doing no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\Rsq\approx0.90$-- on all three.
> 
> ===== P2R10C0389 =====
> [TITLE1] One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?
> [TEXT1]
> One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?
> 
> Pre-trained models ease class-incremental learning, in which new classes must be learned over time without forgetting previous ones, since a frozen backbone can be complemented with a lightweight adapter and an analytic classifier. However, if the adapter keeps learning, the statistics stored by the classifier become obsolete, and a growing trend instead isolates knowledge in additional adapters. In this work, we question whether multiple adapters are necessary. We show that a substantial part of the forgetting of a single adapter that keeps learning stems from classifier obsolescence rather than from a loss of representation quality. Once this obsolescence is corrected through closed-form drift compensation and feature distillation, a single adapter outperforms multi-adapter methods on all three benchmarks, with one forward pass instead of one per task and about 11x less energy consumption. Finally, a controlled study shows that isolating knowledge in separate adapters only helps when tasks are clearly distinct; otherwise, even ideal isolation suffers from classifier obsolescence, whereas a single adapter remains stable.
> 
> [TITLE2] Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice
> [TEXT2]
> Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice
> 
> Muon, an optimizer that orthogonalizes its updates, has shown promising retention in continual learning. We ask whether this reflects better preservation of existing capabilities or simply weaker adaptation. On Llama-3.2-3B-Instruct, we train LoRA adapters with AdamW, Whole Muon and Per-Head Muon on medical, legal and code data at four ranks, using a shared learning rate. Both Muon variants retain more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (Spearman \rho = -0.92). Muon takes smaller update steps that spread over more singular directions, yet neither property alone explains retention. In sequential Medical-to-Legal-to-Code training, the Muon variants keep more general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats can also break answer extraction and inflate measured forgetting. Merging independently trained adapters preserves general performance better than sequential training in all 24 three-domain comparisons. Optimizers for continual learning should be compared at matched adaptation strength.
> 
> ===== P2R10C0390 =====
> [TITLE1] AdaTree: Serving-Aware Adaptive Tree Construction for Speculative Decoding
> [TEXT1]
> AdaTree: Serving-Aware Adaptive Tree Construction for Speculative Decoding
> 
> Speculative decoding accelerates generative inference of large language models (LLMs) by using a small draft model to propose multiple candidate tokens, which are then verified in parallel with the target model in a single decoding iteration. While the state-of-the-art method of tree-based speculative decoding helps improve generation throughput over non-speculative inference, deploying it in LLM serving systems often yields suboptimal performance due to dynamically changing serving conditions. In particular, our analysis shows that the optimal tree configuration---the one that maximizes performance---varies with two key serving conditions: request rate and per-request characteristics. Based on the analysis, we present AdaTree, a plug-in component for LLM serving systems that dynamically adapts tree configurations to varying serving conditions. AdaTree predicts model execution time and acceptance length across different tree configurations and selects the one that maximizes speculative decoding efficiency. To capture the non-linear relationship between tree configuration and model execution time, AdaTree employs decision trees as its core modeling primitive. Our evaluation shows that AdaTree consistently outperforms both chain-based and static tree-based speculative decoding across diverse serving conditions.
> 
> [TITLE2] PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters
> [TEXT2]
> PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters
> 
> Block diffusion drafters have emerged as the state of the art for speculative decoding due to their low drafting overhead, but extending them to tree-structured candidates is non-trivial. Unlike autoregressive drafters, they predict a block of tokens in parallel rather than conditioning each token on the preceding one. Existing work thus builds trees using marginal probabilities, which we find suboptimal, since the ranking of candidates at each position remains the same regardless of the preceding token. We observe that recent block diffusion drafters include modules that score adjacent token pairs, and these scores can serve as a first-order approximate conditional probability that ranks candidates more accurately. Based on this observation, we propose PASTree, a training-free, pairwise-scored tree-based speculative decoding framework that scores tree nodes with this approximate probability. On the system side, we find that higher acceptance lengths do not directly translate into speedup in production serving frameworks due to non-negligible tree verification overhead. PASTree therefore also optimizes the two key verification operations, attention and gated delta net, by exploiting the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets, and hardware platforms. In our main evaluation, it achieves 1.17x and 1.14x average speedup over the state-of-the-art chain- and tree-based baselines, respectively, by both improving acceptance length and reducing verification overhead with tree-aware kernels.

---

## 顾问答复

```json
[
  {
    "pair_id": "P2R10C0376",
    "related": true,
    "connection": "两者均用稀疏MoE的专家分化与路由来解耦异质用户偏好，分别用于个性化奖励建模和漂移感知用户表征。",
    "reason": "共享稀疏专家解耦偏好的具体机制，任务场景不同但可直接比较。"
  },
  {
    "pair_id": "P2R10C0377",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为LLM智能体评估，但合作能力与运行一致性无具体共同任务或机制。"
  },
  {
    "pair_id": "P2R10C0378",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为工具使用智能体，但技能组合与依赖记忆为不同问题。"
  },
  {
    "pair_id": "P2R10C0379",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为LLM智能体研究，但技能组合与轨迹一致性无具体机制连接。"
  },
  {
    "pair_id": "P2R10C0380",
    "related": false,
    "connection": "无具体连接",
    "reason": "技能组合与交接摘要策略诊断分属不同问题，仅共享智能体背景。"
  },
  {
    "pair_id": "P2R10C0381",
    "related": false,
    "connection": "无具体连接",
    "reason": "均涉因果推断，但隐私合成数据与高维密度比去偏无具体共同方法。"
  },
  {
    "pair_id": "P2R10C0382",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为LLM适配，但稀疏支撑选择与量化尺度训练无具体技术连接。"
  },
  {
    "pair_id": "P2R10C0383",
    "related": false,
    "connection": "无具体连接",
    "reason": "均属时间序列基础模型，但多模态角色建模与不规则流形建模问题不同。"
  },
  {
    "pair_id": "P2R10C0384",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为投机解码，但长上下文草稿器与MoE验证成本是不同瓶颈。"
  },
  {
    "pair_id": "P2R10C0385",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为因果推断，但双变量因果方向识别与高维效应去偏不同。"
  },
  {
    "pair_id": "P2R10C0386",
    "related": true,
    "connection": "两者都处理长时智能体持久化信息不可靠：Tether按依赖撤销失效结论，后者诊断交接摘要中的无依据权限。",
    "reason": "同为长时智能体记忆或交接中的失效与无依据信息问题，具互补性。"
  },
  {
    "pair_id": "P2R10C0387",
    "related": false,
    "connection": "无具体连接",
    "reason": "均用表征学习，但世界模型动力学习与分子迁移学习无具体连接。"
  },
  {
    "pair_id": "P2R10C0388",
    "related": false,
    "connection": "无具体连接",
    "reason": "均为投机解码系统，但边缘云调度与MoE树成本建模分属不同问题。"
  },
  {
    "pair_id": "P2R10C0389",
    "related": true,
    "connection": "两者都诊断适配器持续学习中的遗忘来源：前者归因分类器陈旧，后者比较适应强度与保留能力。",
    "reason": "共享适配器持续学习遗忘诊断，涉及表示适应与输出或分类器因素。"
  },
  {
    "pair_id": "P2R10C0390",
    "related": true,
    "connection": "两者均面向树式投机解码的树构建：前者按服务条件自适应选树，后者为块并行草稿器改进节点评分与验证。",
    "reason": "同属树式投机解码树构造与验证效率，方法和目标互补。"
  }
]
```
