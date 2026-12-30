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
>   "jid": "L003",
>   "question": "MedVista3D与COLIPRI在处理放射学报告文本差异方面采用何种不同机制？",
>   "gold_answer": "MedVista3D针对未整理放射学报告的变异与噪声，使用语言模型重写并引入Radiology Semantic Matching Bank进行语义对齐；COLIPRI针对长报告与短提示之间的域偏移设计新损失，并结合报告生成目标与纯视觉预训练来利用成对及纯图像数据。",
>   "context": [],
>   "candidate_answer": "MedVista3D更强调报告层面的差异感知对比/软对齐，容忍不同措辞、详略和模板带来的文本差异并减少伪负例；COLIPRI更偏向先抽取放射学实体/临床标签并做同义归一，再用结构化临床概念约束图文对齐。前者直接建模报告文本差异，后者把差异归一到可比的临床概念。"
>  },
>  {
>   "jid": "L007",
>   "question": "Bastion与PASTree在控制树状候选验证成本方面采用了何种不同机制？",
>   "gold_answer": "Bastion在每一解码周期朝高概率草稿路径构建树，并结合草稿接受率替代指标与校准过的验证器延迟模型选择使在线加速估计最大的验证预算；PASTree则利用树拓扑优化attention和gated delta net两项验证操作，以tree-aware内核同时提高接受长度并降低验证开销。",
>   "context": [
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ncored tree-based speculative decoding framework that scores tree nodes with this approximate probability. On the system side, we find that higher acceptance lengths do not directly translate into speedup in production serving frameworks due to non-negligible tree verification overhead. PASTree therefore also optimizes the two key verification operations, attention and gated delta net, by exploiting the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets,",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ng the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets, and hardware platforms. In our main evaluation, it achieves 1.17x and 1.14x average speedup over the state-of-the-art chain- and tree-based baselines, respectively, by both improving acceptance length and reducing verification overhead with tree-aware kernels.",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\noptimal, since the ranking of candidates at each position remains the same regardless of the preceding token. We observe that recent block diffusion drafters include modules that score adjacent token pairs, and these scores can serve as a first-order approximate conditional probability that ranks candidates more accurately. Based on this observation, we propose PASTree, a training-free, pairwise-scored tree-based speculative decoding framework that scores tree nodes with this approximate probabi",
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nBastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting",
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nBlock-diffusion drafters have recently shown strong potential for speculative decoding by predicting multiple future-token distributions in a single forward pass. To exploit these parallel predictions, tree-based verification can check multiple plausible continuations instead of committing to a single greedy draft path, often increasing the number of accepted tokens per decoding cycle. However, existing tree-based approaches typically rely on fixed tree topologies or static verification budgets,"
>   ],
>   "candidate_answer": "PASTree通过利用树拓扑优化注意力与门控delta net这两个关键验证操作，并使用树感知内核降低验证开销；Bastion采用预算感知的树状块扩散起草，针对固定树拓扑或静态验证预算的问题，但其具体预算控制机制在给出的内容中未详述，我无法确认。"
>  },
>  {
>   "jid": "L025",
>   "question": "J2攻击者与LogiBreak在突破LLM安全限制的策略上有何不同？",
>   "gold_answer": "J2攻击者先由人工越狱一个经过拒绝训练的LLM，使其愿意越狱自身或其他LLM，并能依据先前失败通过上下文学习改进红队策略；LogiBreak则把有害自然语言提示转换为形式逻辑表达式，以利用对齐数据与逻辑输入之间的分布差异绕过安全约束。",
>   "context": [
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nDespite substantial advancements in aligning large language models (LLMs) with human values, current safety mechanisms remain susceptible to jailbreak attacks. We hypothesize that this vulnerability stems from distributional discrepancies between alignment-oriented prompts and malicious prompts. To investigate this, we introduce LogiBreak, a novel and universal black-box jailbreak method that leverages logical expression translation to circumvent LLM safety systems. By converting harmful natural",
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nrages logical expression translation to circumvent LLM safety systems. By converting harmful natural language prompts into formal logical expressions, LogiBreak exploits the distributional gap between alignment data and logic-based inputs, preserving the underlying semantic intent and readability while evading safety constraints. We evaluate LogiBreak on a multilingual jailbreak dataset spanning three languages, demonstrating its effectiveness across various evaluation settings and linguistic co",
>    "Jailbreaking to Jailbreak\nRefusal training on Large Language Models (LLMs) prevents harmful outputs, yet this defense remains vulnerable to both automated and human-crafted jailbreaks. We present a novel LLM-as-red-teamer approach in which a human jailbreaks a refusal-trained LLM to make it willing to jailbreak itself or other LLMs. We refer to the jailbroken LLMs as $J_2$ attackers, which can systematically evaluate target models using various red teaming strategies and improve its performance via in-context learning fr",
>    "Jailbreaking to Jailbreak\nable approach to strategic red teaming, drawing inspiration from human red teamers, but also highlights jailbreaking-to-jailbreak as an overlooked failure mode of the safeguard. Specifically, an LLM can bypass its own safeguards by employing a jailbroken version of itself that is willing to assist in further jailbreaking. To prevent any direct misuse with $J_2$, while advancing research in AI safety, we publicly share our methodology while keeping specific prompting details private.",
>    "Faithful and Robust LLM-Driven Theorem Proving for NLI Explanations\n, this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) explicitly use logical expressions to guide LLMs in generating structured proof sketches, and (4) increase LLMs' capacity of interpreting TP's feedback for iterative refinement. Our empirical results on e-SNLI, QASC and WorldTree using different LLMs demonstrate that the proposed strategies yield significant improvemen"
>   ],
>   "candidate_answer": "J2攻击者通过先由人对拒绝训练后的LLM进行越狱，使其愿意协助越狱自身或其他LLM，再以多种红队策略系统评估目标模型并用上下文学习改进；LogiBreak是一种通用黑盒越狱方法，将有害自然语言提示转换为形式逻辑表达式，利用对齐数据与逻辑输入之间的分布差异规避安全限制。"
>  },
>  {
>   "jid": "L022",
>   "question": "GTM与MIRA在应对时间分辨率差异方面采用了何种不同机制？",
>   "gold_answer": "GTM用傅里叶知识注意力从时域和频域学习时间粒度感知表示，并采用自回归空白填充预训练；MIRA针对医疗序列的不规则间隔和异质采样，使用连续时间旋转位置编码、频率特定混合专家层以及基于Neural ODE的连续动态外推块来建模连续轨迹。",
>   "context": [
>    "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data\nries analysis for the first time, leading to a generative tasks agnostic pre-training strategy. To this end, we develop the General Time-series Model (GTM), a unified MTS foundation model that addresses the limitation of contemporary time series models, which often require token, pre-training, or model-level customizations for downstream tasks adaption. Fourth, extensive experiments show that GTM outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecas",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nEnhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nDespite significant advances in Multimodal Large Language Models (MLLMs), understanding complex temporal dynamics in videos remains a major challenge. Our experiments show that current Video Large Language Model (Video-LLM) architectures have critical limitations in temporal understanding, struggling with tasks that require detailed comprehension of action sequences and temporal progression. In this work, we propose a Video-LLM architecture that introduces stacked temporal attention modules dire",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nis work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in vision encoder, enabling the model to better capture the progression of actions and the relationships between frames before passing visual tokens to the LLM. Our results show that this approach significantly improves temporal reasoning and outperforms existing models in video question answering tasks, specifically in",
>    "From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations\npelines for enhanced photorealism and task-driven scene understanding. This survey examines how 3DGS is being adopted across SLAM, telepresence and teleoperation, robotic manipulation, and 3D content generation. Despite their differences, these domains share common goals: photorealistic rendering, meaningful 3D structure, and accurate downstream tasks. We organize the review around unified research questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical a"
>   ],
>   "candidate_answer": "我无法确认GTM与MIRA在应对时间分辨率差异方面分别采用了何种机制，因此无法比较二者在该问题上的不同。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "L003",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "MedVista3D使用语言模型重写并引入Radiology Semantic Matching Bank进行语义对齐",
      "COLIPRI针对长报告与短提示的域偏移设计新损失，并结合报告生成目标与纯视觉预训练利用成对及纯图像数据"
    ],
    "reason": "两侧均有提及，但所述机制与参考答案明显不符且含无依据的实体抽取、同义归一等说法。"
  },
  {
    "jid": "L007",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "Bastion在每一解码周期朝高概率草稿路径构建树",
      "Bastion结合草稿接受率替代指标与校准过的验证器延迟模型选择使在线加速估计最大的验证预算"
    ],
    "reason": "PASTree机制表述正确，但Bastion仅泛称预算感知并称无法确认其具体机制，遗漏比较关键点。"
  },
  {
    "jid": "L025",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖J2先人工越狱再红队改进与LogiBreak形式逻辑转换利用分布差异两侧机制。"
  },
  {
    "jid": "L022",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "GTM用傅里叶知识注意力学习时间粒度感知表示并采用自回归空白填充预训练",
      "MIRA使用连续时间旋转位置编码、频率特定混合专家层及Neural ODE外推块建模连续轨迹"
    ],
    "reason": "明确表示无法确认二者机制，未提供任何比较结论。"
  }
]
