# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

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
> 7) 自包含：问句不出现任何来源标签或元话语；**不得使用“这/该/上述/前述 + 两种/两类/两项/两套/两篇”等依赖上下文的指代**；必须从摘要点名具体的方法/模型/数据集/机制/对象名称（可用摘要中出现的简称）；若无法点名，必须 usable=false。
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
> 5b) 问句只能依赖“这两种/该两类”等上下文指代才能说清，无法点名摘要中的具体对象名称。
> 6) 两篇是同一文档，或文本不完整到无法出题。
> 7) 任何一条硬规则你无法同时满足。
> usable=false 时：query、answer、quote1、quote2 必须为空字符串，note 写明原因（<=60 汉字）。usable=false 是合法结果，不是失败；但不得用 false 逃避本可自然出题的条目。
> 
> 【七、输出 schema 与 pid（严格）】
> 1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、解释、标题或第二个代码块。
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R35Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R35C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R35Cxxx`，不得输出 B001、AR001 或编号。
> 5) usable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
> 6) usable=true 时：query/answer/quote1/quote2 必须为非空字符串，note 必须为空字符串；usable=false 时：四个字段为空字符串，note 为非空字符串。
> 7) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 markdown 表格。
> 
> 【八、输出前自检（任何一项不过就改或 usable=false）】
> - 恰好一个问号且在句末；无内部问号/句号/感叹号/分号/换行。
> - 无并列连接词拼接两个疑问；无编号/列表/两段式。
> - 无来源标签、无元话语；无“这/该+两种/两类/两项/两套/两篇”等上下文指代，具体对象/方法名已在问句中点名。
> - 问句不含 quote 原文/翻译/改写/压缩/结果数字；无“既然/在……背景下”式伪连接。
> - 单文本消融：text1-only 与 text2-only 都不能完整回答。
> - quote1/quote2 逐字、去空白 20–80 字符（原文≤100）、单句、主要事实、能支撑 answer。
> - answer 同时使用两篇承重事实，不只是复述前提。
> - schema 7 键、pid 精确、数组完整、布尔值类型正确。
> 
> 下面是本批源文本：
> 
> ===== P2R35C010 =====
> [文本1]
> Deep Learning: A Case-Based Handbook
> 
> This case-based handbook teaches deep learning problem-first, from a single training loop to agents, foundation models, and edge deployment. It spans thirteen parts and 159 chapters across two volumes. Volume I is the core path to building, training, and evaluating models: tensors, backbones, optimization, the training loop, losses, gradients, and supervision. Volume II groups advanced material by goal -- representation, metric, graph, and multimodal learning; generative, physical, and probabilistic models; efficient adaptation, compression, and serving; reinforcement learning, alignment, and foundation models; interpretability, robustness, and security; cloud-edge and federated deployment; causality, evaluation, and transfer; capstone cases; ethics and governance; and autonomous agents and self-improvement. Each chapter follows one shape: an opening scene, a one-sentence statement of the problem, why the method exists, how it works as mathematics plus minimal runnable PyTorch, explicit conditions under which it fails, a comparison table, and exercises. The thread running through all of it is three questions -- why does this mechanism exist, what does it assume, and when does it fail? -- so the reader can diagnose a broken run and know what to try next. A marked minimum core of about twenty chapters carries first-time readers to two complete training cases; the rest serves as reference.
> [文本2]
> A Physiology-Aware Hierarchical Foundation Model for Long-Context Waveform Representation Learning
> 
> Photoplethysmography (PPG) contains information at multiple timescales, from morphology within a cardiac cycle to changes across beats, minutes, and hours. Most existing PPG foundation models, however, divide signals into fixed-length patches and encode short windows of seconds to minutes independently. Consequently, their representation units may cut across meaningful cardiac structures, and their encoders cannot carry information from one window to the next. We introduce Physio-HNet, a causal hierarchical encoder that addresses both limitations and extends the context of PPG representation learning from seconds to hours. Waveform landmarks and cardiac-cycle structure guide variable-length sub-beat and beat-level chunking, replacing fixed-length patches with physiologically informed units. Hierarchical compression yields one embedding per cardiac cycle, and recurrent state carries these embeddings through hours of recording. Following self-supervised pretraining, continued pretraining uses routinely measured vital signs to supervise the representation at successive measurement times along each recording. We then discard the layers and heads added for this stage and evaluate the frozen encoder on two external clinical cohorts. With 1.2 million parameters, the self-supervised encoder achieves performance comparable to AnyPPG, the strongest existing PPG foundation model, and better than the others, including in forecasting intraoperative hypotension. Continued pretraining further improves blood-pressure estimation across two cohorts and two probing protocols, and the encoder remains level with or above AnyPPG when AnyPPG receives the same continued pretraining. With these layers and heads kept, increasing available context to two hours improves estimation for most targets. Cardiac-cycle chunking improves several clinical estimates over fixed-stride chunking.
> 
> ===== P2R35C014 =====
> [文本1]
> Limited Benefits of Artificial Language Pre-pretraining in Low-Resource Settings: Evidence from 19 Languages
> 
> Pre-pretraining language models on artificial languages has recently emerged as a way to induce structural biases that facilitate the learning of natural language. This strategy would be most valuable for low-resource settings, yet existing evidence is limited to English and a small set of other languages, and relies on large compute and data budgets. In this study, we test whether pre-pretraining benefits hold for English and 18 other typologically diverse languages on small models and less data. We pre-pretrain on k-Shuffle Dyck, the formal language most often adopted in prior work, as well as on linguistically motivated alternatives, including artificial languages tailored to the word order of each target language. We evaluate each model in terms of validation loss and language-specific grammatical knowledge. Our results call into question the usefulness of pre-pretraining when data is scarce. Only with our largest model and dataset does pre-pretraining on k-Shuffle Dyck improve language modeling across all languages, and even then the gains do not carry over consistently to grammatical evaluation. Linguistically motivated pre-pretraining is even less reliable, with results varying across languages and seeds.
> [文本2]
> Exploring Shared Emotion Geometry and Cross-Lingual Control through Language Calibration
> 
> Does a multilingual language model hold one emotion space or one per language? Across 14 languages and 20 emotions the answer is both. Languages agree on how the emotions relate to one another, yet language identity explains most of the variance among emotion directions. Most of this language effect is a per-language offset, and removing it makes emotion the largest remaining factor in nine of ten models. Subtracting each language's mean, a known label-free mean-centering step that we call Language Calibration (LangCal), closes 23% to 37% of the cross-lingual probing gap in all ten models. Applied to the direction inventory, it raises the causal effect of steering with one English direction in all four models we steer, substantially in two, whereas rotating that direction into the target language's own frame raises their cosine to 0.97 and barely changes behavior. Cross-lingual emotional control therefore improves far more by removing what emotion directions share than by aligning them. Code and data are available at https://github.com/ntunlplab/emotion-langcal.
> 
> ===== P2R35C007 =====
> [文本1]
> Retrieval-Augmented Modular Prompt Tuning for Low-Resource Data-to-Text Generation
> 
> Data-to-text (D2T) generation describes the task of verbalizing data, often given as attribute-value pairs. While this task is relevant for many different data domains beyond the traditionally well-explored tasks of weather forecasting, restaurant recommendations, and sports reporting, a major challenge to the applicability of data-to-text generation methods is typically data sparsity. For many applications, there is extremely little training data in terms of attribute-value inputs and target language outputs available for training a model. Given the sparse data setting, recently developed prompting methods seem most suitable for addressing D2T tasks since they do not require substantial amounts of training data, unlike finetuning approaches. However, prompt-based approaches are also challenging, as a) the design and search of prompts are non-trivial; and b) hallucination problems may occur because of the strong inductive bias of these models. In this paper, we propose a retrieval-augmented modular prompt tuning () method, which constructs prompts that fit the input data closely, thereby bridging the domain gap between the large-scale language model and the structured input data. Experiments show that our method generates texts with few hallucinations and achieves state-of-the-art performance on a dataset for drone handover message generation.
> [文本2]
> FreqRoute: Frequency-Guided Low-Rank Adaptation for Fine-Grained Remote Sensing Vision-Language Understanding
> 
> Remote sensing visual question answering (VQA) requires models to integrate global structure and fine-grained visual evidence across spatial locations and scales according to the question. Models trained on general-purpose multimodal pretraining and instruction-tuning datasets commonly emphasize high-level semantics in natural images. When these models are adapted to remote sensing with standard LoRA, the shared, static low-rank updates do not explicitly distinguish modality-specific requirements or spatial variations in frequency content. Our analysis of a remote sensing VQA failure traces layerwise frequency responses and answer support and relates answer attention to spatial frequency responses. It shows similar frequency trajectories in Base and LoRA, together with incomplete target-region coverage. We present FreqRoute (Frequency-Guided Unified Routing for Low-Rank Adaptation), a parameter-efficient method for fine-grained remote sensing vision-language understanding. FreqRoute separates textual and visual adaptation within the decoder Q/K/V projections. For visual tokens, Haar wavelet decomposition constructs low- and high-frequency reconstructions alongside the original representation. Spatial, Low, and High experts process these complementary inputs. A token-wise router combines their updates according to local visual content, while image-conditioned layer scaling adjusts the fused visual residual across samples and decoder layers. A fixed total rank budget preserves parameter efficiency. Across Qwen3-VL-2B/4B/8B, FreqRoute improves VRSBench-VQA accuracy over the strongest compared parameter-efficient fine-tuning method by 2.65-2.85 points. Zero-shot evaluations on our newly constructed HF-RS-VQA and RSVQA-HR demonstrate cross-dataset generalization.
> 
> ===== P2R35C019 =====
> [文本1]
> GReCF: Generative Recommendation via Continuous-Space Collaborative Filtering
> 
> Generative recommendation aims to create and recommend novel items beyond fixed catalogs, addressing users' evolving or unrepresented preferences that existing catalogs cannot adequately capture. It is important to generate content aligned with users' historical preferences while reliably extrapolating beyond observed history. We formulate this task as collaborative preference-field completion in continuous item space, with user-based and item-based collaborative filtering providing two completion mechanisms. We instantiate this formulation in GReCF, our proposed reference-free generative recommender in the image modality. GReCF represents users with adaptive multi-interest themes, anchors each generation to one theme, and injects user and theme conditions into a pretrained diffusion model through residual preference attention. Shared training transfers evidence across users, while masked-interest training learns relations among co-occurring themes to support extrapolation beyond observed history. To support generative recommendation research, we construct CIGR, a synthetic dataset with one million positive interactions. We also introduce an extrapolation-focused evaluation protocol specifically for the generative recommendation task. Across three datasets, GReCF achieves competitive ranking, strong personalization, favorable image quality, high coverage, and reliable CF extrapolation with few unsupported generations. We further investigate the cold-start generation capability of GReCF and show that it preserves initial interests while enabling CF extrapolation.
> [文本2]
> Task-Driven Collaborative Inference for Remote Sensing Foundation Models in LEO Satellite Networks
> 
> Remote sensing foundation models offer new opportunities for intelligent Earth observation, yet their substantial computing and communication demands pose challenges to timely inference in low-Earth-orbit(LEO) satellite networks. In this article, we present a task-driven collaborative inference(TDCI) framework that exploits distributed computing resources across multiple satellites. By exploiting redundancy in intermediate representations, the framework adapts the degree of token merging to task-specific accuracy requirements, thereby reducing computational workloads and intermediate feature sizes. To leverage this flexibility, we further develop a distributed hierarchical reinforcement learning approach that jointly determines model partitioning and routing according to task-dependent resource demands and time-varying network conditions. A case study using SatMAE demonstrates that reducing the patch-token count by 50% incurs a classification accuracy loss of approximately one percentage point. At the highest evaluated task generation rate, the proposed approach improves task success rates by 9%-33% and reduces average inference latency by 22%-34% relative to three representative baselines. These results highlight the benefits of coordinating information reduction, model execution, and network resource allocation according to task requirements.

---

## 顾问答复

```json
[
  {"pid":"P2R35C010","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"深度学习教材概览与PPG基础模型研究仅领域宽泛相关，缺少共同可比较事实，无法构成单一问题"},
  {"pid":"P2R35C014","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"人工语言预预训练研究与多语言情感校准研究的问题、任务和评价维度不同，仅共享多语言主题"},
  {"pid":"P2R35C007","usable":true,"query":"Retrieval-augmented modular prompt tuning与FreqRoute在适配各自目标任务时发挥作用的位置有何不同？","answer":"Retrieval-augmented modular prompt tuning通过构造贴合输入数据的提示，弥合大语言模型与结构化输入之间的差距；FreqRoute则在解码器的Q/K/V投影中分离文本与视觉适配，并利用按局部视觉内容组合更新的词元路由器处理空间、低频和高频专家输入。因此前者作用于提示构造，后者作用于解码器内部适配。","quote1":"constructs prompts that fit the input data closely","quote2":"FreqRoute separates textual and visual adaptation within the decoder Q/K/V projections","note":""},
  {"pid":"P2R35C019","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"生成式推荐与低轨卫星协同推理的问题、对象和评价维度不同，仅协作一词表面重合"}
]
```
