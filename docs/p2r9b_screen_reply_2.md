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
>   "idx": 15,
>   "query": "两种强化学习方法在不确定性下实现保守性所采用的可计算机制有何不同？",
>   "gold_answer": "一种方法把离线偏好强化学习构造成策略与模型之间的双人博弈，以可处理的方式施加保守性而无需显式置信集；另一种则在悲观原则下构造并优化目标域性能的保守估计，由此给出性能下界并避免负迁移。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "Efficient and Sharp Off-Policy Learning under Unobserved Confounding"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2508.02912",
>     "text": "Robust coordination is critical for effective decision-making in multi-agent systems, especially under partial observability. A central question in Multi-Agent Reinforcement Learni"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "nges. Currently, this emerging field lacks in-depth exploration into RL approaches specifically tailored for the LLM Agent context, alongside a scarcity of flexible and easily exte"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "Continual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars bu"
>    },
>    {
>     "doc_id": "arxiv:2510.16077",
>     "text": "Domain Incremental Learning (DIL) is a continual learning sub-branch that aims to address never-ending arrivals of new domains without catastrophic forgetting problems. Despite the"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Large Language Models (LLMs) are increasingly being explored for building Agents capable of active environmental interaction (e.g., via tool use) to solve complex problems. Reinfor"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding"
>    }
>   ]
>  },
>  {
>   "idx": 16,
>   "query": "余弦相似度所刻画的嵌入空间几何关系，在图像文本表示与句子表示中分别能可靠揭示什么？",
>   "gold_answer": "在图像文本表示中，与模态均值向量的余弦相似度可准确估计实例的一致性度量，且模态间隔优化了图像与文本一致性分布的匹配；在句子表示中，余弦相似度只反映浅层的共同点或差异，不能预测具体任务表现，语言信息更多编码在不同维度的加权组合中。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.00142",
>     "text": "We introduce the Lorentzian Graph Isomorphic Network (LGIN), a novel graph neural network (GNN) designed to operate in hyperbolic spaces, leveraging the Lorentzian model to enhance"
>    },
>    {
>     "doc_id": "arxiv:2511.13889",
>     "text": "1K question-answer pairs, and is built upon Hema-Former, a multimodal module that bridges visual and textual representations at the hierarchy level for the different tasks (detecti"
>    },
>    {
>     "doc_id": "arxiv:2506.21401",
>     "text": "optimization gap between disconnected stages. However, parametric curves inherently lack suitability for rendering-based multi-view optimization, necessitating a complementary repr"
>    },
>    {
>     "doc_id": "arxiv:2506.21401",
>     "text": "Curve-Aware Gaussian Splatting for 3D Parametric Curve Reconstruction"
>    },
>    {
>     "doc_id": "arxiv:2501.08326",
>     "text": "Omni-RGPT: Unifying Image and Video Region-level Understanding via Token Marks"
>    },
>    {
>     "doc_id": "arxiv:2504.00142",
>     "text": "er-Lehman test. Through extensive evaluation across nine benchmark datasets, including molecular and protein structures, LGIN consistently outperforms or matches state-of-the-art G"
>    },
>    {
>     "doc_id": "arxiv:2503.09675",
>     "text": "Text-based diffusion models have made significant breakthroughs in generating high-quality images and videos from textual descriptions. However, the lengthy sampling time of the de"
>    },
>    {
>     "doc_id": "arxiv:2605.04515",
>     "text": "ounterparts. We further propose Physics-Anchored Reasoner (PhyAR), a lightweight training framework. Its Visually Anchored Reasoning Chain grounds physical attribution and judgment"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2506.21401",
>     "text": "ht correspondence formulates a curve-aware Gaussian representation, \\textbf{CurveGaussian}, that enables differentiable rendering of 3D curves, allowing direct optimization guided "
>    }
>   ]
>  },
>  {
>   "idx": 17,
>   "query": "两种安全强化学习方法在不确定性下降低风险时所依赖的核心机制有何不同？",
>   "gold_answer": "一种方法用最优传输量化动作相关的不确定性，并把该分数纳入决策目标以偏向结果更可预测的动作，从而降低进入不安全状态的概率；另一种方法指出强对偶在鲁棒约束强化学习中一般不成立，因而直接在原始问题上优化，在模型不确定下寻求近似最优的可行策略并保持安全。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "Efficient and Sharp Off-Policy Learning under Unobserved Confounding"
>    },
>    {
>     "doc_id": "arxiv:2503.03684",
>     "text": "Towards Trustworthy Federated Learning"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "Modern security analytics are increasingly powered by deep learning models, but their performance often degrades as threat landscapes evolve and data representations shift. While c"
>    },
>    {
>     "doc_id": "arxiv:2503.03684",
>     "text": "This paper develops a comprehensive framework to address three critical trustworthy challenges in federated learning (FL): robustness against Byzantine attacks, fairness, and priva"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "remain inadequate for security-critical scenarios, facing two coupled challenges in knowledge transfer: preserving prior knowledge without old data and integrating new knowledge wi"
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "ss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defense"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "nse methods. This work exposes significant vulnerabilities of safety measures against learning-style elicitation, highlighting a critical challenge of fulfilling both helpfulness a"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "nges. Currently, this emerging field lacks in-depth exploration into RL approaches specifically tailored for the LLM Agent context, alongside a scarcity of flexible and easily exte"
>    }
>   ]
>  },
>  {
>   "idx": 18,
>   "query": "两类基于大语言模型的文档重排方法在组织候选文档内容供模型评分时有何不同？",
>   "gold_answer": "一类先选出并聚合最相关的文本块，再连同每篇文档的摘要一起送入LLM评分，以同时保留局部证据和全局语义；另一类先基于类别、章节、关键词等语义特征提取紧凑文档表示进行粗排，再对粗排靠前的候选使用全文做细排，以扩大候选覆盖并保留细节。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "ReCoSplat: Autoregressive Feed-Forward Gaussian Splatting Using Render-and-Compare"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "upport long sequences, we propose a hybrid KV cache compression strategy combining early-layer truncation with chunk-level selective retention, reducing the KV cache size by over 9"
>    },
>    {
>     "doc_id": "arxiv:2502.19982",
>     "text": "In this paper, we investigate knowledge forgetting in large language models with a focus on its generalisation--ensuring that models forget not only specific training samples but a"
>    },
>    {
>     "doc_id": "arxiv:2607.09287",
>     "text": "Large language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signa"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "Large Language Models as Formalizers on Constraint Satisfaction Problems"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "Speculative decoding accelerates Large Language Model (LLM) inference by verifying multiple drafted tokens in parallel. However, for Mixture-of-Experts (MoE) models, this paralleli"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "se to propose ModHiFi, an algorithm for model modification that requires no training data or loss function access. ModHiFi-P, for structured pruning, achieves an 11% speedup over t"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Recent advances in large language models (LLMs) have shown promise in formal theorem proving, yet evaluating semantic correctness remains challenging. Existing evaluations rely on "
>    },
>    {
>     "doc_id": "arxiv:2505.12094",
>     "text": "ing large language models. Theoretical verification shows that AP-Calculus not only extends but can also subsume traditional do-calculus for many practical applications, offering a"
>    }
>   ]
>  },
>  {
>   "idx": 19,
>   "query": "两种低资源机器翻译方法在平行数据受限时分别依靠什么途径弥补数据不足？",
>   "gold_answer": "一种在仅有平行圣经数据、双语词典和高资源语单语目标域语料的条件下评估域适应方法，并发现最简单的DALI最有效；另一种使用分片示例提示按句法覆盖检索翻译示例，还可通过枢轴分片提示在缺少直接平行数据时完成翻译。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "Unlearning in large foundation models (e.g., LLMs) is essential for enabling dynamic knowledge updates, enforcing data deletion rights, and correcting model behavior. However, exis"
>    },
>    {
>     "doc_id": "arxiv:2602.13151",
>     "text": "Large Language Model (LLM) unlearning aims to remove targeted knowledge from a trained model, but practical deployments often require post-training quantization (PTQ) for efficient"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2510.17480",
>     "text": "Decentralized Learning (DL) enables users to collaboratively train models without sharing raw data by iteratively averaging local updates with neighbors in a network graph. This se"
>    },
>    {
>     "doc_id": "arxiv:2602.08607",
>     "text": "ned on a limited scale of only 6K hours of speech data, VocalNet-MDM achieves a 3.7$\\times$--10$\\times$ decoding speedup and reduces first-chunk latency by 34\\% compared to AR base"
>    },
>    {
>     "doc_id": "arxiv:2604.14575",
>     "text": "dom labeling, GAI strictly improves asymptotic efficiency over human-data-only estimation whenever AI outputs are informative for true labels. Empirical studies on real-world datas"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "and model merging without prescribing a replay allocation in advance. Replay concentrates on sources that are more vulnerable to forgetting and dynamically increases and redistribu"
>    }
>   ]
>  },
>  {
>   "idx": 20,
>   "query": "两类面向低资源语言的机器翻译方案在构建翻译能力时分别依赖哪些资源和技术路径？",
>   "gold_answer": "一类把神经机器翻译与由既有术语表和翻译记忆引导的大语言模型后编辑结合，并让用户协作建设术语资源；另一类探索在NLLB-200多语翻译模型中加入新语言的微调能力，并配套发布平行语料和适配车臣语的句子编码器。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "te that PTE achieves an excellent balance between unlearning effectiveness and model utility across multiple general and industrial benchmarks such as CWRU and SCUT-FD."
>    },
>    {
>     "doc_id": "arxiv:2608.06246",
>     "text": "s how adaptation strategies evolve from traditional machine learning through deep learning, foundation models, large language models, and multimodal large language models. It also "
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "Natural language explanations play a fundamental role in Natural Language Inference (NLI) by revealing how premises logically entail hypotheses. Recent work has shown that the inte"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2503.16541",
>     "text": "reliable, language-inclusive AI systems. The dataset is publicly available to advance research in responsible AI, fact-checking methodologies, and multilingual NLP, promoting great"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "hree languages, demonstrating its effectiveness across various evaluation settings and linguistic contexts."
>    },
>    {
>     "doc_id": "arxiv:2601.21702",
>     "text": "harnessed for developing models that require stronger capabilities and controllable behaviors."
>    },
>    {
>     "doc_id": "arxiv:2601.20334",
>     "text": "Robotic manipulation has increasingly adopted vision-language-action (VLA) models, which achieve strong performance but typically require task-specific demonstrations and fine-tuni"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "ies of parameters for each gradient step. Furthermore, our method outperforms common merging techniques such as Task Arithmetic, TIES Merging, and WiSE-FT, as well as other penalty"
>    }
>   ]
>  },
>  {
>   "idx": 21,
>   "query": "两项信息检索评估研究分别指出了哪些会削弱性能结论可比性的变异来源？",
>   "gold_answer": "一项研究指出随机种子的变化会使transformer类检索模型出现很大性能波动而统计模型较稳定，因而小于0.02的差异被当作改进并不可靠；另一项研究指出嵌入压缩的最优方法会随模型而变，并且语料规模与文档长度也会强烈影响稠密检索表现，因此需要受控的大规模比较。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "flawed methodology rather than accelerating meaningful science. We introduce , a curated benchmark of 1,099 real research proposals, with source verified extraction, reviewer-deriv"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2512.24013",
>     "text": "onding textual attributes into an information-dense prompt to support VLM inference. Extensive experiments were conducted to validate the effectiveness of the Hilbert-VLM model. On"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    }
>   ]
>  },
>  {
>   "idx": 22,
>   "query": "RPO与CompSelect在提升RAG对检索知识的利用上采取了怎样不同的技术路径？",
>   "gold_answer": "RPO通过奖励模型中的检索相关性隐表示，把检索评估与回答生成整合到同一模型，从而按检索相关性自适应利用多源知识；CompSelect则用线索提取器、重排器和截断器组织紧凑线索，在最小充分线索集下完成RAG推理。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2612.41086",
>     "text": "Machine learning has driven much of the recent progress in materials science, from experimental characterization to in silico property prediction. A key limitation, however, is poo"
>    },
>    {
>     "doc_id": "arxiv:2503.19859",
>     "text": "ide a foundation for understanding the success of techniques such as Low-Rank Adaptation (LoRA) in fine-tuning, inspire new parameter-efficient low-rank training strategies, and ex"
>    },
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "Reasoning in visual navigation of end-to-end trained agents: a dynamical systems approach"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "FastEagle: Cascaded Drafting for Accelerating Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 23,
>   "query": "RealFactBench与考察事实性基准时效性的研究在提升事实性评测可信度上分别补充了什么能力？",
>   "gold_answer": "RealFactBench扩展了面向真实错误信息场景的评测覆盖，涵盖知识验证、谣言检测和事件核查等任务，包含多模态内容并引入Unknown Rate考察不确定性处理；考察事实性基准时效性的研究则用最新事实检索流程和多项指标量化基准老化，揭示大量过期样本会导致不可靠的模型事实性评估。二者分别补充了任务覆盖与不确定性评估，以及时间有效性与基准可靠性诊断。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.15566",
>     "text": "nging benchmark, designed to test compositionality capabilities. We show that our Expert Composition method is able to achieve a much higher accuracy than baseline algorithms while"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Benchmarking Testing in Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypotheticality. Further, new metrics are introduced to thoroughly evaluate the efficiency"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "flawed methodology rather than accelerating meaningful science. We introduce , a curated benchmark of 1,099 real research proposals, with source verified extraction, reviewer-deriv"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "As the mathematical capabilities of large language models (LLMs) improve, it becomes increasingly important to evaluate their performance on research-level tasks at the frontier of"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    }
>   ]
>  },
>  {
>   "idx": 24,
>   "query": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？",
>   "gold_answer": "基因疾病关联预测框架比较发现，节点对分类能识别所有真阳性，但链接预测方法整体表现更优且更能利用知识图谱语义；GCAT在知识图谱链接预测中持续优于规则方法，并与现有神经嵌入模型相比具竞争力或更优。因此，前者的比较结论侧重任务形式化与语义利用的整体取舍，后者侧重注意力架构相对规则和神经嵌入模型的性能优势。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2510.22008",
>     "text": "% AUROC, 79.16% accuracy). The framework also achieved 77.42% accuracy for enzyme classification and 86.04% accuracy for protein family classification. DPEB supports multiple graph"
>    },
>    {
>     "doc_id": "arxiv:2603.27176",
>     "text": "rst, learnable anomaly-aware tokens (<Ano>) encourage the model to focus on abnormal regions and build more discriminative lesion centered representations. Second, inter image diff"
>    },
>    {
>     "doc_id": "arxiv:2510.22008",
>     "text": "statistics (ProtVec]). AlphaFold2 protein structures are available through public databases (e.g., AlphaFold2 Protein Structure Database), but the internal neural network embedding"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "uided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain "
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization"
>    },
>    {
>     "doc_id": "arxiv:2507.12435",
>     "text": "vely updates them along a targeting gradient, derived from projecting the influence functions onto the span of the gradients of the loss with respect to weights. This procedure yie"
>    },
>    {
>     "doc_id": "arxiv:2604.14575",
>     "text": "se Generative Augmented Inference (GAI), a framework that treats AI outputs as general, potentially high-dimensional informative features for learning human labels rather than as s"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifi"
>    },
>    {
>     "doc_id": "arxiv:2604.14575",
>     "text": "dom labeling, GAI strictly improves asymptotic efficiency over human-data-only estimation whenever AI outputs are informative for true labels. Empirical studies on real-world datas"
>    }
>   ]
>  },
>  {
>   "idx": 25,
>   "query": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？",
>   "gold_answer": "长链推理研究强调奖励塑形对稳定 CoT 长度增长很关键，并把缩放可验证奖励信号视为强化学习的关键；Think When You Need 则通过长度和质量比较构造奖励，在保持答案正确性的同时鼓励更简洁的解释。两者的奖励设计差异在于：前者关注长链推理能否出现并稳定增长，后者关注按问题需要抑制过度思考、兼顾简洁与质量。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "Vegas: Self-Speculative Decoding with Verification-Guided Sparse Attention"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "ConfQA: Answer Only If You Are Confident"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "Inverse design is a central goal in much of science and engineering, including frequency-selective surfaces (FSS) that are critical to microelectronics for telecommunications and o"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "tification in machine-learning-driven inverse design for high-dimensional problems, and establish physics-informed uncertainty as a viable alternative to quantifying uncertainty in"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "Physics-Informed Uncertainty Enables Reliable AI-driven Design"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    }
>   ]
>  },
>  {
>   "idx": 26,
>   "query": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？",
>   "gold_answer": "XIFBench 通过文化可访问性标注、约束级翻译验证以及以英文需求为语义锚点的需求式评估，支持跨语言一致评估；MCBench 提供客观、确定且代码可验证的评估，并用并行参考代码检查输出。差异在于前者侧重跨语言约束的语义锚定与翻译验证，后者侧重逐步执行结果的代码化客观核验。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "We introduce MCP-Bench, a benchmark for evaluating large language models (LLMs) on realistic, multi-step tasks that demand tool use, cross-tool coordination, precise parameter cont"
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "ific computing, and academic search. Unlike prior API-based benchmarks, each MCP server provides a set of complementary tools designed to work together, enabling the construction o"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "onsisting of 77 peer-reviewed problems developed by expert mathematicians. Each problem requires a detailed proof and is paired with subproblems that have final answers, supporting"
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "for complex objectives, ground responses in intermediate tool outputs, and orchestrate cross-domain workflows - capabilities not adequately evaluated by existing benchmarks that re"
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "ng, and task completion. Experiments on 20 advanced LLMs reveal persistent challenges in MCP-Bench. Code and data: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "As the mathematical capabilities of large language models (LLMs) improve, it becomes increasingly important to evaluate their performance on research-level tasks at the frontier of"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "IMProofBench: Benchmarking AI on Research-Level Mathematical Proof Generation"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "flawed methodology rather than accelerating meaningful science. We introduce , a curated benchmark of 1,099 real research proposals, with source verified extraction, reviewer-deriv"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    }
>   ]
>  },
>  {
>   "idx": 27,
>   "query": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？",
>   "gold_answer": "LMT 用 Strategic Downsampling 缓解对称多向微调导致的方向退化，并用 Parallel Multilingual Prompting 借助类型学相关辅助语言增强跨语言迁移；HY-MT1.5 的训练框架整合通用与面向机器翻译的预训练、监督微调、on-policy 蒸馏和强化学习。差异在于 LMT 侧重数据采样与提示层面的多语言迁移策略，HY-MT1.5 侧重多阶段训练流程的组合。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2510.00705",
>     "text": "Multimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long v"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "Contrastive Language Audio Pretraining (CLAP) is a widely-used method to bridge the gap between audio and text domains. Current CLAP methods enable sound and music retrieval in Eng"
>    },
>    {
>     "doc_id": "arxiv:2503.16541",
>     "text": "of LLMs such as ChatGPT and the LLaMA series. Our analysis reveals how topic distribution and web resource availability influence hallucination frequency, uncovering language-speci"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "Large language models have transformed many applications but remain expensive to train. Sparse Mixture of Experts (MoE) addresses this through conditional computation, with Expert "
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2506.11350",
>     "text": "luations across 50 languages emphasize GLAP's advanced multilingual capabilities. Finally, multilingual sound and music understanding is evaluated across four languages. Checkpoint"
>    },
>    {
>     "doc_id": "arxiv:2502.09638",
>     "text": "able approach to strategic red teaming, drawing inspiration from human red teamers, but also highlights jailbreaking-to-jailbreak as an overlooked failure mode of the safeguard. Sp"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "er introduces FastMTP, a simple yet effective method that improves multi-step draft quality by aligning MTP training with its inference pattern, significantly enhancing speculative"
>    }
>   ]
>  },
>  {
>   "idx": 28,
>   "query": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？",
>   "gold_answer": "MSTS 发现非英语提示会提高不安全模型响应率，并显示多模态组合可揭示纯文本不显现的安全风险；多语言视觉语言模型综述则指出跨语言能力差异、翻译式评估占主导以及语言中立与文化意识之间的张力。两者结合说明，多语言视觉语言模型评估不能只看英语或纯文本，也不能仅依赖翻译式基准，而需纳入非英语文化情境和多模态安全测试。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "With the emergence of strong vision language capabilities, multimodal large language models (MLLMs) have demonstrated tremendous potential for real-world applications. However, the"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "Multimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation,"
>    },
>    {
>     "doc_id": "arxiv:2608.06246",
>     "text": "s how adaptation strategies evolve from traditional machine learning through deep learning, foundation models, large language models, and multimodal large language models. It also "
>    },
>    {
>     "doc_id": "arxiv:2510.23217",
>     "text": "Automating radiology report generation with Large Vision-Language Models (LVLMs) holds great potential, yet these models often produce clinically critical hallucinations, posing se"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it "
>    },
>    {
>     "doc_id": "arxiv:2509.03800",
>     "text": "with precise localized detection, global volume-level reasoning, and semantically consistent natural language reporting. However, existing 3D vision-language models are unable to m"
>    },
>    {
>     "doc_id": "arxiv:2505.12094",
>     "text": "ing large language models. Theoretical verification shows that AP-Calculus not only extends but can also subsume traditional do-calculus for many practical applications, offering a"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning"
>    },
>    {
>     "doc_id": "arxiv:2505.03380",
>     "text": "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "Continual learning (CL) is crucial for deploying large language models (LLMs) in dynamic real-world environments without costly retraining. While recent model ensemble and model me"
>    }
>   ]
>  },
>  {
>   "idx": 29,
>   "query": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？",
>   "gold_answer": "面向短答案评分的自适应RAG根据问题和学生答案动态检索并纳入领域知识，以弥补模型领域知识不足并提高评分准确性；Zero-RAG 则用 Mastery-Score 剪枝 RAG 语料中的冗余知识，并通过 Query Router 和 Noise-Tolerant Tuning 让已掌握问题主要依赖模型内部知识。前者侧重补充外部领域知识，后者侧重削减外部冗余并更好利用内部知识。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "simple queries, while coarse retrieval for complex, multi-hop reasoning can miss key information. Such single-step retrieval severely limits the trade-off between efficiency and co"
>    },
>    {
>     "doc_id": "arxiv:2506.13589",
>     "text": "Multimodal Large Language Models (MLLMs) perform well in video understanding but degrade on long videos due to fixed-length context and weak long-term dependency modeling. Retrieva"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2501.11755",
>     "text": "A generalizable 3D framework and model for self-supervised learning in medical imaging"
>    },
>    {
>     "doc_id": "arxiv:2503.19859",
>     "text": "ide a foundation for understanding the success of techniques such as Low-Rank Adaptation (LoRA) in fine-tuning, inspire new parameter-efficient low-rank training strategies, and ex"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "nced paradigm, explicitly decomposing the process into planning, execution, and revision stages to identify and refine unsupported claims. It employs minimal task-routing prompts t"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifi"
>    },
>    {
>     "doc_id": "arxiv:2605.30992",
>     "text": "language and vision tasks, under both clean and corrupt data settings, demonstrate the strong generalization and robustness of SSMoE. Our findings highlight how a deeper understand"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":15,"label":"Not","evidence":"候选仅含离策略学习标题及持续学习、多智能体等无关片段，未出现两种机制。","doc_ids":[]},
  {"idx":16,"label":"Not","evidence":"候选涉及双曲图网络、3D重建等，未讨论余弦相似度在图文与句子表示中的结论。","doc_ids":[]},
  {"idx":17,"label":"Not","evidence":"候选多为联邦学习、安全分析和LLM智能体，未含最优传输或鲁棒约束原问题优化机制。","doc_ids":[]},
  {"idx":18,"label":"Not","evidence":"候选涉及高斯泼溅、KV缓存、定理证明等，未描述两类LLM文档重排方案。","doc_ids":[]},
  {"idx":19,"label":"Not","evidence":"候选集中于LLM遗忘、持续学习、联邦学习等，未含DALI或分片示例提示翻译。","doc_ids":[]},
  {"idx":20,"label":"Not","evidence":"候选仅泛谈适应策略或多语言NLP，未含术语表后编辑或NLLB车臣语微调细节。","doc_ids":[]},
  {"idx":21,"label":"Not","evidence":"候选未涉及随机种子对检索模型的影响，也无嵌入压缩与语料/文档长度比较。","doc_ids":[]},
  {"idx":22,"label":"Not","evidence":"候选仅有泛化RAG/视频检索片段，未出现RPO或CompSelect的技术路径。","doc_ids":[]},
  {"idx":23,"label":"Not","evidence":"候选未提及RealFactBench或基准时效性量化，仅泛含事实核查、基准测试主题。","doc_ids":[]},
  {"idx":24,"label":"Not","evidence":"候选涉及蛋白分类、医学影像等，未比较基因疾病链接预测与节点对分类或GCAT。","doc_ids":[]},
  {"idx":25,"label":"Not","evidence":"候选未含长链CoT奖励塑形、可验证奖励缩放或Think When You Need长度质量奖励。","doc_ids":[]},
  {"idx":26,"label":"Not","evidence":"候选为MCP-Bench、数学证明等，未提供XIFBench与MCBench的可验证方式。","doc_ids":[]},
  {"idx":27,"label":"Not","evidence":"候选未提LMT降采样、并行多语言提示或HY-MT1.5多阶段训练框架。","doc_ids":[]},
  {"idx":28,"label":"Not","evidence":"候选未含多语言VLM综述跨语言评估结论或MSTS非英语提示安全发现。","doc_ids":[]},
  {"idx":29,"label":"Not","evidence":"候选未涉及短答案评分自适应RAG，也未出现Zero-RAG剪枝与查询路由机制。","doc_ids":[]}
]
```
