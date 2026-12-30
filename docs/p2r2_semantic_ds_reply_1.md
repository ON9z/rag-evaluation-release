# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的多文档问答审稿人。下面每条给出一个生成的 query、参考答案 answer_ref、两段源文本 text1/text2、以及该 query 对应的 quote1/quote2。请**只看所给文本**，逐条做严格审计，并先尝试单文本作答再做判断：
> 1) natural：query 是否自然、自包含、没有 pid/文本1/文本2/A/B/材料/摘要/原文等标签污染？
> 2) one_question：query 是否真正是单一自然问句（只有一个疑问焦点，恰好一个问号且在句末）？
> 3) mechanical_parallel：query 是否只是两个独立子问/独立摘要拼接，或“文本1背景+文本2主问”的伪连接（即使只有一个问号）？
> 4) text1_only_can_answer：只给 query 与 text1（不给 text2），一位只读 text1 的答题者能否完整回答**核心问题**？若能，填 true；若不能，填 false。请先在心中尝试用 text1 作答再判。
> 5) text2_only_can_answer：只给 query 与 text2（不给 text1），能否完整回答核心问题？
> 6) other_text_role：另一篇（非主答文本）在问句中扮演什么角色？枚举：required_fact / background / premise / definition / motivation / redundant / none。只有 required_fact 才可能 both_required=true。
> 7) both_required：必须由消融推出 true 仅当 text1_only_can_answer=false 且 text2_only_can_answer=false，且 answer_ref 确实同时使用两篇承重事实（删去任一篇事实核心答案不完整）；若一篇只是背景/前提/复述或答案删去仍完整，必须 false。
> 8) leakage：query 是否包含 quote1/quote2 的逐字片段、**中文翻译**、近义改写、压缩版、结果数字（分数/百分比/倍数/准确率/F1/耗时等），或直接把答案/结论先说在问题里？**只要语义上把 quote 翻成中文或换词复述，就判 true**；请给出 leakage_type：none|verbatim|translation|paraphrase|compression|numeric|answer_leak，以及 evidence 指向子句。
> 只输出一个 ```json 代码块，数组对象：{"pid":"PP01","natural":true,"one_question":true,"mechanical_parallel":false,"text1_only_can_answer":false,"text2_only_can_answer":false,"other_text_role":"required_fact","both_required":true,"leakage":false,"leakage_type":"none","leakage_evidence":"","reason":"<=80字"}。不要输出其他内容。
> 
> 待审条目：
> [
>  {
>   "pid": "PP08",
>   "query": "GODE与GOProteinGNN在融合结构与知识图谱信息的方式上有何不同？",
>   "answer_ref": "GODE把分子同时视为自身图结构和更大分子知识图谱中的节点，预训练两个作用于不同图结构的GNN，并以对比学习融合分子图与对应知识图谱子结构，从而提升分子性质预测；GOProteinGNN则把蛋白质知识图谱信息融入蛋白质语言模型生成氨基酸级表示的过程，并进一步在训练中学习整个蛋白质知识图谱，以捕获超越三元组的关系依赖。前者强调分子局部图与知识图谱子结构的双层对比对齐，后者强调从氨基酸到整蛋白并利用完整知识图谱的跨层次整合。",
>   "quote1": "GODE effectively fuses molecular structures with their corresponding knowledge graph substructures",
>   "quote2": "GOProteinGNN uniquely learns the entire protein knowledge graph during training",
>   "text1": "Bi-level Contrastive Learning for Knowledge-Enhanced Molecule Representations\n\nMolecular representation learning is vital for various downstream applications, including the analysis and prediction of molecular properties and side effects. While Graph Neural Networks (GNNs) have been a popular framework for modeling molecular data, they often struggle to capture the full complexity of molecular representations. In this paper, we introduce a novel method called GODE, which accounts for the dual-level structure inherent in molecules. Molecules possess an intrinsic graph structure and simultaneously function as nodes within a broader molecular knowledge graph. GODE integrates individual molecular graph representations with multi-domain biochemical data from knowledge graphs. By pre-training two GNNs on different graph structures and employing contrastive learning, GODE effectively fuses molecular structures with their corresponding knowledge graph substructures. This fusion yields a more robust and informative representation, enhancing molecular property predictions by leveraging both chemical and biological information. When fine-tuned across 11 chemical property tasks, our model significantly outperforms existing benchmarks, achieving an average ROC-AUC improvement of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks.",
>   "text2": "GOProteinGNN: Leveraging Protein Knowledge Graphs for Protein Representation Learning\n\nProteins play a vital role in biological processes and are indispensable for living organisms. Accurate representation of proteins is crucial, especially in drug development. Recently, there has been a notable increase in interest in utilizing machine learning and deep learning techniques for unsupervised learning of protein representations. However, these approaches often focus solely on the amino acid sequence of proteins and lack factual knowledge about proteins and their interactions, thus limiting their performance. In this study, we present GOProteinGNN, a novel architecture that enhances protein language models by integrating protein knowledge graph information during the creation of amino acid level representations. Our approach allows for the integration of information at both the individual amino acid level and the entire protein level, enabling a comprehensive and effective learning process through graph-based learning. By doing so, we can capture complex relationships and dependencies between proteins and their functional annotations, resulting in more robust and contextually enriched protein representations. Unlike previous methods, GOProteinGNN uniquely learns the entire protein knowledge graph during training, which allows it to capture broader relational nuances and dependencies beyond mere triplets as done in previous work. We perform a comprehensive evaluation on several downstream tasks demonstrating that GOProteinGNN consistently outperforms previous methods, showcasing its effectiveness and establishing it as a state-of-the-art solution for protein representation learning."
>  },
>  {
>   "pid": "PP22",
>   "query": "EDC2-RAG与Zero-RAG在削减RAG冗余知识时所依据的判别信号有何不同？",
>   "answer_ref": "EDC2-RAG利用文档间潜在关系来同时去除无关信息和冗余内容，而Zero-RAG先用Mastery-Score识别语言模型已掌握的外部冗余知识并剪枝，再以查询路由和噪声容忍调优减少干扰。",
>   "quote1": "utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content",
>   "quote2": "propose the Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it",
>   "text1": "Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation\n\nRetrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content. We validate our approach, built upon GPT-3.5-Turbo and GPT-4o-mini, on widely used knowledge-QA and Hallucination-Detection datasets. Experimental results show that our method achieves consistent performance improvements across various scenarios and experimental settings, demonstrating strong robustness and applicability. Our code and datasets are available at this https URL.",
>   "text2": "Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge\n\nRetrieval-Augmented Generation has shown remarkable results to address Large Language Models' hallucinations, which usually uses a large external corpus to supplement knowledge to LLMs. However, with the development of LLMs, the internal knowledge of LLMs has expanded significantly, thus causing significant knowledge redundancy between the external corpus and LLMs. On the one hand, the indexing cost of dense retrieval is highly related to the corpus size and thus significant redundant knowledge intensifies the dense retrieval's workload. On the other hand, the redundant knowledge in the external corpus is not helpful to LLMs and our exploratory analysis shows that it instead hurts the RAG performance on those questions which the LLM can answer by itself. To address these issues, we propose Zero-RAG to tackle these challenges. Specifically, we first propose the Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it. After pruning, answers to \"mastered\" questions rely primarily on internal knowledge of the LLM. To better harness the internal capacity, we propose Query Router and Noise-Tolerant Tuning to avoid the irrelevant documents' distraction and thus further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results show that Zero-RAG prunes the Wikipedia corpus by 30\\% and accelerates the retrieval stage by 22\\%, without compromising RAG's performance."
>  },
>  {
>   "pid": "PP01",
>   "query": "推理规模对链式思维压缩效果与扰动稳健性的制约方式有何不同？",
>   "answer_ref": "两项研究都把链式思维的规模作为关键变量，但落点不同：一项发现压缩指令下推理长度与准确率存在普遍权衡，且每题存在决定成功所需的最小词元复杂度，提示压缩策略远未达到理论极限；另一项给出在输出波动可接受时输入扰动的上界，并证明该上界随链式思维推理步数增加而提高，但即使无限长也不能消除扰动影响。因此，推理规模一方面关联解题所需的最小词元阈值与压缩空间，另一方面关联对输入扰动的容许范围，却无法把扰动影响归零。",
>   "quote1": "we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains",
>   "quote2": "This upper bound is positively correlated with the number of reasoning steps in the CoT",
>   "text1": "How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach\n\nChain-of-thought prompting has emerged as a powerful technique for enabling large language models (LLMs) to solve complex reasoning tasks. However, these reasoning chains can be verbose, raising concerns about efficiency. In response, recent works have sought to decrease response lengths through simple prompting strategies (e.g. 'be concise'). In this work, we conduct the first systematic study of the relationship between reasoning length and model performance across a diverse range of compression instructions (e.g. 'use 10 words or less' or 'remove all punctuation'). In doing so, we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains. We demonstrate that this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity' - a minimal number of tokens required for successful problem-solving. We show how token complexity enables us to compute information-theoretic limits on the accuracy-compression tradeoff, and find that prompt-based compression strategies operate far from these theoretical limits. This suggests there may be significant room for improvement and our framework provides a benchmark to help researchers evaluate progress in reasoning efficiency. Our work also highlights the importance of adaptive compression -- giving shorter responses for easier questions -- and we show that token complexity is a useful tool for measuring this capability.",
>   "text2": "Bounds of Chain-of-Thought Robustness: Reasoning Steps, Embed Norms, and Beyond\n\nExisting research indicates that the output of Chain-of-Thought (CoT) is significantly affected by input perturbations. Although many methods aim to mitigate such impact by optimizing prompts, a theoretical explanation of how these perturbations influence CoT outputs remains an open area of research. This gap limits our in-depth understanding of how input perturbations propagate during the reasoning process and hinders further improvements in prompt optimization methods. Therefore, in this paper, we theoretically analyze the effect of input perturbations on the fluctuation of CoT outputs. We first derive an upper bound for input perturbations under the condition that the output fluctuation is within an acceptable range, based on which we prove that: (i) This upper bound is positively correlated with the number of reasoning steps in the CoT; (ii) Even an infinitely long reasoning process cannot eliminate the impact of input perturbations. We then apply these conclusions to the Linear Self-Attention (LSA) model, which can be viewed as a simplified version of the Transformer. For the LSA model, we prove that the upper bound for input perturbation is negatively correlated with the norms of the input embedding and hidden state vectors. To validate this theoretical analysis, we conduct experiments on three mainstream datasets and four mainstream models. The experimental results align with our theoretical analysis, empirically demonstrating the correctness of our findings."
>  },
>  {
>   "pid": "PP15",
>   "query": "长文档摘要的规划式生成与输出位置分析共同揭示了哪些忠实性失效环节？",
>   "answer_ref": "规划引导式摘要中计划本身与摘要一样可能产生幻觉，因而不能保证摘要是忠实的；位置分析则发现长回答中的幻觉偏向后段集中。两者共同指出忠实性失效可出现在计划层和输出后段。",
>   "quote1": "plans are equally likely to contain hallucinations compared to summaries",
>   "quote2": "hallucinations tend to concentrate disproportionately in the latter parts of the generated long response",
>   "text1": "Exploration of Plan-Guided Summarization for Narrative Texts: the Case of Small Language Models\n\nPlan-guided summarization attempts to reduce hallucinations in small language models (SLMs) by grounding generated summaries to the source text, typically by targeting fine-grained details such as dates or named entities. In this work, we investigate whether plan-based approaches in SLMs improve summarization in long document, narrative tasks. Narrative texts' length and complexity often mean they are difficult to summarize faithfully. We analyze existing plan-guided solutions targeting fine-grained details, and also propose our own higher-level, narrative-based plan formulation. Our results show that neither approach significantly improves on a baseline without planning in either summary quality or faithfulness. Human evaluation reveals that while plan-guided approaches are often well grounded to their plan, plans are equally likely to contain hallucinations compared to summaries. As a result, the plan-guided summaries are just as unfaithful as those from models without planning. Our work serves as a cautionary tale to plan-guided approaches to summarization, especially for long, complex domains such as narrative texts. Code available at this https URL",
>   "text2": "Hallucinate at the Last in Long Response Generation: A Case Study on Long Document Summarization\n\nLarge Language Models (LLMs) have significantly advanced text generation capabilities, including tasks like summarization, often producing coherent and fluent outputs. However, faithfulness to source material remains a significant challenge due to the generation of hallucinations. While extensive research focuses on detecting and reducing these inaccuracies, less attention has been paid to the positional distribution of hallucination within generated text, particularly in long outputs. In this work, we investigate where hallucinations occur in LLM-based long response generation, using long document summarization as a key case study. Focusing on the challenging setting of long context-aware long response generation, we find a consistent and concerning phenomenon: hallucinations tend to concentrate disproportionately in the latter parts of the generated long response. To understand this bias, we explore potential contributing factors related to the dynamics of attention and decoding over long sequences. Furthermore, we investigate methods to mitigate this positional hallucination, aiming to improve faithfulness specifically in the concluding segments of long outputs."
>  }
> ]

---

## 顾问答复

```json
[
  {
    "pid": "PP08",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": true,
    "leakage_type": "compression",
    "leakage_evidence": "融合结构与知识图谱信息",
    "reason": "比较题；单文本仅覆盖一方方法，需两篇；问句压缩复述quote1融合表述。"
  },
  {
    "pid": "PP22",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": true,
    "leakage_type": "compression",
    "leakage_evidence": "削减RAG冗余知识",
    "reason": "比较题；各篇只给一方判别信号，需两篇；问句压缩复述引文削减冗余知识。"
  },
  {
    "pid": "PP01",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "单一比较问；两篇分别给压缩权衡与扰动上界，缺一不可；未泄漏结论。"
  },
  {
    "pid": "PP15",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "共性问题；两篇分别给计划层与前/后段证据，缺一不可；问句未复述引文。"
  }
]
```
