# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及新语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于审计新语料是否泄漏旧结论，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 能完整回答且与 gold_answer 关键结论一致；Partial：含相关具体信息但不足以完整回答；Not：不能回答。不要仅因同主题给 Partial。只输出 JSON 数组，每项 {"idx":1000,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。
> 
> 待审条目：
> [
>  {
>   "idx": 1015,
>   "query": "显式推理模型使用链式思维提示的准确率收益和计算开销，与LRMs的推理效率与结果质量相比有何共同问题？",
>   "gold_answer": "大型推理模型在简单问题上会生成不必要地冗长的推理链，许多模型虽有较高链式思维质量却效率偏低；显式推理模型接受链式思维提示时准确率往往只有边际收益甚至没有提升，却显著增加生成时间和词元消耗，两者都呈现推理质量或形式上更长的思考与成本效率不匹配的问题。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, w"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "rformance due to erroneous predictions in data-sparse regions. Here, we introduce and validate a fundamentally different paradigm of Physics-Informed Uncertainty, where the degree "
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    }
>   ]
>  },
>  {
>   "idx": 1016,
>   "query": "对比提示干预与嵌入空间几何分析在判断句子嵌入质量上的侧重点有何不同？",
>   "gold_answer": "前者通过对比辅助提示引导现有提示编码句子核心语义、减少非必要信息，从而提升现有基于提示的方法在STS任务和下游分类上的表现；后者考察不同方式得到的句子嵌入，发现其嵌入空间的余弦几何不能预测多项任务上的相对表现，语言信息更多体现在不同维度的加权组合中。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "spired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending "
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "ed machine learning framework that allows for valid prediction intervals when only a subset of confounders is measured in the target population, a common challenge referred to as r"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "ocess Reward Model (PRM) adapted for this vision-language task. Our PRM predicts the factual correctness of each generated sentence, conditioned on clinical context and preceding t"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "h questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities an"
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "s paper, we show that aligning the manifold of routing weights with that of task embedding can effectively reduce the gap and improve MoE LLMs' generalization performance. Our meth"
>    }
>   ]
>  },
>  {
>   "idx": 1017,
>   "query": "在RAG流程中，参数知识与检索知识的协调和输入查询的变化分别作用于哪个环节？",
>   "gold_answer": "参数知识与检索知识的协调问题出现在生成前，模型在两类知识冲突或不可靠时难以平衡，可用BRIDGE选择信任内部知识、外部知识或拒答；输入查询变化则作用于查询和检索层面，轻微变化就可能使常用检索器明显退化，并影响端到端问答。",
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
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "uided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain "
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    }
>   ]
>  },
>  {
>   "idx": 1018,
>   "query": "Finetune-RAG与Zero-RAG在缓解检索知识干扰时，对模型适配和外部语料处理的侧重点有何不同？",
>   "gold_answer": "Finetune-RAG通过模仿真实不完美检索的RAG训练数据微调模型，以抵制无关检索内容引发的幻觉，并使事实准确率比基座模型提高21.2%；Zero-RAG则用Mastery-Score裁剪外部语料中的冗余知识，再以查询路由器和噪声容忍调优减少无关文档干扰、更多利用模型内部知识，实现约30%的语料裁剪和22%的检索加速。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.25241",
>     "text": "Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge"
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "ation. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding models) with solution generation (by MoE LLMs). In experiments, we finetune router"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "chieving competitive performance on standard audio-text retrieval benchmarks like Clotho and AudioCaps, while significantly surpassing existing methods in speech retrieval and clas"
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "te that PTE achieves an excellent balance between unlearning effectiveness and model utility across multiple general and industrial benchmarks such as CWRU and SCUT-FD."
>    },
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": ", successfully resolving complex contextual ambiguities and heterogeneous reporting formats that challenge traditional extraction methods including rule-based natural language proc"
>    },
>    {
>     "doc_id": "arxiv:2510.10254",
>     "text": "Are Video Models Emerging as Zero-Shot Learners and Reasoners in Medical Imaging?"
>    }
>   ]
>  },
>  {
>   "idx": 1019,
>   "query": "在文本嵌入适配中，结合提示工程与对比微调的方案和采用自监督增强的方案在数据条件与适用表现上有何不同？",
>   "gold_answer": "结合提示工程并基于合成正例做对比微调的方案，通过适配解码器LLM的聚合方式、任务提示和文本级增强来形成竞争性的聚类嵌入；采用自监督增强的方案则比较数据增强策略，发现裁剪明显优于随机失活，且域内短时微调即可得到高质量嵌入，但域外数据上仍明显低于监督先进模型。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2603.14271",
>     "text": "ine how adaptation choices interact with validation protocols, calibration stability, multi-institutional deployment, and regulatory oversight. By reframing adaptation as a process"
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "Inverse design is a central goal in much of science and engineering, including frequency-selective surfaces (FSS) that are critical to microelectronics for telecommunications and o"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "WorldTree using different LLMs demonstrate that the proposed strategies yield significant improvements in autoformalisation (+18.46%, +34.2%, +39.77%) and explanation refinement (+"
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "ocess Reward Model (PRM) adapted for this vision-language task. Our PRM predicts the factual correctness of each generated sentence, conditioned on clinical context and preceding t"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "GateTS: Versatile and Efficient Forecasting via Attention-Inspired routed Mixture-of-Experts"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "To address the performance limitations of the Segment Anything Model (SAM) in specific domains, existing works primarily adopt adapter-based one-step adaptation paradigms. However,"
>    }
>   ]
>  },
>  {
>   "idx": 1020,
>   "query": "长文档分块重排与科学检索紧凑特征重排方案在候选覆盖和细粒度相关性上的取舍有何不同？",
>   "gold_answer": "分块重排把文档切成短块离线编码，以查询—块相似度聚合和Top-k交互精化降低长文档交叉编码开销并提升排序，同时暴露贡献块；紧凑特征重排则离线提取类别、章节、关键词等特征先扩大候选覆盖，再对入选候选全文精排，从而提升科学检索表现。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "Mixture of Experts (MoE) models scale capacity but often suffer from representation collapse and gradient instability. We propose Dynamic Subspace Composition (DSC), a framework th"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2612.34595",
>     "text": "through scene-aware probabilistic sampling. Given 3D anchors constructed from image features and estimated geometry, our sampling module jointly learns anchor selection and spatial"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "e-Gated Simplex Interpolation to ensure continuity at the identity. Unlike standard Mixture-of-LoRAs, which incurs O(M rd) parameter complexity by retrieving independent rank-r mat"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Block-diffusion drafters have recently shown strong potential for speculative decoding by predicting multiple future-token distributions in a single forward pass. To exploit these "
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifi"
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "ly, the regularization encourages the routing weights of each sample to be close to those of its successful neighbors (whose routing weights lead to correct answers) in a task embe"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "a novel weighted best-of-N selection process on the MIMIC-CXR test set, our PRM show relative improvements in clinical metrics of 7.4% for F1-CheXbert and 0.6% for BERTScore. These"
>    }
>   ]
>  },
>  {
>   "idx": 1021,
>   "query": "TaciTree的层级摘要检索与MemGAS的多粒度记忆选择在长期对话历史的信息组织与检索方式上有何不同？",
>   "gold_answer": "TaciTree把长期对话历史组织成多级摘要树，并通过逐层选择相关细节的检索方式处理隐式上下文依赖；MemGAS则构造多粒度记忆单元，用高斯混合模型关联新旧记忆，并由熵路由器按查询自适应选择粒度后再经LLM过滤，在多个长期记忆基准的问答和检索上优于现有方法。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "1K question-answer pairs, and is built upon Hema-Former, a multimodal module that bridges visual and textual representations at the hierarchy level for the different tasks (detecti"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memor"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    }
>   ]
>  },
>  {
>   "idx": 1022,
>   "query": "这两种排序方法在生成最终排序分数时分别把与输入相关的计算放在哪一环节？",
>   "gold_answer": "前者用候选聚合编码器压缩全局候选信息并以缓存嵌入内积排序，同时把额外推理放在测试时扩展环节，对分区条件化的查询嵌入集成排序分数；后者先由线性教师给出位置固定的分数，再蒸馏到能依据上下文学习物品影响变化的神经学生，并可组合师生分数进行排序。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "ng methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that merges currently training models with earlier checkpoints during the course of "
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "Soup to go: mitigating forgetting during continual learning with model averaging"
>    },
>    {
>     "doc_id": "arxiv:2504.06803",
>     "text": "Diffusion Transformer (DiT), an emerging diffusion model for visual generation, has demonstrated superior performance but suffers from substantial computational costs. Our investig"
>    },
>    {
>     "doc_id": "arxiv:2503.09675",
>     "text": "ch often only works with specific network structures. To address this issue, we discover a new statistical relationship in the transition operator between adjacent steps, focusing "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks"
>    }
>   ]
>  },
>  {
>   "idx": 1023,
>   "query": "这两种思维链研究对内部推理过程的刻画方式有何不同？",
>   "gold_answer": "一种研究通过保留保存中间结果的词元并随机干预其数值，观察到后续推理与最终答案随之改变，从而把 CoT 词元类比为程序变量来揭示局部依赖；另一种研究用词元嵌入的谱分析聚类出语义潜状态，并将步骤进展建模为马尔可夫链以刻画全局转移结构。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "rst, learnable anomaly-aware tokens (<Ano>) encourage the model to focus on abnormal regions and build more discriminative lesion centered representations. Second, inter image diff"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "ntain shared task understanding, balance individual and collective incentives, and repair misalignment as interaction unfolds. Decades of research in Computer-Supported Cooperative"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2512.06520",
>     "text": "Molecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established "
>    },
>    {
>     "doc_id": "arxiv:2506.21401",
>     "text": "optimization gap between disconnected stages. However, parametric curves inherently lack suitability for rendering-based multi-view optimization, necessitating a complementary repr"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "1K question-answer pairs, and is built upon Hema-Former, a multimodal module that bridges visual and textual representations at the hierarchy level for the different tasks (detecti"
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "Automating radiology report generation with Large Vision-Language Models (LVLMs) holds great potential, yet these models often produce clinically critical hallucinations, posing se"
>    },
>    {
>     "doc_id": "arxiv:2601.03577",
>     "text": "al sparse posterior approximation and prior regularization from a Bayesian perspective, while simultaneously framing them as mechanisms to minimize routing ambiguity and maximize c"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "IMProofBench: Benchmarking AI on Research-Level Mathematical Proof Generation"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "ed, multi-task, multi-modal reasoning across the complexities of digital hematopathology. To overcome these limitations, we propose Uni-Hema, a multi-task, unified model for digita"
>    }
>   ]
>  },
>  {
>   "idx": 1024,
>   "query": "这两套信息检索评测基准各自侧重考察哪类模型能力？",
>   "gold_answer": "一套基准由大模型自动生成覆盖多任务、多领域和多语言的数据并持续扩充，用于跨域通用检索模型评估；另一套聚焦多条件检索，系统考察检索与重排模型的多条件鲁棒性、相关性单调排序和查询格式敏感性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.08900",
>     "text": "asks. The comparison with general and specialized FMs and segmentation methods shows the superiority of MIRAGE in both types of tasks, highlighting its suitability as a basis for t"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "ir data suits TSFM approaches or whether simpler, cheaper models suffice. We demonstrate that \\Omega stratifies model performance predictably, offering a practical first-pass filte"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "failures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's outp"
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "om one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-state information, allowing probabilistic, distributional, and semantic evidence to"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "As the mathematical capabilities of large language models (LLMs) improve, it becomes increasingly important to evaluate their performance on research-level tasks at the frontier of"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2506.08900",
>     "text": "MIRAGE: Multimodal foundation model and benchmark for comprehensive retinal OCT image analysis"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "Video-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: so"
>    },
>    {
>     "doc_id": "arxiv:2501.17901",
>     "text": "ntation aims to provide richer information than purely sequence-based models and better efficiency than structural ones. Across 132 datasets, including LRGB and five other peptide "
>    }
>   ]
>  },
>  {
>   "idx": 1025,
>   "query": "这两种推荐方法分别利用用户的哪类信息来引导推荐过程？",
>   "gold_answer": "一种方法从用户历史生成候选集合并在注入阶段把它转成偏好对齐的直觉嵌入，以初始化并引导潜空间推理；另一种方法在冻结推荐器的情况下用组合式请求读取器解析用户的自然语言偏好属性与约束数量，再借候选树前瞻让满足约束的条目保留下来。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.02102",
>     "text": "eometric regularization is introduced to couple rendered depth gradients with normal information, supervising Gaussian rotation, scale, and position to improve point cloud and surf"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "different deployment settings. The proposed method, namely XShare, requires no retraining and dynamically adapts to each batch by maximizing the total gating score of selected expe"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "Previous work on data privacy in federated learning systems focuses on privacy-preserving operations for data from users who have agreed to share their data for training. However, "
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "ng methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that merges currently training models with earlier checkpoints during the course of "
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency"
>    },
>    {
>     "doc_id": "arxiv:2610.39180",
>     "text": "ation is that tasks often share subgoals whose completion can be assessed independently of overall task success. We therefore introduce an outcome-grounded subgoal experience that "
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "Although LLMs exhibit strong reasoning capabilities, existing training methods largely depend on outcome-based feedback, which can produce correct answers with flawed reasoning. Pr"
>    },
>    {
>     "doc_id": "arxiv:2503.03684",
>     "text": "central server to crop the gradients that have the l lowest norms and h highest norms. TNBS functions as a screening tool to filter out potential malicious participants whose gradi"
>    }
>   ]
>  },
>  {
>   "idx": 1026,
>   "query": "两类金融推理方法分别借助什么机制来引导模型的金融判断？",
>   "gold_answer": "一类方法通过提示策略并融入语义新闻信息，使 ChatGPT 在推理中给出更可解释的预测并克服行为偏差；另一类方法把经济预测映射到情绪、技术分析和时机等概念并比较重要性，还能在保持整体表现的同时调节模型的风险厌恶、乐观或悲观倾向，以纠正或模拟偏差。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "MoE-Spec: Expert Budgeting for Efficient Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "om one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-state information, allowing probabilistic, distributional, and semantic evidence to"
>    },
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "g curves into the scanning mechanism of the Mamba State Space Model (SSM) to maximize the preservation of spatial locality in 3D data, a property critical for medical image analysi"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "s CNNs and well-trained Transformers (which, contrary to existing literature, we find exhibit Lipschitz continuity). This motivates using the locally reconstructive behavior of com"
>    },
>    {
>     "doc_id": "arxiv:2505.12094",
>     "text": "ing large language models. Theoretical verification shows that AP-Calculus not only extends but can also subsume traditional do-calculus for many practical applications, offering a"
>    },
>    {
>     "doc_id": "arxiv:2510.13080",
>     "text": "tions in diffusion models and offer new insights into the investigation of hallucination phenomena in image generation."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    }
>   ]
>  },
>  {
>   "idx": 1027,
>   "query": "检索与重排在工具框架层面和单一嵌入模型层面的整合方式各侧重解决什么瓶颈？",
>   "gold_answer": "Rankify 在工具框架层面针对方案分散、缺少统一实现及难以在一致环境中比较评估的问题，把稠密与稀疏检索、先进重排模型、RAG 流程和预检索基准数据纳入同一套模块化工具；E²Rank 在单一嵌入模型层面针对嵌入检索保真度不足与专用重排器成本高的问题，通过列表式排序目标继续训练同一文本嵌入模型，使其同时完成检索与列表式重排并保持低延迟。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "Recent studies suggest that Visual Language Models (VLMs) hold great potential for tasks such as automated medical diagnosis. However, processing complex three-dimensional (3D) mul"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "h questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities an"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "ain on a single-task and single dataset models, across diverse hematological tasks, while providing interpretable, morphologically relevant insights at the single-cell level. Our f"
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "te that PTE achieves an excellent balance between unlearning effectiveness and model utility across multiple general and industrial benchmarks such as CWRU and SCUT-FD."
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "onsisting of 77 peer-reviewed problems developed by expert mathematicians. Each problem requires a detailed proof and is paired with subproblems that have final answers, supporting"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "e in an agentic framework with tools like web search for literature review and mathematical software such as SageMath. Our results show that current LLMs can already solve a signif"
>    }
>   ]
>  },
>  {
>   "idx": 1028,
>   "query": "多模块检索增强生成与检索后可信响应框架分别把什么信号作为决策依据？",
>   "gold_answer": "MMOA-RAG 把最终答案的 F1 分数等作为统一奖励，让查询改写、检索、文档过滤和答案生成等组件作为协同强化学习代理朝同一目标优化；BRIDGE 则用软偏置自适应加权知识收集与最大软偏置决策树，评估内外部知识并选择信任内部、信任外部或拒答等响应策略。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2509.25080",
>     "text": "ut but also the regression model's prediction, providing a task-aware reliability score. Across numerous scientific datasets, including PDE datasets, satellite imagery and brain tu"
>    },
>    {
>     "doc_id": "arxiv:2602.08607",
>     "text": "VocalNet-MDM: Accelerating Streaming Speech LLM via Self-Distilled Masked Diffusion Modeling"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    }
>   ]
>  },
>  {
>   "idx": 1029,
>   "query": "长链思维成本控制中 token 作用机制与任务级推理模式选择分别提供什么着力点？",
>   "gold_answer": "在 token 层面，CoT 中只有保存中间结果的 token 对性能起关键作用，保留这些 token 即可达到相近表现，中间结果也可改用潜在形式存储，随机改动其值还会连带改变后续 CoT 与最终答案，因此可聚焦于承载中间结果的部分；在任务层面，可先用监督微调赋予长短链能力，再以结合题目复杂度的自适应组奖励和基于 logit 的模式切换损失进行强化学习，使模型自主选择短链或长链推理。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "ivation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore m"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "nsistency in agent behavior across executions. Separately, agent behavior is analyzed either at the token level using probability distributions or at the single-response level usin"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "loys a speculation-and-selection scheme that first constructs candidate token trees for each request and then dynamically selects tokens to meet individual SLO constraints while op"
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {"idx":1015,"label":"Not","evidence":"top10无CoT准确率收益、开销或LRM效率质量不匹配内容","doc_ids":[]},
  {"idx":1016,"label":"Not","evidence":"top10无句子嵌入、对比提示干预或嵌入几何分析相关内容","doc_ids":[]},
  {"idx":1017,"label":"Not","evidence":"top10无参数/检索知识协调、BRIDGE或查询变化检索退化","doc_ids":[]},
  {"idx":1018,"label":"Not","evidence":"top10无Finetune-RAG或Zero-RAG机制与裁剪加速信息","doc_ids":[]},
  {"idx":1019,"label":"Not","evidence":"top10无文本嵌入适配、对比微调或自监督增强策略","doc_ids":[]},
  {"idx":1020,"label":"Not","evidence":"top10无分块重排、紧凑特征重排或科学检索候选细排内容","doc_ids":[]},
  {"idx":1021,"label":"Not","evidence":"top10仅在长期记忆等主题偶有近似，未涉及TaciTree或MemGAS","doc_ids":[]},
  {"idx":1022,"label":"Not","evidence":"top10无候选聚合缓存内积、测试时扩展或教师蒸馏排序信息","doc_ids":[]},
  {"idx":1023,"label":"Not","evidence":"top10无CoT词元干预、潜状态谱聚类或马尔可夫链刻画","doc_ids":[]},
  {"idx":1024,"label":"Not","evidence":"top10无两套信息检索评测基准及其模型能力侧重点","doc_ids":[]},
  {"idx":1025,"label":"Not","evidence":"top10无用户历史直觉嵌入或自然语言偏好约束推荐方法","doc_ids":[]},
  {"idx":1026,"label":"Not","evidence":"top10无金融判断提示新闻或情绪技术择时偏差调节内容","doc_ids":[]},
  {"idx":1027,"label":"Not","evidence":"top10无Rankify/E²Rank及框架统一或嵌入检索重排瓶颈","doc_ids":[]},
  {"idx":1028,"label":"Not","evidence":"top10无MMOA-RAG统一奖励或BRIDGE知识可信决策内容","doc_ids":[]},
  {"idx":1029,"label":"Not","evidence":"top10无CoT token留存机制或长短链自适应训练选择内容","doc_ids":[]}
]
