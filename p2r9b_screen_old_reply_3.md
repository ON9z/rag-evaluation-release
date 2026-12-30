# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及旧语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于旧-330 正控，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 能完整回答且与 gold_answer 关键结论一致；Partial：含相关具体信息但不足以完整回答；Not：不能回答。
> 不要仅因同主题给 Partial。只输出 JSON 数组，每项 {"idx":0,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。
> 
> 待审条目：
> [
>  {
>   "idx": 24,
>   "query": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？",
>   "gold_answer": "基因疾病关联预测框架比较发现，节点对分类能识别所有真阳性，但链接预测方法整体表现更优且更能利用知识图谱语义；GCAT在知识图谱链接预测中持续优于规则方法，并与现有神经嵌入模型相比具竞争力或更优。因此，前者的比较结论侧重任务形式化与语义利用的整体取舍，后者侧重注意力架构相对规则和神经嵌入模型的性能优势。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.08445",
>     "text": "ation of diseases slightly improves performance, while additional links generate a greater impact. Link prediction methods better explore the semantic richness encoded in knowledge"
>    },
>    {
>     "doc_id": "arxiv:2504.08445",
>     "text": "machine learning pipeline. However, the use of negative examples and the lack of validated gene-disease associations to train embedding models may constrain its effectiveness. This"
>    },
>    {
>     "doc_id": "arxiv:2504.08445",
>     "text": "s between them. The gene-disease association problem naturally frames itself as a link prediction task, where embedding algorithms directly predict associations by exploring the st"
>    },
>    {
>     "doc_id": "arxiv:2504.08445",
>     "text": "Discovery gene-disease links is important in biology and medicine areas, enabling disease identification and drug repurposing. Machine learning approaches accelerate this process b"
>    },
>    {
>     "doc_id": "arxiv:2507.03947",
>     "text": "ti-head attention to jointly encode both entity and relation features within local neighborhood structures. To advance this line of research, we introduce \\textbf{GCAT} (Graph Coll"
>    },
>    {
>     "doc_id": "arxiv:2506.13196",
>     "text": "Accurate prediction of protein-ligand binding affinity is critical for drug discovery. While recent deep learning approaches have demonstrated promising results, they often rely so"
>    },
>    {
>     "doc_id": "arxiv:2510.01510",
>     "text": "somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art pe"
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "w that combining gene expression datasets and domain-specific knowledge improves patient diagnosis in all three settings."
>    },
>    {
>     "doc_id": "arxiv:2502.21138",
>     "text": "Background: With the increasing availability of healthcare data, predictive modeling finds many applications in the biomedical domain, such as the evaluation of the level of risk f"
>    },
>    {
>     "doc_id": "arxiv:2502.21138",
>     "text": "n biomedical predictive modeling. Method: We simulated synthetic but realistic data of patients with intracranial aneurysm and experimented on the task of predicting their clinical"
>    }
>   ]
>  },
>  {
>   "idx": 25,
>   "query": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？",
>   "gold_answer": "长链推理研究强调奖励塑形对稳定 CoT 长度增长很关键，并把缩放可验证奖励信号视为强化学习的关键；Think When You Need 则通过长度和质量比较构造奖励，在保持答案正确性的同时鼓励更简洁的解释。两者的奖励设计差异在于：前者关注长链推理能否出现并稳定增长，后者关注按问题需要抑制过度思考、兼顾简洁与质量。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2510.00144",
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited set"
>    },
>    {
>     "doc_id": "arxiv:2504.03234",
>     "text": "Chain of Thought (CoT) reasoning enhances language models' performance but often leads to inefficient \"overthinking\" on simple problems. We identify that existing approaches direct"
>    },
>    {
>     "doc_id": "arxiv:2506.07142",
>     "text": "For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the ti"
>    },
>    {
>     "doc_id": "arxiv:2505.20101",
>     "text": "Adaptive Deep Reasoning: Triggering Deep Thinking When Needed"
>    },
>    {
>     "doc_id": "arxiv:2504.03234",
>     "text": "ctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground truth is unavailable. Experiments across multiple reasoning benchmarks demonstrate "
>    },
>    {
>     "doc_id": "arxiv:2504.03234",
>     "text": "Think When You Need: Self-Adaptive Chain-of-Thought Learning"
>    },
>    {
>     "doc_id": "arxiv:2505.22113",
>     "text": "Our analysis reveals that most LRMs exhibit overthinking in handling easy questions, generating unnecessarily lengthy reasoning chains. While many LRMs demonstrate high CoT quality"
>    },
>    {
>     "doc_id": "arxiv:2505.22113",
>     "text": "THINK-Bench: Evaluating Thinking Efficiency and Chain-of-Thought Quality of Large Reasoning Models"
>    },
>    {
>     "doc_id": "arxiv:2510.00144",
>     "text": "The ability of reinforcement learning algorithms to learn effective policies is determined by the rewards available during training. However, for practical problems, obtaining larg"
>    },
>    {
>     "doc_id": "arxiv:2509.01324",
>     "text": "with human judgments. Experimental results show that ParSeR consistently outperforms strong baselines, achieving the best results across multiple LLMs. Notably, compared to standar"
>    }
>   ]
>  },
>  {
>   "idx": 26,
>   "query": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？",
>   "gold_answer": "XIFBench 通过文化可访问性标注、约束级翻译验证以及以英文需求为语义锚点的需求式评估，支持跨语言一致评估；MCBench 提供客观、确定且代码可验证的评估，并用并行参考代码检查输出。差异在于前者侧重跨语言约束的语义锚定与翻译验证，后者侧重逐步执行结果的代码化客观核验。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.07539",
>     "text": "Large Language Models (LLMs) have demonstrated remarkable instruction-following capabilities across various applications. However, their performance in multilingual settings lacks "
>    },
>    {
>     "doc_id": "arxiv:2503.07539",
>     "text": "XIFBench: Evaluating Large Language Models on Multilingual Instruction Following"
>    },
>    {
>     "doc_id": "arxiv:2510.07892",
>     "text": "Recent frontier-level LLMs have saturated many previously difficult benchmarks, leaving little room for further differentiation. This progress highlights the need for challenging b"
>    },
>    {
>     "doc_id": "arxiv:2510.07892",
>     "text": "nlike prior benchmarks that depend on subjective judgments or general reasoning, MCBench offers an objective, deterministic and codeverifiable evaluation. This setup allows us to s"
>    },
>    {
>     "doc_id": "arxiv:2510.07892",
>     "text": "ation of these abilities, we provide a parallel reference code that can evaluate the accuracy of LLM output. We provide three evaluative metrics and three benchmark variants design"
>    },
>    {
>     "doc_id": "arxiv:2503.05185",
>     "text": "g graphs and dense indexes. Its effectiveness has been validated in extensive experiments, but notable gaps remain, highlighting the challenges presented by our FinTMMBench."
>    },
>    {
>     "doc_id": "arxiv:2503.08823",
>     "text": ", covering applications from finite state machines to financial computing. Our open-source evaluation framework automatically tests LLMs by generating Verilog code, verifying corre"
>    },
>    {
>     "doc_id": "arxiv:2506.12538",
>     "text": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
>    },
>    {
>     "doc_id": "arxiv:2503.07539",
>     "text": "on validation, and requirement-based evaluation using English requirements as semantic anchors across languages. Extensive experiments with various LLMs not only quantify performan"
>    },
>    {
>     "doc_id": "arxiv:2503.05185",
>     "text": "Finance decision-making often relies on in-depth data analysis across various data sources, including financial tables, news articles, stock prices, etc. In this work, we introduce"
>    }
>   ]
>  },
>  {
>   "idx": 27,
>   "query": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？",
>   "gold_answer": "LMT 用 Strategic Downsampling 缓解对称多向微调导致的方向退化，并用 Parallel Multilingual Prompting 借助类型学相关辅助语言增强跨语言迁移；HY-MT1.5 的训练框架整合通用与面向机器翻译的预训练、监督微调、on-policy 蒸馏和强化学习。差异在于 LMT 侧重数据采样与提示层面的多语言迁移策略，HY-MT1.5 侧重多阶段训练流程的组合。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.12140",
>     "text": "results show that incorporating multiple translation paradigms improves document-level translation quality and inference speed compared to prompting and agent-based methods."
>    },
>    {
>     "doc_id": "arxiv:2504.14669",
>     "text": "The rise of Large Language Models (LLMs) has reshaped machine translation (MT), but multilingual MT still relies heavily on parallel data for supervised fine-tuning (SFT), facing c"
>    },
>    {
>     "doc_id": "arxiv:2511.07003",
>     "text": "s and 234 translation directions. During development, we identify a previously overlooked phenomenon of \\textbf{directional degeneration}, where symmetric multi-way fine-tuning dat"
>    },
>    {
>     "doc_id": "arxiv:2511.07003",
>     "text": "egeneration. In addition, we design \\textbf{Parallel Multilingual Prompting (PMP)}, which leverages typologically related auxiliary languages to enhance cross-lingual transfer. Thr"
>    },
>    {
>     "doc_id": "arxiv:2512.24092",
>     "text": "language test sets. Beyond standard translation, the HY-MT1.5 series supports advanced constraints, including terminology intervention, context-aware translation, and format preser"
>    },
>    {
>     "doc_id": "arxiv:2511.07003",
>     "text": "Large language models have significantly advanced Multilingual Machine Translation (MMT), yet the broad language coverage, consistent translation quality, and English-centric bias "
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "Large Language Models (LLMs) have demonstrated strong capabilities in multilingual machine translation, sometimes even outperforming traditional neural systems. However, previous r"
>    },
>    {
>     "doc_id": "arxiv:2512.24092",
>     "text": "In this report, we introduce our latest translation models, HY-MT1.5-1.8B and HY-MT1.5-7B, a new family of machine translation models developed through a holistic training framewor"
>    },
>    {
>     "doc_id": "arxiv:2504.14669",
>     "text": "al knowledge of LLM. TRANS-ZERO combines Genetic Monte-Carlo Tree Search (G-MCTS) with preference optimization, achieving strong translation performance that rivals supervised meth"
>    },
>    {
>     "doc_id": "arxiv:2512.17639",
>     "text": "Large language models (LLMs) exhibit distinct and consistent personalities that greatly impact trust and engagement. While this means that personality frameworks would be highly va"
>    }
>   ]
>  },
>  {
>   "idx": 28,
>   "query": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？",
>   "gold_answer": "MSTS 发现非英语提示会提高不安全模型响应率，并显示多模态组合可揭示纯文本不显现的安全风险；多语言视觉语言模型综述则指出跨语言能力差异、翻译式评估占主导以及语言中立与文化意识之间的张力。两者结合说明，多语言视觉语言模型评估不能只看英语或纯文本，也不能仅依赖翻译式基准，而需纳入非英语文化情境和多模态安全测试。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.22123",
>     "text": "Multilingual Vision-Language Models, A Survey"
>    },
>    {
>     "doc_id": "arxiv:2503.03854",
>     "text": "Vision-Language Models Struggle to Align Entities across Modalities"
>    },
>    {
>     "doc_id": "arxiv:2509.10697",
>     "text": "A Survey on Retrieval And Structuring Augmented Generation with Large Language Models"
>    },
>    {
>     "doc_id": "arxiv:2509.22123",
>     "text": "This survey examines multilingual vision-language models that process text and images across languages. We review 33 models and 23 benchmarks, spanning encoder-only and generative "
>    },
>    {
>     "doc_id": "arxiv:2501.10057",
>     "text": "MSTS: A Multimodal Safety Test Suite for Vision-Language Models"
>    },
>    {
>     "doc_id": "arxiv:2407.17914",
>     "text": "Modelling Multimodal Integration in Human Concept Processing with Vision-Language Models"
>    },
>    {
>     "doc_id": "arxiv:2501.10057",
>     "text": "Vision-language models (VLMs), which process image and text inputs, are increasingly integrated into chat assistants and other consumer AI applications. Without proper safeguards, "
>    },
>    {
>     "doc_id": "arxiv:2411.03888",
>     "text": "# Title:Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models\nView a PDF of the paper titled Multi3Hate: Multimodal, Multilingua"
>    },
>    {
>     "doc_id": "arxiv:2509.09013",
>     "text": "Can Vision-Language Models Solve Visual Math Equations?"
>    },
>    {
>     "doc_id": "arxiv:2503.06492",
>     "text": "VisualSimpleQA: A Benchmark for Decoupled Evaluation of Large Vision-Language Models in Fact-Seeking Question Answering"
>    }
>   ]
>  },
>  {
>   "idx": 29,
>   "query": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？",
>   "gold_answer": "面向短答案评分的自适应RAG根据问题和学生答案动态检索并纳入领域知识，以弥补模型领域知识不足并提高评分准确性；Zero-RAG 则用 Mastery-Score 剪枝 RAG 语料中的冗余知识，并通过 Query Router 和 Noise-Tolerant Tuning 让已掌握问题主要依赖模型内部知识。前者侧重补充外部领域知识，后者侧重削减外部冗余并更好利用内部知识。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches "
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization"
>    },
>    {
>     "doc_id": "arxiv:2511.00505",
>     "text": "st of dense retrieval is highly related to the corpus size and thus significant redundant knowledge intensifies the dense retrieval's workload. On the other hand, the redundant kno"
>    },
>    {
>     "doc_id": "arxiv:2511.00505",
>     "text": "Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge"
>    },
>    {
>     "doc_id": "arxiv:2408.08444",
>     "text": "In knowledge-intensive tasks such as open-domain question answering (OpenQA), large language models (LLMs) often struggle to generate factual answers, relying solely on their inter"
>    },
>    {
>     "doc_id": "arxiv:2507.06956",
>     "text": "Large language models (LLMs) are very costly and inefficient to update with new information. To address this limitation, retrieval-augmented generation (RAG) has been proposed as a"
>    },
>    {
>     "doc_id": "arxiv:2511.00505",
>     "text": "Zero-RAG to tackle these challenges. Specifically, we first propose the Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it. After pruning, answers t"
>    },
>    {
>     "doc_id": "arxiv:2501.15228",
>     "text": "d to different RAG pipelines and benchmarks."
>    },
>    {
>     "doc_id": "arxiv:2505.17238",
>     "text": "Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)"
>    },
>    {
>     "doc_id": "arxiv:2511.00505",
>     "text": "further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results show that Zero-RAG prunes the Wikipedia corpus by 30\\% and accelerates the retr"
>    }
>   ]
>  },
>  {
>   "idx": 30,
>   "query": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？",
>   "gold_answer": "MULTITAT从3个主流TATQA数据集中采样数据；m3TQA则先整理50张中英文真实世界表格作为源数据。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.17253",
>     "text": "Question answering on the hybrid context of tables and text (TATQA) is a critical task, with broad applications in data-intensive domains. However, existing TATQA datasets are limi"
>    },
>    {
>     "doc_id": "arxiv:2502.17253",
>     "text": "ables and texts frequently appear in non-English languages. To address the limitations, we propose the first multilingual TATQA dataset (MULTITAT). Specifically, we sample data fro"
>    },
>    {
>     "doc_id": "arxiv:2508.16265",
>     "text": "ese limitations, we introduce a comprehensive framework for massively multilingual multitask table question answering, featuring m3TQA-Instruct, a large-scale benchmark spanning 97"
>    },
>    {
>     "doc_id": "arxiv:2508.16265",
>     "text": "eralization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a n"
>    },
>    {
>     "doc_id": "arxiv:2508.16265",
>     "text": "M3TQA: Massively Multilingual Multitask Table Question Answering"
>    },
>    {
>     "doc_id": "arxiv:2502.17253",
>     "text": "MULTITAT: Benchmarking Multilingual Table-and-Text Question Answering"
>    },
>    {
>     "doc_id": "arxiv:2502.17253",
>     "text": "ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Fur"
>    },
>    {
>     "doc_id": "arxiv:2508.16265",
>     "text": "Tabular data is a fundamental component of real-world information systems, yet most research in table understanding remains confined to English, leaving multilingual comprehension "
>    },
>    {
>     "doc_id": "arxiv:2505.19163",
>     "text": "Large Language Models (LLMs) have demonstrated remarkable performance across various disciplines and tasks. However, benchmarking their capabilities with multilingual spoken querie"
>    },
>    {
>     "doc_id": "arxiv:2405.07765",
>     "text": "Language models, potentially augmented with tool usage such as retrieval are becoming the go-to means of answering questions. Understanding and answering questions in real-world se"
>    }
>   ]
>  },
>  {
>   "idx": 31,
>   "query": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
>   "gold_answer": "GRIT训练一个大语言模型，通过指令区分并同时处理生成与嵌入任务；面向BERT的表示塑造方法则针对预训练模型测试token聚合和表示后处理等技术来提取句子嵌入。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2408.08073",
>     "text": "representation extraction methods improve the performance on STS and clustering tasks for all models considered. Very high improvements for static token-based models, especially ra"
>    },
>    {
>     "doc_id": "arxiv:2408.08073",
>     "text": "resentation post-processing techniques. We also test multiple ways of using a general Wikitext dataset to complement BERT's sentence embeddings. All methods are tested on eight Sem"
>    },
>    {
>     "doc_id": "arxiv:2408.08073",
>     "text": "nsive review of existing sentence embedding extraction and refinement methods, we thoroughly test different combinations and our original extensions of the most promising ones on p"
>    },
>    {
>     "doc_id": "arxiv:2410.05021",
>     "text": "DEPT: Decoupled Embeddings for Pre-training Language Models"
>    },
>    {
>     "doc_id": "arxiv:2402.09906",
>     "text": "All text-based language problems can be reduced to either generation or embedding. Current models only perform well at one or the other. We introduce generative representational in"
>    },
>    {
>     "doc_id": "arxiv:2502.02047",
>     "text": "text. For this purpose, we used cosine similarity utilizing embeddings from a fine-tuned BERT-based model for Amharic and Longest Common Subsequence (LCS). Additionally, we fine-tu"
>    },
>    {
>     "doc_id": "arxiv:2402.09906",
>     "text": "sets a new state of the art on the Massive Text Embedding Benchmark (MTEB) and outperforms all models up to its size on a range of generative tasks. By scaling up further, GritLM 8"
>    },
>    {
>     "doc_id": "arxiv:2402.09906",
>     "text": "h at no performance loss. Among other benefits, the unification via GRIT speeds up Retrieval-Augmented Generation (RAG) by > 60% for long documents, by no longer requiring separate"
>    },
>    {
>     "doc_id": "arxiv:2509.24254",
>     "text": "We examine how textual features in earnings press releases predict stock returns on earnings announcement days. Using over 138,000 press releases from 2005 to 2023, we compare trad"
>    },
>    {
>     "doc_id": "arxiv:2410.05021",
>     "text": "ting communication costs in direct proportion to both the communication frequency and the reduction in parameters, (3) enhance transformer body plasticity and generalization, impro"
>    }
>   ]
>  },
>  {
>   "idx": 32,
>   "query": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？",
>   "gold_answer": "Think When You Need通过长度与质量比较构造奖励来约束推理链，使模型在保持正确性的同时生成更简洁解释；多位乘法和动态规划任务上的分析则发现只保留存储中间结果的token即可获得相当性能，且中间结果以潜在形式保存也不影响表现。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.04955",
>     "text": "Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve comp"
>    },
>    {
>     "doc_id": "arxiv:2503.06232",
>     "text": "oT more effectively than LLMs. Furthermore, we highlight that annotation structure influences performance-explicit reasoning markers aid LLMs, while unmarked CoT better aligns with"
>    },
>    {
>     "doc_id": "arxiv:2505.16838",
>     "text": "d demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a"
>    },
>    {
>     "doc_id": "arxiv:2505.22113",
>     "text": "Our analysis reveals that most LRMs exhibit overthinking in handling easy questions, generating unnecessarily lengthy reasoning chains. While many LRMs demonstrate high CoT quality"
>    },
>    {
>     "doc_id": "arxiv:2505.04955",
>     "text": "would change correspondingly. These findings suggest that CoT tokens may function like variables in computer programs but with potential drawbacks like unintended shortcuts and com"
>    },
>    {
>     "doc_id": "arxiv:2505.20101",
>     "text": "approaches, such as length-aware prompt engineering, supervised fine-tuning on CoT data with variable lengths, and reinforcement learning with length penalties. Although these meth"
>    },
>    {
>     "doc_id": "arxiv:2505.20101",
>     "text": "ong CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess "
>    },
>    {
>     "doc_id": "arxiv:2505.16838",
>     "text": "Chain-of-Thought (CoT) reasoning enhances large language models (LLMs) by enabling step-by-step problem-solving, yet its extension to Long-CoT introduces substantial computational "
>    },
>    {
>     "doc_id": "arxiv:2504.03234",
>     "text": "ctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground truth is unavailable. Experiments across multiple reasoning benchmarks demonstrate "
>    },
>    {
>     "doc_id": "arxiv:2511.22176",
>     "text": "reasoning paths. On arithmetic word problems, F-CoT reduces generated tokens by 2-3x while maintaining accuracy comparable to standard zero-shot CoT. These results highlight struct"
>    }
>   ]
>  },
>  {
>   "idx": 33,
>   "query": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？",
>   "gold_answer": "Imit-MNMT借助专家模型生成伪平行语料，并用语言特定加权和翻译行为模仿来扩展新语言且减轻遗忘；灾难性遗忘条件研究发现模型与数据规模的相对比例是主要决定因素，指令遵循能力比架构更关键，跨语言对齐也可缓解遗忘。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2311.08538",
>     "text": "ew and existing languages while mitigating catastrophic forgetting."
>    },
>    {
>     "doc_id": "arxiv:2311.08538",
>     "text": "etween the new language and English is available. Previous methods, such as continued training on parallel data including the new language, often suffer from catastrophic forgettin"
>    },
>    {
>     "doc_id": "arxiv:2311.08538",
>     "text": "guage processing. Specifically, we leverage an expert model to generate pseudo-parallel corpora between the new language and the existing languages. We then introduce a data distri"
>    },
>    {
>     "doc_id": "arxiv:2311.08538",
>     "text": "Despite the growing variety of languages supported by existing multilingual neural machine translation (MNMT) models, most of the world's languages are still being left behind. We "
>    },
>    {
>     "doc_id": "arxiv:2406.08092",
>     "text": "Understanding representation transfer in multilingual neural machine translation (MNMT) can reveal the reason for the zero-shot translation deficiency. In this work, we systematica"
>    },
>    {
>     "doc_id": "arxiv:2507.08309",
>     "text": "strong monolingual OCR ability while learning to translate text across languages. Comprehensive experiments demonstrate the proposed SSR learning helps mitigate catastrophic forget"
>    },
>    {
>     "doc_id": "arxiv:2507.08309",
>     "text": "in the forgetting of the model's existing monolingual abilities, such as OCR. To address these challenges, we introduce a novel fine-tuning paradigm, named Synchronously Self-Revie"
>    },
>    {
>     "doc_id": "arxiv:2507.08309",
>     "text": "Multimodal Large Language Models (MLLMs) have shown strong performance in document image tasks, especially Optical Character Recognition (OCR). However, they struggle with Document"
>    },
>    {
>     "doc_id": "arxiv:2505.15291",
>     "text": "Large Language Models (LLMs) have significantly advanced text generation capabilities, including tasks like summarization, often producing coherent and fluent outputs. However, fai"
>    },
>    {
>     "doc_id": "arxiv:2507.12672",
>     "text": "ian to Chechen and reverse direction, respectively. The release of the translation models is accompanied by the distribution of parallel words, phrases and sentences corpora and mu"
>    }
>   ]
>  },
>  {
>   "idx": 34,
>   "query": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？",
>   "gold_answer": "零样本长度可控摘要策略通过长度近似、目标调整、样本过滤和自动修订等推理期方法改善长度遵循，无需微调模型或改动架构；PRE则把与三角不耐烦信号相连的连续进度比例嵌入集成进标准Transformer架构来实现稳定的长度控制。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.06938",
>     "text": "Progress Ratio Embeddings: An Impatience Signal for Robust Length Control in Neural Text Generation"
>    },
>    {
>     "doc_id": "arxiv:2512.06938",
>     "text": "remaining token count leads to instability. To provide robust length control, we introduce Progress Ratio Embeddings (PRE), as continuous embeddings tied to a trigonometric impatie"
>    },
>    {
>     "doc_id": "arxiv:2512.06938",
>     "text": "Modern neural language models achieve high accuracy in text generation, yet precise control over generation length remains underdeveloped. In this paper, we first investigate a rec"
>    },
>    {
>     "doc_id": "arxiv:2501.17039",
>     "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
>    },
>    {
>     "doc_id": "arxiv:2508.03453",
>     "text": "Cropping outperforms dropout as an augmentation strategy for self-supervised training of text embeddings"
>    },
>    {
>     "doc_id": "arxiv:2505.12831",
>     "text": "Contrastive Prompting Enhances Sentence Embeddings in LLMs through Inference-Time Steering"
>    },
>    {
>     "doc_id": "arxiv:2503.17279",
>     "text": "The meaning conveyed by a sentence often depends on the context in which it appears. Despite the progress of sentence embedding methods, it remains unclear how to best modify a sen"
>    },
>    {
>     "doc_id": "arxiv:2410.05021",
>     "text": "DEPT: Decoupled Embeddings for Pre-training Language Models"
>    },
>    {
>     "doc_id": "arxiv:2510.22733",
>     "text": "cument-document interactions. In this paper, we propose a simple yet effective unified framework \\text{E}^2\\text{Rank}, means Efficient Embedding-based Ranking (also means Embeddin"
>    },
>    {
>     "doc_id": "arxiv:2510.19340",
>     "text": "CoRECT: A Framework for Evaluating Embedding Compression Techniques at Scale"
>    }
>   ]
>  },
>  {
>   "idx": 35,
>   "query": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？",
>   "gold_answer": "TREC Deep Learning 2019 的重标注显示，判断者分歧未改变系统排名，但新相关性判断会使部分模型明显退化，因此测试集需经受重复使用后的有效性检验；NeuCLIRBench 则以大规模判断、单语/跨语言/多语言场景和强神经检索融合基线来增强区分力并减少对 BM25 的依赖。二者分别从失效风险与覆盖和基线设计两方面互补。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.20937",
>     "text": "needed if top-effectiveness requires overfitting to a single interpretation of relevance. We run a reproducibility study and re-annotate the relevance judgments of the 2019~TREC De"
>    },
>    {
>     "doc_id": "arxiv:2511.14758",
>     "text": "ion supports several retrieval scenarios including: monolingual retrieval in English, Chinese, Persian, or Russian; cross-language retrieval with English as the query language and "
>    },
>    {
>     "doc_id": "arxiv:2511.14758",
>     "text": "NeuCLIRBench: A Modern Evaluation Collection for Monolingual, Cross-Language, and Multilingual Information Retrieval"
>    },
>    {
>     "doc_id": "arxiv:2511.14758",
>     "text": "To measure advances in retrieval, test collections with relevance judgments that can faithfully distinguish systems are required. This paper presents NeuCLIRBench, an evaluation co"
>    },
>    {
>     "doc_id": "arxiv:2411.06254",
>     "text": "rs: BM25, bi-encoder, and cross-encoder, and adapts decoder-only LLMs to compute fine-grained relevance scores on the selected content. Experiments demonstrate that abstract-augmen"
>    },
>    {
>     "doc_id": "arxiv:2603.09891",
>     "text": "iven responses. Participants are tasked with designing pipelines that combine retrieval and generation while ensuring transparency and factual grounding. The track leverages the MS"
>    },
>    {
>     "doc_id": "arxiv:2511.14758",
>     "text": "topics of 2022, 2023, and 2024. The 250,128 judgments across approximately 150 queries for the monolingual and cross-language tasks and 100 queries for multilingual retrieval provi"
>    },
>    {
>     "doc_id": "arxiv:2509.22123",
>     "text": "This survey examines multilingual vision-language models that process text and images across languages. We review 33 models and 23 benchmarks, spanning encoder-only and generative "
>    },
>    {
>     "doc_id": "arxiv:2505.13757",
>     "text": "Scientific retrieval is essential for advancing academic discovery. Within this process, document reranking plays a critical role by refining first-stage retrieval results. However"
>    },
>    {
>     "doc_id": "arxiv:2503.08823",
>     "text": "ResBench: A Resource-Aware Benchmark for LLM-Generated FPGA Designs"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "idx": 24,
    "label": "Partial",
    "evidence": "仅见链接预测更利用KG语义及GCAT架构；缺节点对分类与GCAT性能比较",
    "doc_ids": ["arxiv:2504.08445", "arxiv:2507.03947"]
  },
  {
    "idx": 25,
    "label": "Partial",
    "evidence": "仅见TTYN正确与简洁表述及过思考背景；缺长链奖励塑形、可验证信号细节",
    "doc_ids": ["arxiv:2504.03234", "arxiv:2510.00144"]
  },
  {
    "idx": 26,
    "label": "Partial",
    "evidence": "见XIF语义锚点与MC代码核验/并行参考；缺文化可及与明确翻译验证",
    "doc_ids": ["arxiv:2503.07539", "arxiv:2510.07892"]
  },
  {
    "idx": 27,
    "label": "Partial",
    "evidence": "见LMT方向退化及PMP；缺Strategic Downsampling与HY多阶段训练",
    "doc_ids": ["arxiv:2511.07003", "arxiv:2512.24092"]
  },
  {
    "idx": 28,
    "label": "Not",
    "evidence": "仅见两项资源名称和范围，未见非英语风险、翻译式评估等具体发现",
    "doc_ids": ["arxiv:2509.22123", "arxiv:2501.10057"]
  },
  {
    "idx": 29,
    "label": "Partial",
    "evidence": "见Zero-RAG剪枝冗余与内部知识利用；缺短答案评分自适应检索细节",
    "doc_ids": ["arxiv:2511.00505"]
  },
  {
    "idx": 30,
    "label": "Not",
    "evidence": "MULTITAT来源被截断，m3TQA未见50张真实表格；原始数据来源差异不明",
    "doc_ids": ["arxiv:2502.17253", "arxiv:2508.16265"]
  },
  {
    "idx": 31,
    "label": "Full",
    "evidence": "GRIT统一生成与嵌入，BERT侧测试表示提取与后处理，核心差异已覆盖",
    "doc_ids": ["arxiv:2402.09906", "arxiv:2408.08073"]
  },
  {
    "idx": 32,
    "label": "Partial",
    "evidence": "见TTYN正确简洁及CoT变量作用；缺仅留中间结果token和潜式保存发现",
    "doc_ids": ["arxiv:2504.03234", "arxiv:2505.04955"]
  },
  {
    "idx": 33,
    "label": "Partial",
    "evidence": "见Imit-MNMT伪平行语料与数据分布；缺灾难性遗忘条件研究的规模/指令结论",
    "doc_ids": ["arxiv:2311.08538"]
  },
  {
    "idx": 34,
    "label": "Partial",
    "evidence": "见PRE连续进度嵌入及三角不耐烦信号；未见零样本长度可控摘要推理期方法",
    "doc_ids": ["arxiv:2512.06938"]
  },
  {
    "idx": 35,
    "label": "Partial",
    "evidence": "见TREC重标注及NeuCLIR多场景大判断；缺重标注结果与神经融合基线",
    "doc_ids": ["arxiv:2502.20937", "arxiv:2511.14758"]
  }
]
