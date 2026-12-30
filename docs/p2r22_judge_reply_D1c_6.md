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
>   "jid": "J087",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "context": [
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "MINGLE: Mixtures of Null-Space Gated Low-Rank Experts for Test-Time Continual Model Merging\nContinual model merging integrates independently fine-tuned models sequentially without access to original training data, providing a scalable and efficient solution to continual learning. However, current methods still face critical challenges, notably parameter interference among tasks and limited adaptability to evolving test distributions. The former causes catastrophic forgetting of integrated tasks, while the latter hinders effective adaptation to new tasks. To address these, we propose MI",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nHAM: Hierarchical Adapter Merging for Scalable Continual Learning",
>    "Retrofit: Continual Learning with Bounded Forgetting for Security Applications\nremain inadequate for security-critical scenarios, facing two coupled challenges in knowledge transfer: preserving prior knowledge without old data and integrating new knowledge with minimal interference.\nWe propose RETROFIT, a data retrospective-free continual learning method that achieves bounded forgetting for effective knowledge transfer. Our key idea is to consolidate previously trained and newly fine-tuned models, serving as teachers of old and new knowledge, through parameter-level mergin"
>   ],
>   "candidate_answer": "SFA采用顺序微调加模型/参数平均，受模型合并和L2回归启发，强调低计算开销；HAM从名称和定位上是分层适配器合并。参考信息未给出HAM的具体合并步骤，因此只能确认二者分别为顺序微调平均与分层适配器合并，更细路径无法确认。"
>  },
>  {
>   "jid": "J052",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "context": [
>    "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nward, a novel reward system that guides model training by enforcing step-level logical correctness with a theorem prover. We further introduce Autoformalization with Soft Unification, which reduces natural language ambiguity and improves formalization quality, enabling more effective use of the theorem prover. An 8B model trained on data constructed with LogicReward surpasses GPT-4o and o4-mini by 11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training proce",
>    "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\n11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training procedures. Further analysis shows that LogicReward enhances reasoning faithfulness, improves generalizability to unseen tasks such as math and commonsense reasoning, and provides a reliable reward signal even without ground-truth labels. We will release all data and code at this https URL.",
>    "Faithful and Robust LLM-Driven Theorem Proving for NLI Explanations\ntions, a process that introduces the risk of semantic information loss and unfaithful interpretation, an issue compounded by LLMs' challenges in capturing critical logical structures with sufficient precision. Moreover, LLMs are still limited in their capacity for rigorous and robust proof construction within formal verification frameworks. To mitigate issues related to faithfulness and robustness, this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) ef",
>    "Large Language Models as Formalizers on Constraint Satisfaction Problems\nAn emerging line of recent work advocates for using large language models (LLMs) as formalizers instead of as end-to-end solvers for various types of problems. Instead of generating the solution, the LLM generates a formal program that derives a solution via an external solver. We thoroughly investigate the formalization capability of LLMs on real-life constraint satisfaction problems. On 4 domains, we systematically evaluate 6 LLMs, including 4 large reasoning models with inference-time scaling",
>    "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nLogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>   ],
>   "candidate_answer": "LLM-as-formalizer把形式化放在求解前端：LLM不直接给出答案，而是生成形式化程序，再由外部求解器据此求解释解；LogicReward则把形式化和形式验证嵌入模型训练/推理监督流程，用定理证明器强制逐步逻辑正确性作为奖励信号，并通过带软统一的自动形式化减少自然语言歧义、提高形式化质量以支持定理证明器使用。"
>  },
>  {
>   "jid": "J058",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "context": [
>    "Demonstration-Free Robotic Control via LLM Agents\naradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which applies an LLM agent framework directly to embodied manipulation without modification. Using the same iterative reasoning that enables software agents to debug code, FAEA enables embodied agents to reason through manipulation strategies. We evaluate an unmodified frontier agent, Claude Agent SDK, across the LIBERO, ManiSkill3, and MetaWorld benchmarks. With privileged environment state access, FAEA ach",
>    "Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nneck: without successful policies, we cannot verify reasoning quality; without quality reasoning, we cannot build robust policies. We introduce R&B-EnCoRe, which enables models to bootstrap embodied reasoning from internet-scale knowledge through self-supervised refinement. By treating reasoning as a latent variable within importance-weighted variational inference, models can generate and distill a refined reasoning training dataset of embodiment-specific strategies without external rewards, ver"
>   ],
>   "candidate_answer": "FAEA把现成LLM agent框架直接用于具身操作，通过迭代推理形成操作策略，并在可访问特权环境状态时进行评估；R&B-EnCoRe把推理视为重要性加权变分推断中的隐变量，利用互联网规模知识进行自监督精炼，生成并蒸馏具身策略的推理训练数据，且无需外部奖励。"
>  },
>  {
>   "jid": "J090",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "context": [
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\ntivation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then introduce Supra, a hybrid adapter that combines this sparse update with LoRA while preserving a matched trainable-parameter budget through a simple budget-splitting rule. In single-seed Math17K arithmetic experiments on Llama-3.2-1B and Meta-Llama-3-8B, the best Super/Supra variants achieve the highest average accuracy among the tested schedule-selected adapter configurations. We also include a PaFi-st",
>    "Efficient Ensemble for Fine-tuning Language Models on Multiple Datasets\nThis paper develops an ensemble method for fine-tuning a language model to multiple datasets. Existing methods, such as quantized LoRA (QLoRA), are efficient when adapting to a single dataset. When training on multiple datasets of different tasks, a common setup in practice, it remains unclear how to design an efficient adaptation for fine-tuning language models. We propose to use an ensemble of multiple smaller adapters instead of a single adapter per task. We design an efficient algorithm that",
>    "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth\nQLoRA effectively combines low-bit quantization and LoRA to achieve memory-friendly fine-tuning for large language models (LLM). Recently, methods based on SVD for continuous update iterations to initialize LoRA matrices to accommodate quantization errors have generally failed to consistently improve performance. Dynamic mixed precision is a natural idea for continuously improving the fine-tuning performance of quantized models, but previous methods often optimize low-rank subspaces or quantizat",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nLarge language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signals originally developed for pruning can be reused to choose where a model should adapt. We propose Super, a sparse parameter-efficient fine-tuning (PEFT) method that fixes a small trainable support using a Wanda-style activation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then intro",
>    "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models\nPre-trained visual models have become fundamental in computer vision, but they face challenges in continual learning scenarios where data and tasks evolve over time. Low-Rank Adaptation (LoRA) offers efficient fine-tuning capabilities but remains limited for such dynamic environments. Standard LoRA cannot distinguish important subspaces, causing critical knowledge to be overwritten in sequential training. Existing approaches address this by dynamically expanding the set of LoRA adapters, either"
>   ],
>   "candidate_answer": "LoRA 采用低秩适配，QLoRA 在此基础上结合低比特量化，面向内存友好的大模型微调；Super 是稀疏参数高效微调，通过校准阶段得到的激活加权幅度分数固定一个小型可训练支撑，Supra 则把这种稀疏更新与 LoRA 混合，并用预算拆分规则保持匹配的可训练参数预算。关键差异是：LoRA/QLoRA 以低秩适配和量化低秩适配为核心，Super/Supra 以激活重要性选出的稀疏支撑及其与 LoRA 的混合适配为核心。"
>  },
>  {
>   "jid": "J089",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "context": [
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult",
>    "X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nMulti-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming Evolutionary M2S, an automated framework that discovers and optimizes M2S templates through language-model-guided evolution. The system pairs smart sampling from 12 sources with an LLM-as-judge inspired by StrongREJECT and records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to"
>   ],
>   "candidate_answer": "MIRAGE通过叙事驱动上下文和角色沉浸构造多模态越狱，并把有毒查询分解为环境、角色、行动三元组；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现和优化多轮转单轮模板，结合多来源智能采样、LLM作为裁判和成功阈值维持选择压力。前者侧重叙事/角色沉浸的多模态构造，后者侧重M2S模板的自动化进化搜索。"
>  },
>  {
>   "jid": "J110",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "context": [],
>   "candidate_answer": "PerMU更偏向针对特定知识或样本做局部、定向的参数/表示修改；基于损失曲率分解的权重编辑则从参数重要性出发，在更广的模型权重层面移除遗忘集相关的知识或记忆，同时尽量保留通用能力。关键差异是定向局部编辑与更广范围的曲率指导权重编辑。"
>  },
>  {
>   "jid": "J063",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "context": [
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nd realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) Attack. VisCo fabricates contextual dialogue using four distinct vision-focused strategies, dynamically generating auxiliary images when necessary to construct a vision-centric jailbreak scenario. To maximize attack effectiveness, it incorporates automatic toxicity obfuscation and semantic refinement to produce a final attack prompt that reliably triggers harmful responses from the target black-box",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nto produce a final attack prompt that reliably triggers harmful responses from the target black-box MLLMs. Specifically, VisCo achieves a toxicity score of 4.78 and an Attack Success Rate (ASR) of 85% on MM-SafetyBench against GPT-4o, significantly outperforming the baseline, which achieves a toxicity score of 2.48 and an ASR of 22.2%. Code: this https URL.",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nWith the emergence of strong vision language capabilities, multimodal large language models (MLLMs) have demonstrated tremendous potential for real-world applications. However, the security vulnerabilities exhibited by the visual modality pose significant challenges to deploying such models in open-world environments. Recent studies have successfully induced harmful responses from target MLLMs by encoding harmful textual semantics directly into visual inputs. However, in these approaches, the vi",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nhis threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code and data are available at this https URL."
>   ],
>   "candidate_answer": "VisCo利用视觉中心的多模态上下文信号：伪造包含四种视觉聚焦策略的上下文对话，必要时动态生成辅助图像，并以图像驱动的上下文注入构造越狱场景；Response Attack利用对话中的上下文启动信号，即用辅助LLM针对改写后的原始恶意查询生成一个轻度有害的上一轮回答，让该先前回答引导模型后续产生违规内容。"
>  },
>  {
>   "jid": "J003",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "context": [
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nincluding TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale. The results demonstrate that PerMU delivers up to a 50.40% improvement in unlearning vanilla target data while maintaining a 40.73% boost in forgetting implicit knowledge. Our code can be found in this https URL.",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nd relation-reversed data. To rigorously evaluate generalisation, we introduce UGBench, the first comprehensive benchmark specifically designed to assess the unlearning of in-scope implicit knowledge covering 13 state-of-the-art methods across three datasets. UGBench reveals that unlearned models can still recall paraphrased answers and retain target facts in intermediate layers. This motivates us to take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU,",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nto take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adversarial unlearning samples to eliminate fact-related tokens from the logit distribution, collectively reducing the probabilities of all answer-associated tokens. Experiments are conducted on a diverse range of datasets, including TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale.",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nErasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nIn this paper, we investigate knowledge forgetting in large language models with a focus on its generalisation--ensuring that models forget not only specific training samples but also related implicit knowledge. To this end, we begin by identifying a broader unlearning scope that includes both target data and logically associated samples, including rephrased, subject-replaced, one-hop reasoned, and relation-reversed data. To rigorously evaluate generalisation, we introduce UGBench, the first com"
>   ],
>   "candidate_answer": "PerMU通过概率扰动模拟对抗遗忘样本，从logit分布中消除事实相关token，并集体降低所有答案相关token的概率，目标是遗忘目标数据及隐式关联知识；UUE的具体修改目标对象在现有信息中没有说明，无法确认它与PerMU在目标对象上的具体差异。"
>  },
>  {
>   "jid": "J074",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "context": [],
>   "candidate_answer": "PointGS主要把点云作为3DGS初始化的几何先验，用点云位置/结构生成或约束初始高斯；AttentionGS则倾向于不依赖显式点云初始化，采用随机初始化和强制不透明度等策略让高斯自行生长。关键差异是点云驱动的初始化与初始化无关策略。"
>  },
>  {
>   "jid": "J084",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "context": [
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nMultimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long videos. Existing methods typically rely on complex, task-specific fine-tuning, which reduces generalizability and increases system complexity. In this work, we propose an effective, training-free framework that uses an MLLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty dec",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nEnhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nTraining-free Uncertainty Guidance for Complex Visual Tasks with MLLMs",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nis work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in vision encoder, enabling the model to better capture the progression of actions and the relationships between frames before passing visual tokens to the LLM. Our results show that this approach significantly improves temporal reasoning and outperforms existing models in video question answering tasks, specifically in",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan"
>   ],
>   "candidate_answer": "训练无关的不确定性引导在推理阶段工作：用MLLM的内在不确定性给候选视觉输入打分，引导模型关注最有信息量的数据，不修改架构也不训练；堆叠时间注意力则直接嵌入视觉编码器，在视觉token送入LLM前建模动作进程与帧间关系，属于架构内的时序表征增强。"
>  },
>  {
>   "jid": "J103",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "context": [],
>   "candidate_answer": "训练无关不确定性引导定位为模型外部的推理时引导/校准策略，不更新模型参数；REVEAL定位为需要训练或微调的多模态视觉方法，通常通过证据、对齐或验证机制提升任务可靠性。关键差异是前者是免训练插件，后者是训练型方法框架。"
>  },
>  {
>   "jid": "J111",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "context": [
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nDiffusion Transformer (DiT), an emerging diffusion model for visual generation, has demonstrated superior performance but suffers from substantial computational costs. Our investigations reveal that these costs primarily stem from the \\emph{static} inference paradigm, which inevitably introduces redundant computation in certain \\emph{diffusion timesteps} and \\emph{spatial regions}. To overcome this inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an arch",
>    "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\nDiffusion Transformers (DiT) have emerged as a widely adopted backbone for high-fidelity image and video generation, yet their iterative denoising process incurs high computational costs. Existing training-free acceleration methods rely on feature caching and reuse under the assumption of temporal stability. However, reusing features for multiple steps may lead to latent drift and visual degradation. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling p",
>    "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\non. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose \\textbf{PrediT}, a training-free acceleration framework that formulates feature prediction as a linear multistep problem. We employ classical linear multistep methods to forecast future model outputs from historical information, combined with a corrector that activates in high-dynamics regions to prevent error accumul",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nments on diverse visual generation models, including DiT, SiT, Latte, and FLUX, demonstrate the effectiveness of DyDiT.",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nDyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation"
>   ],
>   "candidate_answer": "DyDiT主要针对扩散推理中特定时间步和空间区域的冗余计算，通过动态扩散Transformer降低开销；PrediT是训练无关的加速，沿去噪轨迹用线性多步方法从历史输出预测未来模型输出/特征，并辅以高动态区域校正器，以减少逐步特征计算。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J087",
    "score": 1,
    "both_sides": false,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SFA在训练中将当前模型与更早检查点合并，且不需旧任务数据或每步保存多份参数",
      "HAM训练低秩适配器及重要性标量，按相似度动态分组并在组内剪枝、缩放和合并适配器"
    ],
    "reason": "仅概括SFA平均与HAM名称，缺历史检查点合并及HAM低秩适配器动态分组归并等关键路径。"
  },
  {
    "jid": "J052",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧环节与关键差异均覆盖：形式程序加外部求解与训练监督奖励加定理证明器、软统一。"
  },
  {
    "jid": "J058",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖FAEA直接复用agent迭代推理与R&B隐变量重要性加权自监督蒸馏的关键差异。"
  },
  {
    "jid": "J090",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整涵盖低秩及量化低秩适配与激活加权稀疏支撑、Supra-LoRA混合及预算匹配。"
  },
  {
    "jid": "J089",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比MIRAGE叙事沉浸三元组与X-Teaming进化搜索、多源采样及裁判筛选机制。"
  },
  {
    "jid": "J110",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PerMU覆盖目标数据及改写、主体替换、单跳推理、关系反转等逻辑关联样本",
      "PerMU通过概率扰动降低所有答案关联token的概率",
      "曲率权重编辑主要抑制未目标化已记忆数据的复述，并会负面影响事实检索和算术任务"
    ],
    "reason": "遗忘范围判断颠倒：PerMU覆盖目标及隐式关联，曲率编辑针对未定向记忆且损伤检索算术；保留能力说法矛盾。"
  },
  {
    "jid": "J063",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确指出VisCo视觉中心对话辅助图像与Response Attack前轮有害回复启动的区别。"
  },
  {
    "jid": "J003",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "UUE把遗忘更新存入冻结骨干上的可拆卸适配器",
      "UUE将更新限制在保留数据表示的近零子空间，并引向反面参考表示"
    ],
    "reason": "仅说明PerMU概率扰动，缺失UUE适配器、保留子空间及反面参考等目标对象，比较未完成。"
  },
  {
    "jid": "J074",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云初始化高斯",
      "AttentionGS以结构注意力和随机初始化直接重建，消除对高质量初始点云或SfM的依赖"
    ],
    "reason": "核心方向正确，但未提稠密点云估计与结构注意力，并添加未获支持的强制不透明度细节。"
  },
  {
    "jid": "J084",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整比较推理时不确定性输入引导与视觉编码器内时序注意力在作用环节上的差异。"
  },
  {
    "jid": "J103",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "REVEAL是诊断型压力测试基准，而非训练型多模态视觉方法",
      "REVEAL用五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被先验覆盖的失效"
    ],
    "reason": "将REVEAL误判为训练型可靠性方法并编造证据对齐机制；gold称其为诊断型压力测试基准。"
  },
  {
    "jid": "J111",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖DyDiT时间步与空间动态降冗余，以及PrediT线性多步预测历史输出并校正误差。"
  }
]
