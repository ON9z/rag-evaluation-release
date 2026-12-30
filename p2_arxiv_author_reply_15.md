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
> ===== AR197 =====
> [文本1]
> e gap between high-level financial agreements and efficient on-chain execution.
> [文本2]
> Which Words Matter Most in Zero-Shot Prompts?
> 
> ===== AR198 =====
> [文本1]
> Can reweighting similarity and popularity recover missed purchases after a long absence? We compare each purchased item with the full catalog on centroid similarity, density similarity, and popularity. If ten items dominate it, no strictly increasing fusion of these signals can rank it in the top ten. We call such targets blocked and the rest reachable. For shoppers returning after at least a year, 91.91-93.80% of targets are blocked across three H&M windows with fixed catalogs and pre-return po
> [文本2]
> Predictable Scale: Part I -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining
> 
> ===== AR199 =====
> [文本1]
> With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can achieve low generalization error when tested on factual knowledge learned during pre-training but not reinforced during the fine-tuning, indicating successful knowledge extraction; 3) When the conditions are not satisfied, transformers exhibit high generalization loss, resulting in hallucinations. Our analysis includes both full fine-tuning and low-rank fine-tuning. Furthermore, our analysis offers
> [文本2]
> findings through controlled experiments on arithmetic and Chain-of-Thought tasks with latent permutations and scalings. Results show empirical degradation aligns with our bounds, highlighting the geometric and functional principles underlying OOD generalization in Transformers.
> 
> ===== AR200 =====
> [文本1]
> high-fidelity scientific reasoning data from diverse and fallible LLMs.
> [文本2]
> Large Language Models (LLMs) have made notable progress in mathematical reasoning, yet often rely on single-paradigm reasoning, limiting their effectiveness across diverse tasks. We introduce Chain-of-Reasoning (CoR), a novel unified framework integrating multiple reasoning paradigms--Natural Language Reasoning (NLR), Algorithmic Reasoning (AR), and Symbolic Reasoning (SR)--to enable synergistic collaboration. CoR generates multiple potential answers via different reasoning paradigms and synthes
> 
> ===== AR201 =====
> [文本1]
> are not.
> Does closeness in the embedding space extend to shared properties for sentence embeddings? We present an investigation of sentence embeddings and show that the geometry of their embedding space is not predictive of their relative performances on a variety of tasks.
> We compute sentence embeddings in three ways: as averaged token embeddings, as the embedding of the special [CLS] token, and as the embedding of a random token from the sentence. We explore whether there is a correlation bet
> [文本2]
> Large language models (LLMs) have shown potential in supporting decision-making applications, particularly as personal assistants in the financial, healthcare, and legal domains. While prompt engineering strategies have enhanced the capabilities of LLMs in decision-making, cognitive biases inherent to LLMs present significant challenges. Cognitive biases are systematic patterns of deviation from norms or rationality in decision-making that can lead to the production of inaccurate outputs. Existi
> 
> ===== AR202 =====
> [文本1]
> and format properties: (i) Metric Guidelines (MGs) that instruct models to optimize self-evaluated metrics; and (ii) Output Constraint Guidelines (OCGs) that constrain generation at both token and sentence levels. LongGuide automatically selects the best combination of guidelines, improving both strong open- and closed-source LLMs by over 5% in both zero- and few-shot settings. We show that LongGuide is generalizable, learnable by weak models to enhance strong ones, and integrates synergistical
> [文本2]
> ement and ultimately achieve simultaneous improvements. We conduct a detailed analysis of the error types across two paradigms, based on which we propose Parrot, a novel training pipeline for mathematical problems: 1) Three target-designed subtasks integrate sequential P-CoT and N-CoT generation. 2) A subtask hybrid training strategy to facilitate natural language semantic transferability. 3) The converted N-CoT auxiliary reward is designed to alleviate the sparse rewards in P-CoT optimization.
> 
> ===== AR203 =====
> [文本1]
> Unequal access to costly datasets essential for empirical research has long hindered researchers from disadvantaged institutions, limiting their ability to contribute to their fields and advance their careers. Recent breakthroughs in Large Language Models (LLMs) have the potential to democratize data access by automating data collection from unstructured sources. We develop and evaluate a novel methodology using GPT-4o-mini within a Retrieval-Augmented Generation (RAG) framework to collect data
> [文本2]
> ummarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summarization and substantial improvement of various metrics on QA. Code available at this https URL
> 
> ===== AR204 =====
> [文本1]
> Language Models are Injective and Hence Invertible
> [文本2]
> reasoning ability of LLMs. Despite the remarkable success of zero-shot Chain-of-Thoughts (CoT) in solving general reasoning tasks, the potential of these methods still remains paid limited attention in the financial reasoning this http URL address this issue, we explore multiple prompt strategies and incorporated semantic news information to improve LLMs' performance on financial reasoning this http URL the best of our knowledge, we are the first to explore this important issue by applying ChatG
> 
> ===== AR205 =====
> [文本1]
> Psychological assessment tools have long helped humans understand behavioural patterns. While Large Language Models (LLMs) can generate content comparable to that of humans, we explore whether they exhibit personality traits. To this end, this work applies psychological tools to LLMs in diverse scenarios to generate personality profiles. Using established trait-based questionnaires such as the Big Five Inventory and by addressing the possibility of training data contamination, we examine the dim
> [文本2]
> Constructing and Evaluating Declarative RAG Pipelines in PyTerrier
> 
> ===== AR206 =====
> [文本1]
> tatively by analyzing the errors produced when code execution fails. Results show that only a small subset of models consistently generate correct, executable code. GPT-4.1 achieved a 100\% success rate across all runs in both experimental tasks, whereas most other models succeeded in fewer than half of the runs, with only Grok-3 and Mistral-Large approaching comparable performance. In addition to benchmarking LLM performance, this approach helps identify shortcomings in third-party libraries, s
> [文本2]
> f document expansion on both training and evaluation. Overall, our findings highlight both the promise and limitations of LLM-driven document expansion, positioning Tool-DE, along with the proposed Tool-Embed and Tool-Rank, as a foundation for future research in tool retrieval.
> 
> ===== AR207 =====
> [文本1]
> Learning to Summarize from LLM-generated Feedback
> [文本2]
> GeoRDF2Vec Learning Location-Aware Entity Representations in Knowledge Graphs
> 
> ===== AR208 =====
> [文本1]
> Aligning visual features with language embeddings is a key challenge in vision-language models (VLMs). The performance of such models hinges on having a good connector that maps visual features generated by a vision encoder to a shared embedding space with the LLM while preserving semantic similarity. Existing connectors, such as multilayer perceptrons (MLPs), often produce out-of-distribution or noisy inputs, leading to misalignment between the modalities. In this work, we propose a novel visio
> [文本2]
> in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \href{this https URL}{this https URL}.
> 
> ===== AR209 =====
> [文本1]
> s. However, we have observed that recent approaches designed to enhance the offline RL performance of the DICE framework inadvertently undermine its ability to perform OPE, making them unsuitable for constrained RL scenarios. In this paper, we identify the root cause of this limitation: their reliance on a semi-gradient optimization, which solves a fundamentally different optimization problem and results in failures in cost estimation. Building on these insights, we propose a novel method to ena
> [文本2]
> on validation, and requirement-based evaluation using English requirements as semantic anchors across languages. Extensive experiments with various LLMs not only quantify performance disparities across resource levels but also provide detailed insights into how language resources, constraint categories, instruction complexity, and cultural specificity influence multilingual instruction-following. Our code and data are available at this https URL.
> 
> ===== AR210 =====
> [文本1]
> Large language models (LLMs) have transformed natural-language processing, yet their scale makes real-world deployment costly. Post-training quantization reduces memory and computation but often degrades accuracy, while quantization-aware training can recover performance at the cost of extra training. Pushing quantization to the ternary (2-bit) regime yields even larger savings but is notoriously unstable. Building on recent work showing that a bias-free, RMS-normalized Transformer with straight
> [文本2]
> orized based on their contents by ChatGPT, where ChatGPT assigns a category name to each of those categories. Those assigned category names are referred to as "aspects" of each celebrity. Then, by applying the framework of retrieval augmented generation (RAG), we show that the large language model is quite effective in the task of judging good/evil reputation of aspects and descriptions of each celebrity. Finally, also in terms of proving the advantages of the proposed method over existing servi

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": false,
    "reason": "金融协议与链上执行之间的差距片段同“零样本提示词中哪些词最重要”的标题没有可相互关联的完整事实，无法形成同时依赖两者的可核验问题。"
  },
  {
    "pid": "B002",
    "usable": false,
    "reason": "长期未购买后阻断目标所占比例的研究，与大模型预训练最优超参数缩放律的标题缺少共同可核验联系。"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "Transformer 在微调事实知识时，满足哪些数据条件才能降低泛化误差、避免幻觉，而在带潜在排列与缩放的算术及思维链受控实验中，经验退化又与什么相符并揭示了哪些原则？",
    "answer": "当微调数据集较大且满足特定的数据多重性条件时，Transformer 对预训练阶段学过而微调阶段未强化的事实知识可取得低泛化误差，说明知识抽取成功；条件不满足则泛化损失较高并产生幻觉。带潜在排列与缩放的算术和思维链受控实验表明，经验退化与所提出的界相符，并揭示了 Transformer 中 OOD 泛化的几何与功能原则。",
    "quote1": "With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can achieve low generalization error",
    "quote2": "empirical degradation aligns with our bounds, highlighting the geometric and functional principles underlying OOD"
  },
  {
    "pid": "B004",
    "usable": false,
    "reason": "关于来自多样且易出错大模型的高保真科学推理数据只是一个片段，而 CoR 统一框架的内容未显示与该片段存在可核验关系，强行组合会沦为两个独立事实。"
  },
  {
    "pid": "B005",
    "usable": false,
    "reason": "句子嵌入空间的几何能否预测任务表现，与大模型在金融、医疗和法律决策中的认知偏差没有共同可核验联系。"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "LongGuide 与面向数学题的 Parrot 训练管线都在改进大模型表现：前者依靠哪两类指南、如何选取并取得多大提升，后者又把训练分解为哪三项设计？",
    "answer": "LongGuide 使用指标指南（MGs）让模型优化自评指标，并使用输出约束指南（OCGs）在 token 和句子层面约束生成；它会自动选出最佳指南组合，使强开源和闭源模型在零样本与少样本设置下均提升超过 5%。Parrot 则把数学题训练分为三项设计：用三个针对性子任务整合顺序的 P-CoT 与 N-CoT 生成；采用子任务混合训练策略促进自然语言语义可迁移性；用转换后的 N-CoT 辅助奖励缓解 P-CoT 优化中的稀疏奖励。",
    "quote1": "LongGuide automatically selects the best combination of guidelines, improving both strong open- and closed-source LLMs by over 5%",
    "quote2": "Parrot, a novel training pipeline for mathematical problems"
  },
  {
    "pid": "B007",
    "usable": false,
    "reason": "用检索增强生成自动收集数据的方法，与摘要及问答任务上的评分改进没有给出可核验关联，不能构成自然的复合问题。"
  },
  {
    "pid": "B008",
    "usable": false,
    "reason": "语言模型单射因而可逆的标题，与金融推理中的提示策略和语义新闻信息没有可直接核验的联系。"
  },
  {
    "pid": "B009",
    "usable": false,
    "reason": "用心理量表研究大模型人格特征，与在 PyTerrier 中构建和评估声明式 RAG 管线之间没有共同可核验事实。"
  },
  {
    "pid": "B010",
    "usable": false,
    "reason": "代码执行成功率基准与工具检索中的文档扩展结论分属不同任务，内容未提供可连接两者的具体事实。"
  },
  {
    "pid": "B011",
    "usable": false,
    "reason": "两段内容分别只是从大模型反馈学习摘要和知识图谱位置感知实体表示的标题，缺少可相互关联的事实与结果。"
  },
  {
    "pid": "B012",
    "usable": false,
    "reason": "视觉特征与语言嵌入对齐的连接器研究，同环境不确定性下的安全行为方法没有可核验的共同关系。"
  },
  {
    "pid": "B013",
    "usable": false,
    "reason": "离线强化学习 DICE 框架的半梯度优化与成本估计问题，同多语言指令遵循评测之间没有共同可核验联系。"
  },
  {
    "pid": "B014",
    "usable": false,
    "reason": "三值量化与无偏置 RMS 归一化 Transformer 的片段，同通过 RAG 判断名人各方面声誉的方法无关，无法形成非拼凑问题。"
  }
]
