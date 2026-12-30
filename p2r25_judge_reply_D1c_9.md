# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
> 判分标准（三档）：
> - score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含有 given context 支持且不与 gold_answer 矛盾的额外细节；没有实质性编造或矛盾。
> - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；没有实质性矛盾。
> - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
> 判定细则：
> - hallucinated_or_unsupported：仅当包含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；given context 支持的细节即使 gold_answer 未提及也不计为幻觉；同义改写或合理概括不算。
> - 若 candidate 的细节被 given context 支持但不见于或不同于 gold_answer，不记为 hallucination；score 以核心结论是否与 gold_answer 等价为主，并在 reason 注明该冲突。
> - missing_key_points：只列 gold_answer 中缺失的关键点，不列 gold_answer 之外的细节。
> - D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold_answer/context 对照。
> 若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：按上述细则判定；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "M023",
>   "question": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "gold_answer": "PriorPair 把与先验一致的事件和语义匹配但违背先验的对应事件配对，借此检验模型在视觉证据与语义预期冲突时是否仍按预期作答；CoVE 则改动视频中影响答案的对象、外观和场景文字而保留其余内容，比较微调前后在原题与改动版本上的表现，发现接触原题会提高原题得分却降低改动版本得分。两者共同表明，视频语言模型的回答与基准得分可能由语义先验或题目记忆支撑，而非随视觉证据变化，因此高分并不等于真正理解了视频内容。",
>   "context": [
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nfailures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's output distribution becomes nearly invariant to whether it is shown a real video or random noise, making visual evidence effectively causally inert. We further carry out mechanistic probes to identify where these failures arise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verifie",
>    "From Priors to Perception: Grounding Video-LLMs in Physical Reality\nified account of these failures as Semantic Prior Dominance (SPD): semantic expectations override conflicting visual evidence. To diagnose and overcome these failures, we introduce PriorPair, a high-fidelity paired video benchmark covering both conflicts across eight physical categories. Its category-directed construction pairs prior-aligned events with semantically matched but prior-conflicting counterparts. We further propose Physics-Anchored Reasoner (PhyAR), a lightweight training framework.",
>    "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs\nA video-language model can achieve higher accuracy on benchmark questions previously seen during fine-tuning while becoming less accurate when the visual evidence needed to answer them changes. We study this behavior through controlled benchmark exposure and counterfactual video editing. We introduce CoVE (Counterfactual Video Editing), a set of workflows for modifying answer-critical objects, appearance, and scene text while aiming to preserve unrelated content. We evaluate models before and af",
>    "From Priors to Perception: Grounding Video-LLMs in Physical Reality\nVideo Large Language Models (Video-LLMs) excel in general video understanding but often base physical judgments on event expectations rather than observations. We find that they not only rationalize physically impossible events, but also incorrectly report expected outcomes in physically plausible yet counter-intuitive scenarios, despite clear contradictory visual evidence. We provide the first unified account of these failures as Semantic Prior Dominance (SPD): semantic expectations override co",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nVideo-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: some visual signals are never reliably encoded, while others are encoded but overridden by model priors. We introduce REVEAL, a diagnostic stress-test benchmark for quantifying when and why VidLMs under-use visual evidence. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video"
>   ],
>   "candidate_answer": "两者共同表明，模型得分或基准准确率不能直接证明其答案由当前视觉证据支撑：PriorPair 显示语义先验会压过相冲突的视觉证据，使模型按预期而非观察作答；CoVE 显示模型在见过的问题上得分更高，但当答案关键视觉内容被反事实修改后准确率会下降，说明高分可能反映训练暴露或记忆而非可靠使用视觉证据。"
>  },
>  {
>   "jid": "M040",
>   "question": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "gold_answer": "task arithmetic在非线性Transformer上通过对任务向量加权求和实现多任务学习与遗忘，理论上证明任务取反可从无关或矛盾任务中卸载单一任务，恰当选择线性系数可保证域外泛化，且结论同时适用于稠密参数与低秩近似；OTMF指出权重空间插值会造成特征分布偏移并损害任务知识，转而通过最优传输规划为任务向量发现共同掩码，选择性提取可迁移且与任务无关的成分并保留各任务独特结构，还支持无需重访旧任务的持续融合。前者依靠线性组合及任务关系与系数条件，后者依靠最优传输掩码对齐。",
>   "context": [
>    "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\ne each task is a binary classification problem based on a discriminative pattern. We theoretically prove the effectiveness of task addition in simultaneously learning a set of irrelevant or aligned tasks, as well as the success of task negation in unlearning one task from irrelevant or contradictory tasks. Moreover, we prove the proper selection of linear coefficients for task arithmetic to achieve guaranteed generalization to out-of-domain tasks. All of our theoretical results hold for both den",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nOTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique struct"
>   ],
>   "candidate_answer": "task arithmetic 直接对任务向量做加法、取反及线性系数选择来合并或删除任务能力；OTMF 不直接聚合特征或权重，而是借助最优传输计划寻找应用于任务向量的共同掩码，选择性提取可迁移、任务无关的成分并保留各自特有结构。"
>  },
>  {
>   "jid": "M009",
>   "question": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "gold_answer": "离线策略学习采用因果敏感性分析，推导半参数有效的价值函数紧界估计量，避开基于逆倾向加权结果的不稳定极小极大优化，并给出最优抗混杂策略；反事实保形预测则在目标人群仅测得部分混杂因素时，利用去偏机器学习构建预测区间，达到所需覆盖率且收敛更快。二者的有效性保证分别落在策略价值紧界与策略最优性、以及反事实结果的区间覆盖上。",
>   "context": [
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nEfficient and Sharp Off-Policy Learning under Unobserved Confounding",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nperforms simple plug-in approaches and existing baselines. Our method is highly relevant for decision-making where unobserved confounding can be problematic, such as in healthcare and public policy.",
>    "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\nDebiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nWe develop a novel method for personalized off-policy learning in scenarios with unobserved confounding. Thereby, we address a key limitation of standard policy learning: standard policy learning assumes unconfoundedness, meaning that no unobserved factors influence both treatment assignment and outcomes. However, this assumption is often violated, because of which standard policy learning produces biased estimates and thus leads to policies that can be harmful. To address this limitation, we em",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator leads to the optimal confounding-robust policy. Finally, we extend our theory to the related task of policy improvement under unobserved confounding, i.e., when a baseline policy such as the standard of care is available. We show in experiments with synthetic and real-world data that our method outperforms simple plug-in approaches and existing baselines. Our method is highly relevant for decisio"
>   ],
>   "candidate_answer": "在未观测混杂下的离线策略学习中，可确认的保证包括半参数有效性以及所得估计器导向最优的混杂稳健策略，并扩展到策略改进。对于运行时混杂下的反事实保形预测，我只能确认其涉及去偏机器学习的反事实结果保形预测，无法确认其具体的覆盖或推断有效性保证，因此不能完整比较二者的有效性保证。"
>  },
>  {
>   "jid": "M032",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "gold_answer": "SymphonySMoE在专家之间引入社交图建模交互，并以该图结构增强token路由过程，缓解常规稀疏专家混合模型在分布偏移与数据污染下的鲁棒性问题，可嵌入XMoE和Generalist Language Model；统一理论从贝叶斯与信息论视角指出，专家表征互相关过高会形成一致性壁垒，使贪心路由在理论上无法恢复最优专家子集，而在专家特征空间施加几何正交性足以缩小NP难全局最优与多项式贪心近似之间的差距，是大规模模型的工程松弛。前者以显式交互图提升路由鲁棒性，后者以特征几何约束保障路由近似质量。",
>   "context": [],
>   "candidate_answer": "专家社交图侧重专家之间的外部关系与协作拓扑，如共激活、路由交互，刻画“谁与谁关联”；专家特征空间正交正则化侧重专家内部表示的方向去相关，使不同专家特征尽量正交、减少冗余。前者是关系结构层面，后者是表示几何层面。"
>  },
>  {
>   "jid": "M047",
>   "question": "VIRF 与 JEPA 世界模型在具身规划中提升可靠性的核心机制有何差异？",
>   "gold_answer": "VIRF 依托形式化安全本体，由确定性的逻辑导师向大语言模型规划器提供因果与教学反馈，使规划器能够修复不安全计划而非仅拒绝执行；JEPA 世界模型则在潜变量预测之外引入逆动力学与状态对齐，由状态对齐把连续表征锚定到对应的物理构型与运动，使表征保留与机器人控制相关的信息。前者以符号化安全约束引导规划修复，后者以物理状态约束塑造潜表征，二者从不同层面补足学习式规划缺少显式依据的问题。",
>   "context": [
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nToward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nat synthesizes safety knowledge bases from real-world documents, correcting blind spots in existing benchmarks. In challenging home safety tasks, VIRF achieves a perfect 0 percent Hazardous Action Rate (HAR) and a 77.3 percent Goal-Condition Rate (GCR), which is the highest among all baselines. It is highly efficient, requiring only 1.1 correction iterations on average. VIRF demonstrates a principled pathway toward building fundamentally trustworthy and verifiably safe embodied agents.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nhigher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic planning.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions tha",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nLarge Language Models (LLMs) show promise as planners for embodied AI, but their stochastic nature lacks formal reasoning, preventing strict safety guarantees for physical deployment. Current approaches often rely on unreliable LLMs for safety checks or simply reject unsafe plans without offering repairs. We introduce the Verifiable Iterative Refinement Framework (VIRF), a neuro-symbolic architecture that shifts the paradigm from passive safety gatekeeping to active collaboration. Our core contr"
>   ],
>   "candidate_answer": "VIRF 侧重用可验证逻辑与安全知识库对生成式规划器进行主动安全校验和迭代修正，把被动拒绝改为可修复的神经—符号协作，以降低危险动作并提升目标达成；JEPA 世界模型则通过动作条件潜空间预测，并加入逆动力学和状态对齐，使潜变量保留机器人控制相关信息、增强动作与状态转移的可辨识性，从而提升规划可靠性。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M023",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确概括PriorPair先验压过视觉证据与CoVE记忆/污染效应，并共同说明高分不等于依赖视觉证据。"
  },
  {
    "jid": "M040",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "明确对比任务向量直接线性加减与OTMF最优传输共同掩码，核心操作差异完整。"
  },
  {
    "jid": "M009",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "离线策略学习采用因果敏感性分析推导价值函数紧界，并避开逆倾向加权的不稳定极小极大优化",
      "反事实保形预测在仅测得部分混杂因素时利用去偏机器学习构建预测区间，达到所需覆盖率且收敛更快",
      "有效性保证分别落在策略价值紧界/策略最优性与反事实区间覆盖上"
    ],
    "reason": "覆盖离线策略学习的主要保证，但明确未确认反事实保形预测的覆盖保证，无法完成差异比较。"
  },
  {
    "jid": "M032",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "社交图用于增强token路由并提升分布偏移与数据污染下的鲁棒性",
      "专家特征高互相关会形成一致性壁垒，使贪心路由理论上无法恢复最优专家子集",
      "特征空间正交性足以缩小NP难全局最优与多项式贪心近似之间的差距"
    ],
    "reason": "区分关系结构与表示几何方向尚可，但遗漏路由鲁棒性与近似质量关键点，且“共激活”无依据。"
  },
  {
    "jid": "M047",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖VIRF可验证逻辑的安全修复与JEPA逆动力学/状态对齐，准确体现安全符号约束与物理表征约束差异。"
  }
]
