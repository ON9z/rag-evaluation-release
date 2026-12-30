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
> ===== AR239 =====
> [文本1]
> guage user simulator coupled with an imperfect natural language understanding module. We propose \textbf{LUSTER}, an \textbf{L}LM-based \textbf{U}nified \textbf{S}ystem for \textbf{T}ask-oriented dialogue with \textbf{E}nd-to-end \textbf{R}einforcement learning with both short-term (user sentiment) and long-term (task success) rewards. Our findings demonstrate that combining LLM capability with structured reward modelling leads to more resilient and emotionally responsive ToD systems, offering a
> [文本2]
> Proactive dialogue systems aim to empower chatbots with the capability of leading conversations towards specific targets, thereby enhancing user engagement and service autonomy. Existing systems typically target pre-defined keywords or entities, neglecting user attributes and preferences implicit in dialogue history, hindering the development of long-term user intimacy. To address these challenges, we take a radical step towards building a more human-like conversational agent by integrating proa
> 
> ===== AR240 =====
> [文本1]
> gory. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets. This explains why the student achieves the highest NDCG while the combined model achieves the highest recall. Code is available at this https URL.
> [文本2]
> ataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to gui
> 
> ===== AR241 =====
> [文本1]
> Variations in Relevance Judgments and the Shelf Life of Test Collections
> [文本2]
> Which Rewards Matter? Reward Selection for Reinforcement Learning under Limited Feedback
> 
> ===== AR242 =====
> [文本1]
> Recent frontier-level LLMs have saturated many previously difficult benchmarks, leaving little room for further differentiation. This progress highlights the need for challenging benchmarks that provide objective verification. In this paper, we introduce MCBench, a benchmark designed to evaluate whether LLMs can execute string-matching NLP metrics by strictly following step-by-step instructions. Unlike prior benchmarks that depend on subjective judgments or general reasoning, MCBench offers an o
> [文本2]
> els have advanced the field of abstractive summarization, but they are resourceintensive and face significant challenges in retaining key information across lengthy documents, which we call being "lost in the middle". To address these issues, we propose a hybrid summarization approach that combines extractive and abstractive techniques. Our method splits the document into smaller text chunks, clusters their vector embeddings, generates a summary for each cluster that represents a key idea in the
> 
> ===== AR243 =====
> [文本1]
> rs: BM25, bi-encoder, and cross-encoder, and adapts decoder-only LLMs to compute fine-grained relevance scores on the selected content. Experiments demonstrate that abstract-augmented block selection consistently improves retrieval effectiveness over strong baselines while substantially lowering inference cost, achieving new SOTA result on TREC DL 2019 document track (0.738 for NDCG@10). This establishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs.
> [文本2]
> a structured and interpretable view of the reasoning process. This abstraction supports a range of analyses, including semantic role identification, temporal pattern visualization, and consistency evaluation.
> 
> ===== AR244 =====
> [文本1]
> Aligning Parallel Literary Texts: Construction and Evaluation of a Marathi--English Corpus
> [文本2]
> y public health agents. These results represent a step toward building more practical agents for public health.
> 
> ===== AR245 =====
> [文本1]
> based filtering. Experiments on four long-term memory benchmarks demonstrate that MemGAS outperforms state-of-the-art methods on both question answer and retrieval tasks, achieving superior performance across different query types and top-K settings.
> [文本2]
> Predicting clinical outcomes from patient care pathways represented with temporal knowledge graphs
> 
> ===== AR246 =====
> [文本1]
> The recent mainstream adoption of large language model (LLM) technology is enabling novel applications in the form of chatbots and virtual assistants across many domains. With the aim of grounding LLMs in trusted domains and avoiding the problem of hallucinations, retrieval-augmented generation (RAG) has emerged as a viable solution. In order to deploy sustainable RAG systems in low-resource settings, achieving high retrieval accuracy is not only a usability requirement but also a cost-saving st
> [文本2]
> effectiveness of ParSeR.
> 
> ===== AR247 =====
> [文本1]
> Financial sentiment analysis using FinBERT with application in predicting stock movement
> 
> We apply sentiment analysis in financial context using FinBERT, and build a deep neural network model based on LSTM to predict the movement of financial market movement. We apply this model on stock news dataset, and compare its effectiveness to BERT, LSTM and classical ARIMA model. We find that sentiment is an effective factor in predicting market movement. We also propose several method to improve the model.
> [文本2]
> text. For this purpose, we used cosine similarity utilizing embeddings from a fine-tuned BERT-based model for Amharic and Longest Common Subsequence (LCS). Additionally, we fine-tune the XLM-R model on the AmaSQuAD synthetic dataset for Amharic Question-Answering. The results show an improvement in baseline performance, with the fine-tuned model achieving an increase in the F1 score from 36.55% to 44.41% and 50.01% to 57.5% on the AmaSQuAD development dataset. Moreover, the model demonstrates im
> 
> ===== AR248 =====
> [文本1]
> Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework
> [文本2]
> ctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground truth is unavailable. Experiments across multiple reasoning benchmarks demonstrate that our method maintains accuracy while generating significantly more concise explanations, effectively teaching models to "think when needed."
> 
> ===== AR249 =====
> [文本1]
> le scenarios. To go beyond performance metrics, we conduct a probing analysis of model embeddings, extracting intermediate representations at key processing stages to examine how well task-relevant information is preserved. Our results show that, depending on task difficulty, a critical vision-language misalignment can emerge: vision encoders successfully capture physical plausibility cues, but this information is not effectively utilized by the language model, leading to failures in reasoning.
> [文本2]
> The rapid evolution of large language models (LLMs) and the real world has outpaced the static nature of widely used evaluation benchmarks, raising concerns about their reliability for evaluating LLM factuality. While substantial works continue to rely on the popular but old benchmarks, their temporal misalignment with real-world facts and modern LLMs, and their effects on LLM factuality evaluation remain underexplored. Therefore, in this work, we present a systematic investigation of this issue
> 
> ===== AR250 =====
> [文本1]
> d demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL
> [文本2]
> safety, and fairness. We analyze model behavior in both a commonly used language, English, and a low-resource language, Turkish. Our aim is to provide a comprehensive ethical assessment and guide safer model development by filling existing gaps in evaluation breadth, language coverage, and model diversity. Our experimental results, based on LLM-as-a-Judge, reveal that optimization efforts for many open-source models appear to have prioritized safety and fairness, and demonstrated good robustnes
> 
> ===== AR251 =====
> [文本1]
> Byte-based machine translation systems have shown significant potential in massively multilingual settings. Unicode encoding, which maps each character to specific byte(s), eliminates the emergence of unknown words, even in new languages. This avoids out-of-vocabulary risk in multilingual translation and enables broad language scalability. However, byte-level tokenization results in sequences that are hard to interpret due to limited semantic information per byte. Local contextualization has pro
> [文本2]
> Evaluating answers from state-of-the-art large language models (LLMs) is challenging: lexical metrics miss semantic nuances, whereas "LLM-as-Judge" scoring is computationally expensive. We re-evaluate a lightweight alternative -- off-the-shelf Natural Language Inference (NLI) scoring augmented by a simple lexical-match flag and find that this decades-old technique matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters. To test human alignment of t
> 
> ===== AR252 =====
> [文本1]
> ptimization, we propose post-training the model through Rerank-DPO. Moreover, for efficient autoregressive inference, we introduce ordered multi-token prediction (OMTP), which trains Gen-Reranker to simultaneously generate multiple future items while preserving their order, ensuring practical deployment in real-time recommender systems. Extensive offline experiments demonstrate that GReF outperforms state-of-the-art reranking methods while achieving latency that is nearly comparable to non-autor
> [文本2]
> al reasoning. Through controlled experiments, we compare CoT-structured and standard textual annotations across large reasoning models (LRMs) and large language models (LLMs). Our evaluation employs a dual-layer framework assessing both intermediate reasoning and final inference quality. Extensive experiments demonstrate that CoT significantly improves 3D semantic grounding, with LRMs leveraging CoT more effectively than LLMs. Furthermore, we highlight that annotation structure influences perfor

