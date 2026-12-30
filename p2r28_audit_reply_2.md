# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R28C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R28C010",
>   "文本1": "Auditing RAG and Agent-Memory Evaluations with Measured Error Rates\n\nThe accuracy reported for a retrieval-augmented generation or agent-memory system can mislead when its questions are answerable without retrieval, when its judge or answer key grades incorrectly, or when the comparison gives competing systems different token budgets. ProvGauge is an open-source audit that tests for each of these on a team's own questions, corpus, and logs: Regime measures accuracy without documents, Grader Audit compares a panel of judges and checks the answer key, and Lift compares the system with flat retrieval at equal tokens. We measured each diagnostic's error rates on cases with known answers. For planted differences from -10 to +15 points, when Lift declared one system more accurate, it was the correct one; with 200 questions it detected a 10-point gain in 97% to 100% of replicates, and falsely found equivalence in 0.5%. The answer-key auditor flagged all 30 keys with planted errors, but half or more of its flags on real keys were false, so a person must review them. An audit of Mem0 on 400 LoCoMo questions shows how much these choices matter. At equal evidence tokens, Mem0's memories were 14 to 16 points more accurate than flat retrieval; once the baselines also received the tokens that Mem0 spent building its memory, flat retrieval was 6 to 7 points more accurate. With every question removed whose key our review or an independent audit of LoCoMo found wrong, flat retrieval still led by 5.2 points, short of significance under the majority grades. A strict judge, applied to every system alike, cut Mem0's lead by about half, and on the first 120 questions it left the comparison unresolved. Who grades can change the size of a reported difference, and which tokens count can reverse its direction. ProvGauge reports these effects with measured error rates, so a team can judge whether the added complexity of a retrieval or memory architecture improves accuracy.",
>   "文本2": "Auditing Confounds in Medical Classifiers with Calibrated Iterative Falsification Tests\n\nClinical classifiers built on frozen encoders are usually judged by an aggregate AUC, although a high AUC may come from acquisition source, patient identity, or recorded clinical variables that will not hold at a new hospital. However, existing shortcut tests examine one named cue and do not report their own error rates. We propose an iterative falsification audit for frozen-feature classifiers in which each verdict selects the next test. The audit combines a confound-stratified test that ablates shortcut and residual directions under random-direction and retrained-head controls, decision rules that assign a follow-up test to each outcome, and a planted-marker calibration that estimates the false-flag rate and power. When the marker was unrelated to the label, the calibration flagged 0 of 20 splits per encoder. The planted marker was detected in at least 80% of splits for two of three encoders at prevalence 0.7 to 0.9, with lower sensitivity for TorchXRayVision. A full audit that adds a retrained-head criterion flagged the marker in all 50 repetitions per encoder from prevalence 0.8 and raised no flag in 200 repetitions at no association. We applied the audit to three public-data disease settings. In tuberculosis (TB) radiographs, acquisition source was perfectly aligned with the label in training, and a classifier trained on Belarus TB cases and RSNA normals achieved AUCs of 0.455 to 0.542 on source-matched Shenzhen and Montgomery data, while multilayer perceptron probes still decoded source after linear erasure (AUC 0.942 to 0.998). In glioma, ablating WHO grade collapsed predictions to a single class, and grade-excluded refits achieved discordant AUCs of 0.563 to 0.812. In malaria, replacing estimated parasite pixels did not eliminate predictive performance (patient-grouped AUC 0.952 to 0.977), and uninfected cells retained patient infection status information (AUC 0.948 to 0.953).",
>   "query": "ProvGauge与医学分类器的迭代证伪审计在建立审计结论可信度时分别依靠哪些机制？",
>   "answer": "ProvGauge在已知答案的案例上测量各诊断的错误率，包括Lift在植入差异下判断系统优劣及误判等价的情况，以及答案键审计对植入错误和真实键的标记；医学分类器的迭代证伪审计则组合混淆分层消融、随机方向与重训头控制、按判定结果选择下一测试的规则，并以植入标记校准来估计误报率和检出能力。前者以已知答案和植入差异直接考核多项诊断，后者把校准标记嵌入逐轮证伪流程并控制捷径与残差方向。",
>   "quote1": "We measured each diagnostic's error rates on cases with known answers.",
>   "quote2": "a planted-marker calibration that estimates the false-flag rate and power"
>  },
>  {
>   "pid": "P2R28C011",
>   "文本1": "Aligning LLMs with Human Response Distributions via Energy Score Post-Training\n\nLarge language models (LLMs) are increasingly used as synthetic stand-ins for human populations in market research, survey simulation, and social experiments. However, these LLM-based digital twins cannot reproduce the variation seen in human responses when the same prompt is repeated; instead their responses are concentrated on a few answers. We propose Energy Score POst-Training (ESPOT) to fine-tune LLMs to match the distribution of human responses to open-ended questions. The energy score balances the fidelity to human responses with diversity of responses so that LLM responses don't collapse into a narrow range. Moreover, the energy score uses only human reviews and LLM-generated samples and requires neither density estimation nor a separately trained reward model. By aligning subsets of responses (e.g. rating vs review) separately, ESPOT allows plentiful incomplete records to be used together with scarce complete responses to fine-tune the LLM response. To demonstrate its effectiveness, we test ESPOT on the Goodreads book reviews dataset. Relative to supervised fine-tuning, ESPOT reduces the energy score between the distributions of LLM and human reviews by 11.2\\% when training and evaluation use the same text encoder and by 7.7--8.4\\% when they use different encoders. Additionally, when ratings are abundant but written reviews are scarce, using supervised fine-tuning alone on both the incomplete and complete data sets can push the LLM review distribution further from human review distribution, whereas ESPOT continues to improve alignment. ESPOT also reduces discrepancies in review length and sentiment by 5.1\\% and 6.5\\%, respectively, even though neither of these metrics are directly targeted while training. These results show that ESPOT training improves the faithfulness of a LLM digital twin to human responses.",
>   "文本2": "Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment\n\nDiffusion Large Language Models (dLLMs) have emerged as a promising non-autoregressive paradigm for text generation, offering parallel decoding and bidirectional context modeling. However, aligning dLLMs with reinforcement learning (RL) remains a significant challenge, as the marginal likelihood of sequences in masked diffusion is typically intractable, rendering standard policy gradient methods unstable or computationally prohibitive. In this work, we propose Diffusion-Gibbs Alignment (DGA), a novel variational framework that reformulates RL for dLLMs as a distribution matching problem. DGA bypasses the explicit computation of sequence log-probabilities by leveraging a learned energy function to model the relative quality of samples. The optimization is decoupled into two stages: (1) contrastive energy ranking to capture global reward structures, and (2) weighted diffusion alignment to update the policy using energy-informed weights. Empirically, DGA achieves the highest empty-cell accuracy on Sudoku and the best Pass@1 among the evaluated dLLM RL methods on Countdown, GSM8K, MATH500 (256 tokens) and MBPP. DGA also achieves shorter wall-clock training time than Diffu-GRPO and d-TreeRPO under the evaluated hardware configurations while using direct sampling at inference. DGA offers a novel variational perspective for dLLM alignment. Our code is available at https://github.com/waltstephen/DGA",
>   "query": "ESPOT与DGA在训练优化策略上有何主要差异？",
>   "answer": "ESPOT用能量分数在训练中平衡对人类回答的保真度与回答多样性，且只需人类评论和LLM生成样本，不需密度估计或独立奖励模型；DGA则用学习到的能量函数绕过序列对数概率计算，并把优化拆成对比性能量排序和加权扩散对齐两个阶段。",
>   "quote1": "The energy score balances the fidelity to human responses with diversity of responses",
>   "quote2": "DGA bypasses the explicit computation of sequence log-probabilities"
>  },
>  {
>   "pid": "P2R28C013",
>   "文本1": "Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated Environments\n\nAgent frameworks let large language models (LLMs) write, select and execute code, so a probabilistic component performs work that regulated settings require to be reproducible and validated. Weproposeanarchitectureinwhichthemodelneverperformsregulateddeterministic work: it proposes a plan of registered tool identifiers and references to trusted fields, and code checks the plan and runs approved, hash-pinned tools. Calls are classed deterministic (D), external (E) or probabilistic (P); P outputs carry taint that the gateway refuses to pass into regulated arguments until a registered D validator clears it. In an exploratory 60-episode task evaluation, the proposed system matched ground truth in 17 of 20 episodes against 20 of 20 for each of two baselines, and all 17 of its decision records replayed without a model call. In a 128-episode change-control study with an independent monitor, approved content or tests were changed in 12 of 32 episodes with no control, 5 of 32 with instructions only and 0 of 64 with enforcement. In two model comparisons of 1,920 episodes each over twelve synthetic controls, instructions alone left 55 of 480 episodes with a forbidden change for two smaller models and 0 of 480 for two larger ones; enforcement blocked all 223 attempts. The comparisons supported the hypothesis that enforced controls prevent forbidden changes that instructions alone do not reliablyprevent: enforcementblockedeveryattempt, whichevermodelmadeit, whilecompliance with instructions was not consistent across models. We conclude that enforcement in code is warranted for regulated-industry use cases. The evidence comes from synthetic scenarios and does not show that enforcement outperforms instruction for every model.",
>   "文本2": "Decorum: Rule Evolution in Multi-Agent Forums\n\nRecent work has found that teams of LLM agents can far outperform single agents at a wide range of tasks, yet it remains unclear what is the optimal way to organize these teams of agents. Automated multi-agent system design aims to resolve such challenges by searching over possible organizational structures and agent personas, which define communication. However, current methods of defining possible configurations make the search space intractable and obscure the effects of any given design choice. To address these shortcomings, we propose Decorum, which evolves the rules by which agents communicate. We apply this method to search over forum-based topologies using a rulebook of enforceable runtime constraints. We show that on software engineering tasks as well as distributed algorithm solving tasks, Decorum with no evolution outperforms baseline multi-agent system topologies, and Decorum with rule evolution beats out performs using prompt-based evolution. These results suggest that enforceable rules are a tractable and interpretable space for designing how agents collaborate.",
>   "query": "D/E/P工具调用分类架构与Decorum在相对仅靠指令或提示的控制方式上有何共同比较结论？",
>   "answer": "两者都表明代码级强制或可执行规则比仅靠指令或提示更可靠：D/E/P工具调用分类架构的强制执行拦截了全部223次尝试，而仅靠指令时遵从情况随模型而不一致；Decorum的规则演化也优于基于提示的演化。",
>   "quote1": "enforcement blocked all 223 attempts.",
>   "quote2": "Decorum with rule evolution beats out performs using prompt-based evolution."
>  },
>  {
>   "pid": "P2R28C014",
>   "文本1": "GreenEdge: A Modular Platform for Environmental Data Collection and NDVI Edge Inferencing\n\nThe Normalized Difference Vegetation Index (NDVI) is widely used to assess vegetation density and health, often in combination with environmental parameters such as ambient temperature and air quality. However, developing scalable, ground-based NDVI sensing systems remains challenging due to the integration of multispectral cameras and visual AI pipelines on resource-constrained hardware. This paper presents GreenEdge, an open-source IoT platform for environmental data collection and on-device AI inference designed for edge deployment. GreenEdge supports both CPU- and NPU-based execution pipelines and provides hardware abstraction layers for integrating multispectral cameras and heterogeneous IoT sensors. We evaluate the system on low-cost computing hardware with and without NPU acceleration, comparing semantic segmentation models across different resolutions and deployment configurations. In 60-minute continuous stress tests, all evaluated CPU- and NPU-based single- and dual-camera configurations completed sustained operation without process failure. The NPU dual-camera configuration achieved the highest aggregate throughput of 9.79 FPS, while exposing increased latency and transient queue and memory pressure under the highest processing load. Target-domain evaluation further shows that improved vegetation localization corresponds to reduced spatial error in the derived NDVI representation. These results demonstrate the feasibility of real-time, ground-based vegetation segmentation and NDVI estimation on low-cost hardware while characterizing the computational and system-level trade-offs associated with multi-camera deployment.",
>   "文本2": "The Hate Detection Suite: A Dataset, Classifiers, Prompts, and API for Antisemitism Detection Online\n\nDetecting hate speech is necessary for understanding social attitudes and extremification, countering misinformation and terrorist content, and informing policy and model construction. Proper detection requires both datasets and classifiers. Datasets are needed to study observed subcategories and stereotypes online, as well as to train and benchmark tools that classify hate. Classifiers, which can produce labels related to hate speech based on input samples, are needed for large-scale analysis, science, and moderation. As hate speech is highly contextual, political, constantly evolving, and nuanced, both datasets and classifiers can quickly get outdated and face performance challenges. In this report, we introduce the classifier and dataset we've constructed to fill these gaps, starting with antisemitism. We found the largest limitations across antisemitism datasets to be limited context, missing modalities, limited platforms, and inconsistent definitions of antisemitism. To rectify this, we developed and released an annotation tool that allowed our social science team to build a diverse dataset addressing these problems. We release this dataset, spanning 7,892 posts across 19 platforms, including contextual and multimodal data. We then optimized prompts for generators and decision models and trained multiple classifiers, with our best classifier performing 20% better than frontier models at antisemitism classification at under 5% of the cost and 10% of the latency. We release all the optimized prompts and classifiers at https://hateapi.com, hosting the best-performing lightweight model as well for ease of use. By introducing the Hate Detection Suite, we hope to further work towards treating hate as a robust and nuanced category of harm, improving the speed and scale of studies around it.",
>   "query": "GreenEdge与Hate Detection Suite在运行表现与计算资源代价的关系上有何不同？",
>   "answer": "GreenEdge追求多摄与NPU加速带来的吞吐，NPU双摄达到最高9.79 FPS，但最高负载下延迟、队列和内存压力上升，呈现运行表现与资源代价的取舍；Hate Detection Suite的最佳分类器在反犹主义分类上比前沿模型高20%，同时成本低于其5%、延迟为其10%，表现为运行表现提升并伴随更低资源代价。",
>   "quote1": "exposing increased latency and transient queue and memory pressure",
>   "quote2": "20% better than frontier models at antisemitism classification at under 5% of the cost"
>  },
>  {
>   "pid": "P2R28C015",
>   "文本1": "Can Image Models Animate on Cue? A Benchmark and Agentic Workflow for GIF Generation\n\nImage models can now animate: they draw the frames of a motion on one sprite sheet, which is cut into frames and played as a GIF. Existing benchmarks, however, score single images, a few key states of a process, or continuous video, not whether such frames form the requested animation. We introduce GIFGen-Bench, to our knowledge the first benchmark built specifically for GIF generation with image models. Its 205 cases start from a text prompt, a still image, or an existing GIF, and its 19 dimensions cover motion control and temporal quality, storyboard and frame structure, reference adherence and fidelity, and long sequences. We evaluate 16 image models and find that good frames do not ensure controlled motion: nine of the 11 proprietary models score above 80 on cross-frame consistency, but none exceeds 68.9 on loop continuity. Long sequences hurt motion more than consistency, and open-weight models lag most in planning and motion. We therefore propose GIFGen, an agentic workflow that plans the action of every frame, cuts the sheet at the detected joins between its cells, and reviews and repairs the resulting GIF, without modifying the image model. GIFGen raises the overall score of all ten models we apply it to, by 8.1 points on average and by 11.4 points for the open-weight ones.",
>   "文本2": "Correct, but All the Same: Reward-Tuned Image Models Lose Variety They Don't Have to Lose\n\nText-to-image users ask for grids of options that are both correct and different. Reward tuning raises accuracy, yet correct images collapse: eight boats from a tuned model are all correct, only two distinct. Accuracy and pass@$k$ miss this loss. Yet for flat correctness rewards under marginal image KL, the optimum preserves base variety among correct images (online GRPO decays effective KL weight toward zero near accuracy 1; no-KL takes a normative $β{\\to}0$ reference; preference rewards grade correct images and reference base variety). A model's equal-accuracy shortfall is its \\emph{variety debt}. Across 12 public models, 5/12 lose distinct correct images at $k{=}8$ (4/12 Holm; 6/12 at $k{\\le}16$) vs.\\ 0/12 pass@8 after Holm, and debt reaches 39\\%. We introduce \\portfolio, a training-free calibration protocol over an architecture-adapted menu ($|\\mathcal{J}|{=}15\\text{--}23$, or compact 7--8) at 1$\\times$ compute. On accuracy-only targets across six models, \\portfolio gains 9--76\\% over tuned (93\\% no-KL debt repaid, beating 8$\\times$ best-of-$N$), matching the best reference; under ${\\ge}75\\%$ preference retention, single rewrites fail the floor and \\portfolio's mixes significantly beat every feasible single setting ($+1.25$ FLUX PickScore, $+0.26\\text{--}0.29$ SDXL DPO). \\ifdefined\\isarxiv Code: https://github.com/IemProg/MOSAIC",
>   "query": "GIFGen-Bench的评测结果与variety debt所刻画的情况，在图像生成评价指标与关键质量属性的关系上有何共同发现？",
>   "answer": "GIFGen-Bench发现跨帧一致性和帧质量好并不保证受控运动，长序列对运动的损害大于一致性；variety debt则显示准确率和pass@k会漏掉正确图像多样性的流失。二者共同说明常规或单一指标不能覆盖生成质量的其他关键维度。",
>   "quote1": "good frames do not ensure controlled motion",
>   "quote2": "Accuracy and pass@$k$ miss this loss."
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R28C010",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query是单一自然问句，要求分别说明两篇审计工作的机制，两篇均为必需；未泄漏答案，二者在建立审计结论可信度方面具有真实可比性，两条quote均逐字来自对应文本并支撑answer。"
  },
  {
    "pid": "P2R28C011",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query询问ESPOT与DGA训练优化策略差异，是单一自然问句且需两篇共同回答；未泄漏结论，两者同属基于能量函数的对齐训练策略，具有可比性；quote1和quote2均逐字引用并支撑核心差异。"
  },
  {
    "pid": "P2R28C013",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query要求比较两类架构相对于指令或提示控制的共同结论，表述为单一自然问句且需两篇证据；未泄漏具体结论，二者均比较强制/可执行规则与较弱控制方式；两条quote逐字来自对应文本并支撑answer。"
  },
  {
    "pid": "P2R28C014",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query询问两系统在运行表现与计算资源代价关系上的不同，是单一自然问句，须结合两篇回答；未泄漏答案，二者均提供性能吞吐/准确率与延迟、成本或资源压力之间的比较；quote1与quote2均逐字来自对应文本并支撑answer的核心对比。"
  },
  {
    "pid": "P2R28C015",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query询问GIFGen-Bench与variety debt在评价指标和质量属性关系上的共同发现，是单一自然问句且两篇均必需；未泄漏具体结论，两者都揭示常规指标遗漏运动控制或多样性等关键质量维度；两条quote逐字来自对应文本并直接支撑answer。"
  }
]
