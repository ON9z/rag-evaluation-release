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
>   "idx": 0,
>   "query": "结构化输入方法与基于压缩指令的压缩策略在缩短思维链的着力点上有何不同？",
>   "gold_answer": "结构化输入方法先把查询中的关键信息整理为简洁结构化上下文，再让模型仅基于该上下文推理，从而减少对无关细节的关注；它在算术应用题上把生成词元减少2–3倍同时保持与零样本思维链相当的准确率。压缩指令策略则体现出推理长度与准确率之间的普遍权衡，问题层面存在完成求解所需的最小词元阈值，且这类提示压缩距离理论极限尚远。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, w"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "performs simple plug-in approaches and existing baselines. Our method is highly relevant for decision-making where unobserved confounding can be problematic, such as in healthcare "
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth"
>    }
>   ]
>  },
>  {
>   "idx": 1,
>   "query": "语义条件消息传递与概率节点—关系等变在知识图谱基础模型跨图泛化中分别针对什么局限？",
>   "gold_answer": "语义条件消息传递针对传统知识图谱推理中的语义隔离，通过联合建模结构不变性与语义不变性来弥补；概率节点—关系等变则针对确定性等变限制模型表达能力的问题，通过保持分布层面的等变并引入随机化来区分结构相似但语义不同的关系，从而提升跨图泛化。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2509.25241",
>     "text": "Recent advancements in training paradigms for Large Language Models (LLMs) have unlocked their remarkable capabilities in natural language processing and cross-domain generalizatio"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "ModHiFi: Identifying High Fidelity predictive components for Model Modification"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2604.14575",
>     "text": "se Generative Augmented Inference (GAI), a framework that treats AI outputs as general, potentially high-dimensional informative features for learning human labels rather than as s"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers"
>    },
>    {
>     "doc_id": "arxiv:2512.06520",
>     "text": "Molecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established "
>    }
>   ]
>  },
>  {
>   "idx": 2,
>   "query": "多维度LLM反馈训练与基于自动指标的摘要评价在关注的质量维度上有何不同？",
>   "gold_answer": "多维度LLM反馈训练围绕人类偏好展开，强调摘要的忠实性、完整性和简洁性，并显示反馈质量、维度和粒度会影响偏好学习；基于自动指标的评测则用ROUGE类指标、BERTScore和METEOR等在多个数据集上考察所生成摘要的连贯性和信息性，并比较不同模型的优势与局限。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "AntiDote: Bi-level Adversarial Training for Tamper-Resistant LLMs"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "by 82%. FastMTP requires only lightweight training and seamlessly integrates with existing inference frameworks, offering a practical and rapidly deployable solution for accelerati"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2602.13151",
>     "text": "Quantization-Robust LLM Unlearning via Low-Rank Adaptation"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "Red-Teaming a Sovereign LLM, Its Reasoning and Its Training Stages"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 3,
>   "query": "用于股票走势预测的新闻情绪方法与价格时间序列技术分析方法在核心输入信息上有何不同？",
>   "gold_answer": "新闻情绪方法以股票新闻中的情绪特征为输入，用FinBERT提取情绪并配合LSTM预测市场走势，发现情绪是有效预测因素。价格时间序列技术分析则把历史股价转换成文本注释，通过语言推理轨迹与时间序列骨干模型生成预测，并借助专家评估推理轨迹。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "the time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benchmarks, such as M5 and electric price forecasting, that contain exogenous inform"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "ries analysis for the first time, leading to a generative tasks agnostic pre-training strategy. To this end, we develop the General Time-series Model (GTM), a unified MTS foundatio"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT-Eval benchmark. We find that large time series foundation models (TSFMs) systema"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "nstrained environments. In response to this growing tension between versatility and affordability, we propose SEMPO, a novel lightweight foundation model that requires pretraining "
>    },
>    {
>     "doc_id": "arxiv:2608.06246",
>     "text": "analysis. The survey concludes by identifying open challenges in evaluation, reproducibility, persistent inference-time adaptation, unlearning, multimodal adaptation, and governanc"
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "ate DSVD's effectiveness, achieving significant improvement in truthfulness (Quesetion-Answering) and factual accuracy (FActScore). Results show the DSVD can be further incorporate"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "h questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities an"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "The recent boom of large pre-trained models witnesses remarkable success in developing foundation models (FMs) for time series forecasting. Despite impressive performance across di"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    }
>   ]
>  },
>  {
>   "idx": 4,
>   "query": "提示工程结合对比微调的文本嵌入方案与跨语言最小对评测框架在语言覆盖范围上有何不同？",
>   "gold_answer": "提示工程与对比微调的适配方案结合多种词元聚合、任务提示和合成正对的资源高效微调，主要在英语聚类赛道上检验文本嵌入，并观察到微调使注意力从提示词转向语义相关词。跨语言最小对评测框架则借助AMR生成受控语义变化的最小对并配以目标语言翻译，覆盖275种以上语言，诊断不同语言、文本长度和语言现象下的语义表示差异。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2509.15389",
>     "text": "ch data with target-language text and minimal target-language speech data enables effective adaptation. Overall, this study provides practical insights into the LALM fine-tuning un"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it "
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "ocess Reward Model (PRM) adapted for this vision-language task. Our PRM predicts the factual correctness of each generated sentence, conditioned on clinical context and preceding t"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "Large Language Models (LLMs) with extended context windows promise direct reasoning over long documents, reducing the need for chunking or retrieval. Constructing annotated resourc"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "luations across 50 languages emphasize GLAP's advanced multilingual capabilities. Finally, multilingual sound and music understanding is evaluated across four languages. Checkpoint"
>    }
>   ]
>  },
>  {
>   "idx": 5,
>   "query": "推理时对比提示与双向量句子嵌入在语义表示策略上有何不同？",
>   "gold_answer": "推理时对比提示方法引入额外辅助提示，通过对比来引导原有提示把句子核心语义而非停用词等非必要信息编码进嵌入，且无需微调即可组合使用。双向量方法则为每个句子分别设置显式语义向量和隐式语义向量，使二者共存于同一空间，便于按任务选择所需语义。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.03577",
>     "text": "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "GateTS: Versatile and Efficient Forecasting via Attention-Inspired routed Mixture-of-Experts"
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "vated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gain"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "o MoE with EP, Multi-Head LatentMoE with HP trains up to 1.61\\times faster while having identical performance. With doubled granularity, it achieves higher overall performance whil"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "MA-LoT: Multi-Agent Lean-based Long Chain-of-Thought Reasoning enhances Formal Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "n be executed at variable widths. This enables conditional computation not only over which experts are activated, but also over how much of each expert is utilized. Consequently, a"
>    }
>   ]
>  },
>  {
>   "idx": 6,
>   "query": "代码生成中的对抗结构化提示与思维链的理论扰动传播分析，分别揭示了哪些鲁棒性表现？",
>   "gold_answer": "在代码生成任务中，经语义保真但结构对抗化的提示扰动后，模型准确率既可能大幅下降，也可能由于表层提示动态而上升，显示表现对提示表面结构敏感。理论分析则给出输入扰动与思维链输出波动的上界关系：允许的扰动上界随推理步数增加而增大，但即使推理过程无限延长也无法消除输入扰动的影响。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "rages logical expression translation to circumvent LLM safety systems. By converting harmful natural language prompts into formal logical expressions, LogiBreak exploits the distri"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "to produce a final attack prompt that reliably triggers harmful responses from the target black-box MLLMs. Specifically, VisCo achieves a toxicity score of 4.78 and an Attack Succe"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Despite substantial advancements in aligning large language models (LLMs) with human values, current safety mechanisms remain susceptible to jailbreak attacks. We hypothesize that "
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "encoding harmful textual semantics directly into visual inputs. However, in these approaches, the visual modality primarily serves as a trigger for unsafe behavior, often exhibitin"
>    }
>   ]
>  },
>  {
>   "idx": 7,
>   "query": "ParamMute与FaithfulRAG在应对参数知识与检索上下文冲突时，对参数知识分别采取何种处理策略？",
>   "gold_answer": "ParamMute将不忠实生成与中深层FFN的过度激活联系起来，通过抑制这些FFN的激活并校准模型向检索知识来减少对参数记忆的依赖；FaithfulRAG则批评强制压制参数知识会破坏内部知识结构，改为在事实层面识别冲突并用自我思考过程整合冲突事实后再生成。两者都针对参数知识与检索上下文的冲突，但前者以抑制相关FFN激活为手段，后者以显式建模和整合冲突为核心。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "in robust generalization across domains and question types. Building on this insight, we propose the Dual Neural Knowledge framework, which seamlessly select between internally par"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "ies of parameters for each gradient step. Furthermore, our method outperforms common merging techniques such as Task Arithmetic, TIES Merging, and WiSE-FT, as well as other penalty"
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2609.39839",
>     "text": "Class-Incremental Learning (CIL) aims to continuously learn new classes without forgetting previously acquired knowledge. Parameter-efficient fine-tuning with pre-trained models re"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2509.22263",
>     "text": "rases target knowledge and outperforms strong baselines across two practical retraining scenarios: (1) adversarial injection of private data, and (2) benign attack using an instruc"
>    }
>   ]
>  },
>  {
>   "idx": 8,
>   "query": "重排序模型在指令遵循与位置变化上的表现是否一致？",
>   "gold_answer": "重排序模型在两个维度上并非完全等同：在指令遵循上，重排序模型总体优于检索模型，但对某些文档属性仍存在挑战；在位置变化上，重排序模型与BM25比稠密嵌入和ColBERT式模型更稳健。因此，重排序模型虽在两处都相对占优，但指令遵循的全面性仍有限，不能把位置稳健性直接等同于全面指令遵循。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.14271",
>     "text": "ine how adaptation choices interact with validation protocols, calibration stability, multi-institutional deployment, and regulatory oversight. By reframing adaptation as a process"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "NextFlow: Unified Sequential Modeling Activates Multimodal Understanding and Generation"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "n be executed at variable widths. This enables conditional computation not only over which experts are activated, but also over how much of each expert is utilized. Consequently, a"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2612.34595",
>     "text": "through scene-aware probabilistic sampling. Given 3D anchors constructed from image features and estimated geometry, our sampling module jointly learns anchor selection and spatial"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    }
>   ]
>  },
>  {
>   "idx": 9,
>   "query": "ClinIQLink与IMB在数据构成和评估设计上有何关键差异？",
>   "gold_answer": "ClinIQLink由4,978条专家验证、医学来源支撑的问答对构成，覆盖七种题型，评估上以自动harness进行匹配或嵌入评分，并由医生小组审计顶尖模型回答；IMB则包含大规模意大利患者—医生论坛对话和医学专科考试多选题，评估比较多种LLM在开放与多选问答上的表现，并实验RAG和领域微调。两者都属医学问答基准，但前者强调专家校验、多题型与医生审计，后者强调非英语论坛数据、考试题和专门适配策略。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2505.12094",
>     "text": "xactly one intermediate node acts as a deconfounder while others serve as confounders, enabling optimal attribution of features to their corresponding labels. The framework formali"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "onsisting of 77 peer-reviewed problems developed by expert mathematicians. Each problem requires a detailed proof and is paired with subproblems that have final answers, supporting"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2603.14271",
>     "text": "Foundation models (FMs) have demonstrated strong transferability across medical imaging tasks, yet their clinical utility depends critically on how pretrained representations are a"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "IMProofBench: Benchmarking AI on Research-Level Mathematical Proof Generation"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "Assimilative Causal Inference"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "M, an adaptive workload selector, and a noise-aware multiple-imputation (NA+MI) procedure for confidence intervals from DP synthetic data. Because the workload is released once, th"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "Previous work on data privacy in federated learning systems focuses on privacy-preserving operations for data from users who have agreed to share their data for training. However, "
>    }
>   ]
>  },
>  {
>   "idx": 10,
>   "query": "EPPO与ORAC在探索机制上分别如何利用不确定性信息？",
>   "gold_answer": "EPPO在on-policy强化学习中用evidential神经网络建模critic的认知与偶然不确定性，使优势函数具有概率解释，从而支持乐观探索并缓解过拟合造成的可塑性下降；ORAC在风险规避约束强化学习中对奖励价值取上置信界、对风险成本取下置信界，并随成本是否超过安全约束调整权重，以在满足安全约束下探索不确定区域。两者都借不确定性信息推动探索，但EPPO侧重保持可塑性，ORAC侧重避免风险规避导致的次优策略。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "on episodes in a real environment with a physical robot, where we analyze the type of reasoning emerging from end-to-end training. In particular, we study the presence of realistic"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "in robust generalization across domains and question types. Building on this insight, we propose the Dual Neural Knowledge framework, which seamlessly select between internally par"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "n flight while earlier replies are still outstanding, and the cloud rejects stale requests before the target-model forward pass (the asynchronous schedule). At the query level, an "
>    },
>    {
>     "doc_id": "arxiv:2612.41086",
>     "text": "omic potentials (MLIPs) are central to materials discovery, yet typically must be retrained for each new material family"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2506.08900",
>     "text": "MIRAGE: Multimodal foundation model and benchmark for comprehensive retinal OCT image analysis"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "CollabSim: A CSCW-Grounded Methodology for Investigating Collaborative Competence of LLM Agents through Controlled Multi-Agent Experiments"
>    }
>   ]
>  },
>  {
>   "idx": 11,
>   "query": "多模态大语言模型视觉与语言信息整合不佳的症结可分别归到哪些环节？",
>   "gold_answer": "可分别归到两类环节：一类在视觉编码之后的信息利用与整合，即视觉编码器已能捕获物理合理性线索，但语言模型未能有效利用这些信息，限制不在视觉组件；另一类在训练中的语言先验匹配，即模型固有语言先验与训练数据语言先验冲突，导致适应样本语言风格、视觉—语言对齐次优，可通过代理语言模型解耦并以视觉相关性动态调整损失来缓解。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "Video-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: so"
>    },
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "With the emergence of strong vision language capabilities, multimodal large language models (MLLMs) have demonstrated tremendous potential for real-world applications. However, the"
>    },
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "Lesion detection, symptom tracking, and visual explainability are central to real-world medical image analysis, yet current medical Vision-Language Models (VLMs) still lack mechani"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": ". REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, th"
>    },
>    {
>     "doc_id": "arxiv:2502.19982",
>     "text": "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models"
>    },
>    {
>     "doc_id": "arxiv:2509.15389",
>     "text": "Large Audio Language Models (LALMs) have emerged as powerful tools for speech-related tasks but remain underexplored for fine-tuning, especially with limited speech data. To bridge"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models"
>    }
>   ]
>  },
>  {
>   "idx": 12,
>   "query": "动态聚类文档压缩与线索锚定推理分别依靠什么机制处理含噪或冗余的检索内容？",
>   "gold_answer": "EDC2-RAG 利用文档间潜在关系并同时删除不相关信息和冗余内容来压缩检索文档；ClueAnchor 先从检索内容抽取关键线索，并在不同知识配置下生成多条推理路径，再依据给定上下文通过奖励式偏好优化选出最合适路径，因而对噪声或部分相关内容更具韧性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "upport long sequences, we propose a hybrid KV cache compression strategy combining early-layer truncation with chunk-level selective retention, reducing the KV cache size by over 9"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "amic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability through real-time hallucination detection and efficient error correction. DSVD int"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2508.10404",
>     "text": "mechanisms, revealing persistent vulnerabilities in current NLP this http URL, the method's effectiveness varies across prompts and layers, and its generalizability to other archit"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2602.08607",
>     "text": "VocalNet-MDM: Accelerating Streaming Speech LLM via Self-Distilled Masked Diffusion Modeling"
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifi"
>    }
>   ]
>  },
>  {
>   "idx": 13,
>   "query": "长链思维的分块压缩与推理效率基准在评价目标上存在怎样的互补关系？",
>   "gold_answer": "R1-Compress 通过片段内压缩和片段间搜索选出短而连贯的序列，目标是减少 token 用量同时保持相近推理准确率；Think-Bench 则把推理过程、结果质量和思维链特征分开考察，并揭示模型在简单问题上仍生成冗长链、思维链质量高不等于效率高。二者一方面给出缩短序列并保持准确性的方法，另一方面提供识别冗余并区分质量与效率的评测依据。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifi"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2612.38485",
>     "text": "optimal, since the ranking of candidates at each position remains the same regardless of the preceding token. We observe that recent block diffusion drafters include modules that s"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "ism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerativ"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "ly decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a multi-turn visual storytelling sequence of images and text using Stable Diffusion, g"
>    },
>    {
>     "doc_id": "arxiv:2506.08900",
>     "text": "asks. The comparison with general and specialized FMs and segmentation methods shows the superiority of MIRAGE in both types of tasks, highlighting its suitability as a basis for t"
>    }
>   ]
>  },
>  {
>   "idx": 14,
>   "query": "LLM 评判者在测试时扩展流程与真实开放任务中分别暴露出的可靠性局限是什么？",
>   "gold_answer": "在测试时扩展中，LLM 评判者虽可在响应重排上与结果奖励模型竞争，但在步骤级束搜索中持续弱于过程奖励模型，其自然语言评语目前也无助于把生成器引向更好回答；在真实开放任务中，已校准评判者常与人类判断弱相关甚至负相关。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "summarization, math word problems, and contradiction detection. Experimental results show that HalluClean significantly improves factual consistency and outperforms competitive bas"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "Recursive Semantic Divergence for LLM Agent Consistency"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "Recent LLM agents benefit from skills for solving complex tasks. Skills encapsulate modular packages of procedural knowledge and instructions for performing specialized tasks, such"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "nges. Currently, this emerging field lacks in-depth exploration into RL approaches specifically tailored for the LLM Agent context, alongside a scarcity of flexible and easily exte"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "ng, and task completion. Experiments on 20 advanced LLMs reveal persistent challenges in MCP-Bench. Code and data: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "The release of open-weight large language models (LLMs) creates a tension between advancing accessible research and preventing misuse, such as malicious fine-tuning to elicit harmf"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":0,"label":"Not","evidence":"候选均为推测解码、量化或持续学习，未涉及结构化输入与压缩指令。","doc_ids":[]},
  {"idx":1,"label":"Not","evidence":"候选未涉及知识图谱推理、语义条件消息传递或概率节点关系等变。","doc_ids":[]},
  {"idx":2,"label":"Not","evidence":"候选均为LLM加速、智能体或安全，未涉及多维偏好反馈与摘要指标评价。","doc_ids":[]},
  {"idx":3,"label":"Not","evidence":"候选仅泛谈时间序列预测，未涉及新闻情绪、FinBERT或技术分析文本化。","doc_ids":[]},
  {"idx":4,"label":"Not","evidence":"候选未涉及对比微调文本嵌入、任务提示或跨语言最小对评测框架。","doc_ids":[]},
  {"idx":5,"label":"Not","evidence":"候选集中于MoE、推测解码等，未涉及对比提示或双向量句子嵌入。","doc_ids":[]},
  {"idx":6,"label":"Not","evidence":"候选涉及越狱或解码加速，未给出代码生成对抗提示与思维链扰动界。","doc_ids":[]},
  {"idx":7,"label":"Not","evidence":"候选未出现ParamMute、FaithfulRAG，也无FFN抑制或冲突事实整合策略。","doc_ids":[]},
  {"idx":8,"label":"Not","evidence":"候选未涉及重排序模型的指令遵循或位置变化稳健性比较。","doc_ids":[]},
  {"idx":9,"label":"Not","evidence":"候选无ClinIQLink或IMB数据构成、题型及医生审计/适配评估信息。","doc_ids":[]},
  {"idx":10,"label":"Not","evidence":"候选未涉及EPPO、ORAC或认知不确定性、风险约束下的探索机制。","doc_ids":[]},
  {"idx":11,"label":"Not","evidence":"候选仅泛涉多模态或视频语言，未说明视觉信息整合或语言先验匹配症结。","doc_ids":[]},
  {"idx":12,"label":"Not","evidence":"候选无EDC2-RAG或ClueAnchor，也未涉及文档去冗与线索锚定推理。","doc_ids":[]},
  {"idx":13,"label":"Not","evidence":"候选未涉及R1-Compress、Think-Bench或长链思维压缩与效率评测互补。","doc_ids":[]},
  {"idx":14,"label":"Not","evidence":"候选未涉及LLM评判者在测试时扩展、步骤束搜索或开放任务中的可靠性。","doc_ids":[]}
]
```
