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
>   "idx": 36,
>   "query": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
>   "gold_answer": "MMOA-RAG 把查询重写、文档检索、文档过滤和答案生成等模块视作多智能体，以多智能体强化学习围绕最终答案的 F1 等统一奖励协调各模块；Finetune-RAG 则微调语言模型，并用模拟真实检索缺陷的 RAG 训练数据增强其抗幻觉能力。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.15228",
>     "text": "mplex interdependencies and collaborative interactions among the modules. To overcome these limitations, we propose treating the complex RAG pipeline with multiple components as a "
>    },
>    {
>     "doc_id": "arxiv:2505.10792",
>     "text": "Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. Ho"
>    },
>    {
>     "doc_id": "arxiv:2505.10792",
>     "text": "Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation"
>    },
>    {
>     "doc_id": "arxiv:2501.15228",
>     "text": "to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer. Experiments conducted on various QA benchmarks demonstrate that MMOA-RAG effective"
>    },
>    {
>     "doc_id": "arxiv:2408.08444",
>     "text": "In knowledge-intensive tasks such as open-domain question answering (OpenQA), large language models (LLMs) often struggle to generate factual answers, relying solely on their inter"
>    },
>    {
>     "doc_id": "arxiv:2505.10792",
>     "text": "d effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructed to mimic real-world imperfections. Experimental results show that Finetune-RAG"
>    },
>    {
>     "doc_id": "arxiv:2505.17238",
>     "text": "Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)"
>    },
>    {
>     "doc_id": "arxiv:2501.15228",
>     "text": "Retrieval-augmented generation (RAG) is widely utilized to incorporate external knowledge into large language models, thereby enhancing factuality and reducing hallucinations in qu"
>    },
>    {
>     "doc_id": "arxiv:2504.05276",
>     "text": "ments and hinder their ability to achieve satisfactory performance. Retrieval-augmented generation (RAG) emerges as a promising solution by enabling LLMs to access relevant domain-"
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their respo"
>    }
>   ]
>  },
>  {
>   "idx": 37,
>   "query": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？",
>   "gold_answer": "ZIP 在词级零样本指令提示中发现任务相关词的重要性层级，名词常占显著词多数，且词重要性与模型表现反向；心理学构念识别的提示策略实验则发现构念定义、任务框架和示例比 persona、思维链等更能影响分类效果。两者都表明提示的具体构成会影响 LLM，但前者聚焦单个词跨任务规律，后者聚焦分类提示要素和策略选择。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.03418",
>     "text": "with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings, consistently representing the majority of significant words; and (4) Word import"
>    },
>    {
>     "doc_id": "arxiv:2502.03418",
>     "text": "While zero-shot instructional prompts like \"Let's think step-by-step\" have revolutionized Large Language Model performance, a fundamental question remains unanswered: which specifi"
>    },
>    {
>     "doc_id": "arxiv:2502.03418",
>     "text": "ility through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy versus LIME's 60%. Our findings advance prompt science, the study of how language "
>    },
>    {
>     "doc_id": "arxiv:2410.17194",
>     "text": "tic setup, we perform preliminary experiments with pre-trained Llama and Mamba models, reproducing the representation shattering effect therein as well. Overall, our work yields a "
>    },
>    {
>     "doc_id": "arxiv:2509.04104",
>     "text": "ine similarity metrics. It was shown that smaller and more compact profiles, created after 10 min of transcribed speech containing 5 items for adjectives, 5 items for conjunctions,"
>    },
>    {
>     "doc_id": "arxiv:2512.17639",
>     "text": "ly depend on context, producing reliable effects in forced-choice tasks but limited influence in open-ended generation or when additional context is present in the prompt."
>    },
>    {
>     "doc_id": "arxiv:2512.20092",
>     "text": "vidence grounding, and (iii) temporal consistency. In particular, the temporal consistency reward provides a dense signal by evaluating alignment with the query time scope at both "
>    },
>    {
>     "doc_id": "arxiv:2502.15851",
>     "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on "
>    },
>    {
>     "doc_id": "arxiv:2504.03234",
>     "text": "ctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground truth is unavailable. Experiments across multiple reasoning benchmarks demonstrate "
>    },
>    {
>     "doc_id": "arxiv:2503.03854",
>     "text": "ddress this gap. Our benchmark, MATE, consists of 5.5k evaluation instances featuring visual scenes aligned with their textual representations. To evaluate cross-modal entity linki"
>    }
>   ]
>  },
>  {
>   "idx": 38,
>   "query": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",
>   "gold_answer": "查询级扰动分析表明，常用检索器在轻微查询变化下也可能显著退化，需在通用和领域数据及端到端问答中检查各模块鲁棒性；关于检索作用的分析则指出，随着 LLM 规模与能力提升，传统 RAG 的相对优势会减弱，但在信息快速演化或领域特定而 LLM 单独不足时 RAG 仍能带来明显提升。因此判断适用性要同时权衡查询端可靠性与 LLM 自身能力缺口。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.05276",
>     "text": "r context. Our approach combines semantic search and curated educational sources to retrieve valuable reference materials. Experimental results in a science education dataset demon"
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "ork that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric "
>    },
>    {
>     "doc_id": "arxiv:2410.20833",
>     "text": "Gemini, LLaMA3, and Mistral). Our research contributes to the ongoing discourse on LLM biases and their implications for RAG-based system, offering insights that may inform the dev"
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their respo"
>    },
>    {
>     "doc_id": "arxiv:2504.05276",
>     "text": "ments and hinder their ability to achieve satisfactory performance. Retrieval-augmented generation (RAG) emerges as a promising solution by enabling LLMs to access relevant domain-"
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches "
>    },
>    {
>     "doc_id": "arxiv:2505.07610",
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "doc_id": "arxiv:2410.20833",
>     "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored a"
>    },
>    {
>     "doc_id": "arxiv:2505.17238",
>     "text": "Collaborative dialogue offers rich insights into students' learning and critical thinking. This is essential for adapting pedagogical agents to students' learning and problem-solvi"
>    },
>    {
>     "doc_id": "arxiv:2504.03165",
>     "text": "Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to t"
>    }
>   ]
>  },
>  {
>   "idx": 39,
>   "query": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",
>   "gold_answer": "长上下文窗口能改善输入整合，却不稳定增强临床推理，RAG 只在部分情形改善幻觉且不能完全解决局限，模型在时间进展和罕见病预测上仍困难；长文档摘要则显示幻觉更集中于生成回应后段。改善长回应忠实性因此既要强化时间推理与检索使用，也要针对结尾段设计缓解和评估机制。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.15291",
>     "text": "entrate disproportionately in the latter parts of the generated long response. To understand this bias, we explore potential contributing factors related to the dynamics of attenti"
>    },
>    {
>     "doc_id": "arxiv:2505.10792",
>     "text": "Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. Ho"
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their respo"
>    },
>    {
>     "doc_id": "arxiv:2612.31943",
>     "text": "Scaling Sequential Recommendation to Large Catalogs via Importance-Resampled Negatives"
>    },
>    {
>     "doc_id": "arxiv:2408.08444",
>     "text": "In knowledge-intensive tasks such as open-domain question answering (OpenQA), large language models (LLMs) often struggle to generate factual answers, relying solely on their inter"
>    },
>    {
>     "doc_id": "arxiv:2512.06938",
>     "text": "Progress Ratio Embeddings: An Impatience Signal for Robust Length Control in Neural Text Generation"
>    },
>    {
>     "doc_id": "arxiv:2603.09891",
>     "text": "iven responses. Participants are tasked with designing pipelines that combine retrieval and generation while ensuring transparency and factual grounding. The track leverages the MS"
>    },
>    {
>     "doc_id": "arxiv:2505.24388",
>     "text": "Retrieval-Augmented Generation (RAG) augments Large Language Models (LLMs) with external knowledge to improve factuality. However, existing RAG systems frequently underutilize the "
>    },
>    {
>     "doc_id": "arxiv:2504.13534",
>     "text": "wledge Graph-driven CoT Generation, featuring knowledge graphs to modulate reasoning chain generation of LLMs, thereby enhancing reasoning credibility; (ii) Learnable Knowledge Cas"
>    },
>    {
>     "doc_id": "arxiv:2504.01018",
>     "text": "Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches "
>    }
>   ]
>  },
>  {
>   "idx": 40,
>   "query": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
>   "gold_answer": "GLoSS 先用基于 4-bit 量化并采用 LoRA 微调的 LLaMA-3 生成查询，再以语义搜索检索超出词面匹配的相关物品；IntuRec 先从用户历史生成候选集合作为推荐直觉，再经自注意力和交叉注意力转化为偏好对齐的直觉嵌入，用作潜在推理起点。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.01910",
>     "text": "antized LlaMA-3 models fine-tuned with low-rank adaptation (LoRA), enabling efficient training and inference on modest hardware. We evaluate GLoSS on three real-world Amazon review"
>    },
>    {
>     "doc_id": "arxiv:2606.27684",
>     "text": "ion stage, the LLM-based recommender generates a top- candidate set based on users' histories as the source of intuition. In the injection stage, the candidate set is transformed i"
>    },
>    {
>     "doc_id": "arxiv:2506.01910",
>     "text": "We propose Generative Low-rank language model with Semantic Search (GLoSS), a generative recommendation framework that combines large language models with dense retrieval for seque"
>    },
>    {
>     "doc_id": "arxiv:2506.01910",
>     "text": "16.1%, respectively. It also outperforms LLM-based recommenders such as P5, GPT4Rec, LlamaRec and E4SRec with Recall@5 gains of 4.3%, 22.8%, and 29.5%. Additionally, user segment e"
>    },
>    {
>     "doc_id": "arxiv:2606.27684",
>     "text": "rained reasoning points, where hidden representations are misaligned with target item embeddings, leading to suboptimal reasoning trajectories.\nInspired by cognitive neuroscience, "
>    },
>    {
>     "doc_id": "arxiv:2506.01910",
>     "text": "GLoSS: Generative Language Models with Semantic Search for Sequential Recommendation"
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor "
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "iently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM reasoning costs remains a challenge for RAG. Inspired by Occam's razor, we fram"
>    },
>    {
>     "doc_id": "arxiv:2606.27684",
>     "text": "oint, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec c"
>    },
>    {
>     "doc_id": "arxiv:2505.13757",
>     "text": "Scientific retrieval is essential for advancing academic discovery. Within this process, document reranking plays a critical role by refining first-stage retrieval results. However"
>    }
>   ]
>  },
>  {
>   "idx": 41,
>   "query": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
>   "gold_answer": "DualSpec在压缩前学习有向物品关系，并用一个线性教师同时预测下一物品和重建原始语言嵌入，再把教师分数蒸馏给能依据上下文调整物品影响的神经学生。CVGR^2则保留多个独立构造的SID视图并加入稠密表示，以补回量化损失，同时用LBF先建立互补预测能力再引入更易利用的信号，避免联合训练偏向单一路径。因此关键差异是前者在压缩前建模关系并蒸馏，后者以多视图、稠密细化和分阶段融合来保留互补信息。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.35385",
>     "text": "ndently constructed SID views to capture different types of item relationships and dense representations to supplement information lost during quantization. Yet richer input inform"
>    },
>    {
>     "doc_id": "arxiv:2612.34193",
>     "text": "A detail that varies little across product descriptions can determine what a user chooses next. Sequential recommenders that compress text embeddings before learning from behavior "
>    },
>    {
>     "doc_id": "arxiv:2612.34193",
>     "text": "DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation"
>    },
>    {
>     "doc_id": "arxiv:2612.35385",
>     "text": "thways. To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy that first establishes complementary predictive capabilities before introducing more readi"
>    },
>    {
>     "doc_id": "arxiv:2612.34193",
>     "text": "gory. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets."
>    },
>    {
>     "doc_id": "arxiv:2612.34193",
>     "text": "available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, "
>    },
>    {
>     "doc_id": "arxiv:2506.21597",
>     "text": "2) audits the top model responses."
>    },
>    {
>     "doc_id": "arxiv:2510.22733",
>     "text": "$\\text{E}^2\\text{Rank}$: Your Text Embedding can Also be an Effective and Efficient Listwise Reranker"
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "doc_id": "arxiv:2612.31943",
>     "text": "re at each step, the model scores a large candidate pool without backpropagating through it, then samples the training negatives from that pool using importance resampling. The res"
>    }
>   ]
>  },
>  {
>   "idx": 42,
>   "query": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",
>   "gold_answer": "Argument-Based Comparative Question Answering Evaluation Benchmark围绕比较型问答答案建立15项评价标准，用人工标注与6个LLM标注并在多种设置下检验若干LLM和人工评价，报告两种评价具有一致性，还发现Llama-3 70B Instruct在摘要评价最好、GPT-4在回答比较问题最好。CUS-QA则用人工正确性判断检验自动指标，发现LLM-based评价指标与人工判断强相关，而传统字符串重叠指标因答案中命名实体多也表现意外地好。二者的共同点是都对照人工判断检验自动评价，差异在于前者聚焦比较型问答摘要及不同LLM的评价分工，后者覆盖文本和视觉开放问答并比较传统与LLM指标。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.22752",
>     "text": "on textual questions and below 30% on visual questions. LLM-based evaluation metrics show strong correlation with human judgment, while traditional string-overlap metrics perform s"
>    },
>    {
>     "doc_id": "arxiv:2507.22752",
>     "text": "We introduce CUS-QA, a benchmark for open-ended regional question answering that encompasses both textual and visual modalities. We also provide strong baselines using state-of-the"
>    },
>    {
>     "doc_id": "arxiv:2502.14476",
>     "text": "Argument-Based Comparative Question Answering Evaluation Benchmark"
>    },
>    {
>     "doc_id": "arxiv:2504.19076",
>     "text": "Large Language Models (LLMs) are increasingly used to evaluate information retrieval (IR) systems, generating relevance judgments traditionally made by human assessors. Recent empi"
>    },
>    {
>     "doc_id": "arxiv:2507.22752",
>     "text": "ons. It includes both purely textual questions and those requiring visual understanding. We evaluate state-of-the-art LLMs through prompting and complement this with human judgment"
>    },
>    {
>     "doc_id": "arxiv:2502.14476",
>     "text": "In this paper, we aim to solve the problems standing in the way of automatic comparative question answering. To this end, we propose an evaluation framework to assess the quality o"
>    },
>    {
>     "doc_id": "arxiv:2408.13006",
>     "text": "LLM-as-a-Judge has been widely applied to evaluate and compare different LLM alignmnet approaches (e.g., RLHF and DPO). However, concerns regarding its reliability have emerged, du"
>    },
>    {
>     "doc_id": "arxiv:2502.01523",
>     "text": "Users often assume that large language models (LLMs) share their cognitive alignment of context and intent, leading them to omit critical information in question-answering (QA) and"
>    },
>    {
>     "doc_id": "arxiv:2507.22752",
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "doc_id": "arxiv:2410.20833",
>     "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored a"
>    }
>   ]
>  },
>  {
>   "idx": 43,
>   "query": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",
>   "gold_answer": "TaciTree把对话历史组织成多层级摘要树，不穷举全部数据，而是让模型逐层筛选相关细节来检索。Memory-T1先用时间和相关性过滤把长历史剪成候选集，再由强化学习代理选择精确证据会话，并以答案准确性、证据支撑和时间一致性多层奖励训练。两者都做由粗到细的历史筛选，差异在于TaciTree依赖层级摘要式检索，Memory-T1依赖过滤加RL证据选择并显式优化时间一致性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.20092",
>     "text": "Temporal reasoning over long, multi-session dialogues is a critical capability for conversational agents. However, existing works and our pilot study have shown that as dialogue hi"
>    },
>    {
>     "doc_id": "arxiv:2503.07018",
>     "text": "ing in personalized dialogues. Additionally, we propose TaciTree, a novel hierarchical tree framework that structures conversation history into multiple levels of summarization. In"
>    },
>    {
>     "doc_id": "arxiv:2512.20092",
>     "text": "n overall score of 67.0\\%, establishing a new state-of-the-art performance for open-source models and outperforming a 14B baseline by 10.2\\%. Ablation studies show temporal consist"
>    },
>    {
>     "doc_id": "arxiv:2503.07018",
>     "text": "r than explicit statements. In such cases, traditional retrieval methods fail to capture relevant context, and long-context modeling also becomes inefficient due to numerous compli"
>    },
>    {
>     "doc_id": "arxiv:2512.20092",
>     "text": "vidence grounding, and (iii) temporal consistency. In particular, the temporal consistency reward provides a dense signal by evaluating alignment with the query time scope at both "
>    },
>    {
>     "doc_id": "arxiv:2512.20092",
>     "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
>    },
>    {
>     "doc_id": "arxiv:2512.20092",
>     "text": "ry-T1, a framework that learns a time-aware memory selection policy using reinforcement learning (RL). It employs a coarse-to-fine strategy, first pruning the dialogue history into"
>    },
>    {
>     "doc_id": "arxiv:2505.19549",
>     "text": "Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents"
>    },
>    {
>     "doc_id": "arxiv:2510.23730",
>     "text": "ynthetic long-context dialogues annotated for question-answering tasks that require diverse reasoning strategies. We analyse full-context prompting, semantic memory through retriev"
>    },
>    {
>     "doc_id": "arxiv:2503.05150",
>     "text": "pData). Furthermore, we introduce a joint framework based on Retrieval Augmented Generation (RAG), featuring three modules: Topic Summarization, Topic Retrieval, and Proactive Topi"
>    }
>   ]
>  },
>  {
>   "idx": 44,
>   "query": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",
>   "gold_answer": "DocBlocks侧重整理高质量文档级数据并对LLM做定向微调，还把带或不带周边上下文的指令用于直接文档到文档和分块翻译等多种范式，以抓住跨句依赖并保持句级翻译表现。You Are What You Train则用不同比例的上下文相关样本构造训练数据，验证上下文样本稀疏是瓶颈，并提出两种利用现有数据的训练策略来改善上下文利用。两者都从训练数据或训练范式入手，差异是前者提供文档级语料与多范式指令微调，后者通过数据构成控制和训练策略提升上下文利用。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.12140",
>     "text": "document-level data, which we curate and introduce as DocBlocks. Our approach supports multiple translation paradigms, including direct document-to-document and chunk-level transla"
>    },
>    {
>     "doc_id": "arxiv:2504.12140",
>     "text": "Large language models (LLMs) have demonstrated strong performance in sentence-level machine translation, but scaling to document-level translation remains challenging, particularly"
>    },
>    {
>     "doc_id": "arxiv:2509.14031",
>     "text": "You Are What You Train: Effects of Data Composition on Training Context-aware Machine Translation Models"
>    },
>    {
>     "doc_id": "arxiv:2507.07129",
>     "text": "We study a constrained training regime for decoder-only Transformers in which the token interface is fixed, previously trained dense blocks are not reopened, and the active trainab"
>    },
>    {
>     "doc_id": "arxiv:2510.27337",
>     "text": "In the absence of sizable training data for most world languages and NLP tasks, translation-based strategies such as translate-test -- evaluating on noisy source language data tran"
>    },
>    {
>     "doc_id": "arxiv:2508.03453",
>     "text": "at fine-tuning only those last layers is sufficient to reach similar embedding quality."
>    },
>    {
>     "doc_id": "arxiv:2510.27337",
>     "text": "TransAlign: Machine Translation Encoders are Strong Word Aligners, Too"
>    },
>    {
>     "doc_id": "arxiv:2509.14031",
>     "text": "Achieving human-level translations requires leveraging context to ensure coherence and handle complex phenomena like pronoun disambiguation. Sparsity of contextually rich examples "
>    },
>    {
>     "doc_id": "arxiv:2505.08823",
>     "text": "An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits"
>    },
>    {
>     "doc_id": "arxiv:2209.15373",
>     "text": "e. In this paper, we propose PART, a contrastively trained model fit to learn \\textbf{authorship embeddings} instead of semantics. We train our model on ~1.5M texts belonging to 11"
>    }
>   ]
>  },
>  {
>   "idx": 45,
>   "query": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",
>   "gold_answer": "基于基因表达知识图谱的方法把多个基因表达数据集与领域知识通过知识图谱整合，再用知识图谱嵌入向量输入图神经网络和多层感知机，在三类设置下改善患者诊断。KEEP先从知识图谱生成嵌入，再用患者记录的带正则化训练自适应融入经验模式并保留本体关系，最终嵌入无需任务特定辅助训练或端到端训练，可服务多个下游应用。差异在于前者把跨数据集知识嵌入直接送入GNN或MLP完成患者诊断，后者在KG嵌入后用临床记录正则化适配并生成通用临床代码嵌入。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2510.05049",
>     "text": "efined Embedding Process), an efficient framework that bridges this gap by combining knowledge graph embeddings with adaptive learning from clinical data. KEEP first generates embe"
>    },
>    {
>     "doc_id": "arxiv:2510.05049",
>     "text": "Machine learning in healthcare requires effective representation of structured medical codes, but current methods face a trade off: knowledge graph based approaches capture formal "
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "ing knowledge graphs, a unique tool for biomedical data integration. Then, vector representations are produced using knowledge graph embedding techniques, which are used as inputs "
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "ns. Although gene expression data can provide valuable insights, challenges arise because the number of patients in expression datasets is usually limited, and the data from differ"
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "Multi-dataset and Transfer Learning Using Gene Expression Knowledge Graphs"
>    },
>    {
>     "doc_id": "arxiv:2510.05049",
>     "text": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings"
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "w that combining gene expression datasets and domain-specific knowledge improves patient diagnosis in all three settings."
>    },
>    {
>     "doc_id": "arxiv:2510.05049",
>     "text": "t task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures. Evaluations on structured EHR from UK Biobank an"
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "Gene expression datasets offer insights into gene regulation mechanisms, biochemical pathways, and cellular functions. Additionally, comparing gene expression profiles between dise"
>    },
>    {
>     "doc_id": "arxiv:2612.29876",
>     "text": "Generative recommenders decode items as semantic IDs (SIDs) from interaction history, yet users often express immediate preferences in natural language, including negations and mix"
>    }
>   ]
>  },
>  {
>   "idx": 46,
>   "query": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？",
>   "gold_answer": "UniRec让预排序与排序两个融合代理共享部分输入嵌入并在同一计算图中传递梯度，再以双轴偏好对齐和属性组相对正则协调两阶段；UniMixer-V2通过nUniMixer-Seq在单一模块内共同缩放特征交互与序列建模，并以UI-nUniMixer-Seq共享用户侧计算。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2609.11052",
>     "text": "g stage alone, and cross-stage methods often align with a downstream-derived score, leaving joint optimization of fusion modules across cascaded stages largely unexplored.\nWe propo"
>    },
>    {
>     "doc_id": "arxiv:2612.34300",
>     "text": "ing of feature interaction and sequence modeling within a single module, and a UI-nUniMixer-Seq architecture to share the user-side computation. UniMixer-V2 achieves substantial im"
>    },
>    {
>     "doc_id": "arxiv:2612.34300",
>     "text": "UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders"
>    },
>    {
>     "doc_id": "arxiv:2612.34300",
>     "text": "the subsequent feature interactions, which hinders the co-scaling of sequential behaviors and non-sequential features. In this work, using the advantages of UniMixer's unified theo"
>    },
>    {
>     "doc_id": "arxiv:2609.11052",
>     "text": "UniRec: Cross-stage Multi-Task Fusion with Preference Alignment for Cascaded Recommender Systems"
>    },
>    {
>     "doc_id": "arxiv:2609.11052",
>     "text": "group-relative regularization, which computes relative advantages and normalizes policy updates within each attribute group, ensuring that uniformly promoting all items in a high-r"
>    },
>    {
>     "doc_id": "arxiv:2612.34300",
>     "text": "s 4-5x higher queries per second (QPS) per machine during online inference serving. Extensive offline and online experiments across diverse tasks and application scenarios demonstr"
>    },
>    {
>     "doc_id": "arxiv:2609.11052",
>     "text": "in app usage duration. UniRec has been fully deployed on the Kuaishou platform."
>    },
>    {
>     "doc_id": "arxiv:2612.34300",
>     "text": "Ranking models in recommender systems have long been developed along two major directions: feature interaction and sequence modeling. However, they have largely developed independe"
>    },
>    {
>     "doc_id": "arxiv:2612.34300",
>     "text": "on scenario, nUniMixer-Seq achieves daily active users (DAU) +0.063% with inference resource consumption increasing by only 9%, respectively."
>    }
>   ]
>  },
>  {
>   "idx": 47,
>   "query": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
>   "gold_answer": "Demystifying Long Chain-of-Thought Reasoning in LLMs强调可验证奖励信号与奖励塑造，并显示对含噪网页抽取答案施加过滤机制在OOD STEM等任务上有潜力；CoT-Evo从多个LLM thinkers构建推理轨迹池，加入自动检索的领域知识，并用新颖性驱动选择、反思重组和变异迭代精炼，以答案正确性、连贯性和知识利用度作适应度筛选。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.03373",
>     "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2505.20101",
>     "text": "Large language models (LLMs) have shown impressive capabilities in handling complex tasks through long-chain reasoning. However, the extensive reasoning steps involved can signific"
>    },
>    {
>     "doc_id": "arxiv:2510.13166",
>     "text": "While chain-of-thought (CoT) distillation from advanced large language models (LLMs) has proven effective in general reasoning tasks, it struggles in scientific domains where even "
>    },
>    {
>     "doc_id": "arxiv:2510.13166",
>     "text": "the performance of smaller student models. To overcome this, we propose CoT-Evo, an evolutionary CoT distillation framework. It begins by constructing a diverse pool of reasoning t"
>    },
>    {
>     "doc_id": "arxiv:2502.03373",
>     "text": "Scaling inference compute enhances reasoning in large language models (LLMs), with long chains-of-thought (CoTs) enabling strategies like backtracking and error correction. Reinfor"
>    },
>    {
>     "doc_id": "arxiv:2505.20101",
>     "text": "still rely on manual control to toggle between short and long CoT. In this work, we propose a novel approach that autonomously switches between short and long reasoning chains base"
>    },
>    {
>     "doc_id": "arxiv:2510.13166",
>     "text": "CoT-Evo: Evolutionary Distillation of Chain-of-Thought for Scientific Reasoning"
>    },
>    {
>     "doc_id": "arxiv:2502.03373",
>     "text": "herently present in base models, but incentivizing these skills effectively for complex tasks via RL demands significant compute, and measuring their emergence requires a nuanced a"
>    },
>    {
>     "doc_id": "arxiv:2509.00190",
>     "text": "Recent advances in chain-of-thought (CoT) prompting have enabled large language models (LLMs) to perform multi-step reasoning. However, the explainability of such reasoning remains"
>    },
>    {
>     "doc_id": "arxiv:2502.09390",
>     "text": "In the rapidly evolving field of Natural Language Processing, Large Language Models (LLMs) are tasked with increasingly complex reasoning challenges. Traditional methods like chain"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {"idx":36,"label":"Full","evidence":"两文分别给出多智能体统一F1奖励与模拟检索缺陷的RAG微调数据","doc_ids":["arxiv:2501.15228","arxiv:2505.10792"]},
  {"idx":37,"label":"Partial","evidence":"有ZIP词重要性与名词占多数信息，缺心理学五项提示策略结果","doc_ids":["arxiv:2502.03418"]},
  {"idx":38,"label":"Not","evidence":"仅泛化RAG或选择性检索，无查询扰动及LLM能力条件互补分析","doc_ids":[]},
  {"idx":39,"label":"Partial","evidence":"仅见幻觉集中于长回应后段，缺临床长上下文与RAG比较结果","doc_ids":["arxiv:2505.15291"]},
  {"idx":40,"label":"Partial","evidence":"见LoRA量化、语义检索与候选直觉集，缺生成查询及注意力转换细节","doc_ids":["arxiv:2506.01910","arxiv:2606.27684"]},
  {"idx":41,"label":"Partial","evidence":"CVGR²多SID视图与LBF清晰，DualSpec压缩前关系及蒸馏机制缺失","doc_ids":["arxiv:2612.35385","arxiv:2612.34193"]},
  {"idx":42,"label":"Partial","evidence":"CUS-QA与人工相关性可见，比较型基准仅有标题框架，缺15标准及结果","doc_ids":["arxiv:2507.22752","arxiv:2502.14476"]},
  {"idx":43,"label":"Partial","evidence":"TrciTree仅见层级摘要树，Memory-T1见RL剪枝与时间奖励，缺逐层筛选","doc_ids":["arxiv:2503.07018","arxiv:2512.20092"]},
  {"idx":44,"label":"Partial","evidence":"DocBlocks文档数据与多范式可见；后者仅见上下文稀疏，缺构成与两策略","doc_ids":["arxiv:2504.12140","arxiv:2509.14031"]},
  {"idx":45,"label":"Full","evidence":"前者整合基因表达KG并作输入，后者以KG嵌入加临床数据自适应学习","doc_ids":["arxiv:2510.05049","arxiv:2503.20400"]},
  {"idx":46,"label":"Partial","evidence":"UniMixer单模块共缩放与用户侧共享可见；UniRec结构及共享梯度缺失","doc_ids":["arxiv:2609.11052","arxiv:2612.34300"]},
  {"idx":47,"label":"Partial","evidence":"仅见Demystifying的RL泛述及CoT-Evo推理池开头，缺奖励塑造与进化步骤","doc_ids":["arxiv:2502.03373","arxiv:2510.13166"]}
]
