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
> ===== AR519 =====
> [文本1]
> Query exposure and ranking fidelity in policy-controlled vector search
> [文本2]
> entional listwise reranking uses the full text of candidate documents in the context window, limiting the number of candidates that can be considered. As a result, many relevant documents are excluded before reranking, which constrains overall retrieval performance. To address these challenges, we explore compact document representations based on semantic features such as categories, sections, and keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval
> 
> ===== AR520 =====
> [文本1]
> Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement
> [文本2]
> The proliferation of artificial intelligence (AI) in financial services has prompted growing demand for tools that can systematically detect AI-related disclosures in corporate filings. While prior approaches often rely on keyword expansion or document-level classification, they fall short in granularity, interpretability, and robustness. This study introduces FinAI-BERT, a domain-adapted transformer-based language model designed to classify AI-related content at the sentence level within financ
> 
> ===== AR521 =====
> [文本1]
> KeyB2+: Summary-Augmented Block Selection for Scalable Long-Document Reranking with LLMs
> [文本2]
> Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization
> 
> ===== AR522 =====
> [文本1]
> Bridging Language Models and Financial Analysis
> [文本2]
> lity to influence the story world. Both are crucial to creating an enjoyable interactive experience, while they have been underexplored in previous work. To enhance these two aspects, we first propose Playwriting-guided Generation, a novel method that helps LLMs craft dramatic stories with substantially improved structures and narrative quality. Additionally, we introduce Plot-based Reflection for LLM agents to refine their reactions to align with the player's intentions. Our evaluation relies o
> 
> ===== AR523 =====
> [文本1]
> CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset
> [文本2]
> This paper presents a systematic evaluation of state-of-the-art multimodal large language models (MLLMs) on intuitive physics tasks using the GRASP and IntPhys 2 datasets. We assess the open-source models InternVL 2.5, Qwen 2.5 VL, LLaVA-OneVision, and the proprietary Gemini 2.0 Flash Thinking, finding that even the latest models struggle to reliably distinguish physically plausible from implausible scenarios. To go beyond performance metrics, we conduct a probing analysis of model embeddings, e
> 
> ===== AR524 =====
> [文本1]
> CoT-RAG: Integrating Chain of Thought and Retrieval-Augmented Generation to Enhance Reasoning in Large Language Models
> [文本2]
> The goal of robust constrained reinforcement learning (RL) is to optimize an agent's performance under the worst-case model uncertainty while satisfying safety or resource constraints. In this paper, we demonstrate that strong duality does not generally hold in robust constrained RL, indicating that traditional primal-dual methods may fail to find optimal feasible policies. To overcome this limitation, we propose a novel primal-only algorithm called Rectified Robust Policy Optimization (RRPO), w
> 
> ===== AR525 =====
> [文本1]
> ueries with extensive negation, to assess the generalisability of negation understanding. Our findings suggest that fine-tuning on one dataset does not reliably improve performance on the other, indicating notable differences in their data distributions. Furthermore, we observe that only cross-encoders and listwise LLM re-rankers achieve reasonable performance across both negation tasks.
> [文本2]
> Fact or Facsimile? Evaluating the Factual Robustness of Modern Retrievers
> 
> ===== AR526 =====
> [文本1]
> nable monolithic baseline. We then consider an extreme fixed interface: each token is represented only by a frozen 16-dim binary token-ID code, deterministically lifted to d_model, so the resulting token embedding matrix has rank at most 16. Even in this setting, continued growth remains viable. In a 68.9B-token run on FineWeb-Edu + Cosmopedia, a 16-layer 269.7M model trained above this fixed interface reaches 28.92\% MMLU after an interleaved LoRA stage. Reported final metrics are measured afte
> [文本2]
> y open-source models appear to have prioritized safety and fairness, and demonstrated good robustness while reliability remains a concern. We demonstrate that ethical evaluation can be effectively conducted independently of the language used. In addition, models with larger parameter counts tend to exhibit better ethical performance, with Gemma and Qwen models demonstrating the most ethical behavior among those evaluated.
> 
> ===== AR527 =====
> [文本1]
> ress this issue, existing methods often depend on single-granularity memory segmentation and retrieval. This approach falls short in capturing deep memory connections, leading to partial retrieval of useful information or substantial noise, resulting in suboptimal performance. To tackle these limits, we propose MemGAS, a framework that enhances memory consolidation by constructing multi-granularity association, adaptive selection, and retrieval. MemGAS is based on multi-granularity memory units
> [文本2]
> tures. However, most existing studies suggest that MLPs are the most contributing components for storing knowledge in transformer-based language models. Meanwhile, our empirical investigations reveal that such simplified models, when trained using standard next-token prediction objectives, may be incapable of acquiring or extracting factual knowledge. To overcome this limitation, we introduce a tractable one-layer transformer framework that crucially incorporates both self-attention and MLP modu
> 
> ===== AR528 =====
> [文本1]
> LexInstructEval: Lexical Instruction Following Evaluation for Large Language Models
> [文本2]
> ture of these ontologies, Bio-KGvec2go also supports regular updates aligned with ontology version releases. By offering up-to-date embeddings with minimal computational effort required from users, Bio-KGvec2go facilitates efficient and timely biomedical research.
> 
> ===== AR529 =====
> [文本1]
> Single-Turn LLM Reformulation Powered Multi-Stage Hybrid Re-Ranking for Tip-of-the-Tongue Known-Item Retrieval
> [文本2]
> tiveness in both real-world and benchmark scenarios: on medical and disaster relief translation tasks for Tetun and Bislama, our system achieves improvements of 16.90-22.41 ChrF++ points over baseline MT systems. Across six low-resource languages on the FLORES dataset, Tulun outperforms both standalone MT and LLM approaches, achieving an average improvement of 2.8 ChrF points over NLLB-54B.
> 
> ===== AR530 =====
> [文本1]
> Improving Plasticity in Non-stationary Reinforcement Learning with Evidential Proximal Policy Optimization
> [文本2]
> e machines (FSMs), and (ii) developing an LLM-based pipeline that automatically extracts CPL code snippets, generates task instructions, and validates functional correctness. We evaluate 14 state-of-the-art general-purpose LLMs and 6 code-oriented LLMs released in the past three years on CrossPL via FSM-based validation. Results reveal that even the best-performing models struggle with CPL scenarios, underscoring the need for more targeted research in this space. Our benchmark and code are avail
> 
> ===== AR531 =====
> [文本1]
> PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m
> [文本2]
> anced business metrics. The source code is available at this https URL.
> 
> ===== AR532 =====
> [文本1]
> documents that extend beyond specialized financial news text. Furthermore, sentiment scores derived using DistilBERT in combination with Top2Vec show stronger correlations with subsequent fund performance compared to other model combinations. These results demonstrate that automated topic modeling and sentiment analysis can effectively process hedge fund documents, providing investors with new data-driven decision support tools.
> [文本2]
> The performance of pre-trained Large Language Models (LLMs) is often sensitive to nuances in prompt templates, requiring careful prompt engineering, adding costs in terms of computing and human effort. In this study, we present experiments encompassing multiple LLMs variants of varying sizes aimed at probing their preference with different prompts. Through experiments on Question Answering, we show prompt preference consistency across LLMs of different sizes. We also show that this consistency e

