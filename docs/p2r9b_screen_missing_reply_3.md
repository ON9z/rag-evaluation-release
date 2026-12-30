# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及新语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于审计新语料是否泄漏旧结论，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 能完整回答且与 gold_answer 关键结论一致；Partial：含相关具体信息但不足以完整回答；Not：不能回答。不要仅因同主题给 Partial。只输出 JSON 数组，每项 {"idx":1000,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。
> 
> 待审条目：
> [
>  {
>   "idx": 1030,
>   "query": "RAG应如何调整检索知识与模型内部知识的使用以保持有效性？",
>   "gold_answer": "应把检索用于模型单独难以处理的问题，同时识别并剪除模型已掌握问题所对应的冗余语料：前者可由RAG补足并带来增益，后者通过Mastery-Score剪枝后主要依靠模型内部知识，并借助Query Router与Noise-Tolerant Tuning减少无关文档干扰，从而在不损害性能的情况下降低检索负担。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "Soup to go: mitigating forgetting during continual learning with model averaging"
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
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "failures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's outp"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "Continual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can "
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    }
>   ]
>  },
>  {
>   "idx": 1031,
>   "query": "越狱提示研究与SACD在LLM偏见问题上分别发挥什么作用？",
>   "gold_answer": "越狱提示研究用于探查模型的隐藏偏见及对抗偏见诱导攻击的鲁棒性，实验显示模型仍可被操纵而生成有偏见或不适当的回答；SACD则针对决策中的单种和多种认知偏见，通过偏见判定、分析和去偏的迭代提示修正提高可靠性，二者体现暴露脆弱性与实施去偏的互补作用。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "LLM-Based Persuasion Enables Guardrail Override in Frontier LLMs"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "The release of open-weight large language models (LLMs) creates a tension between advancing accessible research and preventing misuse, such as malicious fine-tuning to elicit harmf"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "AntiDote: Bi-level Adversarial Training for Tamper-Resistant LLMs"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization"
>    }
>   ]
>  },
>  {
>   "idx": 1032,
>   "query": "激活空间 steering vector 注入与长短自适应组奖励结合 logit 推理模式切换损失的训练方法，在引导模型产生推理链的方式上有何不同？",
>   "gold_answer": "steering vector 注入是在推理阶段把由语言模型激活导出的向量注入模型，以激活空间干预诱导链式推理而无需自然语言提示；Adaptive Deep Reasoning 方法先通过监督微调赋予长短链能力，再用强化学习结合长短自适应组奖励与 logit 推理模式切换损失，使模型根据问题复杂度选择短链或长链。两者触发推理的机制不同：前者是推理时激活干预，后者是训练时奖励与模式切换损失驱动的自适应选择。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "ntroduce SPIRe, a draft model that combines static sparse attention, pruned initialization, and feedback memory to increase the modeled throughput of speculative decoding by over 1"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ossless manner. However, they rely on a standalone KV selection algorithm to select the KV entries used for drafting and overlook the fact that the criticality of each KV entry is "
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "eventing developers from easily controlling model behavior and capabilities. The use of Sparse Autoencoders (SAEs) has recently emerged as a potential method of unraveling represen"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2601.23149",
>     "text": "that supervised fine-tuning reduces misleading susceptibility while decode-time steering reveals controllable hidden-state directions."
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "truction Proxy (WMDP) dataset within gemma-2-2b internals and use feature steering to reduce the model's ability to answer harmful questions while retaining its performance on harm"
>    },
>    {
>     "doc_id": "arxiv:2510.00705",
>     "text": "LM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified me"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    }
>   ]
>  },
>  {
>   "idx": 1033,
>   "query": "CoT-RAG与CoT-Evo在利用检索知识改进思维链时分别作用于哪个环节？",
>   "gold_answer": "CoT-RAG在推理生成阶段用知识图谱调制思维链生成，并检索子案例和子描述；CoT-Evo则在构建和演化推理轨迹的数据阶段加入自动检索的领域知识，再用于微调小模型。",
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
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "nd long-term coherence in proof generation, with which past methods struggle. We do this by leveraging emergent formal reasoning ability in Long CoT using our novel LoT-Transfer Le"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    }
>   ]
>  },
>  {
>   "idx": 1034,
>   "query": "CoR与多位乘法和动态规划任务上的CoT token作用分析在推理过程的组织方式上有何不同？",
>   "gold_answer": "CoR把自然语言推理、算法推理和符号推理等多种范式整合到统一框架中，生成多个候选答案后综合；多位乘法和动态规划任务上的分析则发现CoT token可能类似计算机程序变量，保留中间结果token即可接近原性能，潜在形式存储也不影响结果。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "across multiple recursive draft steps. By integrating language-aware dynamic vocabulary compression into the MTP head, we further reduce computational overhead in the drafting proc"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2612.38485",
>     "text": "optimal, since the ranking of candidates at each position remains the same regardless of the preceding token. We observe that recent block diffusion drafters include modules that s"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Block-diffusion drafters have recently shown strong potential for speculative decoding by predicting multiple future-token distributions in a single forward pass. To exploit these "
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    }
>   ]
>  },
>  {
>   "idx": 1035,
>   "query": "对基于 FOMC 文本的货币政策预测，模型评估应如何衡量 LLM 输出的重复一致性与结构化经济指标和文本信号的融合效果？",
>   "gold_answer": "金融与会计任务的重复运行显示，LLM 输出一致性随任务而变，复杂任务波动更大，而将多次运行结果简单聚合可显著提高一致性；基于 FOMC 文本的货币政策预测实验则表明，混合模型优于单模态基线，其中文本稀疏特征与经济指标结合表现最佳，同时需考虑可解释性。评估时应同时考察重复稳定性与多模态融合的效果及解释性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "Recursive Semantic Divergence for LLM Agent Consistency"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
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
>     "doc_id": "arxiv:2506.07309",
>     "text": "Can we teach Large Language Models (LLMs) to refrain from hallucinating factual statements? In this paper we present a fine-tuning strategy that we call ConfQA, which can reduce ha"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "WorldTree using different LLMs demonstrate that the proposed strategies yield significant improvements in autoformalisation (+18.46%, +34.2%, +39.77%) and explanation refinement (+"
>    }
>   ]
>  },
>  {
>   "idx": 1036,
>   "query": "LRanker与Constella分别通过什么计算机制应对大规模候选检索的开销？",
>   "gold_answer": "LRanker用K-means候选聚合编码器压缩候选表示并以缓存候选嵌入的内积评分处理海量候选，同时用图式测试时缩放把额外推理分配给分区条件查询嵌入；Constella保持已建的Stella索引，提供较小的Constella Nano和基于学习查找表且不运行神经网络的Constella Zero查询编码器，按请求选择以降低查询编码与搜索开销。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "st discover acceptance criteria, data permissions, and hardware constraints in the discovery phase, then plan and execute a post-training recipe in the delivery phase. Across 15 mo"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "(AVCE), a framework that grounds erasure in the model's latent representations. AVCE audits the embedding neighborhood of each concept and condenses the discovered vulnerable direc"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "No Concept Escapes the Audit: Auditing-Aware Unlearning for Verifiable Concept Erasure in Diffusion Models"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Exploring MLLM-Diffusion Information Transfer with MetaCanvas"
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "https URL ."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "Can LLM Agents Be Forward-Deployed Engineers? Requirement Discovery and Delivery for Enterprise Text-to-SQL"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "outer delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud."
>    }
>   ]
>  },
>  {
>   "idx": 1037,
>   "query": "MCBench与LexInstructEval分别通过什么机制实现细粒度指令遵循的客观评测？",
>   "gold_answer": "MCBench要求模型严格按步骤执行字符串匹配NLP指标，并用并行参考代码、三种指标和三种变体对输出进行确定性核验；LexInstructEval用形式化规则语法把复杂指令拆成<Procedure, Relation, Value>三元组，经多阶段人工参与管线生成数据并由透明程序化引擎验证。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "for complex objectives, ground responses in intermediate tool outputs, and orchestrate cross-domain workflows - capabilities not adequately evaluated by existing benchmarks that re"
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "ng, and task completion. Experiments on 20 advanced LLMs reveal persistent challenges in MCP-Bench. Code and data: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "ific computing, and academic search. Unlike prior API-based benchmarks, each MCP server provides a set of complementary tools designed to work together, enabling the construction o"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "onsisting of 77 peer-reviewed problems developed by expert mathematicians. Each problem requires a detailed proof and is paired with subproblems that have final answers, supporting"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "FastEagle: Cascaded Drafting for Accelerating Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "rom O(1) recall to O(N) reasoning). While the causal mechanism underlying this behavioral shift requires further investigation, our findings provide a dynamic weight-level counterp"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "tation forms. Each task includes ground-truth equations, variable semantics, and synthetically sampled three dimensional data. Unlike prior SR datasets, our tasks reflect surface-l"
>    }
>   ]
>  },
>  {
>   "idx": 1038,
>   "query": "Token Democracy与Towards Alignment-Centric Paradigm综述对通过指令微调实现可靠对齐分别侧重什么？",
>   "gold_answer": "Token Democracy认为Transformer对所有token一视同仁，使安全指令没有特权地位并与对抗输入竞争，因而提示或微调只能形成偏好而非硬约束；Towards Alignment-Centric Paradigm综述把指令微调视为对齐的关键技术，汇总数据构建、全参及参数高效微调和评测路径，并主张融合数据、算法与人类反馈。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2501.08326",
>     "text": "., boxes or masks) and simultaneously incorporated into the text prompt to specify the target, establishing a direct connection between visual and text tokens. To further support r"
>    },
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "rst, learnable anomaly-aware tokens (<Ano>) encourage the model to focus on abnormal regions and build more discriminative lesion centered representations. Second, inter image diff"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2511.07419",
>     "text": "Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs"
>    },
>    {
>     "doc_id": "arxiv:2501.08326",
>     "text": "Omni-RGPT: Unifying Image and Video Region-level Understanding via Token Marks"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    }
>   ]
>  },
>  {
>   "idx": 1039,
>   "query": "预训练Transformer句子嵌入的表示塑形技术与CASE分别采用什么具体技术来改造用于语义文本相似度的句子嵌入？",
>   "gold_answer": "预训练Transformer句子嵌入的表示塑形技术考察token聚合与表示后处理，并可借助Wikitext补充BERT嵌入以提升STS和聚类表现；CASE先用LLM构造条件嵌入，使句子在条件token池化时影响注意力分数，再学习有监督非线性投影降低LLM文本嵌入维度并改善条件语义文本相似度。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "of pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mi"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "Mixture of Experts (MoE) pretraining is more scalable than dense Transformer pretraining, because MoEs learn to route inputs to a sparse set of their feedforward parameters. Howeve"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "We characterize how memorization is represented in transformer models and show that it can be disentangled in the weights of both language models (LMs) and vision transformers (ViT"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": ", the theoretical understanding of why task vectors can execute various conceptual operations remains limited, due to the highly non-convexity of training Transformer-based models."
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "se to propose ModHiFi, an algorithm for model modification that requires no training data or loss function access. ModHiFi-P, for structured pruning, achieves an 11% speedup over t"
>    },
>    {
>     "doc_id": "arxiv:2510.15042",
>     "text": "ain, we develop the Comprehensive Language-Image Pre-training (COLIPRI) encoder family. Our COLIPRI encoders achieve state-of-the-art performance in report generation, semantic seg"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Diffusion Transformers (DiT) have emerged as a widely adopted backbone for high-fidelity image and video generation, yet their iterative denoising process incurs high computational"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2506.05327",
>     "text": "ity -- a well-known limitation of depth-based representations. To tackle this issue, we introduce PM-Loss, a novel regularization loss based on a pointmap predicted by a pre-traine"
>    }
>   ]
>  },
>  {
>   "idx": 1040,
>   "query": "Rankify与BRIGHT基线工作分别通过什么工具组织方式来支持检索与重排实验？",
>   "gold_answer": "Rankify以模块化开源工具包统一稠密与稀疏检索、先进重排模型和预检索基准数据集，并提供文档、代码包与PyPI安装；BRIGHT工作把稀疏、稠密、融合检索及LLM列表式重排基线集成到Anserini、Pyserini和RankLLM并以两次点击复现，还集成了查询侧BM25以处理其与标准词袋查询向量的差异。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2606.06685",
>     "text": "and spikes. Proximity attention point rendering (PAPR) instead carries no per-primitive shape; each pixel is recomposed at render time from the deformed primitives' positions, so t"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2604.13328",
>     "text": "etastasis (TNM) staging, histologic grade, and biomarkers. We fine-tune a Llama-3-8B-Instruct encoder using Low-Rank Adaptation (LoRA) on a curated, expert-verified dataset of 10,6"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "idx": 1030,
    "label": "Not",
    "evidence": "仅有检索粒度与效率片段，无内部知识剪枝、Mastery-Score或Query Router等关键机制。",
    "doc_ids": []
  },
  {
    "idx": 1031,
    "label": "Not",
    "evidence": "仅见越狱与护栏内容，无隐藏偏见实验，也无SACD偏见判定和迭代去偏信息。",
    "doc_ids": []
  },
  {
    "idx": 1032,
    "label": "Partial",
    "evidence": "仅见SAE及解码时隐藏状态steering，缺CoT诱导和长短链组奖励、模式切换损失。",
    "doc_ids": ["arxiv:2503.11127", "arxiv:2601.23149"]
  },
  {
    "idx": 1033,
    "label": "Not",
    "evidence": "仅有具身CoT模板等，未出现CoT-RAG知识图谱调制或CoT-Evo轨迹演化检索。",
    "doc_ids": []
  },
  {
    "idx": 1034,
    "label": "Not",
    "evidence": "无CoR多范式整合，也无多位乘法和动态规划任务的CoT token作用分析。",
    "doc_ids": []
  },
  {
    "idx": 1035,
    "label": "Not",
    "evidence": "只有LLM一致性标题及置信问答，无金融重复运行一致性或FOMC多模态融合评估。",
    "doc_ids": []
  },
  {
    "idx": 1036,
    "label": "Not",
    "evidence": "无LRanker或Constella，未涉及K-means候选聚合、缓存内积或查找表查询编码。",
    "doc_ids": []
  },
  {
    "idx": 1037,
    "label": "Not",
    "evidence": "候选为MCP、数学等基准，未涉及MCBench字符串核验或LexInstructEval三元组规则引擎。",
    "doc_ids": []
  },
  {
    "idx": 1038,
    "label": "Not",
    "evidence": "无Token Democracy或对齐综述，未涉及token平等、指令特权与多要素对齐融合。",
    "doc_ids": []
  },
  {
    "idx": 1039,
    "label": "Not",
    "evidence": "无句子嵌入表示塑形或CASE条件池化及非线性投影，仅泛见Transformer预训练。",
    "doc_ids": []
  },
  {
    "idx": 1040,
    "label": "Not",
    "evidence": "无Rankify、BRIGHT、Anserini/Pyserini/RankLLM等工具组织或复现信息。",
    "doc_ids": []
  }
]
