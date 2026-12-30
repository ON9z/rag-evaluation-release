# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "实验与复核模块同时管7臂、哈希校验和跨臂任务集对齐时，开卷面30题实际采用哪三臂，判分容差与strict怎么定，什么情况下算memorized？",
>   "gold_answer": "实验与复核模块负责7臂、指标、重算summary、预注册及代码和config哈希校验、跨臂task_id集一致性以及JSON/CSV结果。开卷面30题的实际三臂是闭卷、开卷（DB行渲染）和错上下文（同形状换内容）；判分为0.5%容差并按题面“保留N位”要求strict；开卷答对且错上下文也答对时记为memorized。",
>   "contexts": [
>    {
>     "chunk_id": 758,
>     "text": "UniRec: Cross-stage Multi-Task Fusion with Preference Alignment for Cascaded Recommender Systems"
>    },
>    {
>     "chunk_id": 1053,
>     "text": "based filtering. Experiments on four long-term memory benchmarks demonstrate that MemGAS outperforms state-of-the-art methods on both question answer and retrieval tasks, achieving superior performance across different query types and top-K settings."
>    },
>    {
>     "chunk_id": 1493,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 40,
>     "text": "further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results show that Zero-RAG prunes the Wikipedia corpus by 30\\% and accelerates the retrieval stage by 22\\%, without compromising RAG's performance."
>    },
>    {
>     "chunk_id": 387,
>     "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
>    },
>    {
>     "chunk_id": 235,
>     "text": "with human judgments. Experimental results show that ParSeR consistently outperforms strong baselines, achieving the best results across multiple LLMs. Notably, compared to standard retrieval with GPT-4o, ParSeR achieves +37.91 higher F1 and +30.81 higher LF-Eval. Further analyses reveal that ParSeR efficiently delivers consistent performance across reasoning depths, with ablations confirming the effectiveness of ParSeR."
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 965,
>     "text": "o accurately identify the correct answer from these candidates. Extensive experiments on three standard MMKG benchmarks demonstrate HERGC's effectiveness and robustness, achieving superior performance over existing methods."
>    },
>    {
>     "chunk_id": 761,
>     "text": "red representations. Second, a dual-axis preference alignment objective coordinates the two stages: horizontally, a compact aggregation term reorganizes dozens of pairwise objectives over heterogeneous prior signals into bidirectional preference evidence; vertically, a cross-stage consistency term transfers downstream pairwise preferences to the upstream fusion score. Third, we introduce attribute group-relative regularization, which computes relative advantages and normalizes policy updates wit"
>    },
>    {
>     "chunk_id": 1271,
>     "text": "odels to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effectively pushes the Pareto frontier for performance and efficiency in multimodal retrieval. We release our code at this https URL"
>    }
>   ],
>   "jid": "AA41"
>  },
>  {
>   "query": "按记录规则，缺产物或需要重训的项应归入哪种状态、能否当作保留或撤回，没有 claim_id 的新结论与全局断言又如何处理；另外，tc32 从主判分子剔除后得到的 16/203，在前提被回滚、第六轮答复后是否仍然成立？",
>   "gold_answer": "缺产物或需重训只能算“未核”，既不得当保留也不得当撤回；无 claim_id 的新结论不入账，全局断言禁止。16/203 在前提被回滚后由第六轮裁决为仍然站住；目标集仍可为 17 并含 tc32，而主判分子剔除了 tc32。",
>   "contexts": [
>    {
>     "chunk_id": 113,
>     "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
>    },
>    {
>     "chunk_id": 128,
>     "text": "A Survey of Long-Document Retrieval in the PLM and LLM Era"
>    },
>    {
>     "chunk_id": 64,
>     "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 830,
>     "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails."
>    },
>    {
>     "chunk_id": 787,
>     "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 1574,
>     "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    },
>    {
>     "chunk_id": 26,
>     "text": "ization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL."
>    }
>   ],
>   "jid": "AA42"
>  },
>  {
>   "query": "当指标显示 203 个样本中某两版本为 28:11、p=0.009475 且标为 VERSION_ONE_SIDED，另又新增了 C115/C116 两条 measured 且 verified=true 并改了 C102 的 verified 状态时，这些变更是否动过 section_status 判据；在硬件/拓扑与部署两项里，哪些仍各有未完成部分或“做了没接”？",
>   "gold_answer": "没有改判据，section_status_20261031.py 一个字未动；新增 C115/C116 两行且 C102 从 inferred 改为 measured、verified 从 false 改为 true，claim_text 一字未动。硬件/拓扑的拓扑半没做，精度半有同运行读数；部署是“做了没接”，目前站在量化结果上，自 2026-11-01 起有判据件但不在自动通路上。",
>   "contexts": [
>    {
>     "chunk_id": 775,
>     "text": ", 91.91-93.80% of targets are blocked across three H&M windows with fixed catalogs and pre-return popularity counts. We then study 19,444 held-out September shoppers using completed-window statistics. Of 1,040 reachable targets missed with equal weights on all three signals, 203 enter the top ten under at least one of four alternatives. A single setting chosen on earlier windows yields fewer hits than equal fusion. Updating item representations raises Hit@10 by 0.737 percentage points for kNN-po"
>    },
>    {
>     "chunk_id": 1271,
>     "text": "odels to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effectively pushes the Pareto frontier for performance and efficiency in multimodal retrieval. We release our code at this https URL"
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 970,
>     "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 1147,
>     "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
>    },
>    {
>     "chunk_id": 387,
>     "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 385,
>     "text": "t under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.\nIn a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented on"
>    },
>    {
>     "chunk_id": 1089,
>     "text": "Provenance-Verified Training Signals for Executable Table Reasoning"
>    }
>   ],
>   "jid": "AA43"
>  },
>  {
>   "query": "开源回测组件为什么不能脱离FinAgent一键运行，真正公开的是什么？同时beta API key怎样列出或吊销，服务端保存什么，key可见次数以及失效、缺少read权限时返回什么状态码？",
>   "gold_answer": "factor_backtester和factor_library依赖pandas、numpy及本地SQLite市场数据库，不能脱离FinAgent独立运行，数据也不在仓库里，所以公开的是标准和结论，而非可一键跑通的独立回测器。API key可用py -3.11 -m scripts.beta_setup --list-api-keys列出，用--revoke-api-key <id>吊销；服务端只存SHA256，key只打印一次；revoked为真或过期后立即401，没有read scope返回403。",
>   "contexts": [
>    {
>     "chunk_id": 1048,
>     "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 1076,
>     "text": "Coding2Anything: Code as an Interface for Generation"
>    },
>    {
>     "chunk_id": 803,
>     "text": "longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves."
>    },
>    {
>     "chunk_id": 1463,
>     "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 811,
>     "text": "led perturbations including synonym replacement, co-hyponym substitution, and strategic removal. Our analysis across four flagship models, seven widely-adopted prompts, and multiple task domains reveals four key findings: (1) Task-specific word hierarchies exist where mathematical problems prioritize \"step-by-step\" while reasoning tasks favor \"think\"; (2) Proprietary models show superior alignment with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings,"
>    },
>    {
>     "chunk_id": 537,
>     "text": "ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas."
>    },
>    {
>     "chunk_id": 1012,
>     "text": ". We release the open-source framework and dataset at this https URL."
>    },
>    {
>     "chunk_id": 787,
>     "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
>    }
>   ],
>   "jid": "AA44"
>  },
>  {
>   "query": "一项评估既想避免把回测幻觉当成系统有效性，又要守住训练题复用闸门：策略层指标在什么前提下才能作辅助？如果闸门漏掉实际用于训练学生的语料目录，修补后分母与题量会怎样变化，复核结果又如何？",
>   "gold_answer": "收益、Sharpe、回撤等策略指标只能辅助，且必须先通过 PIT、交易摩擦与 DSR/PBO 门槛。补齐漏扫目录后，分母由 14 个增至 18 个、题干由 5424 条增至 10272 条，并新增 arms_L0、L16、L31、L48；复核得到 id_overlap=0、input_overlap=0、复用旧题=0、最大覆盖率 0.130。",
>   "contexts": [
>    {
>     "chunk_id": 102,
>     "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
>    },
>    {
>     "chunk_id": 1194,
>     "text": "Rectified Robust Policy Optimization for Model-Uncertain Constrained Reinforcement Learning without Strong Duality"
>    },
>    {
>     "chunk_id": 142,
>     "text": "Logical Consistency is Vital: Neural-Symbolic Information Retrieval for Negative-Constraint Queries"
>    },
>    {
>     "chunk_id": 1453,
>     "text": "needed if top-effectiveness requires overfitting to a single interpretation of relevance. We run a reproducibility study and re-annotate the relevance judgments of the 2019~TREC Deep Learning track. We can reproduce prior work in the neural retrieval setting, showing that assessor disagreement does not affect system rankings. However, we observe that some models substantially degrade with our new relevance judgments, and some have already reached the effectiveness of humans as rankers, providin"
>    },
>    {
>     "chunk_id": 739,
>     "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
>    },
>    {
>     "chunk_id": 1427,
>     "text": "idates. Our experiments test multiple models with three scoring functions on two retrieval datasets to demonstrate that HPS dramatically reduces tie-induced instability, and TRM accurately recovers expected metric values. This combination enables a more consistent and reliable evaluation system for lower-precision retrievals."
>    },
>    {
>     "chunk_id": 20,
>     "text": "systems, comprehensive evaluation becomes crucial. To this end, we propose FRAMES (Factuality, Retrieval, And reasoning MEasurement Set), a high-quality evaluation dataset designed to test LLMs' ability to provide factual responses, assess retrieval capabilities, and evaluate the reasoning required to generate final answers. While previous work has provided datasets and benchmarks to evaluate these abilities in isolation, FRAMES offers a unified framework that provides a clearer picture of LLM"
>    },
>    {
>     "chunk_id": 1168,
>     "text": "The ability of reinforcement learning algorithms to learn effective policies is determined by the rewards available during training. However, for practical problems, obtaining large quantities of reward labels is often infeasible due to computational or financial constraints, particularly when relying on human feedback. When reinforcement learning must proceed with limited feedback -- only a fraction of samples get rewards labeled -- a fundamental question arises: which samples should be labeled"
>    },
>    {
>     "chunk_id": 101,
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
>    },
>    {
>     "chunk_id": 1426,
>     "text": "ress this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets"
>    }
>   ],
>   "jid": "AA45"
>  },
>  {
>   "query": "记录一次未通过的预注册检验时，实际观察到的方向与事先预测哪里相反、D3 与 D1 各有多少条记录表现为谓词给 `na` 而标注者看到了结构；生命周期表里哪些面算“实测”，两列为何不能相减，逐面日志在哪里？",
>   "gold_answer": "事先预计的是谓词与标注在 D1 上系统性单向分歧、且为谓词假阳；实际方向相反，是谓词返回 `na` 而标注者看到了结构，D3 有 32/41、D1 有 24/41。三个“实测”面是 `量化/压缩`、`评测/课程`、`持续学习`，另计 `设计` 的部分准入；两列不许相减，也不能把准入列件数填进第三列，因为第三列是 A5 的读数。逐面日志是 `logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`，整表日志是 `logs/tmp/_mc4/lifecycle_faces_20261030.log`。",
>   "contexts": [
>    {
>     "chunk_id": 1454,
>     "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
>    },
>    {
>     "chunk_id": 1450,
>     "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
>    },
>    {
>     "chunk_id": 142,
>     "text": "Logical Consistency is Vital: Neural-Symbolic Information Retrieval for Negative-Constraint Queries"
>    },
>    {
>     "chunk_id": 26,
>     "text": "ization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL."
>    },
>    {
>     "chunk_id": 1493,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 128,
>     "text": "A Survey of Long-Document Retrieval in the PLM and LLM Era"
>    },
>    {
>     "chunk_id": 960,
>     "text": "o construct fine-grained joint embeddings for prediction. Experiments on two benchmark datasets across both in-domain and cross-domain scenarios demonstrate that KEPLA consistently outperforms state-of-the-art baselines. Furthermore, interpretability analyses based on knowledge graph relations and cross attention maps provide valuable insights into the underlying predictive mechanisms."
>    },
>    {
>     "chunk_id": 941,
>     "text": "tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process."
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 894,
>     "text": "ntire graphs. Through comprehensive experiments on 31 diverse benchmarks spanning transductive, inductive, and cross-domain settings, we demonstrate consistent state-of-the-art performance with minimal adaptation, improving the prediction performance by up to 35\\% compared to the strongest baselines."
>    }
>   ],
>   "jid": "AA46"
>  },
>  {
>   "query": "在文档清单中，哪份条目记载了 R1–R4 的模型剖析和 10 题、30 条 trace 的旧模型实验，哪份 36 格详细审计因体积大而需按节读且未列入本轮哈希表；另外，训练里能够使用 logits_to_keep 的唯一结构性依据是什么？",
>   "gold_answer": "前者是 docs/mc4-anatomy-r-20261212.md；后者是 docs/research/anatomy-thoroughness-audit-20261126.md。唯一结构性依据是 encode() 把监督段放在末尾连续区间，因此切最后 R 个位置恰好覆盖监督标签。",
>   "contexts": [
>    {
>     "chunk_id": 1540,
>     "text": "nd simple baseline models."
>    },
>    {
>     "chunk_id": 930,
>     "text": "t task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures. Evaluations on structured EHR from UK Biobank and MIMIC IV demonstrate that KEEP outperforms both traditional and Language Model based approaches in capturing semantic relationships and predicting clinical outcomes. Moreover, KEEP's minimal computational requirements make it particularly suitable for resource constrained environments."
>    },
>    {
>     "chunk_id": 927,
>     "text": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings"
>    },
>    {
>     "chunk_id": 167,
>     "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
>    },
>    {
>     "chunk_id": 117,
>     "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
>    },
>    {
>     "chunk_id": 380,
>     "text": "training instability -- often manifesting as spikes or divergence in the training loss during a run.\nIn this work, we identify one source of this instability: SA's limited ability to capture short-range dependencies, especially in tasks like language modeling, where almost every token heavily relies on its nearby neighbors. This limitation causes the pre-softmax logits of SA to grow rapidly, destabilizing training. To address this, we propose decomposing the SA into local (short-range) and glob"
>    },
>    {
>     "chunk_id": 1097,
>     "text": "gical similarities among the paths it explores. Our setting considers library methods equipped with refinement-type specifications that enrich ordinary base types with a set of rich logical qualifiers to constrain the set of values accepted by that type. We perform a search over a tree automata variant called Qualified Tree Automata that intelligently records information about enumerated terms, leveraging subtyping constraints over the refinement types associated with these terms to enable reaso"
>    },
>    {
>     "chunk_id": 363,
>     "text": "rrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By the"
>    },
>    {
>     "chunk_id": 193,
>     "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
>    },
>    {
>     "chunk_id": 929,
>     "text": "efined Embedding Process), an efficient framework that bridges this gap by combining knowledge graph embeddings with adaptive learning from clinical data. KEEP first generates embeddings from knowledge graphs, then employs regularized training on patient records to adaptively integrate empirical patterns while preserving ontological relationships. Importantly, KEEP produces final embeddings without task specific auxiliary or end to end training enabling KEEP to support multiple downstream applic"
>    }
>   ],
>   "jid": "AA47"
>  },
>  {
>   "query": "回测执行中，t+1开盘买入遇涨停或停牌最多顺延几个交易日？每日巡检里allocator的no_eligible算合法还是异常，risk_gate默认会阻断吗？",
>   "gold_answer": "t+1开盘买入若遇涨停或停牌最多顺延3个交易日；每日巡检中allocator的no_eligible是合法状态，只有快照≥20且显式opt-in才可能分配；risk_gate默认处于shadow，只记录不阻断。",
>   "contexts": [
>    {
>     "chunk_id": 1234,
>     "text": "Optimistic Exploration for Risk-Averse Constrained Reinforcement Learning"
>    },
>    {
>     "chunk_id": 68,
>     "text": "LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 1522,
>     "text": "Contrastive Prompting Enhances Sentence Embeddings in LLMs through Inference-Time Steering"
>    },
>    {
>     "chunk_id": 764,
>     "text": "Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction"
>    },
>    {
>     "chunk_id": 766,
>     "text": "genuine purchase intent, but click-space losses truncate it to a negative. We propose \\textsc{Ceos}, which extends supervision beyond the click space while keeping the serving score inside it. On a shared backbone, an auxiliary head trained on un-clicked exposures is coupled to the click path by a decomposition-consistency loss, so un-clicked orders become positive supervision for the first time; the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving sc"
>    },
>    {
>     "chunk_id": 765,
>     "text": "Conversion rate (CVR) prediction is a core signal for ranking and billing in industrial recommenders. Current CVR models are supervised inside the click space, yet on multi-entry platforms a click is not a prerequisite for conversion: a user may skip the exposing entry and still buy the item via search, recommendation, or a detail page. We call such an order a \\emph{cross-entry order}; it reflects genuine purchase intent, but click-space losses truncate it to a negative. We propose \\textsc{Ceos}"
>    },
>    {
>     "chunk_id": 1378,
>     "text": "Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy"
>    },
>    {
>     "chunk_id": 784,
>     "text": "Query exposure and ranking fidelity in policy-controlled vector search"
>    },
>    {
>     "chunk_id": 1414,
>     "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
>    },
>    {
>     "chunk_id": 548,
>     "text": "Zero-Shot Strategies for Length-Controllable Summarization"
>    }
>   ],
>   "jid": "AA48"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"AA41","verdict":"not","cited_chunk_ids":[],"reason":"上下文均为检索推荐类摘要，未涉及三臂、判分容差或memorized。"},
  {"jid":"AA42","verdict":"not","cited_chunk_ids":[],"reason":"上下文无claim_id、未核、tc32或16/203相关记录。"},
  {"jid":"AA43","verdict":"not","cited_chunk_ids":[],"reason":"上下文未提section_status判据、C115/C116或部署完成情况。"},
  {"jid":"AA44","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及factor_backtester、beta API key及状态码。"},
  {"jid":"AA45","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及PIT、DSR/PBO门槛、漏扫目录或复用复核数值。"},
  {"jid":"AA46","verdict":"not","cited_chunk_ids":[],"reason":"上下文未提预注册检验、D1/D3记录、生命周期面或日志。"},
  {"jid":"AA47","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及指定审计文档、36格审计或logits_to_keep依据。"},
  {"jid":"AA48","verdict":"not","cited_chunk_ids":[],"reason":"上下文未提t+1顺延3日、no_eligible或risk_gate默认行为。"}
]
```
