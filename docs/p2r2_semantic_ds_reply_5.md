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
>   "pid": "PP16",
>   "query": "TANQ与M3TQA在表格问答数据的构建重点上有何不同？",
>   "answer_ref": "TANQ围绕跨多个来源的信息构建表格，并要求给出结果表格各单元格的来源；M3TQA从中英文真实表格出发，经多步LLM翻译流程扩展到多种语言并设计多类表格推理任务。",
>   "quote1": "the answers require building tables from information across multiple sources",
>   "quote2": "curating 50 real-world tables in Chinese and English, then applying a robust six-step LLM-based translation pipeline",
>   "text1": "TANQ: An open domain dataset of table answered questions\n\nLanguage models, potentially augmented with tool usage such as retrieval are becoming the go-to means of answering questions. Understanding and answering questions in real-world settings often requires retrieving information from different sources, processing and aggregating data to extract insights, and presenting complex findings in form of structured artifacts such as novel tables, charts, or infographics. In this paper, we introduce TANQ, the first open domain question answering dataset where the answers require building tables from information across multiple sources. We release the full source attribution for every cell in the resulting table and benchmark state-of-the-art language models in open, oracle, and closed book setups. Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead.",
>   "text2": "M3TQA: Massively Multilingual Multitask Table Question Answering\n\nTabular data is a fundamental component of real-world information systems, yet most research in table understanding remains confined to English, leaving multilingual comprehension significantly underexplored. Existing multilingual table benchmarks suffer from geolinguistic imbalance - overrepresenting certain languages and lacking sufficient scale for rigorous cross-lingual analysis. To address these limitations, we introduce a comprehensive framework for massively multilingual multitask table question answering, featuring m3TQA-Instruct, a large-scale benchmark spanning 97 languages across diverse language families, including underrepresented and low-resource languages. We construct m3TQA by curating 50 real-world tables in Chinese and English, then applying a robust six-step LLM-based translation pipeline powered by DeepSeek and GPT-4o, achieving high translation fidelity with a median BLEU score of 60.19 as validated through back-translation. The benchmark includes 2,916 professionally annotated question-answering pairs across four tasks designed to evaluate nuanced table reasoning capabilities. Experiments on state-of-the-art LLMs reveal critical insights into cross-lingual generalization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a new standard for multilingual table understanding, providing both a challenging evaluation platform and a scalable methodology for future research."
>  },
>  {
>   "pid": "PP18",
>   "query": "AlignVLM与DPA在视觉—语言对齐中对语言先验的处理方式有何不同？",
>   "answer_ref": "AlignVLM把视觉特征映射为LLM文本嵌入的加权平均以利用语言先验进行对齐，而DPA在预训练中用代理LLM把视觉—语言对齐与语言先验干扰解耦，并辅以按视觉相关性调整损失；区别在于前者主动利用语言先验，后者着力隔离其干扰。",
>   "quote1": "maps visual features to a weighted average of LLM text embeddings",
>   "quote2": "a proxy LLM during pretraining to decouple the vision-language alignment process from language prior interference",
>   "text1": "AlignVLM: Bridging Vision and Language Latent Spaces for Multimodal Understanding\n\nAligning visual features with language embeddings is a key challenge in vision-language models (VLMs). The performance of such models hinges on having a good connector that maps visual features generated by a vision encoder to a shared embedding space with the LLM while preserving semantic similarity. Existing connectors, such as multilayer perceptrons (MLPs), often produce out-of-distribution or noisy inputs, leading to misalignment between the modalities. In this work, we propose a novel vision-text alignment method, AlignVLM, that maps visual features to a weighted average of LLM text embeddings. Our approach leverages the linguistic priors encoded by the LLM to ensure that visual features are mapped to regions of the space that the LLM can effectively interpret. AlignVLM is particularly effective for document understanding tasks, where scanned document images must be accurately mapped to their textual content. Our extensive experiments show that AlignVLM achieves state-of-the-art performance compared to prior alignment methods. We provide further analysis demonstrating improved vision-text feature alignment and robustness to noise.",
>   "text2": "Decoupled Proxy Alignment: Mitigating Language Prior Conflict for Multimodal Alignment in MLLM\n\nMultimodal large language models (MLLMs) have gained significant attention due to their impressive ability to integrate vision and language modalities. Recent advancements in MLLMs have primarily focused on improving performance through high-quality datasets, novel architectures, and optimized training strategies. However, in this paper, we identify a previously overlooked issue, language prior conflict, a mismatch between the inherent language priors of large language models (LLMs) and the language priors in training datasets. This conflict leads to suboptimal vision-language alignment, as MLLMs are prone to adapting to the language style of training samples. To address this issue, we propose a novel training method called Decoupled Proxy Alignment (DPA). DPA introduces two key innovations: (1) the use of a proxy LLM during pretraining to decouple the vision-language alignment process from language prior interference, and (2) dynamic loss adjustment based on visual relevance to strengthen optimization signals for visually relevant tokens. Extensive experiments demonstrate that DPA significantly mitigates the language prior conflict, achieving superior alignment performance across diverse datasets, model families, and scales. Our method not only improves the effectiveness of MLLM training but also shows exceptional generalization capabilities, making it a robust approach for vision-language alignment. Our code is available at this https URL."
>  }
> ]

---

## 顾问答复

```json
[
  {
    "pid": "PP16",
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
    "reason": "单一比较问句，无标签污染；两篇分别给出各自构建重点，缺一无法完成对比。"
  },
  {
    "pid": "PP18",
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
    "reason": "单一差异比较问句；需两篇分别说明对语言先验的利用与解耦，缺一不完整。"
  }
]
```
