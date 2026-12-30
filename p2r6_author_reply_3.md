# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是多文档问答出题人，同时负责在输出前做严格自检。下面每条给出两篇同一检索主题下经关联预筛的论文摘要全文（文本1、文本2）。请逐条判断能否出好题：能则 usable=true 并写一个单一自然问句；不能则 usable=false 并说明原因。宁可 usable=false，绝不允许硬造、拼凑或把一篇当背景。所有输出只依据两篇摘要，不引入外部知识。
> 
> 【一、好题必须同时满足】
> 1) 单一自然问句：只问一件事、只有一个疑问焦点；整句恰好一个问号且位于句末。
> 2) 两篇都必需：答案必须同时使用文本1和文本2各自至少一个“承重事实”；两篇事实共同进入答案核心推理（比较、差异、条件、互补或共同推断）。**答案的核心结论不能只由一篇摘要单独支撑；若删除另一篇的事实后核心答案仍完整，必须 usable=false。**
> 3) 不是背景/前提：若删去任一文本后核心问题仍可完整回答，或另一文本只提供背景、动机、定义、铺垫、数据背景、评价指标或泛泛主题，均不算必需。
> 4) 真实关系：两篇必须有明确共同维度、共享问题、直接对照、条件依赖或可验证的互补关系；仅“都关于多模态/问答/LLM/长文本/金融”等宽泛主题不算；不得编造原文没有的因果或优劣关系。
> 5) 不泄漏：问句不得包含 quote 原文、翻译、近义改写、压缩版，也不得把 quote 中的结果数字当前提或把答案先说在问题里。
> 6) 引用合规：quote1/quote2 逐字连续来自对应摘要；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（保证完整落入单一检索分块），来自主要事实（方法机制、结果、条件、对比），不能是标题、作者单位、URL、代码链接、致谢或“code available”等套话；必须位于同一连续片段内。
> 7) 自包含：问句不出现任何来源标签或元话语。
> 
> 【二、单一自然问句硬规则】
> 1) 恰好一个问号（？或?），只能是全句最后一个非空白字符；问号不得出现在句中。
> 2) 问句只能是一句：不得含句号（。）、感叹号（！/!）、分号（；/;）或换行；不得用编号、项目符号、冒号列表组织两个问题。
> 3) 不得把两个独立问题或两个子问用“并/并且/另外/此外/同时/以及/and”等连接；不得写“A如何……？B如何……？”“A有什么特点，B有什么特点？”“第一……第二……”“一方面……另一方面……”。
> 4) “与/和/及”只允许在同一个问句内连接两个比较对象或并列名词（如“A与B在X上有何不同？”），不得用来引出第二个问句。
> 5) 禁止任何标签或元话语：PPxx、P2R2Cxxxx、ARxxx、Bxxx、文本1/文本2/文本一/文本二、A/B、第一篇/第二篇、第一段/第二段、上述/该摘要/本文/文中等。问句必须独立可读。
> 6) 避免“在……背景下/既然……/面对……时/当……时/鉴于……”式长铺垫。只有在该条件本身来自两篇共同事实、且删去后问题无法成立、答案确实同时依赖两篇时，才允许条件从句；否则删掉铺垫，直接问核心关系。
> 7) 禁止伪连接：坏例：既然[文本1的事实]，为什么[文本2的问题]？坏例：在[文本1的背景/数字]下，[文本2的方法]表现如何？坏例：一篇只给定义/动机/背景/评价指标，另一篇给实质答案。
> 8) 问句尽量 20–100 个汉字，不得超过 120 个汉字（不含标点）；不得用逗号堆叠多个主题。
> 
> 【三、both_required 消融（必须逐条在草稿中做）】
> 先写 answer，再分别假设只能看文本1、只能看文本2：若任一单篇即可完整回答核心问句，或把某篇事实从答案中删去核心答案仍完整成立，则 usable=false。answer 里出现两篇内容不等于 both_required；若一篇事实只是在答案开头复述问题前提，而删掉它核心结论仍成立，该篇不算必需。
> 
> 【四、反泄漏规则（零容忍）】
> 1) 不得在问句中包含 quote 原文片段；不得把 quote 翻译成中文、换同义词、压缩成半句、改写成“背景/前提/条件”。只要问句中的某个陈述与 quote 的核心谓词/结论语义一一对应，即使没有逐字重合，也算泄漏。仅点出对象名/主题/比较维度不算泄漏；但若主题短语本身编码了 quote 的机制/结论/结果数字，则算泄漏。
> 2) 不得把 quote 中的结果数字（分数、百分比、倍数、排名、准确率、F1、耗时等）搬进问句当前提或背景。仅用于识别对象所必需的方法名、数据集名、模型名、版本号可保留；但不得同时复述该 quote 的谓词和结论。
> 3) 问句不得直接给出答案、结论或“为什么……还不能……”中的已知理由。问题应让答题者从两篇摘要中读出事实并建立关系，而不是从问题里读到事实。
> 4) 与任一原文去空白后的最长连续公共子串（LCS）不得超过 15 个字符（必要的专有名词本身除外，且专有名词不得带谓词/结果）；不得包含完整 quote（去空白后）。
> 5) 若无法在不翻译/不改写 quote 的情况下提问，必须 usable=false，不要绕行。
> 
> 【五、quote 与 answer 规则】
> 1) quote1 必须逐字连续复制自文本1摘要，quote2 必须逐字连续复制自文本2摘要；只允许忽略空白与换行差异；不得改写、补标点、拼贴、跨句截取；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（确保落单 chunk）。
> 2) quote 必须来自摘要的主要事实，不能是标题、作者单位、URL、代码链接、致谢或套话；必须位于同一句/同一连续片段内。
> 3) quote1/quote2 必须分别是 answer 的承重证据；answer 必须说明两篇事实如何共同回答问句；answer 不得只复述一篇或只复述问题前提。
> 4) answer 只依据两篇摘要，简洁完整，不引入外部知识；不得包含“根据文本1/文本2”等标签。
> 
> 【六、usable=false 条件（满足任一即 false）】
> 1) 无法写出单一自然问句；必须用两个问题、并列子问、编号列举或“并/另外/此外/同时/以及”拼接才能成形。
> 2) 任一单文本消融成立：一篇仅背景/前提/动机/定义/数据背景/评价指标/宽泛主题，另一篇即可完整回答；或答案删去某篇事实仍完整成立。
> 3) 两篇只有宽泛领域重合，没有共同评价维度、共享问题、直接对照或可验证的互补关系；或需要编造原文未支持的因果/优劣/互补关系。
> 4) 无法从两篇各取得 20–80 字符（去空白；原文含空格≤100）、逐字、来自主要事实的 quote；或必须把 quote 翻译/改写成问句才能提问。
> 5) 问句需要外部知识、需要源文本没有的事实、或必须用来源标签才能说清。
> 6) 两篇是同一文档，或文本不完整到无法出题。
> 7) 任何一条硬规则你无法同时满足。
> usable=false 时：query、answer、quote1、quote2 必须为空字符串，note 写明原因（<=60 汉字）。usable=false 是合法结果，不是失败；但不得用 false 逃避本可自然出题的条目。
> 
> 【七、输出 schema 与 pid（严格）】
> 1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、解释、标题或第二个代码块。
> 2) 顶层必须是 JSON 数组；每个输入 `===== RPxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"RP53","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `RPxx`，不得输出 B001、AR001 或编号。
> 5) usable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
> 6) usable=true 时：query/answer/quote1/quote2 必须为非空字符串，note 必须为空字符串；usable=false 时：四个字段为空字符串，note 为非空字符串。
> 7) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 markdown 表格。
> 
> 【八、输出前自检（任何一项不过就改或 usable=false）】
> - 恰好一个问号且在句末；无内部问号/句号/感叹号/分号/换行。
> - 无并列连接词拼接两个疑问；无编号/列表/两段式。
> - 无来源标签、无元话语。
> - 问句不含 quote 原文/翻译/改写/压缩/结果数字；无“既然/在……背景下”式伪连接。
> - 单文本消融：text1-only 与 text2-only 都不能完整回答。
> - quote1/quote2 逐字、去空白 20–80 字符（原文≤100）、单句、主要事实、能支撑 answer。
> - answer 同时使用两篇承重事实，不只是复述前提。
> - schema 7 键、pid 精确、数组完整、布尔值类型正确。
> 
> 下面是本批源文本：
> 
> ===== RP53 =====
> [文本1]
> LRanker: Scaling LLM Ranking to Millions of Candidates with Test-Time Scaling
> 
> Large language models (LLMs) offer strong semantic representations for ranking, but processing candidate texts within limited contexts and repeatedly invoking an LLM for candidate-level comparisons can be costly when candidate pools contain millions of items. We propose LRanker, a framework for scaling LLM ranking to millions of candidates with test-time scaling. The framework combines two complementary components. A candidate aggregation encoder summarizes offline candidate embeddings using K-means clustering and conditions the LLM on compact global candidate information; ranking then uses inner-product scores with cached candidate embeddings. A graph-based test-time scaling mechanism allocates additional inference computation to partition-conditioned query embeddings and ensembles their ranking scores. This separates the ability to score large candidate pools from the use of additional test-time computation to improve ranking quality. We evaluate LRanker on seven tasks across three scenarios in RBench, including a recommendation task with more than 6.8M candidates. Against the strongest baseline reported for each task, the relative MRR improvements in RBench-Large are 27.5%, 3.9%, 0.9%, and 8.9% on Rec-Movie, Rec-Toy, MS MARCO, and ESCI, respectively. On RBench-Small, the reported task scores improve by 26.7% on Rec-Music and 6.1% on Routing-Balance; on the 6.8M-candidate Rec-Clothing task, the improvement over Tiger is 27.0%. Ablations support the complementary contributions of candidate aggregation and test-time ensembling. These results demonstrate a practical approach to million-scale LLM ranking, with test-time computation providing an additional means of improving ranking effectiveness.
> [文本2]
> DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation
> 
> A detail that varies little across product descriptions can determine what a user chooses next. Sequential recommenders that compress text embeddings before learning from behavior risk losing such details, especially for rare items with few interactions. We introduce DualSpec, which learns directed item relations before compression. A linear teacher uses the same coefficients to predict the next item and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, the remaining components alone outperform the leading 128 on rare targets. Across three Amazon categories, combining student and teacher scores improves NDCG@10 by 71.6% to 89.5% over the strongest baseline in each category. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets. This explains why the student achieves the highest NDCG while the combined model achieves the highest recall. Code is available at this https URL.
> 
> ===== RP54 =====
> [文本1]
> RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation
> 
> While Retrieval-Augmented Generation (RAG) has exhibited promise in utilizing external knowledge, its generation process heavily depends on the quality and accuracy of the retrieved context. Large language models (LLMs) struggle to evaluate the correctness of non-parametric knowledge retrieved externally when it differs from internal memorization, leading to knowledge conflicts during response generation. To this end, we introduce the Retrieval Preference Optimization (RPO), a lightweight and effective alignment method to adaptively leverage multi-source knowledge based on retrieval relevance. An implicit representation of retrieval relevance is derived and incorporated into the reward model to integrate retrieval evaluation and response generation into a single model, solving the problem that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness of retrieval relevance in training, overcoming mathematical obstacles. Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component, exhibiting its robust generalization.
> [文本2]
> FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation
> 
> Large language models (LLMs) augmented with retrieval systems have demonstrated significant potential in handling knowledge-intensive tasks. However, these models often struggle with unfaithfulness issues, generating outputs that either ignore the retrieved context or inconsistently blend it with the LLM`s parametric knowledge. This issue is particularly severe in cases of knowledge conflict, where the retrieved context conflicts with the model`s parametric knowledge. While existing faithful RAG approaches enforce strict context adherence through well-designed prompts or modified decoding strategies, our analysis reveals a critical limitation: they achieve faithfulness by forcibly suppressing the model`s parametric knowledge, which undermines the model`s internal knowledge structure and increases the risk of misinterpreting the context. To this end, this paper proposes FaithfulRAG, a novel framework that resolves knowledge conflicts by explicitly modeling discrepancies between the model`s parametric knowledge and retrieved context. Specifically, FaithfulRAG identifies conflicting knowledge at the fact level and designs a self-thinking process, allowing LLMs to reason about and integrate conflicting facts before generating responses. Extensive experiments demonstrate that our method outperforms state-of-the-art methods. The code is available at this https URL
> 
> ===== RP55 =====
> [文本1]
> Chain-of-Thought Tokens are Computer Program Variables
> 
> Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve complex reasoning tasks. However, the inner mechanism of CoT still remains largely unclear. In this paper, we empirically study the role of CoT tokens in LLMs on two compositional tasks: multi-digit multiplication and dynamic programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in computer programs but with potential drawbacks like unintended shortcuts and computational complexity limits between tokens. The code and data are available at this https URL.
> [文本2]
> Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics
> 
> Recent advances in chain-of-thought (CoT) prompting have enabled large language models (LLMs) to perform multi-step reasoning. However, the explainability of such reasoning remains limited, with prior work primarily focusing on local token-level attribution, such that the high-level semantic roles of reasoning steps and their transitions remain underexplored. In this paper, we introduce a state-aware transition framework that abstracts CoT trajectories into structured latent dynamics. Specifically, to capture the evolving semantics of CoT reasoning, each reasoning step is represented via spectral analysis of token-level embeddings and clustered into semantically coherent latent states. To characterize the global structure of reasoning, we model their progression as a Markov chain, yielding a structured and interpretable view of the reasoning process. This abstraction supports a range of analyses, including semantic role identification, temporal pattern visualization, and consistency evaluation.
> 
> ===== RP56 =====
> [文本1]
> AIR-Bench: Automated Heterogeneous Information Retrieval Benchmark
> 
> Evaluation plays a crucial role in the advancement of information retrieval (IR) models. However, current benchmarks, which are based on predefined domains and human-labeled data, face limitations in addressing evaluation needs for emerging domains both cost-effectively and efficiently. To address this challenge, we propose the Automated Heterogeneous Information Retrieval Benchmark (AIR-Bench). AIR-Bench is distinguished by three key features: 1) Automated. The testing data in AIR-Bench is automatically generated by large language models (LLMs) without human intervention. 2) Heterogeneous. The testing data in AIR-Bench is generated with respect to diverse tasks, domains and languages. 3) Dynamic. The domains and languages covered by AIR-Bench are constantly augmented to provide an increasingly comprehensive evaluation benchmark for community developers. We develop a reliable and robust data generation pipeline to automatically create diverse and high-quality evaluation datasets based on real-world corpora. Our findings demonstrate that the generated testing data in AIR-Bench aligns well with human-labeled testing data, making AIR-Bench a dependable benchmark for evaluating IR models. The resources in AIR-Bench are publicly available at this https URL.
> [文本2]
> MultiConIR: Towards multi-condition Information Retrieval
> 
> In this paper, we introduce MultiConIR, the first benchmark designed to evaluate retrieval models in multi-condition scenarios. Unlike existing datasets that primarily focus on single-condition queries from search engines, MultiConIR captures real-world complexity by incorporating five diverse domains: books, movies, people, medical cases, and legal documents. We propose three tasks to systematically assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking, and query format sensitivity. Our findings reveal that existing retrieval and reranking models struggle with multi-condition retrieval, with rerankers suffering severe performance degradation as query complexity increases. We further investigate the performance gap between retrieval and reranking models, exploring potential reasons for these discrepancies, and analysis the impact of different pooling strategies on condition placement sensitivity. Finally, we highlight the strengths of GritLM and Nv-Embed, which demonstrate enhanced adaptability to multi-condition queries, offering insights for future retrieval models. The code and datasets are available at this https URL.
> 
> ===== RP57 =====
> [文本1]
> Chain-of-Code Collapse: Reasoning Failures in LLMs via Adversarial Prompting in Code Generation
> 
> Large Language Models (LLMs) have achieved remarkable success in tasks requiring complex reasoning, such as code generation, mathematical problem solving, and algorithmic synthesis -- especially when aided by reasoning tokens and Chain-of-Thought prompting. Yet, a core question remains: do these models truly reason, or do they merely exploit shallow statistical patterns? In this paper, we introduce Chain-of-Code Collapse, where we systematically investigate the robustness of reasoning LLMs by introducing a suite of semantically faithful yet adversarially structured prompt perturbations. Our evaluation -- spanning 700 perturbed code generations derived from LeetCode-style problems -- applies transformations such as storytelling reframing, irrelevant constraint injection, example reordering, and numeric perturbation. We observe that while certain modifications severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by up to 35.3%, suggesting sensitivity not only to semantics but also to surface-level prompt dynamics. These findings expose the fragility and unpredictability of current reasoning systems, underscoring the need for more principles approaches to reasoning alignments and prompting robustness. We release our perturbation datasets and evaluation framework to promote further research in trustworthy and resilient LLM reasoning.
> [文本2]
> Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting
> 
> This is the second in a series of short reports that seek to help business, education, and policy leaders understand the technical details of working with AI through rigorous testing. In this report, we investigate Chain-of-Thought (CoT) prompting, a technique that encourages a large language model (LLM) to "think step by step" (Wei et al., 2022). CoT is a widely adopted method for improving reasoning tasks, however, our findings reveal a more nuanced picture of its effectiveness. We demonstrate two things:
> - The effectiveness of Chain-of-Thought prompting can vary greatly depending on the type of task and model. For non-reasoning models, CoT generally improves average performance by a small amount, particularly if the model does not inherently engage in step-by-step processing by default. However, CoT can introduce more variability in answers, sometimes triggering occasional errors in questions the model would otherwise get right. We also found that many recent models perform some form of CoT reasoning even if not asked; for these models, a request to perform CoT had little impact. Performing CoT generally requires far more tokens (increasing cost and time) than direct answers.
> - For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response.
> 
> ===== RP58 =====
> [文本1]
> Intuition-Guided Latent Reasoning for LLM-Based Recommendation
> 
> Large Language Models (LLMs) have demonstrated impressive reasoning capabilities in complex problem-solving tasks, motivating their use for preference reasoning in recommender systems. Latent reasoning, which operates in continuous hidden spaces rather than discrete tokens, has recently emerged as a promising paradigm for LLM-based recommendation. However, existing methods often start from unconstrained reasoning points, where hidden representations are misaligned with target item embeddings, leading to suboptimal reasoning trajectories.
> Inspired by cognitive neuroscience, which suggests that human multi-step reasoning is guided by intuition as a latent prior, we propose \emph{IntuRec}, a two-stage framework that anchors latent reasoning with \emph{recommendation intuition}. In the extraction stage, the LLM-based recommender generates a top- candidate set based on users' histories as the source of intuition. In the injection stage, the candidate set is transformed into a preference-aligned intuition embedding using self- and cross-attention mechanisms, which initializes the reasoning start point and guides subsequent latent reasoning. By providing a semantically grounded starting point, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec consistently outperforms state-of-the-art baselines. We release our code at this https URL.
> [文本2]
> Say What You Want, Skip What You Don't: Steering Generative Recommenders via Decoupled Reading and Descendant Look-Ahead
> 
> Generative recommenders decode items as semantic IDs (SIDs) from interaction history, yet users often express immediate preferences in natural language, including negations and mixed requests like "something lighthearted, no politics." Fine-tuning the recommender on such requests causes request misreading: in diagnostic probes, polarity accuracy on held-out negation idioms falls from 67.6% to 40.0%, and single-polarity controllers cannot express mixed constraints. We propose ReqSteer, which keeps the recommender frozen and delegates parsing to a Compositional Request Reader scoring attributes and constraint count via textual entailment. Because SIDs form a finite catalog trie, Cumulative Descendant Look-Ahead aggregates over real descendant items so compliant candidates survive early beam pruning, while Co-Visitation History Support addresses user-agnostic tie-breaking. Under cross-annotation and dual-threshold evaluation on MIND, Beauty, and ML-25M, ReqSteer attains the highest positive satisfaction among frozen-backbone controllers in all three domains, outperforms a backbone-retrained controller sharing the same Reader on every ML-25M request metric and every Beauty ranking metric, improves joint satisfaction across all six MIND dual-condition groups, and transfers across five backbones and two domains without retraining.
> 
> ===== RP59 =====
> [文本1]
> Optimistic Exploration for Risk-Averse Constrained Reinforcement Learning
> 
> Risk-averse Constrained Reinforcement Learning (RaCRL) aims to learn policies that minimise the likelihood of rare and catastrophic constraint violations caused by an environment's inherent randomness. In general, risk-aversion leads to conservative exploration of the environment which typically results in converging to sub-optimal policies that fail to adequately maximise reward or, in some cases, fail to achieve the goal. In this paper, we propose an exploration-based approach for RaCRL called Optimistic Risk-averse Actor Critic (ORAC), which constructs an exploratory policy by maximising a local upper confidence bound of the state-action reward value function whilst minimising a local lower confidence bound of the risk-averse state-action cost value function. Specifically, at each step, the weighting assigned to the cost value is increased or decreased if it exceeds or falls below the safety constraint value. This way the policy is encouraged to explore uncertain regions of the environment to discover high reward states whilst still satisfying the safety constraints. Our experimental results demonstrate that the ORAC approach prevents convergence to sub-optimal policies and improves significantly the reward-cost trade-off in various continuous control tasks such as Safety-Gymnasium and a complex building energy management environment CityLearn.
> [文本2]
> Rectified Robust Policy Optimization for Model-Uncertain Constrained Reinforcement Learning without Strong Duality
> 
> The goal of robust constrained reinforcement learning (RL) is to optimize an agent's performance under the worst-case model uncertainty while satisfying safety or resource constraints. In this paper, we demonstrate that strong duality does not generally hold in robust constrained RL, indicating that traditional primal-dual methods may fail to find optimal feasible policies. To overcome this limitation, we propose a novel primal-only algorithm called Rectified Robust Policy Optimization (RRPO), which operates directly on the primal problem without relying on dual formulations. We provide theoretical convergence guarantees under mild regularity assumptions, showing convergence to an approximately optimal feasible policy with iteration complexity matching the best-known lower bound when the uncertainty set diameter is controlled in a specific level. Empirical results in a grid-world environment validate the effectiveness of our approach, demonstrating that RRPO achieves robust and safe performance under model uncertainties while the non-robust method can violate the worst-case safety constraints.
> 
> ===== RP60 =====
> [文本1]
> Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment
> 
> Large Language Models (LLMs) have achieved remarkable success recently, displaying exceptional capabilities in creating understandable and organized text. These LLMs have been utilized in diverse fields, such as clinical research, where domain-specific models like Med-Palm have achieved human-level performance. Recently, researchers have employed advanced prompt engineering to enhance the general reasoning ability of LLMs. Despite the remarkable success of zero-shot Chain-of-Thoughts (CoT) in solving general reasoning tasks, the potential of these methods still remains paid limited attention in the financial reasoning this http URL address this issue, we explore multiple prompt strategies and incorporated semantic news information to improve LLMs' performance on financial reasoning this http URL the best of our knowledge, we are the first to explore this important issue by applying ChatGPT to the gold this http URL this work, our aim is to investigate the financial reasoning capabilities of LLMs and their capacity to generate logical and persuasive investment opinions. We will use ChatGPT, one of the most powerful LLMs recently, and prompt engineering to achieve this goal. Our research will focus on understanding the ability of LLMs in sophisticated analysis and reasoning within the context of investment decision-making. Our study finds that ChatGPT with CoT prompt can provide more explainable predictions and overcome behavioral biases, which is crucial in finance-related tasks and can achieve higher investment returns.
> [文本2]
> A Financial Brain Scan of the LLM
> 
> Emerging techniques in computer science make it possible to "brain scan" large language models (LLMs), identify the plain-English concepts that guide their reasoning, and steer them while holding other factors constant. We show that this approach can map LLM-generated economic forecasts to concepts such as sentiment, technical analysis, and timing, and compute their relative importance without reducing performance. We also show that models can be steered to be more or less risk-averse, optimistic, or pessimistic, which allows researchers to correct or simulate biases. The method is transparent, lightweight, and replicable for empirical research in the social sciences.

