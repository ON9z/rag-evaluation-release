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
> ===== AR253 =====
> [文本1]
> o not consistently enhance clinical reasoning, and LLMs are still struggling with temporal progression and rare disease prediction. While RAG shows improvements in hallucination in some cases, it does not fully address these limitations. Our work fills the gap in long clinical text summarization, establishing a foundation for evaluating LLMs with multi-modal data and temporal reasoning.
> [文本2]
> LLM agents to refine their reactions to align with the player's intentions. Our evaluation relies on human judgment to assess the gains of our methods in terms of immersion and agency.
> 
> ===== AR254 =====
> [文本1]
> Keep Security! Benchmarking Security Policy Preservation in Large Language Model Contexts Against Indirect Attacks in Question Answering
> [文本2]
> CASE -- Condition-Aware Sentence Embeddings for Conditional Semantic Textual Similarity Measurement
> 
> ===== AR255 =====
> [文本1]
> iven responses. Participants are tasked with designing pipelines that combine retrieval and generation while ensuring transparency and factual grounding. The track leverages the MS MARCO V2.1 corpus and employs a multi-layered evaluation framework encompassing relevance assessment, response completeness, attribution verification, and agreement analysis. By emphasizing multi-faceted narratives and attribution-rich answers from over 150 submissions this year, the TREC 2025 RAG Track aims to foster
> [文本2]
> Controlling the length of generated text can be crucial in various text-generation tasks, including summarization. Existing methods often require complex model alterations, limiting compatibility with pre-trained models. We address these limitations by developing a simple approach for controlling the length of automatic text summaries by increasing the importance of correctly predicting the EOS token in the cross-entropy loss computation. The proposed methodology is agnostic to architecture and
> 
> ===== AR256 =====
> [文本1]
> vidence grounding, and (iii) temporal consistency. In particular, the temporal consistency reward provides a dense signal by evaluating alignment with the query time scope at both the session-level (chronological proximity) and the utterance-level (chronological fidelity), enabling the agent to resolve subtle chronological ambiguities. On the Time-Dialog benchmark, Memory-T1 boosts a 7B model to an overall score of 67.0\%, establishing a new state-of-the-art performance for open-source models an
> [文本2]
> HY-MT1.5 Technical Report
> 
> ===== AR257 =====
> [文本1]
> Knowledge Editing (KE) algorithms alter models' weights to perform targeted updates to incorrect, outdated, or otherwise unwanted factual associations. To better identify the possibilities and limitations of these approaches, recent work has shown that applying KE can adversely affect models' factual recall accuracy and diminish their general reasoning abilities. While these studies give broad insights into the potential harms of KE algorithms, e.g., via performance evaluations on benchmarks, we
> [文本2]
> Looped Transformers spend more compute per token by reusing layers. Can a pretrained model learn to reason better by running its middle layers twice? We show that post- training alone is enough on 9B and 27B hybrid models. We train the shared middle layers, freeze the surrounding layers, and use a small gate to control what the first pass sends to the second. On math and science problems where both runs use exactly 1,024 thinking tokens, looping beats matched single-pass models by 4.8 percentage
> 
> ===== AR258 =====
> [文本1]
> ty cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing methods in terms of stable performance improvements and showed clearer confidence distributions over correct options. This framework thus offers a new standard for enhancing the fairness and reliability of LLM evaluations.
> [文本2]
> and document length strongly affect dense retrieval performance. In this paper, we introduce CoRECT (Controlled Retrieval Evaluation of Compression Techniques), a framework for large-scale evaluation of embedding compression methods, supported by a newly curated dataset collection. To demonstrate its utility, we benchmark eight representative types of compression methods. Notably, we show that non-learned compression achieves substantial index size reduction, even on up to 100M passages, with s
> 
> ===== AR259 =====
> [文本1]
> infer user intent embedded in context-driven prompts and whether understanding implicature improves response generation. Results show that larger models approximate human interpretations more closely, while smaller models struggle with implicature inference. Furthermore, implicature-based prompts significantly enhance the perceived relevance and quality of responses across models, with notable gains in smaller models. Overall, 67.6% of participants preferred responses with implicature-embedded p
> [文本2]
> models, exploring potential reasons for these discrepancies, and analysis the impact of different pooling strategies on condition placement sensitivity. Finally, we highlight the strengths of GritLM and Nv-Embed, which demonstrate enhanced adaptability to multi-condition queries, offering insights for future retrieval models. The code and datasets are available at this https URL.
> 
> ===== AR260 =====
> [文本1]
> From What to Respond to When to Respond: Timely Response Generation for Open-domain Dialogue Agents
> [文本2]
> to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer. Experiments conducted on various QA benchmarks demonstrate that MMOA-RAG effectively boost the overall performance of the pipeline and outperforms existing baselines. Furthermore, comprehensive ablation studies validate the contributions of individual components and demonstrate MMOA-RAG can be adapted to different RAG pipelines and benchmarks.
> 
> ===== AR261 =====
> [文本1]
> ewards. Experiments under varying signal-to-noise ratios demonstrate that AirLLM consistently enhances fine-tuning performance while significantly reducing transmission costs, highlighting the effectiveness of reinforcement-driven, diffusion-refined rank adaptation for scalable and efficient remote fine-tuning over the air.
> [文本2]
> hlight several novel LLM methodologies, exploring their distinctive capabilities and their potential relevance to financial data analysis. By synthesizing insights from a broad range of studies, this paper aims to serve as a valuable resource for researchers and practitioners, offering direction on promising research avenues and outlining future opportunities for advancing LLM applications in finance.
> 
> ===== AR262 =====
> [文本1]
> roximation and bounded trajectory concentrability, we derive a sample complexity bound. To our knowledge, APPO is the first offline PbRL algorithm to offer both statistical efficiency and practical applicability. Experimental results on continuous control tasks demonstrate that APPO effectively learns from complex datasets, showing comparable performance with existing state-of-the-art methods.
> [文本2]
> pretable reasoning. In this work, we present KGRAG-Ex, a RAG system that improves both factual grounding and explainability by leveraging a domain-specific KG constructed via prompt-based information extraction. Given a user query, KGRAG-Ex identifies relevant entities and semantic paths in the graph, which are then transformed into pseudo-paragraphs: natural language representations of graph substructures that guide corpus retrieval. To improve interpretability and support reasoning transparenc
> 
> ===== AR263 =====
> [文本1]
> Performance Optimization of Ratings-Based Reinforcement Learning
> [文本2]
> rsity of generations and a resulting degradation of performance during Best-of-N sampling for large N values. In this work, we focus on optimizing the max@k metric, a continuous generalization of pass@k. We derive an unbiased on-policy gradient estimate for direct optimization of this metric. Furthermore, we extend our derivations to the off-policy updates, a common element in modern RLVR algorithms, that allows better sample efficiency. Empirically, we show that our objective effectively optimi
> 
> ===== AR264 =====
> [文本1]
> spanning six document-level attributes: Audience, Keyword, Format, Language, Length, and Source, and introduce novel metrics -- Strict Instruction Compliance Ratio (SICR) and Weighted Instruction Sensitivity Evaluation (WISE) to accurately assess the models' responsiveness to instructions. Our findings reveal that while reranking models generally surpass retrieval models in instruction following, they still face challenges in handling certain attributes. Moreover, although instruction fine-tunin
> [文本2]
> and compare a variety of LLM architectures on both open and multiple-choice question answering tasks. Our experiments with Retrieval Augmented Generation (RAG) and domain-specific fine-tuning reveal that specialized adaptation strategies can outperform larger, general-purpose models in medical question answering tasks. These findings suggest that effective medical AI systems may benefit more from domain expertise and efficient information retrieval than from increased model scale. We release bo
> 
> ===== AR265 =====
> [文本1]
> ta-driven decision support tools.
> [文本2]
> ent levels of interaction lengths.
> 
> ===== AR266 =====
> [文本1]
> MSTS: A Multimodal Safety Test Suite for Vision-Language Models
> [文本2]
> thways. To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy that first establishes complementary predictive capabilities before introducing more readily exploitable signals for refinement. Extensive controlled experiments demonstrate the benefits of multi-view modeling, dense refinement, history-aware re-ranking, and LBF. Across ten public datasets, CVGR^2 improves mean Recall@10 by 23.06% over the strongest baseline.

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "当检索增强生成仍无法完全化解大语言模型在临床推理的时序进展与罕见病预测上的困难时，长临床文本摘要后续应建立哪类评估基础；而对于按玩家意图调整反应的 LLM 智能体，其沉浸感和代理感方面的收益又靠什么来判断？",
    "answer": "检索增强生成只在部分情况下改善幻觉，并不能完全解决这些限制；长临床文本摘要工作需要建立面向多模态数据与时序推理的 LLM 评估基础。对于调整反应以贴合玩家意图的 LLM 智能体，其沉浸感和代理感收益依靠人工判断来评估。",
    "quote1": "LLMs are still struggling with temporal progression and rare disease prediction",
    "quote2": "Our evaluation relies on human judgment to assess the gains of our methods in terms of immersion and agency."
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "一项研究要对大语言模型上下文在间接攻击下保持安全策略的能力做基准测试，另一项则提出用于条件语义文本相似度测量的条件感知句子嵌入；这两项工作各自的题名或简称是什么？",
    "answer": "前一项工作题为《Keep Security! Benchmarking Security Policy Preservation in Large Language Model Contexts Against Indirect Attacks in Question Answering》；后一项工作的简称是 CASE，完整题名为《CASE -- Condition-Aware Sentence Embeddings for Conditional Semantic Textual Similarity Measurement》。",
    "quote1": "Benchmarking Security Policy Preservation in Large Language Model Contexts Against Indirect Attacks in Question Answering",
    "quote2": "CASE -- Condition-Aware Sentence Embeddings for Conditional Semantic Textual Similarity Measurement"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "TREC 2025 RAG 赛道要求把检索与生成结合起来并兼顾透明度和事实依据，同时使用 MS MARCO V2.1 语料，从相关性、回应完整性、归因核验和一致性分析等层面评测；若还要控制自动摘要长度，能否用不改造预训练模型的简单办法，通过怎样调整交叉熵损失来实现？",
    "answer": "赛道采用 MS MARCO V2.1 语料和多层评测框架，涵盖相关性评估、回应完整性、归因核验与一致性分析，并强调多面向叙述和可归因回答。长度控制可提高正确预测 EOS 令牌在交叉熵损失中的重要性；该方法无需复杂模型改造，对架构无关，并改善与预训练模型的兼容性。",
    "quote1": "The track leverages the MS MARCO V2.1 corpus and employs a multi-layered evaluation framework",
    "quote2": "increasing the importance of correctly predicting the EOS token in the cross-entropy loss computation"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "在 Time-Dialog 基准上，借助会话级和话语级时间一致性奖励的 Memory-T1 把 7B 模型提升到多少总体分数，并取得怎样的开源模型成绩；同时，版本号为 HY-MT1.5 的技术报告完整标题是什么？",
    "answer": "Memory-T1 在 Time-Dialog 基准上把 7B 模型的总体分数提升到 67.0%，为开源模型建立了新的最先进性能。另一份技术报告的完整标题是《HY-MT1.5 Technical Report》。",
    "quote1": "Memory-T1 boosts a 7B model to an overall score of 67.0\\%, establishing a new state-of-the-art performance for open-source models",
    "quote2": "HY-MT1.5 Technical Report"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "知识编辑会改写模型权重以更新事实关联，但已有评测显示它可能损害哪些能力；与此相对，在 9B 和 27B 混合模型上让中层运行两次的后训练方案如何安排可训练层和门控，并在数学与科学题上相比匹配的单次运行提高多少？",
    "answer": "知识编辑可能不利地影响模型的事实回忆准确性并削弱其通用推理能力。让中层运行两次的方案只训练共享的中间层、冻结周边层，并用一个小门控决定第一遍传给第二遍的内容；在数学和科学题上，当两次运行都恰好使用 1,024 个思考令牌时，循环运行比匹配的单次运行模型高出 4.8 个百分点。",
    "quote1": "recent work has shown that applying KE can adversely affect models' factual recall accuracy and diminish their general reasoning abilities",
    "quote2": "We train the shared middle layers, freeze the surrounding layers, and use a small gate to control what the first pass sends to the second."
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "在大语言模型评估中，SCOPE 相比既有去偏方法在稳定性能改进和正确选项的置信度分布上有什么表现；而用于大规模评估嵌入压缩方法的 CoRECT，在对八类代表性压缩方法做基准测试后发现，非学习型压缩即使处理多大规模的段落仍能显著缩小索引？",
    "answer": "SCOPE 在多组基准实验中稳定优于既有去偏方法，性能改进更稳定，并显示出更清晰的正确选项置信度分布，因而为提升 LLM 评估的公平性与可靠性提供了新标准。CoRECT 基准测试了八类代表性压缩方法，发现非学习型压缩即使在多达 1 亿段落时也能大幅减小索引规模。",
    "quote1": "SCOPE consistently outperformed existing debiasing methods in terms of stable performance improvements",
    "quote2": "non-learned compression achieves substantial index size reduction, even on up to 100M passages"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "当研究模型能否从情境化提示中推断用户意图、并考察言外之意是否改善回答时，较大模型与较小模型在理解人类解释上分别怎样，参与者多数偏好哪类回应；而在多条件查询的检索模型分析中，不同池化策略会影响什么敏感性，GritLM 和 Nv-Embed 又强在哪项适应能力上？",
    "answer": "较大模型更接近人类的解释，较小模型则难以完成言外之意推断；基于言外之意的提示能显著提升各模型回答的感知相关性和质量，并在较小模型上收益更明显，67.6% 的参与者偏好带有嵌入言外之意的回应。不同池化策略会影响模型对条件放置的敏感性；GritLM 和 Nv-Embed 的优势是更能适应多条件查询。",
    "quote1": "Results show that larger models approximate human interpretations more closely, while smaller models struggle with implicature inference.",
    "quote2": "analysis the impact of different pooling strategies on condition placement sensitivity"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "在开放域对话中，回应生成从“回应什么”进一步转向“何时回应”；多智能体 RAG 则通过统一目标提升最终答案。请给出前一项研究的完整英文题名，并说明 MMOA-RAG 用哪种统一奖励协调各智能体、在哪类问答基准上验证整体性能提升。",
    "answer": "前一项研究的完整题名是《From What to Respond to When to Respond: Timely Response Generation for Open-domain Dialogue Agents》。MMOA-RAG 用最终答案的 F1 分数等统一奖励来协调所有智能体的目标，并在多种问答基准上验证了流水线整体性能的提升。",
    "quote1": "From What to Respond to When to Respond: Timely Response Generation for Open-domain Dialogue Agents",
    "quote2": "to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "在无线信道下进行远程微调时，AirLLM 在不同信噪比下同时改善哪项性能、降低哪项成本，其方法可概括为什么；而一篇综述新型 LLM 方法在金融数据分析中相关性的论文，希望通过综合广泛研究为研究者和从业者提供怎样的资源？",
    "answer": "AirLLM 在不同信噪比下持续提升微调性能，同时显著降低传输成本；其方法是面向无线远程微调、可扩展且高效的强化驱动、扩散精炼的秩自适应。金融领域综述则综合广泛研究的见解，力求成为研究者和从业者的有价值资源，指明有前景的研究方向及推进 LLM 金融应用的机会。",
    "quote1": "AirLLM consistently enhances fine-tuning performance while significantly reducing transmission costs",
    "quote2": "By synthesizing insights from a broad range of studies, this paper aims to serve as a valuable resource for researchers and practitioners"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "在离线 PbRL 中，APPO 是在哪类近似与有界轨迹集中性条件下导出样本复杂度界，并因同时具备哪两项特性而被称为首个此类算法；在基于领域知识图谱的检索增强系统里，KGRAG-Ex 又如何把用户查询相关的实体和语义路径转化为能引导语料检索的自然语言表示？",
    "answer": "APPO 在近似与有界轨迹集中性条件下导出样本复杂度界，并因同时兼具统计效率与实际适用性而被称为首个具备这两点的离线 PbRL 算法；在连续控制任务上，它能从复杂数据集中有效学习并达到与现有最先进方法相当的性能。KGRAG-Ex 会识别图中的相关实体和语义路径，再将其转化为“伪段落”，即用以引导语料检索的图子结构自然语言表示。",
    "quote1": "APPO is the first offline PbRL algorithm to offer both statistical efficiency and practical applicability.",
    "quote2": "identifies relevant entities and semantic paths in the graph, which are then transformed into pseudo-paragraphs"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "一项研究以基于评分的强化学习性能优化为题；另一项则关注生成多样性下降以及 Best-of-N 在大 N 时性能退化，并通过无偏梯度估计直接优化可将 pass@k 连续推广的指标。请给出前者的完整题名，并说明后者把推导扩展到了哪类更新、目的是什么。",
    "answer": "前者的完整题名是《Performance Optimization of Ratings-Based Reinforcement Learning》。后者直接优化的是 max@k，它是对 pass@k 的连续推广；研究推导出该指标的无偏在策略梯度估计，并把推导扩展到现代 RLVR 算法常见的离策略更新，以提高样本效率。",
    "quote1": "Performance Optimization of Ratings-Based Reinforcement Learning",
    "quote2": "We derive an unbiased on-policy gradient estimate for direct optimization of this metric."
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "在根据受众、关键词、格式、语言、长度和来源六类文档属性评估模型遵循指令的能力时，哪类模型总体优于哪类、仍在哪些属性的处理上有挑战，并引入了哪两个新指标；而在医学问答中，结合 RAG 与领域微调的实验为何说明单纯扩大模型规模未必最优？",
    "answer": "在六类文档属性上的评估中，重排模型总体优于检索模型，但在处理某些属性时仍有挑战；研究引入了严格指令遵循率 SICR 和加权指令敏感性评估 WISE。医学问答实验显示，专门的适配策略可以超越更大的通用模型，说明有效的医学 AI 系统可能更多受益于领域专长和高效信息检索，而非单纯增加模型规模。",
    "quote1": "spanning six document-level attributes: Audience, Keyword, Format, Language, Length, and Source",
    "quote2": "specialized adaptation strategies can outperform larger, general-purpose models in medical question answering tasks"
  },
  {
    "pid": "B013",
    "usable": false,
    "reason": "两段都只是被截断的短语，仅见“ta-driven decision support tools.”和“ent levels of interaction lengths.”，缺少足够上下文，无法构成既自然又同时依赖两段具体事实的可核验问题。",
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": ""
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "多模态安全测试套件 MSTS 针对哪类模型；为避免某一问题而提出的 LBF 训练策略又按什么顺序先建立互补预测能力、再引入更易被利用的信号进行精炼，并与多视角建模、密集精炼和历史感知重排一起使 CVGR^2 在十个公开数据集上的平均 Recall@10 比最强基线提高多少？",
    "answer": "MSTS 是面向视觉-语言模型的多模态安全测试套件。LBF 训练策略先建立互补的预测能力，再引入更容易被利用的信号来做精炼；在十个公开数据集上，CVGR^2 的平均 Recall@10 比最强基线提高 23.06%。",
    "quote1": "MSTS: A Multimodal Safety Test Suite for Vision-Language Models",
    "quote2": "To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy"
  }
]
