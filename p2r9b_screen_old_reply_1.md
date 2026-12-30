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
>   "idx": 0,
>   "query": "结构化输入方法与基于压缩指令的压缩策略在缩短思维链的着力点上有何不同？",
>   "gold_answer": "结构化输入方法先把查询中的关键信息整理为简洁结构化上下文，再让模型仅基于该上下文推理，从而减少对无关细节的关注；它在算术应用题上把生成词元减少2–3倍同时保持与零样本思维链相当的准确率。压缩指令策略则体现出推理长度与准确率之间的普遍权衡，问题层面存在完成求解所需的最小词元阈值，且这类提示压缩距离理论极限尚远。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.22176",
>     "text": "reasoning paths. On arithmetic word problems, F-CoT reduces generated tokens by 2-3x while maintaining accuracy comparable to standard zero-shot CoT. These results highlight struct"
>    },
>    {
>     "doc_id": "arxiv:2509.21284",
>     "text": "Existing research indicates that the output of Chain-of-Thought (CoT) is significantly affected by input perturbations. Although many methods aim to mitigate such impact by optimiz"
>    },
>    {
>     "doc_id": "arxiv:2503.01141",
>     "text": "estion level: each task has an intrinsic 'token complexity' - a minimal number of tokens required for successful problem-solving. We show how token complexity enables us to compute"
>    },
>    {
>     "doc_id": "arxiv:2511.22176",
>     "text": "Recent large language models achieve strong reasoning performance by generating detailed chain-of-thought traces, but this often leads to excessive token use and high inference lat"
>    },
>    {
>     "doc_id": "arxiv:2503.01141",
>     "text": "Chain-of-thought prompting has emerged as a powerful technique for enabling large language models (LLMs) to solve complex reasoning tasks. However, these reasoning chains can be ve"
>    },
>    {
>     "doc_id": "arxiv:2511.22176",
>     "text": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
>    },
>    {
>     "doc_id": "arxiv:2502.09390",
>     "text": "In the rapidly evolving field of Natural Language Processing, Large Language Models (LLMs) are tasked with increasingly complex reasoning challenges. Traditional methods like chain"
>    },
>    {
>     "doc_id": "arxiv:2502.09390",
>     "text": "te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in"
>    },
>    {
>     "doc_id": "arxiv:2502.09390",
>     "text": "SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models"
>    },
>    {
>     "doc_id": "arxiv:2505.04955",
>     "text": "Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve comp"
>    }
>   ]
>  },
>  {
>   "idx": 1,
>   "query": "语义条件消息传递与概率节点—关系等变在知识图谱基础模型跨图泛化中分别针对什么局限？",
>   "gold_answer": "语义条件消息传递针对传统知识图谱推理中的语义隔离，通过联合建模结构不变性与语义不变性来弥补；概率节点—关系等变则针对确定性等变限制模型表达能力的问题，通过保持分布层面的等变并引入随机化来区分结构相似但语义不同的关系，从而提升跨图泛化。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.13339",
>     "text": "How Expressive are Knowledge Graph Foundation Models?"
>    },
>    {
>     "doc_id": "arxiv:2410.12609",
>     "text": "Towards Graph Foundation Models: Training on Knowledge Graphs Enables Transferability to General Graphs"
>    },
>    {
>     "doc_id": "arxiv:2410.17194",
>     "text": "sk wherein a Transformer is trained from scratch to internalize a \"structured\" knowledge graph. The structure enforces relationships between entities of the graph, such that editin"
>    },
>    {
>     "doc_id": "arxiv:2502.10886",
>     "text": "erformance, yet substantial limitations remain, especially in long-horizon multimodal scenarios. Our results highlight the need for improved multimodal representations and reasonin"
>    },
>    {
>     "doc_id": "arxiv:2510.15511",
>     "text": "Transformer components such as non-linear activations and normalization are inherently non-injective, suggesting that different inputs could map to the same output and prevent exac"
>    },
>    {
>     "doc_id": "arxiv:2503.03854",
>     "text": "Vision-Language Models Struggle to Align Entities across Modalities"
>    },
>    {
>     "doc_id": "arxiv:2503.20400",
>     "text": "Multi-dataset and Transfer Learning Using Gene Expression Knowledge Graphs"
>    },
>    {
>     "doc_id": "arxiv:2509.16914",
>     "text": "CUTE: A Multilingual Dataset for Enhancing Cross-Lingual Knowledge Transfer in Low-Resource Languages"
>    },
>    {
>     "doc_id": "arxiv:2410.17194",
>     "text": "Representation Shattering in Transformers: A Synthetic Study with Knowledge Editing"
>    },
>    {
>     "doc_id": "arxiv:2511.17561",
>     "text": "nical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline and facilitates ob"
>    }
>   ]
>  },
>  {
>   "idx": 2,
>   "query": "多维度LLM反馈训练与基于自动指标的摘要评价在关注的质量维度上有何不同？",
>   "gold_answer": "多维度LLM反馈训练围绕人类偏好展开，强调摘要的忠实性、完整性和简洁性，并显示反馈质量、维度和粒度会影响偏好学习；基于自动指标的评测则用ROUGE类指标、BERTScore和METEOR等在多个数据集上考察所生成摘要的连贯性和信息性，并比较不同模型的优势与局限。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2410.13116",
>     "text": "nsional LLM feedback on summaries of varying quality across diverse domains. Our experiments show how feedback quality, dimensionality, and granularity influence preference learnin"
>    },
>    {
>     "doc_id": "arxiv:2410.13116",
>     "text": "Developing effective text summarizers remains a challenge due to issues like hallucinations, key information omissions, and verbosity in LLM-generated summaries. This work explores"
>    },
>    {
>     "doc_id": "arxiv:2504.19076",
>     "text": "of LLMs in IR evaluation."
>    },
>    {
>     "doc_id": "arxiv:2504.19076",
>     "text": "Large Language Models (LLMs) are increasingly used to evaluate information retrieval (IR) systems, generating relevance judgments traditionally made by human assessors. Recent empi"
>    },
>    {
>     "doc_id": "arxiv:2410.20833",
>     "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored a"
>    },
>    {
>     "doc_id": "arxiv:2612.34193",
>     "text": "DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation"
>    },
>    {
>     "doc_id": "arxiv:2505.07610",
>     "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
>    },
>    {
>     "doc_id": "arxiv:2505.13757",
>     "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly im"
>    },
>    {
>     "doc_id": "arxiv:2505.07610",
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "doc_id": "arxiv:2410.13116",
>     "text": "Learning to Summarize from LLM-generated Feedback"
>    }
>   ]
>  },
>  {
>   "idx": 3,
>   "query": "用于股票走势预测的新闻情绪方法与价格时间序列技术分析方法在核心输入信息上有何不同？",
>   "gold_answer": "新闻情绪方法以股票新闻中的情绪特征为输入，用FinBERT提取情绪并配合LSTM预测市场走势，发现情绪是有效预测因素。价格时间序列技术分析则把历史股价转换成文本注释，通过语言推理轨迹与时间序列骨干模型生成预测，并借助专家评估推理轨迹。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.08616",
>     "text": "While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Tec"
>    },
>    {
>     "doc_id": "arxiv:2511.08616",
>     "text": "ce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to produce stock time-series forecasts that are both accurate and interpretable. To r"
>    },
>    {
>     "doc_id": "arxiv:2306.02136",
>     "text": "Financial sentiment analysis using FinBERT with application in predicting stock movement\n\nWe apply sentiment analysis in financial context using FinBERT, and build a deep neural ne"
>    },
>    {
>     "doc_id": "arxiv:2511.08616",
>     "text": "ing, we condition the outputs of a time-series backbone model on the reasoning-based attributes. Experiments on stock datasets across U.S., Chinese, and European markets show that "
>    },
>    {
>     "doc_id": "arxiv:2503.16974",
>     "text": "tion. Using three OpenAI models (GPT-3.5-turbo, GPT-4o-mini, and GPT-4o), we generate over 3.4 million outputs from diverse financial source texts and data, covering MD&As, FOMC st"
>    },
>    {
>     "doc_id": "arxiv:2509.24254",
>     "text": "ng models enhances explanatory strength and interpretability of the content of press releases. Stock prices fully reflect the content of press releases at market open. If press rel"
>    },
>    {
>     "doc_id": "arxiv:2503.05185",
>     "text": "three significant advantages. 1) Multi-modal Corpus: It encompasses a hybrid of financial tables, news articles, daily stock prices, and visual technical charts as the corpus. 2) T"
>    },
>    {
>     "doc_id": "arxiv:2511.08616",
>     "text": "Reasoning on Time-Series for Financial Technical Analysis"
>    },
>    {
>     "doc_id": "arxiv:2509.24254",
>     "text": "We examine how textual features in earnings press releases predict stock returns on earnings announcement days. Using over 138,000 press releases from 2005 to 2023, we compare trad"
>    },
>    {
>     "doc_id": "arxiv:2512.06620",
>     "text": "g document sentiment to fund performance, transforming qualitative information traditionally requiring expert interpretation into systematic investment signals. In sentiment analys"
>    }
>   ]
>  },
>  {
>   "idx": 4,
>   "query": "提示工程结合对比微调的文本嵌入方案与跨语言最小对评测框架在语言覆盖范围上有何不同？",
>   "gold_answer": "提示工程与对比微调的适配方案结合多种词元聚合、任务提示和合成正对的资源高效微调，主要在英语聚类赛道上检验文本嵌入，并观察到微调使注意力从提示词转向语义相关词。跨语言最小对评测框架则借助AMR生成受控语义变化的最小对并配以目标语言翻译，覆盖275种以上语言，诊断不同语言、文本长度和语言现象下的语义表示差异。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.05395",
>     "text": "resentations across diverse linguistic tasks. The structured encoding framework ensures that hierarchical embeddings maintain coherence across varying abstraction levels, allowing "
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "Large Language Models (LLMs) have demonstrated strong capabilities in multilingual machine translation, sometimes even outperforming traditional neural systems. However, previous r"
>    },
>    {
>     "doc_id": "arxiv:2507.19904",
>     "text": "As large language models (LLMs) become increasingly embedded in software engineering workflows, a critical capability remains underexplored: generating correct code that enables cr"
>    },
>    {
>     "doc_id": "arxiv:2411.10557",
>     "text": "f modalities. By incorporating diverse text-only data in the visual instruction tuning stage, we vary vision-language data in various controlled experiments to investigate the impo"
>    },
>    {
>     "doc_id": "arxiv:2508.16265",
>     "text": "eralization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a n"
>    },
>    {
>     "doc_id": "arxiv:2507.11114",
>     "text": "MSA at ImageCLEF 2025 Multimodal Reasoning: Multilingual Multimodal Reasoning With Ensemble Vision Language Models"
>    },
>    {
>     "doc_id": "arxiv:2503.06492",
>     "text": "els such as GPT-4o achieve merely 60%+ correctness in multimodal fact-seeking QA on VisualSimpleQA and 30%+ on VisualSimpleQA-hard. Furthermore, the decoupled evaluation across the"
>    },
>    {
>     "doc_id": "arxiv:2502.01341",
>     "text": "Aligning visual features with language embeddings is a key challenge in vision-language models (VLMs). The performance of such models hinges on having a good connector that maps vi"
>    },
>    {
>     "doc_id": "arxiv:2411.14517",
>     "text": "Contrastive Language-Image Pre-Training (CLIP) is highly instrumental in machine learning applications within a large variety of domains. We investigate the geometry of this embedd"
>    },
>    {
>     "doc_id": "arxiv:2502.08026",
>     "text": "Contextual Subspace Manifold Projection for Structural Refinement of Large Language Model Representations"
>    }
>   ]
>  },
>  {
>   "idx": 5,
>   "query": "推理时对比提示与双向量句子嵌入在语义表示策略上有何不同？",
>   "gold_answer": "推理时对比提示方法引入额外辅助提示，通过对比来引导原有提示把句子核心语义而非停用词等非必要信息编码进嵌入，且无需微调即可组合使用。双向量方法则为每个句子分别设置显式语义向量和隐式语义向量，使二者共存于同一空间，便于按任务选择所需语义。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.12831",
>     "text": "n, such as stop words, limiting its encoding capacity. To this end, we propose a Contrastive Prompting (CP) method that introduces an extra auxiliary prompt to elicit better senten"
>    },
>    {
>     "doc_id": "arxiv:2411.14517",
>     "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing"
>    },
>    {
>     "doc_id": "arxiv:2502.10886",
>     "text": "erformance, yet substantial limitations remain, especially in long-horizon multimodal scenarios. Our results highlight the need for improved multimodal representations and reasonin"
>    },
>    {
>     "doc_id": "arxiv:2606.27684",
>     "text": "rained reasoning points, where hidden representations are misaligned with target item embeddings, leading to suboptimal reasoning trajectories.\nInspired by cognitive neuroscience, "
>    },
>    {
>     "doc_id": "arxiv:2609.11052",
>     "text": "red representations. Second, a dual-axis preference alignment objective coordinates the two stages: horizontally, a compact aggregation term reorganizes dozens of pairwise objectiv"
>    },
>    {
>     "doc_id": "arxiv:2602.10321",
>     "text": "Retrieving known items from vague descriptions, Tip-of-the-Tongue (ToT) retrieval, remains a significant challenge. We propose using a single call to a generic 8B-parameter LLM for"
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "doc_id": "arxiv:2506.12543",
>     "text": "e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we iso"
>    },
>    {
>     "doc_id": "arxiv:2411.14517",
>     "text": "Contrastive Language-Image Pre-Training (CLIP) is highly instrumental in machine learning applications within a large variety of domains. We investigate the geometry of this embedd"
>    },
>    {
>     "doc_id": "arxiv:2502.09390",
>     "text": "te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in"
>    }
>   ]
>  },
>  {
>   "idx": 6,
>   "query": "代码生成中的对抗结构化提示与思维链的理论扰动传播分析，分别揭示了哪些鲁棒性表现？",
>   "gold_answer": "在代码生成任务中，经语义保真但结构对抗化的提示扰动后，模型准确率既可能大幅下降，也可能由于表层提示动态而上升，显示表现对提示表面结构敏感。理论分析则给出输入扰动与思维链输出波动的上界关系：允许的扰动上界随推理步数增加而增大，但即使推理过程无限延长也无法消除输入扰动的影响。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.12039",
>     "text": "rt manual analysis of the dataset, which revealed that humans are more inclined towards E(extending)-creativity, while LLMs favor F(ixed)-creativity."
>    },
>    {
>     "doc_id": "arxiv:2505.14347",
>     "text": "al performance."
>    },
>    {
>     "doc_id": "arxiv:2512.03818",
>     "text": "tions most aligned with expert judgments resulted from a few-shot prompt combining codebook-guided empirical prompt selection with automatic prompt engineering. Based on our findin"
>    },
>    {
>     "doc_id": "arxiv:2504.03234",
>     "text": "ctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground truth is unavailable. Experiments across multiple reasoning benchmarks demonstrate "
>    },
>    {
>     "doc_id": "arxiv:2512.03818",
>     "text": "and explanatory prompting - with zero-shot and few-shot classification. We find that persona, chain-of-thought, and explanations do not fully address performance loss accompanying "
>    },
>    {
>     "doc_id": "arxiv:2407.08441",
>     "text": "or bias elicitation. Extensive experiments are conducted using the most widespread LLMs at different scales, confirming that LLMs can still be manipulated to produce biased or inap"
>    },
>    {
>     "doc_id": "arxiv:2612.34193",
>     "text": "gory. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets."
>    },
>    {
>     "doc_id": "arxiv:2506.03704",
>     "text": "stency throughout the generation process. The code and demo are available at: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2505.22113",
>     "text": "THINK-Bench: Evaluating Thinking Efficiency and Chain-of-Thought Quality of Large Reasoning Models"
>    },
>    {
>     "doc_id": "arxiv:2511.09219",
>     "text": "Planning in Branch-and-Bound: Model-Based Reinforcement Learning for Exact Combinatorial Optimization"
>    }
>   ]
>  },
>  {
>   "idx": 7,
>   "query": "ParamMute与FaithfulRAG在应对参数知识与检索上下文冲突时，对参数知识分别采取何种处理策略？",
>   "gold_answer": "ParamMute将不忠实生成与中深层FFN的过度激活联系起来，通过抑制这些FFN的激活并校准模型向检索知识来减少对参数记忆的依赖；FaithfulRAG则批评强制压制参数知识会破坏内部知识结构，改为在事实层面识别冲突并用自我思考过程整合冲突事实后再生成。两者都针对参数知识与检索上下文的冲突，但前者以抑制相关FFN激活为手段，后者以显式建模和整合冲突为核心。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.15543",
>     "text": "mMute significantly enhances faithfulness across both CoFaithfulQA and the established ConFiQA benchmark, achieving substantial reductions in reliance on parametric memory. These f"
>    },
>    {
>     "doc_id": "arxiv:2506.08938",
>     "text": "e the retrieved context conflicts with the model`s parametric knowledge. While existing faithful RAG approaches enforce strict context adherence through well-designed prompts or mo"
>    },
>    {
>     "doc_id": "arxiv:2502.15543",
>     "text": "ext, but often overlook the persistent influence of internal parametric knowledge during generation. In this work, we investigate the internal mechanisms behind unfaithful generati"
>    },
>    {
>     "doc_id": "arxiv:2506.08938",
>     "text": "creases the risk of misinterpreting the context. To this end, this paper proposes FaithfulRAG, a novel framework that resolves knowledge conflicts by explicitly modeling discrepanc"
>    },
>    {
>     "doc_id": "arxiv:2506.08938",
>     "text": "Large language models (LLMs) augmented with retrieval systems have demonstrated significant potential in handling knowledge-intensive tasks. However, these models often struggle wi"
>    },
>    {
>     "doc_id": "arxiv:2502.15543",
>     "text": "ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation"
>    },
>    {
>     "doc_id": "arxiv:2502.15543",
>     "text": "Large language models (LLMs) integrated with retrieval-augmented generation (RAG) have improved factuality by grounding outputs in external evidence. However, they remain susceptib"
>    },
>    {
>     "doc_id": "arxiv:2502.15543",
>     "text": "e), a framework that improves contextual faithfulness by suppressing the activation of unfaithfulness-associated FFNs and calibrating the model toward retrieved knowledge. To evalu"
>    },
>    {
>     "doc_id": "arxiv:2506.08938",
>     "text": "FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation"
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "Current RAG retrievers are designed primarily for human readers, emphasizing complete, readable, and coherent paragraphs. However, LLMs benefit more from precise, compact, and well"
>    }
>   ]
>  },
>  {
>   "idx": 8,
>   "query": "重排序模型在指令遵循与位置变化上的表现是否一致？",
>   "gold_answer": "重排序模型在两个维度上并非完全等同：在指令遵循上，重排序模型总体优于检索模型，但对某些文档属性仍存在挑战；在位置变化上，重排序模型与BM25比稠密嵌入和ColBERT式模型更稳健。因此，重排序模型虽在两处都相对占优，但指令遵循的全面性仍有限，不能把位置稳健性直接等同于全面指令遵循。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor "
>    },
>    {
>     "doc_id": "arxiv:2510.05038",
>     "text": "odels to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effective"
>    },
>    {
>     "doc_id": "arxiv:2510.15511",
>     "text": "Language Models are Injective and Hence Invertible"
>    },
>    {
>     "doc_id": "arxiv:2509.07759",
>     "text": "We systematize the evolution from classical lexical and early neural models to modern pre-trained (PLM) and large language models (LLMs), covering key paradigms like passage aggreg"
>    },
>    {
>     "doc_id": "arxiv:2511.09219",
>     "text": "Planning in Branch-and-Bound: Model-Based Reinforcement Learning for Exact Combinatorial Optimization"
>    },
>    {
>     "doc_id": "arxiv:2612.31943",
>     "text": "against a small sample of negative items, i.e., other catalog items that the model learns to rank below the true next item. However, negatives drawn from a fixed distribution are u"
>    },
>    {
>     "doc_id": "arxiv:2503.02152",
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "doc_id": "arxiv:2507.07129",
>     "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the d"
>    },
>    {
>     "doc_id": "arxiv:2508.12837",
>     "text": "Learning In-context n-grams with Transformers: Sub-n-grams Are Near-stationary Points"
>    },
>    {
>     "doc_id": "arxiv:2411.17075",
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    }
>   ]
>  },
>  {
>   "idx": 9,
>   "query": "ClinIQLink与IMB在数据构成和评估设计上有何关键差异？",
>   "gold_answer": "ClinIQLink由4,978条专家验证、医学来源支撑的问答对构成，覆盖七种题型，评估上以自动harness进行匹配或嵌入评分，并由医生小组审计顶尖模型回答；IMB则包含大规模意大利患者—医生论坛对话和医学专科考试多选题，评估比较多种LLM在开放与多选问答上的表现，并实验RAG和领域微调。两者都属医学问答基准，但前者强调专家校验、多题型与医生审计，后者强调非英语论坛数据、考试题和专门适配策略。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.21597",
>     "text": "In this paper, we present an overview of ClinIQLink, a shared task, collocated with the 24th BioNLP workshop at ACL 2025, designed to stress-test large language models (LLMs) on me"
>    },
>    {
>     "doc_id": "arxiv:2510.18468",
>     "text": "IMB: An Italian Medical Benchmark for Question Answering"
>    },
>    {
>     "doc_id": "arxiv:2506.21597",
>     "text": "Overview of the ClinIQLink 2025 Shared Task on Medical Question-Answering"
>    },
>    {
>     "doc_id": "arxiv:2510.18468",
>     "text": "Online medical forums have long served as vital platforms where patients seek professional healthcare advice, generating vast amounts of valuable knowledge. However, the informal n"
>    },
>    {
>     "doc_id": "arxiv:2510.18468",
>     "text": "benchmarks: \\textbf{IMB-QA}, containing 782,644 patient-doctor conversations from 77 medical categories, and \\textbf{IMB-MCQA}, comprising 25,862 multiple-choice questions from med"
>    },
>    {
>     "doc_id": "arxiv:2509.04104",
>     "text": "or personalising conversational agents and investigates the construction of stable, personalised lexical profiles as a basis for lexical alignment. Specifically, we varied the amou"
>    },
>    {
>     "doc_id": "arxiv:2505.19630",
>     "text": "ating practical value in assisting clinical consultations. this https URL"
>    },
>    {
>     "doc_id": "arxiv:2612.36467",
>     "text": "framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. BridgeSQL introduces two core mechanisms: (1) Code-Driven Database Population, which"
>    },
>    {
>     "doc_id": "arxiv:2512.03818",
>     "text": "Improving Alignment Between Human and Machine Codes: An Empirical Assessment of Prompt Engineering for Construct Identification in Psychology"
>    },
>    {
>     "doc_id": "arxiv:2506.06971",
>     "text": "and numeric perturbation. We observe that while certain modifications severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by"
>    }
>   ]
>  },
>  {
>   "idx": 10,
>   "query": "EPPO与ORAC在探索机制上分别如何利用不确定性信息？",
>   "gold_answer": "EPPO在on-policy强化学习中用evidential神经网络建模critic的认知与偶然不确定性，使优势函数具有概率解释，从而支持乐观探索并缓解过拟合造成的可塑性下降；ORAC在风险规避约束强化学习中对奖励价值取上置信界、对风险成本取下置信界，并随成本是否超过安全约束调整权重，以在满足安全约束下探索不确定区域。两者都借不确定性信息推动探索，但EPPO侧重保持可塑性，ORAC侧重避免风险规避导致的次优策略。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.08793",
>     "text": ", fail to achieve the goal. In this paper, we propose an exploration-based approach for RaCRL called Optimistic Risk-averse Actor Critic (ORAC), which constructs an exploratory pol"
>    },
>    {
>     "doc_id": "arxiv:2503.01468",
>     "text": "heir synaptic connections$\\unicode{x2013}$with overfitting identified as the primary cause. To address this, we present the first application of evidential learning in an on-policy"
>    },
>    {
>     "doc_id": "arxiv:2507.08793",
>     "text": "the weighting assigned to the cost value is increased or decreased if it exceeds or falls below the safety constraint value. This way the policy is encouraged to explore uncertain "
>    },
>    {
>     "doc_id": "arxiv:2503.01468",
>     "text": "s on non-stationary continuous control tasks, where the environment dynamics change at regular intervals, we demonstrate that EPPO outperforms state-of-the-art on-policy reinforcem"
>    },
>    {
>     "doc_id": "arxiv:2510.25220",
>     "text": "generator is typically implemented as an autoregressive model. However, these two-stage methods face two main challenges. First, the separation of the generator and evaluator hinde"
>    },
>    {
>     "doc_id": "arxiv:2506.04290",
>     "text": "n 2020-2025 with the PRISMA research strategy. And we examined the data used for scenarios such as credit default prediction and risk analysis. Since the main focus of the paper is"
>    },
>    {
>     "doc_id": "arxiv:2612.33328",
>     "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
>    },
>    {
>     "doc_id": "arxiv:2501.15446",
>     "text": "Token Democracy: The Architectural Limits of Alignment in Transformer-Based Language Models"
>    },
>    {
>     "doc_id": "arxiv:2502.20937",
>     "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
>    },
>    {
>     "doc_id": "arxiv:2510.25220",
>     "text": "GReF: A Unified Generative Framework for Efficient Reranking via Ordered Multi-token Prediction"
>    }
>   ]
>  },
>  {
>   "idx": 11,
>   "query": "多模态大语言模型视觉与语言信息整合不佳的症结可分别归到哪些环节？",
>   "gold_answer": "可分别归到两类环节：一类在视觉编码之后的信息利用与整合，即视觉编码器已能捕获物理合理性线索，但语言模型未能有效利用这些信息，限制不在视觉组件；另一类在训练中的语言先验匹配，即模型固有语言先验与训练数据语言先验冲突，导致适应样本语言风格、视觉—语言对齐次优，可通过代理语言模型解耦并以视觉相关性动态调整损失来缓解。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.16572",
>     "text": "is information is not effectively utilized by the language model, leading to failures in reasoning. This misalignment suggests that the primary limitation of MLLMs in intuitive phy"
>    },
>    {
>     "doc_id": "arxiv:2503.12149",
>     "text": "Seeing Sarcasm Through Different Eyes: Analyzing Multimodal Sarcasm Perception in Large Vision-Language Models"
>    },
>    {
>     "doc_id": "arxiv:2509.09013",
>     "text": "Despite strong performance in visual understanding and language-based reasoning, Vision-Language Models (VLMs) struggle with tasks requiring integrated perception and symbolic comp"
>    },
>    {
>     "doc_id": "arxiv:2511.10688",
>     "text": "Modeling and Predicting Multi-Turn Answer Instability in Large Language Models"
>    },
>    {
>     "doc_id": "arxiv:2503.03854",
>     "text": "Vision-Language Models Struggle to Align Entities across Modalities"
>    },
>    {
>     "doc_id": "arxiv:2411.10557",
>     "text": "We present a novel visual instruction tuning strategy to improve the zero-shot task generalization of multimodal large language models by building a firm text-only knowledge base. "
>    },
>    {
>     "doc_id": "arxiv:2509.09013",
>     "text": "Can Vision-Language Models Solve Visual Math Equations?"
>    },
>    {
>     "doc_id": "arxiv:2503.06232",
>     "text": "Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning"
>    },
>    {
>     "doc_id": "arxiv:2411.03888",
>     "text": "Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models"
>    },
>    {
>     "doc_id": "arxiv:2407.17914",
>     "text": "ncoded in their unimodal modules. Altogether, our findings indicate an advantage of multimodal models in predicting human brain activations, which reveals that modelling language a"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {"idx":0,"label":"Partial","evidence":"F-CoT给出词元减2–3倍及结构化输入题名，token complexity给最小词元阈值；缺压缩指令策略与理论极限差距。","doc_ids":["arxiv:2511.22176","arxiv:2503.01141"]},
  {"idx":1,"label":"Not","evidence":"仅有KG基础模型可表达性/迁移标题，未提语义条件消息传递或概率等变。","doc_ids":[]},
  {"idx":2,"label":"Partial","evidence":"有反馈质量、维度、粒度及幻觉/漏关键信息/冗余，但无自动指标ROUGE等评测侧。","doc_ids":["arxiv:2410.13116"]},
  {"idx":3,"label":"Full","evidence":"FinBERT新闻情绪用于走势预测；VTA将历史价格推理轨迹接入时序骨干，输入差异明确。","doc_ids":["arxiv:2511.08616","arxiv:2306.02136"]},
  {"idx":4,"label":"Not","evidence":"top10未涉及提示工程+对比微调嵌入或跨语言最小对及275语言覆盖。","doc_ids":[]},
  {"idx":5,"label":"Partial","evidence":"有对比提示引入辅助提示以避开停用词等，但无显/隐式双向量句子嵌入方案。","doc_ids":["arxiv:2505.12831"]},
  {"idx":6,"label":"Not","evidence":"未见代码生成对抗结构化提示或思维链扰动传播上界分析。","doc_ids":[]},
  {"idx":7,"label":"Full","evidence":"ParamMute抑制不忠实相关FFN并校准向检索知识；FaithfulRAG转为事实级冲突显式建模。","doc_ids":["arxiv:2502.15543","arxiv:2506.08938"]},
  {"idx":8,"label":"Not","evidence":"未见重排序模型在指令遵循与位置变化稳健性上的比较证据。","doc_ids":[]},
  {"idx":9,"label":"Partial","evidence":"有IMB的论坛对话与医考题数量及ClinIQLink概览，但缺ClinIQLink数据细节、评分与医生审计。","doc_ids":["arxiv:2506.21597","arxiv:2510.18468"]},
  {"idx":10,"label":"Partial","evidence":"EPPO仅见evidential learning与过拟合；ORAC见安全成本权重与探索不确定，缺具体置信界处理。","doc_ids":["arxiv:2503.01468","arxiv:2507.08793"]},
  {"idx":11,"label":"Partial","evidence":"仅见视觉信息未被语言模型有效利用这一归因；缺语言先验冲突与训练匹配环节。","doc_ids":["arxiv:2507.16572"]}
]
