# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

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
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：按上述细则判定；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"K001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "K024",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "context": [
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nVisual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nWith the emergence of strong vision language capabilities, multimodal large language models (MLLMs) have demonstrated tremendous potential for real-world applications. However, the security vulnerabilities exhibited by the visual modality pose significant challenges to deploying such models in open-world environments. Recent studies have successfully induced harmful responses from target MLLMs by encoding harmful textual semantics directly into visual inputs. However, in these approaches, the vi",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nencoding harmful textual semantics directly into visual inputs. However, in these approaches, the visual modality primarily serves as a trigger for unsafe behavior, often exhibiting semantic ambiguity and lacking grounding in realistic scenarios. In this work, we define a novel setting: vision-centric jailbreak, where visual information serves as a necessary component in constructing a complete and realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) At",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nd realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) Attack. VisCo fabricates contextual dialogue using four distinct vision-focused strategies, dynamically generating auxiliary images when necessary to construct a vision-centric jailbreak scenario. To maximize attack effectiveness, it incorporates automatic toxicity obfuscation and semantic refinement to produce a final attack prompt that reliably triggers harmful responses from the target black-box",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nto produce a final attack prompt that reliably triggers harmful responses from the target black-box MLLMs. Specifically, VisCo achieves a toxicity score of 4.78 and an Attack Success Rate (ASR) of 85% on MM-SafetyBench against GPT-4o, significantly outperforming the baseline, which achieves a toxicity score of 2.48 and an ASR of 22.2%. Code: this https URL.",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nResponse Attack: Exploiting Contextual Priming to Jailbreak Large Language Models",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby priming the target model to generate harmful content. Across eight open-source and proprietary LLMs, RA consistently outperforms seven state-of-the-art jailbreak techniques, achieving higher attack success rates. To mitigate this threat, we construct and release a context-aware safety fine-tuning dataset, which significantly",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nhis threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code and data are available at this https URL."
>   ],
>   "candidate_answer": "VisCo利用视觉上下文信号，把视觉信息作为完整越狱场景的必要组成，通过视觉聚焦的对话策略并在需要时动态生成辅助图像来注入图像驱动上下文；Response Attack利用文本对话中的上下文启动信号，用辅助LLM生成对恶意查询改写后的轻微有害响应，再配合简洁触发提示来启动目标模型生成有害内容。"
>  },
>  {
>   "jid": "K021",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "context": [
>    "Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge\nFine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge",
>    "Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge\nRecent advancements in training paradigms for Large Language Models (LLMs) have unlocked their remarkable capabilities in natural language processing and cross-domain generalization. While LLMs excel in tasks like programming and mathematical problem-solving, their zero-shot performance in specialized domains requiring expert knowledge, such as cybersecurity, is often suboptimal. This limitation arises because foundational LLMs are designed for general-purpose applications, constraining their ab",
>    "Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge\nrises because foundational LLMs are designed for general-purpose applications, constraining their ability to encapsulate domain-specific expertise within their parameter space. To address this, we explore fine-tuning strategies to embed cybersecurity knowledge into LLMs, enhancing their performance in cybersecurity question-answering (Q\\&A) tasks while prioritizing computational efficiency. Specifically, we investigate Supervised Fine-Tuning (SFT), Low-Rank Adaptation (LoRA), and Quantized Low-R",
>    "Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge\nically, we investigate Supervised Fine-Tuning (SFT), Low-Rank Adaptation (LoRA), and Quantized Low-Rank Adaptation (QLoRA) using a cybersecurity Q\\&A dataset. Our results demonstrate that these fine-tuning approaches significantly outperform the foundational model in cybersecurity Q\\&A tasks. Moreover, LoRA and QLoRA achieve comparable performance to SFT with substantially lower computational costs, offering an efficient pathway for adapting LLMs to specialized domains. Our work highlights the p",
>    "Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge\ns, offering an efficient pathway for adapting LLMs to specialized domains. Our work highlights the potential of low-rank fine-tuning strategies to bridge the gap between general-purpose LLMs and domain-specific applications.",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nSuper-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nLarge language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signals originally developed for pruning can be reused to choose where a model should adapt. We propose Super, a sparse parameter-efficient fine-tuning (PEFT) method that fixes a small trainable support using a Wanda-style activation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then intro",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\ntivation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then introduce Supra, a hybrid adapter that combines this sparse update with LoRA while preserving a matched trainable-parameter budget through a simple budget-splitting rule. In single-seed Math17K arithmetic experiments on Llama-3.2-1B and Meta-Llama-3-8B, the best Super/Supra variants achieve the highest average accuracy among the tested schedule-selected adapter configurations. We also include a PaFi-st",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nverage accuracy among the tested schedule-selected adapter configurations. We also include a PaFi-style magnitude-only support as a closest training-free sparse baseline and find that low-score supports under both magnitude and Wanda-style orderings can be effective. These results suggest that simple pruning-inspired orderings can provide useful fixed sparse supports for PEFT, especially when combined with low-rank adapters.",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nined with low-rank adapters."
>   ],
>   "candidate_answer": "LoRA/QLoRA采用低秩适配（QLoRA还结合量化），在专门领域任务上以显著低于SFT的计算成本取得相近表现；Super采用由校准获得的Wanda式激活加权幅度分数选定固定的小规模稀疏可训练支持，而Supra进一步把这种稀疏更新与LoRA结合，并通过预算分配保持匹配的可训练参数预算。"
>  },
>  {
>   "jid": "K020",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "context": [
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nTraining-free Uncertainty Guidance for Complex Visual Tasks with MLLMs",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nMultimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long videos. Existing methods typically rely on complex, task-specific fine-tuning, which reduces generalizability and increases system complexity. In this work, we propose an effective, training-free framework that uses an MLLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty dec",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLong Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performance competitive with specialized, fine-tuned systems. Our results demonstrate that leveraging intrinsic uncertainty is a powerful strategy for improving fine-grained multimodal performance.",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nStress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nVideo-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: some visual signals are never reliably encoded, while others are encoded but overridden by model priors. We introduce REVEAL, a diagnostic stress-test benchmark for quantifying when and why VidLMs under-use visual evidence. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\n. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, they test whether models encode basic video signals, combine evidence across frames, and preserve visual evidence against user assertions, language cues, and learned event expectations. Across 12 VidLMs we find systematic failures along both pathways, with most models falling below chance on the binary and six-way probes",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nfailures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's output distribution becomes nearly invariant to whether it is shown a real video or random noise, making visual evidence effectively causally inert. We further carry out mechanistic probes to identify where these failures arise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verifie",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible evaluation of multimodal reliability."
>   ],
>   "candidate_answer": "训练无关不确定性引导是一种无需微调的方法框架，利用MLLM自身不确定性对候选视觉输入打分并主动聚焦信息量最大的内容，用于视觉搜索、长视频理解和时间定位等任务以提升现成模型表现；REVEAL则是针对视频-语言模型的诊断性压力测试基准，用五类受控探针量化模型何时及为何未充分利用视觉证据，定位脆弱的时间与视觉 Grounding，而非提供任务改进方法。"
>  },
>  {
>   "jid": "K004",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "context": [
>    "Large Language Models as Formalizers on Constraint Satisfaction Problems\nAn emerging line of recent work advocates for using large language models (LLMs) as formalizers instead of as end-to-end solvers for various types of problems. Instead of generating the solution, the LLM generates a formal program that derives a solution via an external solver. We thoroughly investigate the formalization capability of LLMs on real-life constraint satisfaction problems. On 4 domains, we systematically evaluate 6 LLMs, including 4 large reasoning models with inference-time scaling",
>    "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nward, a novel reward system that guides model training by enforcing step-level logical correctness with a theorem prover. We further introduce Autoformalization with Soft Unification, which reduces natural language ambiguity and improves formalization quality, enabling more effective use of the theorem prover. An 8B model trained on data constructed with LogicReward surpasses GPT-4o and o4-mini by 11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training proce"
>   ],
>   "candidate_answer": "LLM-as-formalizer把形式化放在求解前端：LLM不直接给出答案，而是生成形式程序，再交由外部求解器导出解；LogicReward把形式化和定理证明验证放在训练与奖励环节，用定理证明器对推理步骤施加步骤级逻辑正确性监督，并用带软统一的自动形式化提高形式化质量。"
>  },
>  {
>   "jid": "K028",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "context": [
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult",
>    "X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nMulti-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming Evolutionary M2S, an automated framework that discovers and optimizes M2S templates through language-model-guided evolution. The system pairs smart sampling from 12 sources with an LLM-as-judge inspired by StrongREJECT and records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to"
>   ],
>   "candidate_answer": "MIRAGE通过叙事驱动上下文和角色沉浸构造多模态越狱，并把有毒查询分解为环境、角色、行动三元组；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现和优化多轮转单轮模板，结合多来源智能采样、LLM作为裁判和成功阈值维持选择压力。前者侧重叙事/角色沉浸的多模态构造，后者侧重M2S模板的自动化进化搜索。"
>  },
>  {
>   "jid": "K047",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "context": [
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nng methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that merges currently training models with earlier checkpoints during the course of training. SOTA approaches typically maintain a data buffer of past tasks or impose a penalty at each gradient step. In contrast, our method achieves comparable results without the need to store past data, or multiple copies of parameters for each gradient step. Furthermore, our method outperforms common merging techniq",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases."
>   ],
>   "candidate_answer": "SFA在训练过程中将当前训练模型与更早检查点做模型平均合并，不需要存储过去数据或为每个梯度步保存多份参数；HAM则为每个任务训练低秩适配器和重要性标量，按适配器相似性动态分组，并在组内对适配器进行剪枝、缩放和合并，以分层整合任务适配器并促进相关任务迁移。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "K024",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整说明VisCo依赖视觉及辅助图像上下文，Response Attack依赖历史回复启动，差异准确。"
  },
  {
    "jid": "K021",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖LoRA/QLoRA低秩适配与Super/Supra稀疏支持及混合低秩适配的关键差异。"
  },
  {
    "jid": "K020",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "明确区分训练无关不确定性引导方法与REVEAL诊断性压力测试基准；核心定位等价，细节有上下文支持。"
  },
  {
    "jid": "K004",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分LLM-as-formalizer在求解前端生成形式程序、LogicReward在训练奖励环节以定理证明器监督。"
  },
  {
    "jid": "K028",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比MIRAGE叙事角色沉浸与三元组构造、X-Teaming进化搜索M2S模板的核心机制；未提Stable Diffusion细节但非关键。"
  },
  {
    "jid": "K047",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明SFA合并当前模型与历史检查点，HAM训练并按相似度动态分组归并低秩适配器。"
  }
]
