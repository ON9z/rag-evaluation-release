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
>   "pid": "PP03",
>   "query": "长短推理链的自适应切换为何可能比统一采用链式思维更可取？",
>   "answer_ref": "链式思维的效果随任务和模型而变，对已有显式推理能力的模型，额外提示链式思维往往只带来很少甚至没有准确率收益，却显著增加时间和词元消耗；而按题目复杂度自适应选择长链或短链推理，可以在保持性能基本不损的情况下按需使用长推理。两者结合说明，与其一律请求逐步推理，不如把长链留给更需要的问题，从而减少低收益的额外开销。",
>   "quote1": "a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards",
>   "quote2": "For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy.",
>   "text1": "Adaptive Deep Reasoning: Triggering Deep Thinking When Needed\n\nLarge language models (LLMs) have shown impressive capabilities in handling complex tasks through long-chain reasoning. However, the extensive reasoning steps involved can significantly increase computational costs, posing challenges for real-world deployment. Recent efforts have focused on optimizing reasoning efficiency by shortening the Chain-of-Thought (CoT) reasoning processes through various approaches, such as length-aware prompt engineering, supervised fine-tuning on CoT data with variable lengths, and reinforcement learning with length penalties. Although these methods effectively reduce reasoning length, they still necessitate an initial reasoning phase. More recent approaches have attempted to integrate long-chain and short-chain reasoning abilities into a single model, yet they still rely on manual control to toggle between short and long CoT. In this work, we propose a novel approach that autonomously switches between short and long reasoning chains based on problem complexity. Our method begins with supervised fine-tuning of the base model to equip both long-chain and short-chain reasoning abilities. We then employ reinforcement learning to further balance short and long CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-chain and short-chain reasoning modes without substantially sacrificing performance. This advancement enhances the practicality of reasoning in large language models for real-world applications.",
>   "text2": "Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting\n\nThis is the second in a series of short reports that seek to help business, education, and policy leaders understand the technical details of working with AI through rigorous testing. In this report, we investigate Chain-of-Thought (CoT) prompting, a technique that encourages a large language model (LLM) to \"think step by step\" (Wei et al., 2022). CoT is a widely adopted method for improving reasoning tasks, however, our findings reveal a more nuanced picture of its effectiveness. We demonstrate two things:\n- The effectiveness of Chain-of-Thought prompting can vary greatly depending on the type of task and model. For non-reasoning models, CoT generally improves average performance by a small amount, particularly if the model does not inherently engage in step-by-step processing by default. However, CoT can introduce more variability in answers, sometimes triggering occasional errors in questions the model would otherwise get right. We also found that many recent models perform some form of CoT reasoning even if not asked; for these models, a request to perform CoT had little impact. Performing CoT generally requires far more tokens (increasing cost and time) than direct answers.\n- For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response."
>  },
>  {
>   "pid": "PP19",
>   "query": "RPO与BRIDGE依据什么来分别决定内部知识和检索知识的使用方式？",
>   "answer_ref": "RPO依据检索相关性构造隐式表示并接入奖励模型，从而自适应整合多源知识；BRIDGE先用名为soft bias的自适应加权机制收集知识，再由Maximum Soft-bias Decision Tree判断并选择信任内部知识、外部知识或拒绝回答。",
>   "quote1": "adaptively leverage multi-source knowledge based on retrieval relevance",
>   "quote2": "a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies",
>   "text1": "RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation\n\nWhile Retrieval-Augmented Generation (RAG) has exhibited promise in utilizing external knowledge, its generation process heavily depends on the quality and accuracy of the retrieved context. Large language models (LLMs) struggle to evaluate the correctness of non-parametric knowledge retrieved externally when it differs from internal memorization, leading to knowledge conflicts during response generation. To this end, we introduce the Retrieval Preference Optimization (RPO), a lightweight and effective alignment method to adaptively leverage multi-source knowledge based on retrieval relevance. An implicit representation of retrieval relevance is derived and incorporated into the reward model to integrate retrieval evaluation and response generation into a single model, solving the problem that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness of retrieval relevance in training, overcoming mathematical obstacles. Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component, exhibiting its robust generalization.",
>   "text2": "After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation\n\nRetrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications."
>  },
>  {
>   "pid": "PP09",
>   "query": "TyDi QA-WANA与CUS-QA对翻译的依赖程度有何不同？",
>   "answer_ref": "TyDi QA-WANA直接以各语言变体收集数据而不使用翻译；CUS-QA则先由母语者创作题目与答案，并附有英语翻译。因此前者对翻译没有依赖，后者包含英语翻译版本。",
>   "quote1": "the data was collected directly in each language variety, without the use of translation",
>   "quote2": "created by native speakers from Czechia, Slovakia, and Ukraine, with accompanying English translations",
>   "text1": "TyDi QA-WANA: A Benchmark for Information-Seeking Question Answering in Languages of West Asia and North Africa\n\nWe present TyDi QA-WANA, a question-answering dataset consisting of 28K examples divided among 10 language varieties of western Asia and northern Africa. The data collection process was designed to elicit information-seeking questions, where the asker is genuinely curious to know the answer. Each question in paired with an entire article that may or may not contain the answer; the relatively large size of the articles results in a task suitable for evaluating models' abilities to utilize large text contexts in answering questions. Furthermore, the data was collected directly in each language variety, without the use of translation, in order to avoid issues of cultural relevance. We present performance of two baseline models, and release our code and data to facilitate further improvement by the research community.",
>   "text2": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset\n\nWe introduce CUS-QA, a benchmark for open-ended regional question answering that encompasses both textual and visual modalities. We also provide strong baselines using state-of-the-art large language models (LLMs). Our dataset consists of manually curated questions and answers grounded in Wikipedia, created by native speakers from Czechia, Slovakia, and Ukraine, with accompanying English translations. It includes both purely textual questions and those requiring visual understanding. We evaluate state-of-the-art LLMs through prompting and complement this with human judgments of answer correctness. Using these human evaluations, we analyze the reliability of existing automatic evaluation metrics. Our baseline results show that even the best open-weight LLMs achieve only around 50% accuracy on textual questions and below 30% on visual questions. LLM-based evaluation metrics show strong correlation with human judgment, while traditional string-overlap metrics perform surprisingly well due to the prevalence of named entities in answers."
>  },
>  {
>   "pid": "PP05",
>   "query": "在检索结果不可靠的RAG中，CompSelect与Finetune-RAG的作用侧重有何不同？",
>   "answer_ref": "CompSelect先提取并重排可能线索，再截断至足以回答的最小线索集，从而降低推理延迟并提升问答表现，同时显示对不可靠检索较稳健；Finetune-RAG则用模拟真实检索缺陷的数据训练模型，使模型在混入无关内容时更能抵抗幻觉，提高事实准确率。前者侧重筛选和组织送入模型的证据以降低推理成本，后者侧重增强模型面对无关检索内容时的输出忠实性。",
>   "quote1": "a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator",
>   "quote2": "Experimental results show that Finetune-RAG improves factual accuracy by 21.2% over the base model.",
>   "text1": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning\n\nCurrent RAG retrievers are designed primarily for human readers, emphasizing complete, readable, and coherent paragraphs. However, LLMs benefit more from precise, compact, and well-structured input, which enhances reasoning quality and efficiency. Existing methods often rely on reranking or summarization to identify key sentences, but may suffer from semantic breaks and unfaithfulness. Thus, efficiently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM reasoning costs remains a challenge for RAG. Inspired by Occam's razor, we frame LLM-centric retrieval as a MinMax optimization: maximizing the extraction of potential clues and reranking them for well-organization, while minimizing reasoning costs by truncating to the smallest sufficient clues set. In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor first uses answer-containing sentences as fine-tuning targets, aiming to extract sufficient potential clues; (2) The reranker is trained to prioritize effective clues based on real LLM feedback; (3) The truncator uses the truncated text containing the minimum sufficient clues for answering the question as fine-tuning targets, thereby enabling efficient RAG reasoning. Experiments on three QA datasets show that CompSelect improves QA performance by approximately 11\\% and reduces Total Latency and Online Latency by approximately 17\\% and 67\\% compared to various baseline methods on both LLaMA3 and Qwen3. Further analysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications.",
>   "text2": "Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation\n\nRetrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. However, ensuring perfect retrieval of relevant information remains challenging, and when irrelevant content is passed downstream to an LLM, it can lead to hallucinations. In this work, we propose Finetune-RAG, a simple and effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructed to mimic real-world imperfections. Experimental results show that Finetune-RAG improves factual accuracy by 21.2% over the base model. We also propose Bench-RAG, an LLM-as-a-judge evaluation pipeline that stress tests models under realistic imperfect retrieval scenarios. Our codebase and dataset are fully open sourced for community use."
>  }
> ]

---

## 顾问答复

```json
[
  {
    "pid": "PP03",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": true,
    "text2_only_can_answer": false,
    "other_text_role": "background",
    "both_required": false,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "问句单一；text1已说明自适应长短链切换可保持性能并降低推理开销，text2仅补充统一CoT收益有限。"
  },
  {
    "pid": "PP19",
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
    "reason": "问句要求分别说明RPO与BRIDGE；text1只及RPO，text2只及BRIDGE，均无法单独完整回答。"
  },
  {
    "pid": "PP09",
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
    "reason": "问句比较两个数据集；text1仅说明TyDi不使用翻译，text2仅说明CUS-QA附英语翻译，需合并。"
  },
  {
    "pid": "PP05",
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
    "reason": "问句比较两种方法侧重；text1只述CompSelect，text2只述Finetune-RAG，任一单篇均缺另一方法。"
  }
]
```
