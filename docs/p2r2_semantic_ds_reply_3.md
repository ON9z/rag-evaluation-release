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
>   "pid": "PP13",
>   "query": "LLM裁判在模型对齐评估和测试时扩展中筛选或改进回答的有效性有何差异？",
>   "answer_ref": "LLM裁判在模型对齐评估中受提示模板显著影响且与人类评价仅呈中等一致；在测试时扩展中则在重排阶段可与结果奖励模型竞争，但在束搜索中持续逊于过程奖励模型，其自然语言批评也难以有效引导改进。",
>   "quote1": "a significant impact of prompt templates on LLM judge performance",
>   "quote2": "they are consistently worse than process reward models in beam search procedures",
>   "text1": "Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks: Explainable Metrics and Diverse Prompt Templates\n\nLLM-as-a-Judge has been widely applied to evaluate and compare different LLM alignmnet approaches (e.g., RLHF and DPO). However, concerns regarding its reliability have emerged, due to LLM judges' biases and inconsistent decision-making. Previous research has developed evaluation frameworks to assess reliability of LLM judges and their alignment with human preferences. However, the employed evaluation metrics often lack adequate explainability and fail to address LLM internal inconsistency. Additionally, existing studies inadequately explore the impact of various prompt templates when applying LLM-as-a-Judge methods, leading to potentially inconsistent comparisons between different alignment algorithms. In this work, we systematically evaluate LLM-as-a-Judge on alignment tasks by defining more theoretically interpretable evaluation metrics and explicitly mitigating LLM internal inconsistency from reliability metrics. We develop an open-source framework to evaluate, compare, and visualize the reliability and alignment of LLM judges, which facilitates practitioners to choose LLM judges for alignment tasks. In the experiments, we examine effects of diverse prompt templates on LLM-judge reliability and also demonstrate our developed framework by comparing various LLM judges on two common alignment datasets (i.e., TL;DR Summarization and HH-RLHF-Helpfulness). Our results indicate a significant impact of prompt templates on LLM judge performance, as well as a mediocre alignment level between the tested LLM judges and human evaluators.",
>   "text2": "Evaluating Judges as Evaluators: The JETTS Benchmark of LLM-as-Judges as Test-Time Scaling Evaluators\n\nScaling test-time computation, or affording a generator large language model (LLM) extra compute during inference, typically employs the help of external non-generative evaluators (i.e., reward models). Concurrently, LLM-judges, models trained to generate evaluations and critiques (explanations) in natural language, are becoming increasingly popular in automatic evaluation. Despite judge empirical successes, their effectiveness as evaluators in test-time scaling settings is largely unknown. In this paper, we introduce the Judge Evaluation for Test-Time Scaling (JETTS) benchmark, which evaluates judge performance in three domains (math reasoning, code generation, and instruction following) under three task settings: response reranking, step-level beam search, and critique-based response refinement. We evaluate 10 different judge models (7B-70B parameters) for 8 different base generator models (6.7B-72B parameters). Our benchmark shows that while judges are competitive with outcome reward models in reranking, they are consistently worse than process reward models in beam search procedures. Furthermore, though unique to LLM-judges, their natural language critiques are currently ineffective in guiding the generator towards better responses."
>  },
>  {
>   "pid": "PP21",
>   "query": "基于FinBERT的金融文本特征在预测市场走势与公告日收益方面共同体现了什么信息价值？",
>   "answer_ref": "金融新闻情绪被证明是预测市场走势的有效因子，而新闻稿软信息也被发现与盈余惊喜等硬信息同样有信息量且FinBERT预测力最高，因此基于FinBERT的金融文本特征在这两类预测情境中都承载可预测信息。",
>   "quote1": "sentiment is an effective factor in predicting market movement",
>   "quote2": "press release content (soft information) is as informative as earnings surprise (hard information)",
>   "text1": "Financial sentiment analysis using FinBERT with application in predicting stock movement\n\nWe apply sentiment analysis in financial context using FinBERT, and build a deep neural network model based on LSTM to predict the movement of financial market movement. We apply this model on stock news dataset, and compare its effectiveness to BERT, LSTM and classical ARIMA model. We find that sentiment is an effective factor in predicting market movement. We also propose several method to improve the model.",
>   "text2": "Extracting the Structure of Press Releases for Predicting Earnings Announcement Returns\n\nWe examine how textual features in earnings press releases predict stock returns on earnings announcement days. Using over 138,000 press releases from 2005 to 2023, we compare traditional bag-of-words and BERT-based embeddings. We find that press release content (soft information) is as informative as earnings surprise (hard information), with FinBERT yielding the highest predictive power. Combining models enhances explanatory strength and interpretability of the content of press releases. Stock prices fully reflect the content of press releases at market open. If press releases are leaked, it offers predictive advantage. Topic analysis reveals self-serving bias in managerial narratives. Our framework supports real-time return prediction through the integration of online learning, provides interpretability and reveals the nuanced role of language in price formation."
>  },
>  {
>   "pid": "PP10",
>   "query": "多语言视觉语言模型在文化差异上的实际对齐表现与现有跨语言评测的取向之间呈现怎样的关系？",
>   "answer_ref": "多语言视觉语言模型在实际标注对齐上更贴近美国文化而非其他文化；现有跨语言评测则多以语义一致性为先的翻译式路径为主。两者共同表明模型的跨文化表现与评测取向之间存在文化意识缺口。",
>   "quote1": "finding that these models align more closely with annotations from the US than with those from other cultures",
>   "quote2": "Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency",
>   "text1": "Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models\n\n# Computer Science > Computation and Language\narXiv:2411.03888 (cs)\n[Submitted on 6 Nov 2024 (v1), last revised 17 Feb 2025 (this version, v2)]\n# Title:Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models\nView a PDF of the paper titled Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models, by Minh Duc Bui and 2 other authors\nHate speech moderation on global platforms poses unique challenges due to the multimodal and multilingual nature of content, along with the varying cultural perceptions. How well do current vision-language models (VLMs) navigate these nuances? To investigate this, we create the first multimodal and multilingual parallel hate speech dataset, annotated by a multicultural set of annotators, called Multi3Hate. It contains 300 parallel meme samples across 5 languages: English, German, Spanish, Hindi, and Mandarin. We demonstrate that cultural background significantly affects multimodal hate speech annotation in our dataset. The average pairwise agreement among countries is just 74%, significantly lower than that of randomly selected annotator groups. Our qualitative analysis indicates that the lowest pairwise label agreement-only 67% between the USA and India-can be attributed to cultural factors. We then conduct experiments with 5 large VLMs in a zero-shot setting, finding that these models align more closely with annotations from the US than with those from other cultures, even when the memes and prompts are presented in the dominant language of the other culture. Code and dataset are available at this https URL.\nComments: | Accepted to NAACL 2025 Main (Camera-Ready Version) \nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite\n## Submission history\nFrom: Minh Duc Bui [view email]",
>   "text2": "Multilingual Vision-Language Models, A Survey\n\nThis survey examines multilingual vision-language models that process text and images across languages. We review 33 models and 23 benchmarks, spanning encoder-only and generative architectures, and identify a key tension between language neutrality (consistent cross-lingual representations) and cultural awareness (adaptation to cultural contexts). Current training methods favor neutrality through contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency, though recent work incorporates culturally grounded content. We find discrepancies in cross-lingual capabilities and gaps between training objectives and evaluation goals."
>  },
>  {
>   "pid": "PP24",
>   "query": "在改进自然语言与程序式思维链方面CoT-RAG与Parrot采用的核心机制有何不同？",
>   "answer_ref": "CoT-RAG通过知识图谱调制的思维链、案例感知检索增强和伪程序提示提升推理可信度与严谨性；Parrot则用整合N-CoT和P-CoT顺序生成的目标子任务、混合训练及辅助奖励实现两类范式相互增强。",
>   "quote1": "promotes greater logical rigor by guiding LLMs to execute reasoning tasks as pseudo-programs",
>   "quote2": "Three target-designed subtasks integrate sequential P-CoT and N-CoT generation",
>   "text1": "CoT-RAG: Integrating Chain of Thought and Retrieval-Augmented Generation to Enhance Reasoning in Large Language Models\n\nChain-of-thought (CoT) reasoning boosts large language models' (LLMs) performance on complex tasks but faces two key limitations: a lack of reliability when solely relying on LLM-generated reasoning chains and lower reasoning performance from natural language prompts compared with code prompts. To address these issues, we propose CoT-RAG, a novel reasoning framework with three key designs: (i) Knowledge Graph-driven CoT Generation, featuring knowledge graphs to modulate reasoning chain generation of LLMs, thereby enhancing reasoning credibility; (ii) Learnable Knowledge Case-aware RAG, which incorporates retrieval-augmented generation (RAG) into knowledge graphs to retrieve relevant sub-cases and sub-descriptions, providing LLMs with learnable information; (iii) Pseudo Program Prompting Execution, which promotes greater logical rigor by guiding LLMs to execute reasoning tasks as pseudo-programs. Evaluations on nine public datasets spanning three reasoning tasks reveal significant accuracy gains-ranging from 4.0% to 44.3%-over state-of-the-art methods. Furthermore, tests on four domain-specific datasets demonstrate exceptional accuracy and efficient execution, underscoring its practical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG.",
>   "text2": "Parrot: A Training Pipeline Enhances Both Program CoT and Natural Language CoT for Reasoning\n\nNatural language chain-of-thought (N-CoT) and Program chain-of-thought (P-CoT) have emerged as two primary paradigms for large language models (LLMs) to solve mathematical reasoning problems. Current research typically endeavors to achieve unidirectional enhancement: P-CoT enhanced N-CoT or N-CoT enhanced P-CoT. In this paper, we seek to fully unleash the two paradigms' strengths for mutual enhancement and ultimately achieve simultaneous improvements. We conduct a detailed analysis of the error types across two paradigms, based on which we propose Parrot, a novel training pipeline for mathematical problems: 1) Three target-designed subtasks integrate sequential P-CoT and N-CoT generation. 2) A subtask hybrid training strategy to facilitate natural language semantic transferability. 3) The converted N-CoT auxiliary reward is designed to alleviate the sparse rewards in P-CoT optimization. Extensive experiments demonstrate that Parrot significantly enhances both the performance of N-CoT and P-CoT, especially on N-CoT. Using Parrot SFT, the N-CoT performance of LLaMA2 and CodeLLaMA achieve gains of +21.87 and +21.48 on MathQA over the RL baseline, which is resource-intensive."
>  }
> ]

---

## 顾问答复

```json
[
  {
    "pid": "PP13",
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
    "reason": "单一比较问；两文分别提供对齐评估与测试时扩展承重事实，删任一篇均不完整。"
  },
  {
    "pid": "PP21",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": true,
    "leakage_type": "translation",
    "leakage_evidence": "“预测市场走势”对应quote1“predicting market movement”",
    "reason": "单一共同信息价值问；两文事实均承重；问句直译quote1核心短语，构成泄漏。"
  },
  {
    "pid": "PP10",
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
    "reason": "单一关系问；实际文化对齐表现与评测取向分别来自两文，缺一不可；未复述结论。"
  },
  {
    "pid": "PP24",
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
    "reason": "单一机制差异问；两系统核心机制分别只见各自文本，需并用；无答案短语泄漏。"
  }
]
```