---

## 顾问答复

[
  {
    "pid": "AR519",
    "usable": true,
    "query": "在政策受控的向量搜索中，一项工作围绕哪两个方面考察检索质量；为缓解候选文档过多导致相关文档在重排前被排除的问题，一种面向科学检索的方案又利用了哪些语义特征，且是否依赖训练或特定模型？",
    "answer": "该工作关注查询曝光与排序保真度。为缓解相关文档在重排前被排除的问题，所提方案利用类别、章节和关键词等语义特征构建紧凑文档表示，并采用无需训练、与具体模型无关的重排框架。",
    "quote1": "Query exposure and ranking fidelity in policy-controlled vector search",
    "quote2": "we explore compact document representations based on semantic features such as categories, sections, and keywords"
  },
  {
    "pid": "AR520",
    "usable": true,
    "query": "两类面向长文本的技术分别采用什么层级来处理信息：一边是用何种嵌入与交互细化来做长文档重排，另一边是为弥补关键词扩展或文档级分类的粒度等不足，FinAI-BERT 借助何种领域适配模型在哪个层级识别金融申报中的人工智能相关内容？",
    "answer": "长文档重排方案采用块级嵌入和 Top-k 交互细化；FinAI-BERT 是领域适配的 Transformer 语言模型，用于在句子层级识别金融申报中的人工智能相关内容。",
    "quote1": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement",
    "quote2": "a domain-adapted transformer-based language model designed to classify AI-related content at the sentence level"
  },
  {
    "pid": "AR521",
    "usable": true,
    "query": "在可扩展的长文档重排与检索增强生成两条技术路线中，KeyB2+ 采用什么机制来处理长文档，而 Self-Routing RAG 将选择性检索与哪一过程绑定起来？",
    "answer": "KeyB2+ 采用摘要增强的块选择机制来支持基于大语言模型的可扩展长文档重排；Self-Routing RAG 则将选择性检索与知识言语化绑定起来。",
    "quote1": "KeyB2+: Summary-Augmented Block Selection for Scalable Long-Document Reranking with LLMs",
    "quote2": "Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization"
  },
  {
    "pid": "AR522",
    "usable": true,
    "query": "把语言模型与金融分析联系起来的工作聚焦何种交叉应用；在互动叙事体验研究中，首先提出的 Playwriting-guided Generation 又如何改善大语言模型创作的戏剧故事？",
    "answer": "该方向旨在连接语言模型与金融分析。Playwriting-guided Generation 帮助大语言模型创作戏剧性故事，并显著改善故事结构和叙事质量。",
    "quote1": "Bridging Language Models and Financial Analysis",
    "quote2": "Generation, a novel method that helps LLMs craft dramatic stories with substantially improved structures and narrative quality"
  },
  {
    "pid": "AR523",
    "usable": true,
    "query": "CUS-QA 面向哪类问答任务，而一项借助 GRASP 和 IntPhys 2 的直观物理研究又发现最新多模态模型在辨别物理上合理与不合理场景时存在什么困难？",
    "answer": "CUS-QA 是面向局部知识的开放式问答数据集；直观物理研究发现，即使是最新的多模态模型也难以可靠区分物理上合理与不合理的场景。",
    "quote1": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset",
    "quote2": "finding that even the latest models struggle to reliably distinguish physically plausible from implausible scenarios"
  },
  {
    "pid": "AR524",
    "usable": true,
    "query": "CoT-RAG 结合了哪两类技术来增强大语言模型推理；在强对偶性通常不成立、传统原始—对偶法可能无法求得最优可行策略的受约束鲁棒强化学习中，新提出的纯原始算法叫什么？",
    "answer": "CoT-RAG 结合思维链与检索增强生成来增强大语言模型推理；受约束鲁棒强化学习中的新算法是 Rectified Robust Policy Optimization（RRPO）。",
    "quote1": "CoT-RAG: Integrating Chain of Thought and Retrieval-Augmented Generation to Enhance Reasoning in Large Language Models",
    "quote2": "we propose a novel primal-only algorithm called Rectified Robust Policy Optimization (RRPO)"
  },
  {
    "pid": "AR525",
    "usable": true,
    "query": "在带有大量否定的查询评估中，哪两类模型能在两个否定任务上都取得尚可表现？与此同时，一项研究评估了现代检索器的哪类稳健性？",
    "answer": "只有交叉编码器和列表式大语言模型重排器能在两项否定任务上都取得尚可表现；另一项研究评估的是现代检索器的事实稳健性。",
    "quote1": "only cross-encoders and listwise LLM re-rankers achieve reasonable performance across both negation tasks",
    "quote2": "Fact or Facsimile? Evaluating the Factual Robustness of Modern Retrievers"
  },
  {
    "pid": "AR526",
    "usable": true,
    "query": "当词元表示被限制为秩至多 16 的固定接口时，模型继续扩展在一项约 689 亿词元的运行中表现如何；而在开源模型伦理表现评估中，参数规模与表现呈什么关系，哪些模型最突出？",
    "answer": "在该固定接口之上训练的 16 层、269.7M 参数模型经过交错的 LoRA 阶段后达到 28.92% MMLU。伦理评估中，参数规模更大的模型往往伦理表现更好，Gemma 和 Qwen 模型最为突出。",
    "quote1": "a 16-layer 269.7M model trained above this fixed interface reaches 28.92\\% MMLU after an interleaved LoRA stage",
    "quote2": "larger parameter counts tend to exhibit better ethical performance, with Gemma and Qwen models demonstrating the most ethical behavior"
  },
  {
    "pid": "AR527",
    "usable": true,
    "query": "为克服单一粒度记忆分割与检索的不足，MemGAS 通过什么方式增强记忆整合；一项可处理的一层 Transformer 框架又为何要同时纳入自注意力与 MLP 模块？",
    "answer": "MemGAS 通过构建多粒度关联、自适应选择和检索来增强记忆整合。一层 Transformer 框架同时纳入自注意力与 MLP，是为了克服简化的下一词元预测模型可能无法获得或提取事实知识的局限。",
    "quote1": "a framework that enhances memory consolidation by constructing multi-granularity association, adaptive selection, and retrieval",
    "quote2": "a tractable one-layer transformer framework that crucially incorporates both self-attention and MLP"
  },
  {
    "pid": "AR528",
    "usable": true,
    "query": "LexInstructEval 关注大语言模型哪类指令遵循能力，而 Bio-KGvec2go 通过提供怎样的嵌入和使用负担来服务生物医学研究？",
    "answer": "LexInstructEval 关注词汇层面的指令遵循评估。Bio-KGvec2go 提供最新的嵌入，并让用户只需极少的计算投入，从而促进高效、及时的生物医学研究。",
    "quote1": "LexInstructEval: Lexical Instruction Following Evaluation for Large Language Models",
    "quote2": "up-to-date embeddings with minimal computational effort required from users"
  },
  {
    "pid": "AR529",
    "usable": true,
    "query": "面向话到嘴边已知条目检索的方法采用什么单轮大模型重写来驱动多阶段混合重排；Tulun 在 Tetun 和 Bislama 的医疗与救灾翻译任务上相较基线机器翻译提升了多少，并在六种低资源语言的 FLORES 数据上相较 NLLB-54B 平均提升多少？",
    "answer": "该方法采用单轮大语言模型重写来驱动多阶段混合重排。Tulun 在 Tetun 和 Bislama 的医疗与救灾翻译任务上较基线机器翻译提升 16.90–22.41 个 ChrF++ 点，在六种低资源语言的 FLORES 数据上较 NLLB-54B 平均提升 2.8 个 ChrF 点。",
    "quote1": "Single-Turn LLM Reformulation Powered Multi-Stage Hybrid Re-Ranking for Tip-of-the-Tongue Known-Item Retrieval",
    "quote2": "our system achieves improvements of 16.90-22.41 ChrF++ points over baseline MT systems"
  },
  {
    "pid": "AR530",
    "usable": true,
    "query": "一项旨在非平稳强化学习中改善可塑性的方法叫什么；另一个借助 FSM 验证、由大模型流水线自动抽取 CPL 代码片段并生成任务说明的 CrossPL 基准，在评估了 14 个通用模型和 6 个代码模型后得出了什么结论？",
    "answer": "前者是 Evidential Proximal Policy Optimization。CrossPL 的评估显示，即使表现最好的模型也难以应对 CPL 场景，说明该领域仍需更有针对性的研究。",
    "quote1": "Improving Plasticity in Non-stationary Reinforcement Learning with Evidential Proximal Policy Optimization",
    "quote2": "Results reveal that even the best-performing models struggle with CPL scenarios"
  },
  {
    "pid": "AR531",
    "usable": true,
    "query": "SCOPE 按什么分布重新分配答案槽位以均衡凭运气命中率；另一处谈到业务指标并说明源代码可得性的工作把代码放在哪里？",
    "answer": "SCOPE 按逆偏置分布重新分配答案槽位，以均衡凭运气命中率；另一处给出的源代码位置是 this https URL。",
    "quote1": "redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate",
    "quote2": "anced business metrics. The source code is available at this https URL."
  },
  {
    "pid": "AR532",
    "usable": true,
    "query": "在分析对冲基金文档时，哪种主题建模与情感模型组合与后续基金表现相关性更强；而针对不同规模大模型的问答实验又发现它们对不同提示模板的偏好是否一致？",
    "answer": "DistilBERT 与 Top2Vec 组合得到的情感分数与后续基金表现的相关性更强；问答实验发现不同规模的大语言模型对提示模板的偏好具有一致性。",
    "quote1": "sentiment scores derived using DistilBERT in combination with Top2Vec show stronger correlations with subsequent fund performance",
    "quote2": "show prompt preference consistency across LLMs of different sizes."
  }
]
