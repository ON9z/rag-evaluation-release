# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R31C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R31C009",
>   "文本1": "Auditing Prosodic Faithfulness in Audio-LLM Speech Emotion Explanations\n\nAudio Large Language Models (Audio-LLMs) increasingly explain their speech-emotion predictions by citing vocal delivery such as tone or pitch. A fluent prosodic rationale, however, does not guarantee that prosody drove the prediction. We find that, in the models we audit, hearing emotional delivery, responding when its pitch and energy are flattened, and reporting it are different things. Our matched audit compares text-only input, original audio, prosody-preserving resynthesis, and pitch- and energy-flattened resynthesis, with controls for resynthesis artifacts and label order. First, apparent reliance depends on these controls. Without them, all five main-audit models measured on CREMA-D appear to rely on pitch and energy. With them, only Kimi-Audio shows a reliable effect on both IEMOCAP and CREMA-D. Second, recognizing emotion in the voice does not imply responding to its pitch and energy. The Qwen models reach 0.78-0.92 same-text accuracy on RAVDESS yet barely respond to flattening. Third, explanations and measured sensitivity diverge in both directions. On 32-47% of utterances, the Qwen models cite vocal delivery where flattening barely changes their answer, while Kimi-Audio responds to flattening yet cites the voice in 3% of its explanations. Qwen2-Audio even cites intonation for audio whose pitch is flat. Across models, including three newer ones, citing the voice does not track the effect of flattening. These findings concern sensitivity to a pitch-and-energy intervention, not every prosodic cue. Explanations are claims to verify against matched interventions, not a record of the cues a model used.",
>   "文本2": "Improving Audio Grounding in Referring Audio-Visual Segmentation via Counterfactual Audio-Text Intervention\n\nReferring Audio-Visual Segmentation (Ref-AVS) aims to segment object described by natural-language expressions in audio-visual scenes. A central challenge is audio grounding: even when expressions require acoustic evidence (e.g., the loudest sounding object), models may ignore audio by simply exploiting spurious visual-text correlations. To mitigate shortcut learning in Ref-AVS, we propose CATI, a data-centric counterfactual augmentation pipeline that re-pairs acoustic states with matched expressions via Counterfactual Audio-Text Intervention with three functional stages: isolating sound sources, intervening on acoustic attributes (e.g., volume), and recombining them with matched expressions to form counterfactual training samples. This process is designed to reduce reliance on spurious visual-text shortcuts by generating intervention-inspired training samples. To learn from the intervened data without sacrificing performance on standard tasks, we propose MISA, an audio-video MLLM-based segmentation framework. MISA aligns acoustic representations with language instructions, ensuring sensitivity to subtle acoustic cues in counterfactual scenarios while preserving robust multimodal behavior. To diagnose modality reliance, we introduce C-Ref-AVSBench, which splits test expressions into Audio-Centric, AV-Grounded, and Visual-Centric subsets. Experiments show that CATI and MISA consistently improve Audio-Centric performance, indicating more reliable use of the audio modality. Because a counterfactual pair requires several concurrent separable sources, the gains concentrate in the categories where such scenes are common, without degrading the other subsets. Project page: https://kyoyachuan.github.io/CATI/.",
>   "query": "Audio-LLM的匹配重合成审计与Ref-AVS中的CATI反事实增强在诊断声学模态依赖的实验设计上有何不同？",
>   "answer": "匹配重合成审计并列比较纯文本、原始音频、保留韵律的重合成和压平音高与能量的重合成，并控制重合成伪影和标签顺序，以区分模型的口头解释与对声学干预的敏感性；CATI则隔离声源、干预音量等声学属性，再与匹配表达重组为反事实训练样本，配合MISA对齐声学表征与语言指令，并用C-Ref-AVSBench的Audio-Centric等子集诊断模态依赖。因此前者侧重以匹配干预核验解释，后者侧重以反事实数据和分项基准减少视觉—文本捷径。",
>   "quote1": "prosody-preserving resynthesis, and pitch- and energy-flattened resynthesis",
>   "quote2": "isolating sound sources, intervening on acoustic attributes (e.g., volume)"
>  },
>  {
>   "pid": "P2R31C012",
>   "文本1": "Don't Wear Too Many Hats: Capability Modularization for Multi-Document Analytical Question Answering\n\nMulti-document analytical question answering (MDocAQA) requires coordination among different information processing capabilities over evidence distributed across files. In existing methods, individual agent typically needs to perform operations across multiple capabilities. Since single agent often struggles to sustain effective reasoning and reflection throughout long-horizon workflows that require coordinating diverse capabilities, its performance tends to be poor. To address this issue, we propose an MDocAQA framework called Sensemaker. Inspired by the model of expert sensemaking, which represents information analysis as an iterative process containing distinct information processing activities, Sensemaker organizes MDocAQA into three layers (i.e., task layer, capability layer, and tool layer) and explicitly defines five modules responsible for different information processing capabilities in the capability layer. During task execution, the task-layer agent dynamically coordinates these modules, each instantiated as a specialized agent equipped with dedicated tools. This explicit capability modularization reduces the workload on individual agent and makes its intermediate states easier to inspect. Extensive experimental results on various benchmarks show that Sensemaker outperforms representative MDocAQA methods, with up to a 29.71% relative improvement in average answer score over the strongest baseline method.",
>   "文本2": "Emergent Computational Compatibility between Large Language Models\n\nPlato's Key demonstrates that factual representations can transfer between independently trained large language models (LLMs) through one scaled rotation, and TransLatent shows that grafted models retain predictive capabilities. While these establish representational compatibility, they don't show computational compatibility, because successful predictions alone are blind to each model's contribution. Even under poor transfer or nearly incompatible preprocessing, simple predictions can succeed if a donor precomputes the answer before handoff or a recipient scavenges clues from the donor embeddings. Proving computational compatibility therefore requires showing that both LLMs contribute significantly, rather than one dominant model masking a weak transfer. We test this by grafting LLMs with a frozen affine transformation on unseen problems neither can solve alone. Across 20 pairings of 5 model families, we taught donors a number code via state matching (0.21% with output-only training) and recipients invented math operators. Together, they averaged 49.5% on unseen two-step problems, showing that both contributed distinct, task-essential computations in one forward pass. This result shows that the donor contributed meaningful preprocessing before the handoff, and the recipient interpreted enough of it to continue the problem midway and add its own contribution. Relaxing Plato's Key's scaled rotation (12.6%) to a full affine map fitted by weighted ridge regression (49.5%) sharply improved accuracy, showing that whole-prompt transfer benefits from greater alignment flexibility. Moreover, explicit state supervision proved unnecessary: training donors purely on prediction error through frozen partners with conflicting operator rules still achieved compatibility. This shows that independently trained LLMs can develop compatible computational structures.",
>   "query": "Sensemaker的层级能力模块化与经冻结仿射变换嫁接的LLM供体和受体在任务分工结构上有什么不同？",
>   "answer": "Sensemaker把MDocAQA分为任务层、能力层和工具层，由任务层智能体动态协调五个能力模块，每个模块实例化为配备专用工具的专门智能体；经冻结仿射变换嫁接的LLM则让供体先完成有意义的预处理，由受体接续问题并加入自身贡献，二者在单次前向中承担不同且任务必需的计算。前者体现为显式、可检查的层级化模块协调，后者体现为供体与受体在融合模型内部的计算接续。",
>   "quote1": "the task-layer agent dynamically coordinates these modules",
>   "quote2": "both contributed distinct, task-essential computations in one forward pass"
>  },
>  {
>   "pid": "P2R31C013",
>   "文本1": "GridOPA: A Large Language Model Agent for Cyber-Physical Power System Operations\n\nThe rising penetration of converter-interfaced renewables and deepening cyber-physical coupling make power system operations increasingly complex and costly. Recent advances in large language models (LLMs) offer promising opportunities to automate these operational workflows. However, existing LLM tools mainly act as passive generators or translators of static and predefined models, rather than enabling LLMs to actively and autonomously operate power grids. In this paper, we develop PyCPSim, an open-source cyber-physical power system simulation platform that couples continuous electromagnetic-transient dynamics with a three-layer asynchronous information layer for multirate co-simulation. Building on PyCPSim, we propose GridOPA, an LLM agent for autonomous cyber-physical power system operations. Given an engineer's objectives, constraints, and permitted actions, GridOPA constructs or selects a study case, autonomously explores candidate electrical and control modifications in simulation, and verifies whether power-flow, modal-damping, and time-domain stability requirements are satisfied. Benchmarks against MATLAB/Simulink confirm the physical-layer accuracy of PyCPSim, while a hybrid islanded case verifies its closed-loop station secondary control. On a 21-task benchmark across five LLM kernels, GridOPA with Qwen3.8-27B passes 60 of 63 trials over three rounds, compared with 47 for Claude Code under the same model and tools, while cutting per-round LLM calls and input tokens by over 98%. Ablation studies further confirm the effectiveness of its core mechanisms.",
>   "文本2": "A-GRC: Active Geometric Risk Control for GUI Agent Grounding\n\nMultimodal intelligence is shifting from passive perception toward autonomous control of live software interfaces, where graphical user interface (GUI) grounding serves as a safety-critical execution layer. However, frozen Vision-Language Models (VLMs) remain prone to silent localization failures on dense interfaces, while existing training-free scaling methods prioritize acquiring magnified views without verifying local visual evidence. We propose Active Geometric Risk Control (A-GRC), a training-free, calibration-free black-box framework for trustworthy, budget-aware GUI grounding. A-GRC turns complementary spatial-equivariance cropping and counterfactual local erasure into active visual evidence verification probes that expose erroneous priors as measurable geometric violations, aggregated via a non-compensatory Noisy-OR risk score to drive a single-parameter global Lagrangian controller. Across 3,388 ScreenSpot-Pro and MMBench-GUI L2-Advanced instances with Qwen3.5-9B, A-GRC raises ScreenSpot-Pro accuracy by 9.55 pp over Direct, achieves 71.81% pooled accuracy versus 71.55% for BAMI, and cuts visual-token usage by 42.4% and 45.4% on the two benchmarks. Zero-tuning transfer to DeepSeek-V4.1-Flash further improves ScreenSpot-Pro accuracy by 23.66 pp with comparable accuracy to BAMI (57.75% vs. 58.25%, p = 0.580) using 42.3% fewer visual API calls, confirming robust cross-backbone evidence verification.",
>   "query": "GridOPA与A-GRC各自要核验的关键问题有什么不同？",
>   "answer": "GridOPA在探索候选电气与控制修改后，核验潮流、模态阻尼和时域稳定等电力系统运行要求是否满足；A-GRC则通过主动视觉证据探针暴露错误先验，并将其转化为可测量的几何违背，以识别冻结视觉语言模型的静默定位失效。两者分别针对运行稳定约束和视觉定位证据可靠性。",
>   "quote1": "verifies whether power-flow, modal-damping, and time-domain stability requirements",
>   "quote2": "expose erroneous priors as measurable geometric violations"
>  },
>  {
>   "pid": "P2R31C016",
>   "文本1": "Read Grouping and the Capacity of DNA Storage Channels\n\nWe study how read grouping affects the capacity of DNA storage channels. The pooled decoder observes an unordered multiset of reads. The grouped decoder also knows which reads come from the same strand. Neither decoder knows the strand indices. We first consider a discrete memoryless read channel with independent and identically distributed read counts of finite mean. We determine the grouped and pooled capacities as the number of strands $M$ and the strand length $L$ tend to infinity with $(\\log_2 M)/L\\to r<\\infty$. For a fixed input distribution, we bound the contribution of each read count to the pooled rate in two ways. A random coding argument shows that joint decoding without prior clustering achieves the expected minimum of the two bounds. Maximizing this expectation over the input distribution gives the pooled capacity. Grouping can strictly increase capacity even when both capacities are positive. Let $c_j$ denote the capacity with $j$ conditionally independent reads per input symbol. If $c_j>c_1$ for some $j$ that occurs with positive probability, the grouping gain is positive on a single open interval. Its unique maximum occurs at $r=c_1$, where the pooled capacity vanishes. If no such $j$ exists, the capacities coincide for all $r$. We extend the capacity formulas to channels with synchronization errors. At equal mean coverage, independent Poisson sampling and a fixed number of uniform draws with replacement give the same capacity. We identify the rate intervals on which fixing the total strictly increases the optimal error exponent below capacity and the optimal correct-decoding exponent~above~capacity.",
>   "文本2": "Beezy: A Hybrid DNA Storage Architecture for Strand Order Recovery\n\nDNA offers high information density and stability, but synthesis length limits require dividing files into short strands. Therefore, recovering block positions from unordered reads commonly requires indices whose length increases with storage scale, reducing space for data. Here we present Beezy, a hybrid DNA storage architecture that uses payload sequence features and short headers to recover strand order, while storing the complete position mapping digitally so that headers need not grow with storage scale. In simulations without error correction or sequence errors, Beezy correctly positions all remaining strands after 80\\% strand loss. With error correction, it completely recovers an image file at $11\\times$ depth under 10\\% total insertion, deletion and substitution errors in simulations and at $7\\times$ sequencing depth in vitro. Calculations show that, for a 48~nt strand budget, storing 1~PB requires 45.45\\% fewer nucleotides than explicit indexing, excluding primers and error correction redundancy.",
>   "query": "DNA 存储中的按链分组解码器所掌握的信息与 Beezy 恢复链顺序所依赖的信息有何不同？",
>   "answer": "按链分组的解码器额外获知哪些读段来自同一条链，但不知道各链的索引；Beezy 则利用负载序列特征和短头恢复链顺序，并把完整位置映射数字化保存，使短头不必随存储规模增长。前者依赖读段的分组归属，后者依赖序列特征、短头与数字位置映射。",
>   "quote1": "The grouped decoder also knows which reads come from the same strand",
>   "quote2": "uses payload sequence features and short headers to recover strand order"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R31C009",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一自然问句，需综合两篇论文的实验设计作答；未直接泄漏答案或引文；两篇均在音频干预与声学模态依赖诊断上具有可比性；两条引文逐字来自对应文本并支撑答案要点。"
  },
  {
    "pid": "P2R31C012",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一自然问句，回答必须结合两篇论文的任务分工结构；查询未泄漏层级、模块或供受体计算等答案细节；两篇分别提供模块化分工和嫁接模型分工，具有真实可比关系；引文均逐字出现并支撑答案。"
  },
  {
    "pid": "P2R31C013",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一自然问句，需分别依据两篇论文说明核验重点；未泄漏潮流稳定或几何违背等具体答案；两篇系统均涉及自主任务中的核验问题，比较关系成立；两条引文逐字来自相应文本并直接支撑回答。"
  },
  {
    "pid": "P2R31C016",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一自然问句，需两篇论文说明两种链信息处理方式；未泄漏读段按链归属、短头或数字映射等具体答案；两篇均讨论DNA存储中的链顺序与分组信息，具有明确可比性；引文逐字来自对应文本并支撑答案。"
  }
]