---

## 顾问答复

```json
[
  {
    "pid": "RP53",
    "usable": true,
    "query": "这两种排序方法在生成最终排序分数时分别把与输入相关的计算放在哪一环节？",
    "answer": "前者用候选聚合编码器压缩全局候选信息并以缓存嵌入内积排序，同时把额外推理放在测试时扩展环节，对分区条件化的查询嵌入集成排序分数；后者先由线性教师给出位置固定的分数，再蒸馏到能依据上下文学习物品影响变化的神经学生，并可组合师生分数进行排序。",
    "quote1": "partition-conditioned query embeddings and ensembles their ranking scores",
    "quote2": "learns from observed choices how the influence of an item varies with its context",
    "note": ""
  },
  {
    "pid": "RP54",
    "usable": true,
    "query": "两种方法在应对检索知识与参数知识冲突时的机制有何不同？",
    "answer": "一种方法将检索相关性的隐式表示纳入奖励模型，把检索评估与响应生成合入单一模型，从而按检索相关性自适应利用多源知识；另一种方法在事实层面识别冲突，并让模型在生成前推理和整合冲突事实，而不是压制参数知识。",
    "quote1": "integrate retrieval evaluation and response generation into a single model",
    "quote2": "identifies conflicting knowledge at the fact level and designs a self-thinking process",
    "note": ""
  },
  {
    "pid": "RP55",
    "usable": true,
    "query": "这两种思维链研究对内部推理过程的刻画方式有何不同？",
    "answer": "一种研究通过保留保存中间结果的词元并随机干预其数值，观察到后续推理与最终答案随之改变，从而把 CoT 词元类比为程序变量来揭示局部依赖；另一种研究用词元嵌入的谱分析聚类出语义潜状态，并将步骤进展建模为马尔可夫链以刻画全局转移结构。",
    "quote1": "subsequent CoT tokens and the final answer would change correspondingly",
    "quote2": "model their progression as a Markov chain, yielding a structured and interpretable view",
    "note": ""
  },
  {
    "pid": "RP56",
    "usable": true,
    "query": "这两套信息检索评测基准各自侧重考察哪类模型能力？",
    "answer": "一套基准由大模型自动生成覆盖多任务、多领域和多语言的数据并持续扩充，用于跨域通用检索模型评估；另一套聚焦多条件检索，系统考察检索与重排模型的多条件鲁棒性、相关性单调排序和查询格式敏感性。",
    "quote1": "automatically generated by large language models (LLMs) without human intervention",
    "quote2": "multi-condition robustness, monotonic relevance ranking, and query format sensitivity",
    "note": ""
  },
  {
    "pid": "RP57",
    "usable": true,
    "query": "这两项研究在考察提示变化如何影响推理表现时分别关注哪些因素？",
    "answer": "一项研究在代码生成任务中对提示做保持语义但改变结构的扰动，包括故事化改写、无关约束、样例重排和数值扰动，发现表现既有大幅下降也有提升；另一项研究则比较任务类型和模型类型，指出 CoT 提示的效果差异很大，对非推理模型提升有限且增加答案波动，对显式推理模型往往只有边际收益却要花更多词元和时间。",
    "quote1": "others surprisingly improve model accuracy by up to 35.3%",
    "quote2": "The effectiveness of Chain-of-Thought prompting can vary greatly",
    "note": ""
  },
  {
    "pid": "RP58",
    "usable": true,
    "query": "这两种推荐方法分别利用用户的哪类信息来引导推荐过程？",
    "answer": "一种方法从用户历史生成候选集合并在注入阶段把它转成偏好对齐的直觉嵌入，以初始化并引导潜空间推理；另一种方法在冻结推荐器的情况下用组合式请求读取器解析用户的自然语言偏好属性与约束数量，再借候选树前瞻让满足约束的条目保留下来。",
    "quote1": "based on users' histories as the source of intuition",
    "quote2": "scoring attributes and constraint count via textual entailment",
    "note": ""
  },
  {
    "pid": "RP59",
    "usable": true,
    "query": "这两种约束强化学习方法在兼顾奖励与安全约束时分别采用怎样的优化途径？",
    "answer": "一种方法构造乐观探索策略，最大化状态动作奖励值的局部上置信界并最小化风险成本值的局部下置信界，还依据成本是否越过安全约束调整权重，以探索高回报区域；另一种方法指出强对偶并非普遍成立，因而直接在不依赖对偶形式的主问题上做鲁棒策略优化并给出收敛保证。",
    "quote1": "lower confidence bound of the risk-averse state-action cost value function",
    "quote2": "operates directly on the primal problem without relying on dual formulations",
    "note": ""
  },
  {
    "pid": "RP60",
    "usable": true,
    "query": "两类金融推理方法分别借助什么机制来引导模型的金融判断？",
    "answer": "一类方法通过提示策略并融入语义新闻信息，使 ChatGPT 在推理中给出更可解释的预测并克服行为偏差；另一类方法把经济预测映射到情绪、技术分析和时机等概念并比较重要性，还能在保持整体表现的同时调节模型的风险厌恶、乐观或悲观倾向，以纠正或模拟偏差。",
    "quote1": "provide more explainable predictions and overcome behavioral biases",
    "quote2": "models can be steered to be more or less risk-averse, optimistic, or pessimistic",
    "note": ""
  }
]
```
