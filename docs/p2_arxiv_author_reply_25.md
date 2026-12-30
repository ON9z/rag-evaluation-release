# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== AR337 =====
> [文本1]
> eadings: model architectures, data types, explainability mechanisms and application areas. Based on this analysis, we highlight the main future trends and research gaps for LLM-based credit scoring systems. This paper aims to be a reference paper for artificial intelligence and financial researchers.
> [文本2]
> hs and limitations of these models in processing various text types.
> 
> ===== AR338 =====
> [文本1]
> luations on mathematical datasets demonstrate that our model can dynamically switch between long-chain and short-chain reasoning modes without substantially sacrificing performance. This advancement enhances the practicality of reasoning in large language models for real-world applications.
> [文本2]
> Bias-Augmented Consistency Training Reduces Biased Reasoning in Chain-of-Thought
> 
> ===== AR339 =====
> [文本1]
> oT more effectively than LLMs. Furthermore, we highlight that annotation structure influences performance-explicit reasoning markers aid LLMs, while unmarked CoT better aligns with LRM inference patterns. Our analyses suggest that CoT is crucial for enhancing multimodal reasoning, with implications beyond 3D tasks. The dataset will be publicly available at this https URL
> [文本2]
> As the basis of generative AI, an autoregressive model requires the generation of a new token depending on all the previously generated tokens, which brings high quality but also restricts the model to generate tokens one by one, forming a bottleneck limiting the generation speed. In this paper, we propose a new decoder architecture that efficiently generates text in parallel for context-aware generation tasks. Our proposed pipelined decoder initiates the generation of multiple subsequences simu
> 
> ===== AR340 =====
> [文本1]
> Knowledge graphs and ontologies represent entities and their relationships in a structured way, having gained significance in the development of modern AI applications. Integrating these semantic resources with machine learning models often relies on knowledge graph embedding models to transform graph data into numerical representations. Therefore, pre-trained models for popular knowledge graphs and ontologies are increasingly valuable, as they spare the need to retrain models for different task
> [文本2]
> In this paper, we aim to solve the problems standing in the way of automatic comparative question answering. To this end, we propose an evaluation framework to assess the quality of comparative question answering summaries. We formulate 15 criteria for assessing comparative answers created using manual annotation and annotation from 6 large language models and two comparative question asnwering datasets. We perform our tests using several LLMs and manual annotation under different settings and d
> 
> ===== AR341 =====
> [文本1]
> choice, unordered list, short answer, short-inverse, multi-hop, and multi-hop-inverse. Participating systems, bundled in Docker or Apptainer images, are executed on the CodaBench platform or the University of Maryland's Zaratan cluster. An automated harness (Task 1) scores closed-ended items by exact match and open-ended items with a three-tier embedding metric. A subsequent physician panel (Task 2) audits the top model responses.
> [文本2]
> ility through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy versus LIME's 60%. Our findings advance prompt science, the study of how language shapes model behavior, providing both practical insights for prompt engineering and theoretical understanding of word-level effects in LLMs.
> 
> ===== AR342 =====
> [文本1]
> All text-based language problems can be reduced to either generation or embedding. Current models only perform well at one or the other. We introduce generative representational instruction tuning (GRIT) whereby a large language model is trained to handle both generative and embedding tasks by distinguishing between them through instructions. Compared to other open models, our resulting GritLM 7B sets a new state of the art on the Massive Text Embedding Benchmark (MTEB) and outperforms all model
> [文本2]
> valuate a set of methods from both low-resource NMT and DA in a realistic setting, in which we aim to translate between a high-resource and a low-resource language with access to only: a) parallel Bible data, b) a bilingual dictionary, and c) a monolingual target-domain corpus in the high-resource language. Our results show that the effectiveness of the tested methods varies, with the simplest one, DALI, being most effective. We follow up with a small human evaluation of DALI, which shows that t
> 
> ===== AR343 =====
> [文本1]
> tations; and (3) investigate how these structured representations integrate with LLMs through prompt-based methods, reasoning frameworks, and knowledge embedding techniques. It also identifies technical challenges in retrieval efficiency, structure quality, and knowledge integration, while highlighting research opportunities in multimodal retrieval, cross-lingual structures, and interactive systems. This comprehensive overview provides researchers and practitioners with insights into RAS methods
> [文本2]
> needed if top-effectiveness requires overfitting to a single interpretation of relevance. We run a reproducibility study and re-annotate the relevance judgments of the 2019~TREC Deep Learning track. We can reproduce prior work in the neural retrieval setting, showing that assessor disagreement does not affect system rankings. However, we observe that some models substantially degrade with our new relevance judgments, and some have already reached the effectiveness of humans as rankers, providin
> 
> ===== AR344 =====
> [文本1]
> , we propose a comparison of RAG (retrieval-augmented generation) approaches. We show that the retriever's ability to locate passages that actually contain the answer is the chief performance bottleneck. We further argue for transparent carbon reporting in AI-for-climate applications, highlighting advantages of techniques such as Weight Quantization.
> [文本2]
> asible solutions. This maxim also applies when we enrich the expressiveness of the specifications affixed to library methods. In both cases, the search must now contend with constraints that may only hold over a small number of the possible execution paths that can be enumerated by a CBS procedure.
> In this paper, we address this challenge by equipping CBS search with the ability to reason about logical similarities among the paths it explores. Our setting considers library methods equipped with
> 
> ===== AR345 =====
> [文本1]
> resentations across diverse linguistic tasks. The structured encoding framework ensures that hierarchical embeddings maintain coherence across varying abstraction levels, allowing for stable transitions between localized syntactic features and global semantic structures. Experimental evaluations indicate that hierarchical embeddings consistently outperform conventional token representations, improving accuracy in linguistic benchmarks while maintaining lower computational overhead. Comparative a
> [文本2]
> nical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline and facilitates objective verification via a transparent, programmatic engine. We release our dataset and open-source evaluation tools to facilitate further research into the controllability and reliability of LLMs.
> 
> ===== AR346 =====
> [文本1]
> This is the second in a series of short reports that seek to help business, education, and policy leaders understand the technical details of working with AI through rigorous testing. In this report, we investigate Chain-of-Thought (CoT) prompting, a technique that encourages a large language model (LLM) to "think step by step" (Wei et al., 2022). CoT is a widely adopted method for improving reasoning tasks, however, our findings reveal a more nuanced picture of its effectiveness. We demonstrate
> [文本2]
> The proliferation of long-form documents presents a fundamental challenge to information retrieval (IR), as their length, dispersed evidence, and complex structures demand specialized methods beyond standard passage-level techniques. This survey provides the first comprehensive treatment of long-document retrieval (LDR), consolidating methods, challenges, and applications across three major eras. We systematize the evolution from classical lexical and early neural models to modern pre-trained (P
> 
> ===== AR347 =====
> [文本1]
> dialogues. Existing personalization approaches typically rely on extensive user history, limiting their effectiveness for new or context-limited users. To address these limitations, we propose leveraging a user model to incorporate a curiosity-based intrinsic reward into multi-turn RLHF. This novel reward mechanism encourages the LLM agent to actively infer user traits by optimizing conversations to improve its user model's accuracy. Consequently, the agent delivers more personalized interactio
> [文本2]
> on as a tool for tuning model behavior.
> 
> ===== AR348 =====
> [文本1]
> A Comparative Approach to Assessing Linguistic Creativity of Large Language Models and Humans
> [文本2]
> Plan-guided summarization attempts to reduce hallucinations in small language models (SLMs) by grounding generated summaries to the source text, typically by targeting fine-grained details such as dates or named entities. In this work, we investigate whether plan-based approaches in SLMs improve summarization in long document, narrative tasks. Narrative texts' length and complexity often mean they are difficult to summarize faithfully. We analyze existing plan-guided solutions targeting fine-gra
> 
> ===== AR349 =====
> [文本1]
> In the absence of sizable training data for most world languages and NLP tasks, translation-based strategies such as translate-test -- evaluating on noisy source language data translated from the target language -- and translate-train -- training on noisy target language data translated from the source language -- have been established as competitive approaches for cross-lingual transfer (XLT). For token classification tasks, these strategies require label projection: mapping the labels from eac
> [文本2]
> for DP. A fixed-hypothesis reference-substitution analysis finds large score changes with a weak heuristic, but differences below 0.09 chrF points with DP and Vecalign on a common subset. The resource comprises correspondence metadata, text-free vector benchmarks, and software for reproducing alignment experiments.
> 
> ===== AR350 =====
> [文本1]
> cting and mixing attention heads, which are treated as contextualization experts. This enhances the flexibility of contextualization scales and allows models to search for better contextualization combinations. Experiment results show that our method outperforms existing methods without extensive manual adjustment of hyper-parameters and surpasses subword-based models with fewer parameters in Ted-59 dataset. Our code is available at this https URL.
> [文本2]
> cross-lingual and paragraph level. ALEE uses Abstract Meaning Representations (AMR) to generate English minimal pairs with controlled, fine-grained semantic shifts, which are paired with translations in target languages. This approach enables targeted diagnostics for models in any language with English parallel data. We conduct a large-scale empirical study across a diverse set of embedding models and 275+ languages spanning three parallel datasets. On ALEE, performance varies substantially acro

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "一篇旨在为人工智能与金融研究者提供参考的LLM信用评分论文，围绕哪些维度进行分析，并提醒这些模型在处理不同文本类型时存在哪类不足？",
    "answer": "它分析模型架构、数据类型、可解释机制和应用领域，并指出这些模型在处理各种文本类型时存在局限性。",
    "quote1": "model architectures, data types, explainability mechanisms and application areas.",
    "quote2": "limitations of these models in processing various text types."
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "有模型在数学数据集上能够怎样切换推理模式而几乎不明显牺牲性能，以提升大语言模型在真实应用中的推理实用性；同时，哪一种训练方法旨在减少思维链中的偏置推理？",
    "answer": "模型可在长链与短链推理模式之间动态切换，且不会明显牺牲性能；减少思维链偏置推理的是偏置增强的一致性训练（Bias-Augmented Consistency Training）。",
    "quote1": "dynamically switch between long-chain and short-chain reasoning modes without substantially sacrificing performance",
    "quote2": "Bias-Augmented Consistency Training Reduces Biased Reasoning in Chain-of-Thought"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "在思维链标注研究中，显式推理标记与未标记思维链分别更有利于哪类模型；而面对自回归模型逐词生成的速度瓶颈，所提出的流水线解码器采用什么方式生成文本？",
    "answer": "显式推理标记有助于LLM，未标记的CoT更符合LRM的推理模式；所提方案是能高效并行生成文本的新解码器架构，流水线解码器会启动多个子序列的生成。",
    "quote1": "explicit reasoning markers aid LLMs, while unmarked CoT better aligns with LRM inference patterns",
    "quote2": "In this paper, we propose a new decoder architecture that efficiently generates text in parallel for context-aware generation tasks."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "在将知识图谱和本体接入机器学习时，面向常见语义资源的预训练模型为何有价值；而在自动比较型问答的摘要质量评估中，共提出了多少条评估准则？",
    "answer": "预训练模型可省去针对不同任务重新训练的需要；评估框架提出了15条准则来评估比较型回答摘要。",
    "quote1": "as they spare the need to retrain models for different task",
    "quote2": "We formulate 15 criteria for assessing comparative answers created using manual annotation"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "在一个涵盖多跳、短答案等题型的评测里，自动评测工具对封闭式题和开放式题分别采用什么计分方式；同时在20条预设关键词的验证提示中，ZIP与LIME的准确率相差多少？",
    "answer": "封闭式题按精确匹配计分，开放式题采用三层嵌入指标；ZIP准确率为90%，LIME为60%，相差30个百分点。",
    "quote1": "scores closed-ended items by exact match and open-ended items with a three-tier embedding metric",
    "quote2": "20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy versus LIME's 60%"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "GRIT如何让大语言模型同时处理生成与嵌入任务；在仅能使用平行圣经、双语词典和高资源语言目标域单语语料的高到低资源翻译评估中，哪种方法被证明最有效？",
    "answer": "GRIT通过指令区分任务，使同一个大模型同时处理生成和嵌入任务；在所述高到低资源翻译设置中，最简单的DALI最有效。",
    "quote1": "trained to handle both generative and embedding tasks by distinguishing between them through instructions",
    "quote2": "the simplest one, DALI, being most effective."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "一项讨论结构化表示如何与LLM整合、并关注检索效率等挑战的综述，列出了哪三类整合方式；而在重新标注TREC 2019深度学习赛道相关性判断的研究里，评审分歧是否影响系统排名，新判断又显示出什么现象？",
    "answer": "可通过基于提示的方法、推理框架和知识嵌入技术整合；评审分歧不影响系统排名，但采用新判断后，有些模型的表现明显下降。",
    "quote1": "integrate with LLMs through prompt-based methods, reasoning frameworks, and knowledge embedding techniques",
    "quote2": "assessor disagreement does not affect system rankings"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "在检索增强生成方法的比较中，最主要的性能瓶颈是什么；而面对只适用于少量可枚举执行路径的约束，CBS搜索被赋予了什么能力？",
    "answer": "最主要瓶颈是检索器找到真正包含答案的段落的能力；CBS搜索被赋予推理其所探索路径之间逻辑相似性的能力。",
    "quote1": "the retriever's ability to locate passages that actually contain the answer is the chief performance bottleneck",
    "quote2": "equipping CBS search with the ability to reason about logical similarities among the paths it explores"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "一种层级嵌入框架通过什么方式在局部句法特征与全局语义结构之间实现稳定转换；而基于“过程—关系—值”三元组语法的数据集采用什么流程生成？",
    "answer": "它能在局部句法特征与全局语义结构之间实现稳定转换；该数据集通过多阶段、人在回路中的流水线生成。",
    "quote1": "allowing for stable transitions between localized syntactic features and global semantic structures",
    "quote2": "generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "一份调查报告如何描述“逐步思考”的提示技术及其效果图景；长文档的哪些特点又使其检索需要超越标准段落级方法？",
    "answer": "该提示技术要求模型“逐步思考”，被广泛用于改进推理任务，但调查发现其效果图景更复杂；长文档因篇幅、分散证据和复杂结构，需要超越标准段落级技术的专门方法。",
    "quote1": "Chain-of-Thought (CoT) prompting, a technique that encourages a large language model (LLM) to \"think step by step\"",
    "quote2": "their length, dispersed evidence, and complex structures demand specialized methods beyond standard passage-level techniques"
  },
  {
    "pid": "B011",
    "usable": false,
    "reason": "第二条摘录仅为从句残片“on as a tool for tuning model behavior.”，缺少被描述对象和完整命题，无法据此构造不依赖材料指代且可核验、同时使用两段事实的问题。"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "旨在比较评估大语言模型与人类语言创造力的研究，其比较对象和评估能力是什么；而针对小语言模型的长篇叙事摘要，计划引导方法通常通过把生成摘要锚定到源文本以减少什么问题？",
    "answer": "它比较评估大语言模型与人类的语言创造力；计划引导摘要通过让生成摘要锚定源文本，试图减少小语言模型的幻觉。",
    "quote1": "A Comparative Approach to Assessing Linguistic Creativity of Large Language Models and Humans",
    "quote2": "reduce hallucinations in small language models (SLMs) by grounding generated summaries to the source text"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "在跨语言迁移中，translate-test是在什么样的数据上评估；而在参考替换分析中，DP与Vecalign在共同子集上的chrF分差低于多少？",
    "answer": "translate-test是在由目标语言翻译而来、带噪声的源语言数据上评估；DP与Vecalign在共同子集上的chrF差异低于0.09分。",
    "quote1": "evaluating on noisy source language data translated from the target language",
    "quote2": "differences below 0.09 chrF points with DP and Vecalign on a common subset"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "一种通过选择、混合注意力头来扩展上下文化尺度组合的方法，在Ted-59上以更少参数相比基于子词的模型表现如何；而跨语言、段落级诊断项目ALEE的大规模实证覆盖了多少种语言和多少个平行数据集？",
    "answer": "该方法在Ted-59数据集上以更少参数超过基于子词的模型；ALEE的大规模实证覆盖275+种语言和三个平行数据集。",
    "quote1": "surpasses subword-based models with fewer parameters in Ted-59 dataset",
    "quote2": "large-scale empirical study across a diverse set of embedding models and 275+ languages spanning three parallel datasets"
  }
]
