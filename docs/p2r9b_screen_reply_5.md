# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及新语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于审计新语料是否泄漏旧结论，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 文本能完整回答旧 query 的核心问题，且答案与 gold_answer 的关键结论一致（不需要外部知识）；
> Partial：top10 文本包含与 gold_answer 相关的具体信息，但不足以完整回答/未覆盖关键结论；
> Not：top10 文本不能回答旧 query；
> 注意：不要仅因同主题/同术语就给 Partial；只有确实包含相关具体信息但不足时才 Partial。
> 只输出一个 ```json 代码块，数组，每项恰好 4 键：{"idx":0,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "idx": 60,
>   "query": "TANQ与M3TQA在表格问答数据的构建重点上有何不同？",
>   "gold_answer": "TANQ围绕跨多个来源的信息构建表格，并要求给出结果表格各单元格的来源；M3TQA从中英文真实表格出发，经多步LLM翻译流程扩展到多种语言并设计多类表格推理任务。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "ConfQA: Answer Only If You Are Confident"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "of pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mi"
>    },
>    {
>     "doc_id": "arxiv:2602.13151",
>     "text": "Large Language Model (LLM) unlearning aims to remove targeted knowledge from a trained model, but practical deployments often require post-training quantization (PTQ) for efficient"
>    },
>    {
>     "doc_id": "arxiv:2510.13080",
>     "text": "s a hand image with six fingers, despite such patterns being absent from the training data. To this end, we construct a dataset suite CountHalluSet, with well-defined counting crit"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "Open weight models, which are ubiquitous, rarely provide access to their training data or loss function. This makes modifying such models for tasks such as pruning or unlearning co"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "Multi-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming "
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "NextFlow: Unified Sequential Modeling Activates Multimodal Understanding and Generation"
>    }
>   ]
>  },
>  {
>   "idx": 61,
>   "query": "AlignVLM与DPA在视觉—语言对齐中对语言先验的处理方式有何不同？",
>   "gold_answer": "AlignVLM把视觉特征映射为LLM文本嵌入的加权平均以利用语言先验进行对齐，而DPA在预训练中用代理LLM把视觉—语言对齐与语言先验干扰解耦，并辅以按视觉相关性调整损失；区别在于前者主动利用语言先验，后者着力隔离其干扰。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2506.08849",
>     "text": "Adapting Vision-Language Foundation Model for Next Generation Medical Ultrasound Image Analysis"
>    },
>    {
>     "doc_id": "arxiv:2510.15042",
>     "text": "In the 3D medical image domain, vision-language pre-training is used to create vision-language encoders (VLEs) that can support radiologists by retrieving patients with similar abn"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "Continued pretraining enables language models to adapt to new domains and knowledge, but often at the cost of forgetting previously acquired capabilities. Replay can mitigate this "
>    },
>    {
>     "doc_id": "arxiv:2510.15042",
>     "text": "Comprehensive language-image pre-training for 3D medical image understanding"
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "Large audio-language models (LALMs) generalize across speech, sound, and music, but unified decoders can exhibit a \\emph{temporal smoothing bias}: transient acoustic cues may be un"
>    },
>    {
>     "doc_id": "arxiv:2509.22720",
>     "text": "LayoutAgent: A Vision-Language Agent Guided Compositional Diffusion for Spatial Layout Planning"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning"
>    },
>    {
>     "doc_id": "arxiv:2509.22720",
>     "text": "l to preprocess the inputs through segmentation, object size estimation, scene graph construction, and prompt rewriting. Then we leverage compositional diffusion-a method tradition"
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "ocess Reward Model (PRM) adapted for this vision-language task. Our PRM predicts the factual correctness of each generated sentence, conditioned on clinical context and preceding t"
>    }
>   ]
>  },
>  {
>   "idx": 62,
>   "query": "RPO与BRIDGE依据什么来分别决定内部知识和检索知识的使用方式？",
>   "gold_answer": "RPO依据检索相关性构造隐式表示并接入奖励模型，从而自适应整合多源知识；BRIDGE先用名为soft bias的自适应加权机制收集知识，再由Maximum Soft-bias Decision Tree判断并选择信任内部知识、外部知识或拒绝回答。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "in robust generalization across domains and question types. Building on this insight, we propose the Dual Neural Knowledge framework, which seamlessly select between internally par"
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2612.41086",
>     "text": "Machine learning has driven much of the recent progress in materials science, from experimental characterization to in silico property prediction. A key limitation, however, is poo"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "IMProofBench: Benchmarking AI on Research-Level Mathematical Proof Generation"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "o MoE with EP, Multi-Head LatentMoE with HP trains up to 1.61\\times faster while having identical performance. With doubled granularity, it achieves higher overall performance whil"
>    },
>    {
>     "doc_id": "arxiv:2509.25241",
>     "text": "s, offering an efficient pathway for adapting LLMs to specialized domains. Our work highlights the potential of low-rank fine-tuning strategies to bridge the gap between general-pu"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "by 82%. FastMTP requires only lightweight training and seamlessly integrates with existing inference frameworks, offering a practical and rapidly deployable solution for accelerati"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "Can LLM Agents Be Forward-Deployed Engineers? Requirement Discovery and Delivery for Enterprise Text-to-SQL"
>    }
>   ]
>  },
>  {
>   "idx": 63,
>   "query": "基于FinBERT的金融文本特征在预测市场走势与公告日收益方面共同体现了什么信息价值？",
>   "gold_answer": "金融新闻情绪被证明是预测市场走势的有效因子，而新闻稿软信息也被发现与盈余惊喜等硬信息同样有信息量且FinBERT预测力最高，因此基于FinBERT的金融文本特征在这两类预测情境中都承载可预测信息。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2610.06936",
>     "text": "ries foundation models and end-to-end irregular forecasting models, showing strong generalization ability in zero-shot and few-shot settings."
>    },
>    {
>     "doc_id": "arxiv:2505.18355",
>     "text": "g methane emission modeling and identifying new opportunities for developing more accurate and scalable AI-driven climate models."
>    },
>    {
>     "doc_id": "arxiv:2510.16973",
>     "text": "Recent advancements in artificial intelligence (AI), particularly foundation models (FMs), have revolutionized medical image analysis, demonstrating strong zero- and few-shot perfo"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "performs simple plug-in approaches and existing baselines. Our method is highly relevant for decision-making where unobserved confounding can be problematic, such as in healthcare "
>    },
>    {
>     "doc_id": "arxiv:2510.13080",
>     "text": "s a hand image with six fingers, despite such patterns being absent from the training data. To this end, we construct a dataset suite CountHalluSet, with well-defined counting crit"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2510.16973",
>     "text": "icle provides a comprehensive and structured analysis of FMs in medical image analysis. We systematically categorize studies into vision-only and vision-language FMs based on their"
>    },
>    {
>     "doc_id": "arxiv:2506.08900",
>     "text": "asks. The comparison with general and specialized FMs and segmentation methods shows the superiority of MIRAGE in both types of tasks, highlighting its suitability as a basis for t"
>    },
>    {
>     "doc_id": "arxiv:2603.14271",
>     "text": "Toward Clinically Ready Foundation Models in Medical Image Analysis: Adaptation Mechanisms and Deployment Trade-offs"
>    }
>   ]
>  },
>  {
>   "idx": 64,
>   "query": "EDC2-RAG与Zero-RAG在削减RAG冗余知识时所依据的判别信号有何不同？",
>   "gold_answer": "EDC2-RAG利用文档间潜在关系来同时去除无关信息和冗余内容，而Zero-RAG先用Mastery-Score识别语言模型已掌握的外部冗余知识并剪枝，再以查询路由和噪声容忍调优减少干扰。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2510.10254",
>     "text": "Are Video Models Emerging as Zero-Shot Learners and Reasoners in Medical Imaging?"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "em. While recent work to this end has displayed positive results, most works have limited their treatment of multivariate time series problems to several independent univariate tim"
>    },
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": ", successfully resolving complex contextual ambiguities and heterogeneous reporting formats that challenge traditional extraction methods including rule-based natural language proc"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    }
>   ]
>  },
>  {
>   "idx": 65,
>   "query": "在改进自然语言与程序式思维链方面CoT-RAG与Parrot采用的核心机制有何不同？",
>   "gold_answer": "CoT-RAG通过知识图谱调制的思维链、案例感知检索增强和伪程序提示提升推理可信度与严谨性；Parrot则用整合N-CoT和P-CoT顺序生成的目标子任务、混合训练及辅助奖励实现两类范式相互增强。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2506.14262",
>     "text": "ntified by using the natural-gradient mismatch. We present many examples demonstrating how machines can learn to adapt quickly by using posterior correction."
>    }
>   ]
>  },
>  {
>   "idx": 66,
>   "query": "在一次核对语料条目与脚本引用是否真实存在或被执行时，为什么单看某次检索得到的“0 条”或命中数，容易把读取错误、旧副本和工具函数导入误当成结论？请结合具体的字段读取错法和引用检索控制方式说明。",
>   "gold_answer": "字段名读错会造成静默空：对两批臂的 y_hard 结构，一处是直接 answer、一处是 answer 包装，却统一用 y.get('answer') or y.get('tool_answer') 去取，结果都得到 None，于是误报 0 条；题面字段实际叫 input，却用 prompt 去取，也会得到空串并误报题面 0 条。引用检索还要看短名控制组：version_face_reading.py 的短名命中来自 _bak 旧副本的 usage 行；four_arm_verdict.py 另有 9 处只是 import 工具函数，并不是执行判决。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2611.17864",
>     "text": "ubspace of retained-data representations and steers forget-set representations toward the antipodes of answer-reinforcing reference representations. With these targets fixed, the r"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    }
>   ]
>  },
>  {
>   "idx": 67,
>   "query": "为什么比较训练语料与不同判决尺的词表分歧时，不能把某个方向简单解释成能力变化？请用 channel、event_type 和 classify 的具体对照，以及规则句槽位的读法约定来说明。",
>   "gold_answer": "表中 v6 站在训练这一侧，但具体对照并不支持直接归因：channel 题数训练为 75、v1 为 8、v2 为 6、v6 为 3；题面出现 channel 的比例训练是 0/75，而 v1、v2 及 v6 都是各自全部题出现。词表上训练用 investor 12 次，v1/v2 用 ir 2 次，v6 又是 investor 1 次。event_type 题数训练 27、v1/v2 各 15，v6 为 0，且该轴未进 v6；classify 题数/标签集数训练为 291/10，v1/v2 为 15/1，v6 为 48/6。另一方面，规则句落在训练里“契约句”占用的同一个槽位，因此 ≤227 的方向不可直接归因到能力；这个读法约定是在学生 T 臂尚未运行前写下的，且强调两边都读原文、不转述。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2608.06246",
>     "text": "ifficult to compare methods or describe how a trained model has been modified. This survey synthesizes the post-training adaptation literature and introduces a six-dimensional taxo"
>    },
>    {
>     "doc_id": "arxiv:2601.15888",
>     "text": "measured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same features before and after fine-tuning, correlates with greater performance improvement"
>    },
>    {
>     "doc_id": "arxiv:2601.03577",
>     "text": "al sparse posterior approximation and prior regularization from a Bayesian perspective, while simultaneously framing them as mechanisms to minimize routing ambiguity and maximize c"
>    },
>    {
>     "doc_id": "arxiv:2605.04515",
>     "text": "ounterparts. We further propose Physics-Anchored Reasoner (PhyAR), a lightweight training framework. Its Visually Anchored Reasoning Chain grounds physical attribution and judgment"
>    },
>    {
>     "doc_id": "arxiv:2610.21892",
>     "text": "direction is inferred as causal. The method requires neither regression fitting nor independence testing. After the empirical probability integral transform, its decisions are inva"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "Can we teach Large Language Models (LLMs) to refrain from hallucinating factual statements? In this paper we present a fine-tuning strategy that we call ConfQA, which can reduce ha"
>    },
>    {
>     "doc_id": "arxiv:2610.21892",
>     "text": "ree-weighted Bayes squared prediction errors plus a non-negative smoothness term of the regression function. As the bandwidth tends to zero, the weights become uniform and the smoo"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    }
>   ]
>  },
>  {
>   "idx": 68,
>   "query": "为什么“某族 8/8 更高”和“六轴为负”都不足以直接说明模型整体能力变强或蒸馏伤了能力？请分别说明各自的判定口径、机制解释和还缺的对照。",
>   "gold_answer": "前一组只在题面与多数口径下成立；最严的“映射·全对”口径是 6/8 更高、1/8 相等、1/8 更低。机制上，学生学的是该族的 gold 标签，不是教师能力；教师在该族本来只有 35.4%（strict）/66.7%（lenient），学生赢的是“这一族被明确教过”，不是整体更强。且 hard_ruler_v1 是 224 条的定向尺，不是 v6 卷；两尺族构成不同，v6 是 12 族×12，而本尺 magnet_collq 占 21.4%，因此这些数不得跨到 §6.2。后一组中，理由臂的 days 损失（−25 题）与已裁决的格式效应是同一件事，纯答案臂没有这个错配；所以目前只能记成“理由臂六轴为负”，不能推广成“蒸馏伤了一般能力”。判据是纯答案臂 arms_L0 在 mc4_exam_v3 上的分轴表：若只在 S1 为正、其余约 0，就是格式；若也六轴负，才是能力损失。该跑未跑，约需 12 分钟 GPU，且不在预注册三格内，须单独记。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.09803",
>     "text": "ngs demonstrate the value of graph difficulty-based ordering while showing that easy-to-hard progression is not universally optimal."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "QLoRA effectively combines low-bit quantization and LoRA to achieve memory-friendly fine-tuning for large language models (LLM). Recently, methods based on SVD for continuous updat"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "High-dimensional causal inference is often complicated by nuisance estimation errors that propagate into first-order bias in the target estimator. Density ratio estimation is centr"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 69,
>   "query": "在评估行业槽相关能力时，为什么必须区分“不同题面数”和“训练行数”，并且哪些组的结果才能支持泛化？无行业槽组和污染审计语料又提示了什么？",
>   "gold_answer": "因为 3 条指不同题面数，即 0045、0046、0047；训练行数却是 4，因为 norm_tax_0459 与 0045 逐字重复。所以预注册的“3 条”没过期，过期的只有“14→35”。泛化证据方面，A 组的名字逐字在训练里，不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化；D 组是无行业槽，学生落后。实体数还要看 JSON 的 _entities，避免把同一实体的 N 种措辞当独立样本。v3 污染审计所用语料 magnet_corpus_v3_contract_20261026 含 102 个 (industry,sw) 槽对、280 条行业训练行。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2506.02897",
>     "text": "y-aware baselines; the results show higher accuracy and faster convergence, indicating that the framework is both theoretically grounded and effective in practice."
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "inty-aware optimization workflow to design complex frequency-selective surfaces within the 20 - 30 GHz range, we increase the success rate of finding performant solutions from less"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "ng with problem complexity, which demonstrates that even the state-of-the-art LLMs have limited ability to generate solutions or formal programs. We present our detailed analysis a"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    }
>   ]
>  },
>  {
>   "idx": 70,
>   "query": "汇总评测结果时，为什么不能只看总体行或“结构审计通过/已裁决”的总数？请用那 20 道行业归属题的表现，以及一批 WorkBuddy 案例中的工具调用与候选标记说明哪些限定不能丢。",
>   "gold_answer": "因为 423 项本身不同质，单行汇总会掩盖一个干净结果：其中 20 项是 pr4_p3_name2code，题面问某只股票属于哪个申万一级行业，金标要求 6 位代码出现在 symbol 参数；教师在这 20 项上正确 0 次，而每个学生臂正确 15 到 19 次。其余 403 项携带教师真值，教师对了 385/403，而每个学生臂在这些项上都低于教师。WorkBuddy 一侧同样不能只看总数：raw/cases 有 10 条且 10/10 结构审计通过，但 v2d 实采 6 次工具调用，其中 data_fund_flow 被记 discarded，不用于评分也不写阻塞冲突，0 unresolved，资金面按台账百分比评分 2；下游 resolver 的 20 条裁决全为 resolved-like，其中 5 条为 resolved_tool_excluded_official_unavailable，且要保留 flags；dirty clean 10/10 只是 CANDIDATE_FLAGGED，待人工/QC，不自动入训，也没有 step_records。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "for complex objectives, ground responses in intermediate tool outputs, and orchestrate cross-domain workflows - capabilities not adequately evaluated by existing benchmarks that re"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2505.03380",
>     "text": "iption triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt forms further enables open-ended prompting, invalid-prompt rejection and flexible s"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2509.20271",
>     "text": "specific tasks, including 68 internal tasks and 24 external validation tasks, spanning 5 major clinical task categories: lesion detection, segmentation, classification, image retri"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "nd records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to $\\theta = 0.70$, we obtain five evolutionary generations, two new template famil"
>    }
>   ]
>  },
>  {
>   "idx": 71,
>   "query": "在构造评估中，为什么题量、教师准确率和多数票参考会决定某些题轴提前饱和或免于可采纳门？与此同时，从清洗到评测的管线又设置了哪些与泄漏、序列长度、拒答比例和预注册有关的具体约束？",
>   "gold_answer": "在 48 项且教师接近 0.97 时，0.97^48 = 0.23，约四分之一构造会在考虑任何学生之前饱和。保留下来的轴是单调用对单调用成本比较；它没有可采纳门，因为其参考不是教师多数票。管线方面，清洗只在 train 上做，设置两层泄漏隔离（strict quarantine / repair-audit 池），权重归一保留 raw，重算 self_check，检查 Call1 与 CoT/跨师一致，并按 pubDate/statDate/修订做 DB-PIT，missing 走 refusal，还保留负池与 manifest。语料层把 D1-schema 完整 memo JSON/字段块与 D1-CoT step_records（S1–S11 按 target_step 计 loss）分开，回放 10–15%，负样本/拒答至少 15–20%，并有 prompt+target+system≤seq 的硬闸、按桶丢弃和分布/多样性/独立组统计。评测层要求协议预注册、同题对盲测、规则金标加人评且双盲 κ≥0.6。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2506.05327",
>     "text": "ity -- a well-known limitation of depth-based representations. To tackle this issue, we introduce PM-Loss, a novel regularization loss based on a pointmap predicted by a pre-traine"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    }
>   ]
>  },
>  {
>   "idx": 72,
>   "query": "在一个同时涉及模型接入和训练数据冻结的上线检查里，删掉模型 key 对应变量并重启后，接口与手动草稿工坊各是什么状态？另外 Freeze v1.3 应由哪个文件取代 v1.2，并包含哪些记录项？",
>   "gold_answer": "删除该变量并重启后，接口返回 503，手动草稿工坊不受影响。Freeze v1.3 由 `_v2_freeze_1_3.json` 取代 v1.2，包含 split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination，以及 compliance hashes 和 stats snapshot。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.21413",
>     "text": "Null-Space Filtering for Data-Free Continual Model Merging: Preserving Stability, Promoting Plasticity"
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "Rethinking Machine Unlearning: Models Designed to Forget via Key Deletion"
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "Probing then Editing: A Push-Pull Framework for Retain-Free Machine Unlearning in Industrial IoT"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2602.13151",
>     "text": "nges that are too small to survive 4-bit quantization. We propose quantization-robust unlearning via low-rank adaptation (LoRA): we freeze the base model and concentrate unlearning"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    }
>   ]
>  },
>  {
>   "idx": 73,
>   "query": "在一次统计复核里，若测得 |t| > 5，按既定规则应先把结果当作什么；同时要追认面级合计，全部记录中只有哪几条行号、最后一条是哪条，且其后回到的算式是什么？",
>   "gold_answer": "遇到 |t| > 5 时应先把结果视为“尺子坏”。面级合计记录只有 3 条，分别是 `:3033`、`:3089`、`:3160`，最后一条是 `:3160`；其后回到的算式为 6 + 6 + 3 + 1 + 1 − 1 = 16。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2504.06803",
>     "text": "s inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an architecture that \\emph{dynamically} adjusts its computation along both \\emph{timest"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2504.06803",
>     "text": "Diffusion Transformer (DiT), an emerging diffusion model for visual generation, has demonstrated superior performance but suffers from substantial computational costs. Our investig"
>    }
>   ]
>  },
>  {
>   "idx": 74,
>   "query": "在复核 `sam_guard13` 的 `s20261013_evalcf6.json` 应落到哪个 Windows 目录时，也不能把档 C 的“没数据”等同于“测过为零”：对 USDCNY 重新取数后返回什么形态、含哪项、覆盖到哪段日期？",
>   "gold_answer": "`s20261013_evalcf6.json` 对应的 Windows 目录是 `C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`。档 C 的“没数据”不等于“测过为零”，该轴必须复核取数；USDCNY 被记为档 C 是因取数失败，但复测通过 `ak.currency_boc_sina('美元', …)` 能取得 `(3,193, 6)`，含央行中间价，覆盖 2015-01-29 至 2026-10-16。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "Large Language Models (LLMs) with extended context windows promise direct reasoning over long documents, reducing the need for chunking or retrieval. Constructing annotated resourc"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "a scarcity and distribution imbalance. We then leverage GroundingDINO to automatically generate spatial bounding box prompts by detecting local lesions. To unify tasks and resolve "
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "his threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code a"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "of either the draft or target models. Our code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "To address the performance limitations of the Segment Anything Model (SAM) in specific domains, existing works primarily adopt adapter-based one-step adaptation paradigms. However,"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx": 60, "label": "Not", "evidence": "top10均未出现TANQ或M3TQA，也无表格问答构建重点相关具体信息。", "doc_ids": []},
  {"idx": 61, "label": "Not", "evidence": "top10未提及AlignVLM或DPA，不涉及视觉—语言对齐中的语言先验处理。", "doc_ids": []},
  {"idx": 62, "label": "Not", "evidence": "top10未出现RPO或BRIDGE，无内部知识与检索知识使用依据的信息。", "doc_ids": []},
  {"idx": 63, "label": "Not", "evidence": "top10未出现FinBERT、金融新闻情绪或公告日收益等具体内容。", "doc_ids": []},
  {"idx": 64, "label": "Not", "evidence": "top10未提及EDC2-RAG或Zero-RAG，也无RAG冗余知识判别信号信息。", "doc_ids": []},
  {"idx": 65, "label": "Not", "evidence": "top10未出现CoT-RAG或Parrot，不涉及自然语言与程序式思维链机制。", "doc_ids": []},
  {"idx": 66, "label": "Not", "evidence": "top10无y_hard、answer字段读取、_bak旧副本或导入误报等核查信息。", "doc_ids": []},
  {"idx": 67, "label": "Not", "evidence": "top10未出现channel、event_type、classify对照或规则句槽位读法约定。", "doc_ids": []},
  {"idx": 68, "label": "Not", "evidence": "top10无8/8、六轴为负、hard_ruler_v1或纯答案臂对照等具体信息。", "doc_ids": []},
  {"idx": 69, "label": "Not", "evidence": "top10未涉及行业槽、不同题面数与训练行数、A/B/D组或污染审计语料。", "doc_ids": []},
  {"idx": 70, "label": "Not", "evidence": "top10无20道行业归属题、423项汇总或WorkBuddy工具调用与候选标记信息。", "doc_ids": []},
  {"idx": 71, "label": "Not", "evidence": "top10未涉及48项饱和、多数票参考、泄漏隔离、序列长度、拒答比例或预注册。", "doc_ids": []},
  {"idx": 72, "label": "Not", "evidence": "top10无模型key删除后503、草稿工坊状态或Freeze v1.3文件记录项信息。", "doc_ids": []},
  {"idx": 73, "label": "Not", "evidence": "top10无|t|>5规则、面级合计行号或算式6+6+3+1+1−1=16等信息。", "doc_ids": []},
  {"idx": 74, "label": "Not", "evidence": "top10无sam_guard13、evalcf6目录、USDCNY取数形态或央行中间价日期信息。", "doc_ids": []}
]
```