---

## 顾问答复

[
  {
    "pid": "AR239",
    "usable": true,
    "query": "在任务型对话中，LUSTER把哪些奖励纳入端到端强化学习？主动对话若只围绕预定义关键词或实体，会忽略什么并给长期用户关系带来什么问题？",
    "answer": "LUSTER同时采用短期奖励（用户情感）和长期奖励（任务成功）。只围绕预定义关键词或实体的系统会忽略对话历史中隐含的用户属性与偏好，从而阻碍长期用户亲密感的发展。",
    "quote1": "with both short-term (user sentiment) and long-term (task success) rewards.",
    "quote2": "neglecting user attributes and preferences implicit in dialogue history, hindering the development of long-term user intimacy."
  },
  {
    "pid": "AR240",
    "usable": true,
    "query": "在Yelp上加入教师分数为何会导致DualSpec-Lite的NDCG最高而组合模型召回率最高？另外，针对含36,266个问题、覆盖四种RAG设置的TRD数据集，现有方法在同时应对不同现实条件时缺少什么？",
    "answer": "加入教师分数有利于发现未见项目，却降低了重复目标的排名；因此学生模型取得最高NDCG，而组合模型取得最高召回率。在TRD所覆盖的多种RAG设置中，现有方法缺少一个能同时处理不同现实条件的统一框架。",
    "quote1": "On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets.",
    "quote2": "lack a unified framework to handle different real-world conditions simultaneously."
  },
  {
    "pid": "AR241",
    "usable": true,
    "query": "关于相关性判断的变化与测试集合的“保质期”，以及有限反馈条件下强化学习的奖励选择，这两个研究主题各自的核心问题是什么？",
    "answer": "一个主题考察相关性判断的变化以及测试集合的可用寿命；另一个主题追问在反馈有限时哪些奖励重要，以及应如何为强化学习选择奖励。",
    "quote1": "Variations in Relevance Judgments and the Shelf Life of Test Collections",
    "quote2": "Which Rewards Matter? Reward Selection for Reinforcement Learning under Limited Feedback"
  },
  {
    "pid": "AR242",
    "usable": true,
    "query": "MCBench旨在考察LLM能否严格按步骤执行哪类NLP任务？面对长文档摘要丢失中间关键信息的问题，所提出的混合方法如何分块、聚类并按簇生成摘要？",
    "answer": "MCBench考察LLM能否严格遵循逐步指令来执行字符串匹配类NLP指标。混合摘要方法把文档切分成较小文本块，聚类其向量嵌入，并为每个簇生成概括该簇核心思想的摘要。",
    "quote1": "evaluate whether LLMs can execute string-matching NLP metrics by strictly following step-by-step instructions.",
    "quote2": "text chunks, clusters their vector embeddings, generates a summary for each cluster that represents a key idea"
  },
  {
    "pid": "AR243",
    "usable": true,
    "query": "KeyB2+适配哪类模型来计算选定内容的细粒度相关性得分，并在TREC DL 2019文档赛道上达到多少NDCG@10？把推理过程呈现为结构化且可解释的视图后，可支持哪三类分析？",
    "answer": "KeyB2+适配仅解码器LLM计算选定内容的细粒度相关性得分，在TREC DL 2019文档赛道上取得0.738的NDCG@10。结构化、可解释的推理视图支持语义角色识别、时间模式可视化和一致性评估三类分析。",
    "quote1": "adapts decoder-only LLMs to compute fine-grained relevance scores on the selected content.",
    "quote2": "including semantic role identification, temporal pattern visualization, and consistency evaluation."
  },
  {
    "pid": "AR244",
    "usable": true,
    "query": "马拉地语—英语平行文学文本语料库的构建与评估工作围绕什么主题展开？所报告的公共卫生代理结果被定位为朝什么方向迈出的一步？",
    "answer": "该工作聚焦平行文学文本的对齐，以及马拉地语—英语语料库的构建与评估；所报告的公共卫生代理结果被视为朝构建更实用的公共卫生代理迈出的一步。",
    "quote1": "Aligning Parallel Literary Texts: Construction and Evaluation of a Marathi--English Corpus",
    "quote2": "These results represent a step toward building more practical agents for public health."
  },
  {
    "pid": "AR245",
    "usable": true,
    "query": "MemGAS在多少个长期记忆基准上优于现有最优方法，并在哪些任务上表现更强？患者护理路径所表示的临床结果预测研究采用了什么图结构？",
    "answer": "MemGAS在四个长期记忆基准上优于最先进方法，并在问答和检索两类任务上均表现更强。患者护理路径的临床结果预测采用时间知识图谱进行表示。",
    "quote1": "on four long-term memory benchmarks demonstrate that MemGAS outperforms state-of-the-art methods",
    "quote2": "Predicting clinical outcomes from patient care pathways represented with temporal knowledge graphs"
  },
  {
    "pid": "AR246",
    "usable": false,
    "reason": "第二段仅剩“effectiveness of ParSeR.”这一句尾片段，缺少ParSeR的任务、指标和具体结论，无法与低资源RAG中检索准确率的成本作用组成自包含且可核验的复合问题。"
  },
  {
    "pid": "AR247",
    "usable": true,
    "query": "用FinBERT进行金融情感分析并结合LSTM预测市场走势时，研究发现情感在预测中起什么作用？在阿姆哈拉语问答上微调XLM-R后，AmaSQuAD开发集的两组F1分数分别从多少提升到多少？",
    "answer": "研究发现情感是预测市场走势的有效因素。微调后的XLM-R在AmaSQuAD开发集上把两组F1分别从36.55%提升到44.41%，从50.01%提升到57.5%。",
    "quote1": "We find that sentiment is an effective factor in predicting market movement.",
    "quote2": "increase in the F1 score from 36.55% to 44.41% and 50.01% to 57.5% on the AmaSQuAD development dataset."
  },
  {
    "pid": "AR248",
    "usable": true,
    "query": "把错误归因纳入大语言模型答案评估框架时，主要要诊断哪类问题？而扩展到没有标准答案的模糊任务后，所提方法在多个推理基准上如何同时处理准确率与解释篇幅？",
    "answer": "该框架主要诊断大语言模型答案中的失败，并引入错误归因。所提方法在多个推理基准上保持准确率，同时生成明显更简洁的解释，相当于教会模型在需要时再思考。",
    "quote1": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework",
    "quote2": "our method maintains accuracy while generating significantly more concise explanations"
  },
  {
    "pid": "AR249",
    "usable": true,
    "query": "探测模型嵌入时，视觉编码器已能捕捉哪类线索，但这类信息若未被语言模型有效利用会导致什么后果？静态评估基准与真实世界事实及现代大语言模型出现时间错位，会对哪类评估造成隐忧？",
    "answer": "视觉编码器能成功捕捉物理合理性线索，但语言模型未能有效利用这些信息时会导致推理失败。静态基准与真实世界事实及现代LLM的时间错位，则引发对其评估LLM事实性可靠性的担忧，相关影响仍缺乏充分研究。",
    "quote1": "vision encoders successfully capture physical plausibility cues, but this information is not effectively utilized by the language model",
    "quote2": "their temporal misalignment with real-world facts and modern LLMs, and their effects on LLM factuality evaluation remain underexplored."
  },
  {
    "pid": "AR250",
    "usable": true,
    "query": "R1-Compress在MATH500上达到多少准确率、相较Long-CoT基线下降多少，并把token使用量减少约多少？在同时分析英语和一种低资源语言的伦理评估中，研究希望填补哪些方面的缺口以推动更安全的模型开发？",
    "answer": "R1-Compress在MATH500上达到92.4%的准确率，仅比Long-CoT基线下降0.6%，同时把token使用量减少约20%。伦理评估覆盖英语和土耳其语，旨在填补评估广度、语言覆盖和模型多样性方面的缺口，以提供全面的伦理评估并引导更安全的模型开发。",
    "quote1": "R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline",
    "quote2": "filling existing gaps in evaluation breadth, language coverage, and model diversity."
  },
  {
    "pid": "AR251",
    "usable": true,
    "query": "字节级机器翻译中，Unicode编码为何能消除新语言中的未知词并避免跨语言翻译的OOV风险，而字节级分词又会造成什么解释难题？在长问答评估中，加入简单词面匹配标记的现成NLI评分能达到与哪个模型相当的准确率、具体是多少，且参数需求如何？",
    "answer": "Unicode把每个字符映射到特定字节，从而消除未知词，即使面对新语言也能避免跨语言翻译中的未登录词风险；但字节级分词所得序列因每个字节语义信息有限而难以解释。该NLI评分在长问答上达到与GPT-4o相当的89.9%准确率，同时所需参数少若干个数量级。",
    "quote1": "byte-level tokenization results in sequences that are hard to interpret due to limited semantic information per byte.",
    "quote2": "matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters."
  },
  {
    "pid": "AR252",
    "usable": true,
    "query": "为了高效自回归推理，GReF的OMTP会训练生成式重排器同时生成什么并保持什么？在比较CoT结构化标注与标准文本标注时，双层评估框架考察哪两个层面，且哪类模型能更有效地利用CoT提升3D语义grounding？",
    "answer": "OMTP训练生成式重排器同时生成多个未来项目并保持其顺序。双层框架同时评估中间推理与最终推断质量；实验显示CoT显著改善3D语义grounding，且大推理模型比一般大语言模型更能有效利用CoT。",
    "quote1": "trains Gen-Reranker to simultaneously generate multiple future items while preserving their order",
    "quote2": "CoT significantly improves 3D semantic grounding, with LRMs leveraging CoT more effectively than LLMs."
  }
]
