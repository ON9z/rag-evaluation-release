# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及新语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于审计新语料是否泄漏旧结论，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 能完整回答且与 gold_answer 关键结论一致；Partial：含相关具体信息但不足以完整回答；Not：不能回答。不要仅因同主题给 Partial。只输出 JSON 数组，每项 {"idx":1000,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。
> 
> 待审条目：
> [
>  {
>   "idx": 1000,
>   "query": "事实核查开放域检索评测与检索器自身事实能力诊断在覆盖的检索难点上有何互补？",
>   "gold_answer": "FactIR把来自生产日志并经人工标注的数据建成真实开放域零样本检索评测，要求为需要支持或反驳的复杂主张寻找证据，并针对需要间接推理的主张；另一项工作则直接诊断检索器的事实能力，发现嵌入版本明显低于其基座语言模型，且候选池扩大时最强检索器的top-1准确率也会下降。前者提供面向复杂事实核查的任务级基准，后者揭示检索器自身能力和抗干扰方面的薄弱点，二者在评测难点上互补。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2509.23688",
>     "text": "ct this shift by directly comparing data across sites, conflicting with FL's privacy constraints. Domain Generalization (DG) offers a privacy-friendly alternative - learning site-i"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "The release of open-weight large language models (LLMs) creates a tension between advancing accessible research and preventing misuse, such as malicious fine-tuning to elicit harmf"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "flawed methodology rather than accelerating meaningful science. We introduce , a curated benchmark of 1,099 real research proposals, with source verified extraction, reviewer-deriv"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "key tasks such as pose-free reconstruction, dynamic 3D reconstruction, and 3D-aware image and video synthesis, highlighting their applications in digital humans, SLAM, robotics, an"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    }
>   ]
>  },
>  {
>   "idx": 1001,
>   "query": "面向可迁移图推理的两类知识图谱基础模型在统一表示机制上有何不同？",
>   "gold_answer": "SCR先在知识图谱上设计任务特定结构以统一不同任务拓扑，再用语义条件消息传递联合建模结构不变性与语义不变性；GraphOracle则把知识图谱转换为关系依赖图，以更少边显式编码组合模式，并用查询相关注意力学习关系与实体的归纳表示。两者都服务于向新图或新任务迁移，但前者侧重统一拓扑与结构—语义不变性建模，后者侧重关系依赖图与查询相关注意力。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "We introduce a generalizable and unified framework to synthesize view-consistent and temporally coherent avatars from a single image, addressing the challenging problem of single-i"
>    },
>    {
>     "doc_id": "arxiv:2509.20271",
>     "text": "ining data, limited model generalizability, and a lack of comprehensive evaluation across clinically relevant tasks. Here, we introduce VersaMammo, a versatile foundation model for"
>    },
>    {
>     "doc_id": "arxiv:2511.02826",
>     "text": "Foundation models trained on large-scale pathology image corpora have demonstrated strong transfer capabilities across diverse histopathology tasks. Building on this progress, we i"
>    },
>    {
>     "doc_id": "arxiv:2608.25773",
>     "text": "interest prediction and interaction prediction tasks."
>    },
>    {
>     "doc_id": "arxiv:2504.21336",
>     "text": "AI-generated findings with visual evidence (e.g., tiny lesions) in images and interpret the results of AI models. To address this challenge, we introduce UniBiomed, the first unive"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "Online novel view synthesis remains challenging, requiring robust scene reconstruction from sequential, often unposed, observations. We present ReCoSplat, an autoregressive feed-fo"
>    },
>    {
>     "doc_id": "arxiv:2604.14575",
>     "text": "se Generative Augmented Inference (GAI), a framework that treats AI outputs as general, potentially high-dimensional informative features for learning human labels rather than as s"
>    },
>    {
>     "doc_id": "arxiv:2504.21336",
>     "text": "UniBiomed: A Universal Foundation Model for Grounded Biomedical Image Interpretation"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "driving signals and the actual human subject, resulting in multi-view and temporal inconsistencies. Our approach bridges this gap by combining the reconstruction power of regressio"
>    }
>   ]
>  },
>  {
>   "idx": 1002,
>   "query": "不同提示设计会怎样影响LLM评判与人类评估的一致性？",
>   "gold_answer": "一项系统评估发现提示模板会显著影响LLM评判表现，且受测评判者与人类评价者只有中等一致性；另一项针对重要性权衡缺口的提示设计通过显式权重机制让评判者优先关注相关信息，使Human Alignment Rate平均提高6%。因此，提示设计既可改变评判总体稳定性与人机一致性，也能通过定向加权带来可测提升。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "WorldTree using different LLMs demonstrate that the proposed strategies yield significant improvements in autoformalisation (+18.46%, +34.2%, +39.77%) and explanation refinement (+"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Despite substantial advancements in aligning large language models (LLMs) with human values, current safety mechanisms remain susceptible to jailbreak attacks. We hypothesize that "
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    }
>   ]
>  },
>  {
>   "idx": 1003,
>   "query": "常规表示重塑与文本嵌入中的异常词元对下游嵌入任务表现有何不同影响？",
>   "gold_answer": "表示重塑类提取方法在所考虑的所有模型上都提升了STS和聚类表现，说明聚合与后处理可改善句子嵌入；而对粘性词元的检测与评估显示，它们会扰乱嵌入距离分布，并在聚类和检索等下游任务中造成最高50%的性能下降，且过度支配模型内部表示。两类现象分别体现嵌入构建的可优化性和词元级异常造成的可靠性风险。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "s paper, we show that aligning the manifold of routing weights with that of task embedding can effectively reduce the gap and improve MoE LLMs' generalization performance. Our meth"
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "ly, the regularization encourages the routing weights of each sample to be close to those of its successful neighbors (whose routing weights lead to correct answers) in a task embe"
>    },
>    {
>     "doc_id": "arxiv:2505.03380",
>     "text": "oop refinement enables efficient case-level correction when greater precision is required. These results establish SyRe as a generalizable foundation for scalable quantitative onco"
>    },
>    {
>     "doc_id": "arxiv:2503.06900",
>     "text": "2D supervisions. The proposed TriRenderer is fully differentiable, so that the rendering loss can supervise both texture and geometry encoding. Furthermore, the triplane representa"
>    },
>    {
>     "doc_id": "arxiv:2503.06900",
>     "text": "high-quality 3D object geometry and rendering results in the text-to-3D task."
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2605.10985",
>     "text": "etwork with differentiable Gumbel-softmax substructure pooling, to perform structure-aware message passing  learn coarse functional substructures for downstream prediction tasks. A"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "Sparse Mixture-of-Experts (MoE) have been widely adopted in recent large language models since it can efficiently scale up the model capability without increasing the inference cos"
>    }
>   ]
>  },
>  {
>   "idx": 1004,
>   "query": "显式CoT词元与激活空间干预在语言模型推理中的作用有何差异？",
>   "gold_answer": "显式CoT词元的实验显示，仅保留存储中间结果的词元即可获得相近表现，且把中间结果改为潜变量形式不影响性能，随机改动其值还会改变后续词元和最终答案，表明其像程序变量；激活空间干预则通过注入引导向量，无需自然语言提示就能诱导CoT式推理，并在多个推理基准上达到与常规CoT提示相当或更好的表现。前者以显式词元承载中间状态，后者直接在激活空间诱导推理模式。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2509.22720",
>     "text": "LayoutAgent: A Vision-Language Agent Guided Compositional Diffusion for Spatial Layout Planning"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2505.12094",
>     "text": "ing large language models. Theoretical verification shows that AP-Calculus not only extends but can also subsume traditional do-calculus for many practical applications, offering a"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "Speculative decoding accelerates Large Language Model (LLM) inference by verifying multiple drafted tokens in parallel. However, for Mixture-of-Experts (MoE) models, this paralleli"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "Large language models have transformed many applications but remain expensive to train. Sparse Mixture of Experts (MoE) addresses this through conditional computation, with Expert "
>    }
>   ]
>  },
>  {
>   "idx": 1005,
>   "query": "应如何为LLM评判选择提示模板以兼顾其可靠性和与人类评价的对齐？",
>   "gold_answer": "测试显示提示模板会显著影响LLM评判者的表现，且评判者与人类评价的对齐仅为中等；鉴于不同规模模型之间存在提示偏好一致性，可用较小模型为较大模型筛选有效模板，从而降低提示工程成本并达到候选最优模板的表现。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Recent advances in large language models (LLMs) have shown promise in formal theorem proving, yet evaluating semantic correctness remains challenging. Existing evaluations rely on "
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "Generative Skill Composition for LLM Agents"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 1006,
>   "query": "RPO与EDC2-RAG在处理检索到的外部内容时分别依赖什么信号来改进生成？",
>   "gold_answer": "RPO从检索相关性构造隐式表示并纳入奖励模型，使检索评估与回答生成合为一体，且在四个数据集上比普通RAG准确率高4-10%；EDC2-RAG则利用文档间潜在关系进行动态文档压缩，去除无关和冗余内容，并在知识问答与幻觉检测场景中取得一致提升。",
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
>     "doc_id": "arxiv:2605.13247",
>     "text": "EMO: Frustratingly Easy Progressive Training of Extendable MoE"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "by 82%. FastMTP requires only lightweight training and seamlessly integrates with existing inference frameworks, offering a practical and rapidly deployable solution for accelerati"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Large Language Models (LLMs) are increasingly being explored for building Agents capable of active environmental interaction (e.g., via tool use) to solve complex problems. Reinfor"
>    },
>    {
>     "doc_id": "arxiv:2501.11755",
>     "text": "sizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation models or further finetuning for a wide range of medical imaging applications."
>    }
>   ]
>  },
>  {
>   "idx": 1007,
>   "query": "SR-RAG与Zero-RAG在减少不必要的外部检索时分别依赖什么机制？",
>   "gold_answer": "SR-RAG让LLM在检索外部知识与表达自身参数知识之间动态选择，并用多任务目标联合优化知识来源选择、知识表达和回答生成，还以最近邻搜索提高来源决策准确性；Zero-RAG先用Mastery-Score识别并剪除语料中的冗余知识，再通过Query Router和噪声容忍调优减少无关文档干扰。",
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
>     "doc_id": "arxiv:2603.15802",
>     "text": "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "nced paradigm, explicitly decomposing the process into planning, execution, and revision stages to identify and refine unsupported claims. It employs minimal task-routing prompts t"
>    },
>    {
>     "doc_id": "arxiv:2510.10254",
>     "text": "Are Video Models Emerging as Zero-Shot Learners and Reasoners in Medical Imaging?"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "tation forms. Each task includes ground-truth equations, variable semantics, and synthetically sampled three dimensional data. Unlike prior SR datasets, our tasks reflect surface-l"
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "transformer that decouples instance-specific memorization from model weights. Here, unlearning corresponds to removing the instance-identifying key, enabling direct zero-shot forge"
>    },
>    {
>     "doc_id": "arxiv:2506.15566",
>     "text": "Compositionality is one of the fundamental abilities of the human reasoning process, that allows to decompose a complex problem into simpler elements. Such property is crucial also"
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "sults highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgent need for more robust defences against cross-modal threats."
>    }
>   ]
>  },
>  {
>   "idx": 1008,
>   "query": "GLoSS与CVGR²在生成推荐中利用稠密语义信息的方式有何不同？",
>   "gold_answer": "GLoSS以LLM生成查询并用语义搜索检索超出词面匹配的相关物品；CVGR²则构建多个独立SID视图，并以稠密表示补充量化时丢失的细粒度信息，还在生成与重排中融合多维预测。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "chieving competitive performance on standard audio-text retrieval benchmarks like Clotho and AudioCaps, while significantly surpassing existing methods in speech retrieval and clas"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "Contrastive Language Audio Pretraining (CLAP) is a widely-used method to bridge the gap between audio and text domains. Current CLAP methods enable sound and music retrieval in Eng"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "We introduce a generalizable and unified framework to synthesize view-consistent and temporally coherent avatars from a single image, addressing the challenging problem of single-i"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "of pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mi"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "GLAP: General contrastive audio-text pretraining across domains and languages"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    }
>   ]
>  },
>  {
>   "idx": 1009,
>   "query": "概念级提示修改与线性人格方向干预在引导大模型行为时的适用边界有何不同？",
>   "gold_answer": "ConceptX通过修改提示中的概念且无需重训练，在三个大模型上实现情感偏移和降低有害性；线性大五人格方向虽能有效探测特质，但引导效果依赖情境，仅在强制选择任务中稳定，在开放式生成或提示含额外上下文时影响有限。因此，前者通过概念级提示修改进行行为引导，后者的人格方向干预则明显受任务形式与上下文约束。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "ModHiFi: Identifying High Fidelity predictive components for Model Modification"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "The release of open-weight large language models (LLMs) creates a tension between advancing accessible research and preventing misuse, such as malicious fine-tuning to elicit harmf"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2510.00705",
>     "text": "Multimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long v"
>    },
>    {
>     "doc_id": "arxiv:2609.03565",
>     "text": "higher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic "
>    },
>    {
>     "doc_id": "arxiv:2509.22720",
>     "text": "LayoutAgent: A Vision-Language Agent Guided Compositional Diffusion for Spatial Layout Planning"
>    }
>   ]
>  },
>  {
>   "idx": 1010,
>   "query": "ClueAnchor与查询级扰动分析在定位RAG失效来源时各自覆盖什么环节？",
>   "gold_answer": "ClueAnchor针对检索内容未被充分利用以及证据隐式、分散或被噪声遮蔽的问题，抽取关键线索并生成、优选多条推理路径，对含噪或部分相关检索内容表现稳健；查询级扰动研究则覆盖输入查询质量这一环节，发现常用检索器在轻微查询变化下也会显著退化，并据此评估整个RAG流程。两者分别覆盖检索内容侧与查询侧的失效来源。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "n flight while earlier replies are still outstanding, and the cloud rejects stale requests before the target-model forward pass (the asynchronous schedule). At the query level, an "
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "and model merging without prescribing a replay allocation in advance. Replay concentrates on sources that are more vulnerable to forgetting and dynamically increases and redistribu"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "TreeFlash: Parallel AR-Approximation for Faster Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "FastEagle: Cascaded Drafting for Accelerating Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    }
>   ]
>  },
>  {
>   "idx": 1011,
>   "query": "扩充疾病本体及额外关联与结合临床记录训练，在改善医学知识图谱嵌入表现上的收益侧重点有何不同？",
>   "gold_answer": "在医学知识图谱嵌入中，丰富疾病本体语义仅带来小幅提升，而增加跨本体关联影响更大，且链接预测方法更能利用图谱语义并总体优于节点对分类；KEEP则先由知识图谱生成嵌入，再用患者记录做正则化训练，在保留本体关系的同时吸收真实世界经验模式，并兼顾多任务应用和较低计算需求。两者分别侧重图谱结构语义的扩充与临床实证数据的融合。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.01533",
>     "text": "A Diffusion-Based Method for Learning the Multi-Outcome Distribution of Medical Treatments"
>    },
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "ential to improve the accuracy and reliability of medical VLM-based analysis."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2504.21336",
>     "text": "mizing AI-assisted biomedical image analysis."
>    },
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": "potential to enhance clinical decision support and accelerate data-driven oncology research."
>    },
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "MEDIC-AD: Towards Medical Vision-Language Model's Clinical Intelligence"
>    },
>    {
>     "doc_id": "arxiv:2601.08078",
>     "text": "Deep learning-based automatic medical image segmentation plays a critical role in clinical diagnosis and treatment planning but remains challenging in few-shot scenarios due to the"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI: SVD-Partitioned Residual Initialization for Data-Constrained MoE Upcycling"
>    },
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "Lesion detection, symptom tracking, and visual explainability are central to real-world medical image analysis, yet current medical Vision-Language Models (VLMs) still lack mechani"
>    },
>    {
>     "doc_id": "arxiv:2504.21336",
>     "text": "n on 70 internal and 14 external datasets demonstrated the state-of-the-art performance of UniBiomed in diverse biomedical tasks, including image segmentation, disease recognition,"
>    }
>   ]
>  },
>  {
>   "idx": 1012,
>   "query": "主动话题转移框架与多粒度记忆系统在利用历史对话信息上的侧重点有何不同？",
>   "gold_answer": "主动话题转移框架以检索增强方式先总结并检索历史主题，再检测并生成话题转移，使对话在合适时机转向相关历史主题；多粒度记忆系统则针对单一粒度切分检索的不足，用高斯混合模型关联新旧记忆，并通过熵路由器选择合适粒度、再由大模型过滤检索结果，以兼顾信息完整性与噪声控制。前者侧重于主动对话的话题引导，后者侧重于长期记忆的关联与自适应选取。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "1K question-answer pairs, and is built upon Hema-Former, a multimodal module that bridges visual and textual representations at the hierarchy level for the different tasks (detecti"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributi"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "rom O(1) recall to O(N) reasoning). While the causal mechanism underlying this behavioral shift requires further investigation, our findings provide a dynamic weight-level counterp"
>    },
>    {
>     "doc_id": "arxiv:2502.19982",
>     "text": "d relation-reversed data. To rigorously evaluate generalisation, we introduce UGBench, the first comprehensive benchmark specifically designed to assess the unlearning of in-scope "
>    },
>    {
>     "doc_id": "arxiv:2507.12435",
>     "text": "nd prior post-hoc approaches. In doing so, TDA establishes a direct, scalable pathway toward rigorous causal inference within modern deep architectures for complex multi-parameter "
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
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    }
>   ]
>  },
>  {
>   "idx": 1013,
>   "query": "低资源机器翻译中，DALI与Tulun在领域适配策略上有何不同？",
>   "gold_answer": "在仅有宗教平行语料、双语词典和高资源目标领域单语语料的设定下，所测领域适配方法效果不一，其中最简单的DALI最有效，但人工评价仍提示需要更细致研究；Tulun则将神经机器翻译与大模型后编辑结合，由术语表和翻译记忆引导，无需模型微调，并在医疗、救灾等任务上较基线提高16.90至22.41个ChrF++点。两者分别体现资源受限设定下的简单适配方法选择与可协作的术语感知后编辑路线。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.20334",
>     "text": "Robotic manipulation has increasingly adopted vision-language-action (VLA) models, which achieve strong performance but typically require task-specific demonstrations and fine-tuni"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "and model merging without prescribing a replay allocation in advance. Replay concentrates on sources that are more vulnerable to forgetting and dynamically increases and redistribu"
>    },
>    {
>     "doc_id": "arxiv:2601.20334",
>     "text": "h for robotics systems to leverage actively maintained agent infrastructure and benefit directly from ongoing advances in frontier models. Code is available at this https URL"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "Continued pretraining enables language models to adapt to new domains and knowledge, but often at the cost of forgetting previously acquired capabilities. Replay can mitigate this "
>    },
>    {
>     "doc_id": "arxiv:2609.03565",
>     "text": "higher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic "
>    },
>    {
>     "doc_id": "arxiv:2504.16918",
>     "text": "OptimAI: Optimization from Natural Language Using LLM-Powered AI Agents"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2607.09287",
>     "text": "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "MoE-Spec: Expert Budgeting for Efficient Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 1014,
>   "query": "多智能体联合优化与紧凑线索选择在改进检索增强生成流程时的优化取向有何不同？",
>   "gold_answer": "多智能体联合优化把查询改写、检索、过滤和答案生成等模块视为协同智能体，以最终答案质量等统一奖励协调其目标；紧凑线索选择则采用最大提取与最小充分线索的取向，通过线索抽取、重排和截断为模型提供最少但充分的证据。前者侧重模块目标对齐与整体准确率，后者在保持问答提升的同时侧重降低推理成本与延迟。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learnin"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "Multi-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming "
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "In embodied artificial intelligence, enabling heterogeneous robot teams to execute long-horizon tasks from high-level instructions remains a critical challenge. While large languag"
>    },
>    {
>     "doc_id": "arxiv:2606.06685",
>     "text": "on, or category template. On synthetic subjects, RigPAPR matches the strongest baseline at the supervised view and exceeds mesh-based and Gaussian-splatting baselines at novel view"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "Continued pretraining enables language models to adapt to new domains and knowledge, but often at the cost of forgetting previously acquired capabilities. Replay can mitigate this "
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "Soup to go: mitigating forgetting during continual learning with model averaging"
>    },
>    {
>     "doc_id": "arxiv:2606.06685",
>     "text": "and spikes. Proximity attention point rendering (PAPR) instead carries no per-primitive shape; each pixel is recomposed at render time from the deformed primitives' positions, so t"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2503.06900",
>     "text": "2D supervisions. The proposed TriRenderer is fully differentiable, so that the rendering loss can supervise both texture and geometry encoding. Furthermore, the triplane representa"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {"idx":1000,"label":"Not","evidence":"候选仅泛涉事实核查/Claim验证，未提FactIR或检索器事实能力诊断","doc_ids":[]},
  {"idx":1001,"label":"Not","evidence":"均涉其他视觉、医学或图任务，未提SCR、GraphOracle及统一表示机制","doc_ids":[]},
  {"idx":1002,"label":"Not","evidence":"候选无LLM评判提示模板设计与人类评估一致性的具体信息","doc_ids":[]},
  {"idx":1003,"label":"Not","evidence":"候选均未见表示重塑或异常词元对STS、聚类、检索的影响","doc_ids":[]},
  {"idx":1004,"label":"Not","evidence":"候选未涉及显式CoT词元作用或激活空间诱导推理","doc_ids":[]},
  {"idx":1005,"label":"Not","evidence":"候选无评判提示模板选择、可靠性及人类评价对齐的相关结论","doc_ids":[]},
  {"idx":1006,"label":"Not","evidence":"候选未提RPO或EDC2-RAG，也无其检索信号与文档压缩机制","doc_ids":[]},
  {"idx":1007,"label":"Not","evidence":"候选未提SR-RAG或Zero-RAG及其减少不必要外部检索的机制","doc_ids":[]},
  {"idx":1008,"label":"Not","evidence":"候选未提GLoSS、CVGR²或生成推荐中的稠密语义利用方式","doc_ids":[]},
  {"idx":1009,"label":"Not","evidence":"候选未涉及概念级提示修改或线性人格方向干预的适用边界","doc_ids":[]},
  {"idx":1010,"label":"Not","evidence":"候选未提ClueAnchor或查询级扰动，无法定位两类RAG失效来源","doc_ids":[]},
  {"idx":1011,"label":"Not","evidence":"候选无疾病本体扩充、跨本体关联或临床记录训练KG嵌入的信息","doc_ids":[]},
  {"idx":1012,"label":"Not","evidence":"候选仅泛及记忆或遗忘，未提主动话题转移或多粒度记忆机制","doc_ids":[]},
  {"idx":1013,"label":"Not","evidence":"候选未提DALI、Tulun或低资源机器翻译领域适配策略","doc_ids":[]},
  {"idx":1014,"label":"Not","evidence":"候选未提多智能体联合优化或紧凑线索选择及其RAG优化取向","doc_ids":[]}
]
