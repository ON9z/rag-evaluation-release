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
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R31Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R31C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R31Cxxx`，不得输出 B001、AR001 或编号。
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
> ===== P2R31C006 =====
> [文本1]
> Adaptive Calibration for Reliable Recommendations
> 
> Modern recommender systems are typically trained offline and deployed with parameters held fixed between periodic refreshes, yet user behavior can evolve substantially during deployment. This can cause ranking utility to degrade over time and makes it difficult to provide formal guarantees about recommendation quality. We propose CARE, an adaptive calibration framework that wraps an arbitrary backbone recommender and outputs variable-size recommendation sets with finite-sample performance guarantees over interaction streams. CARE combines (i) a loss-based monitoring module that localizes behavioral changes and triggers threshold recalibration, and (ii) an online aggregation rule that promotes compact recommendation sets by dynamically reweighting candidate set predictors. We provide theoretical results establishing finite-sample guarantees for utility-based risk control and bounds on the expected set size relative to the best constituent predictor. Experiments across multiple datasets and backbone models demonstrate that CARE improves robustness and maintains compact recommendation sets while preserving the desired statistical guarantees.
> [文本2]
> When Combining Sources Improves Estimation but Hurts Retrieval
> 
> Combining a few relevant examples with an independent source can improve our estimate of what to look for yet leave us with fewer relevant results. We study few-shot retrieval in a high-dimensional Gaussian model. In the large-pool limit, we show when competition from irrelevant records creates two thresholds in the fraction returned. Below the first, the examples alone maximize precision, while the weight best for estimation helps only above the second. In between, that weight hurts retrieval, yet a smaller one beats both inputs. The precision-optimal source weight never decreases as the list grows. We observe estimation gains carrying over to image retrieval and trace precision losses to competition in text and EEG retrieval. In EEG-based image retrieval, adding a detector trained on two categories to 16 examples from one improves estimation. All 28 held-out participants show the predicted reversal relative to the examples alone. Mean precision falls 6.8 percentage points in the top five and rises 5.0 in the top fifty. Removing the competing category turns the loss into a gain. Removing as many background images does not.
> 
> ===== P2R31C003 =====
> [文本1]
> Human, AI, or Both? Visual Vocabulary and Mental Models of Content Origin
> 
> With the rising prominence of AI generated content present on online information ecosystems, labeling content origin and provenance have been increasing crucial. Yet existing disclosure mechanisms including, AI label, indicators, provenance systems largely begin with designer-defined communication model, leaving unclear whether their visual vocabulary aligns with users mental models. We investigated visual vocabulary through four co-design workshops with 28 participants, who produced 420 icon sketches representing human-created, human-AI-generated, and AI-generated content. Our work synthesized participants icon sketches and visual metaphors with their sense-making of content origin and reasoning behind its visual representation. We identified visual convergence and semantic contestation as complementary criteria for evaluating candidate visual presentation of content. Our results provide a starting point for the creation of visual indicators for origin that build on shared visual associations while identifying promising candidates for standardization.
> [文本2]
> Crumble: Large-Scale Pretraining for Human-Object Interaction Reconstruction
> 
> Images of people interacting with objects are abundant, yet their 3D annotations are scarce and mostly limited to lab captures. Existing approaches to 3D human-object interaction reconstruction either train on these constrained datasets and fail to generalize, or rely on foundation models for initialization followed by typically costly per-image optimization. Our key idea is to trade clean labels and test-time optimization for large-scale noisy supervision. We automatically annotate 1.45M diverse in-the-wild interactions with off-the-shelf foundation models that reconstruct humans and objects independently, and align them through monocular depth estimates. Individually, these labels can be noisy; at scale, they enable training our model "Crumble", which jointly predicts whole-body human and object poses, along with an interaction distance field, from a single image. On the challenging Open3DHOI in-the-wild benchmark, it outperforms all optimization-based and initialization-free learning-based methods without any initialization or test-time optimization. We also show successful transfer results on the standard in-lab BEHAVE benchmark. Beyond reconstruction, probing Crumble's frozen features sets a new state of the art for dense 3D human contact estimation on the DAMON and 3DIR benchmarks, surpassing all specialized methods. Our data, code, and models will be publicly released on the project page: https://crumble.abenetatos.com.
> 
> ===== P2R31C012 =====
> [文本1]
> Don't Wear Too Many Hats: Capability Modularization for Multi-Document Analytical Question Answering
> 
> Multi-document analytical question answering (MDocAQA) requires coordination among different information processing capabilities over evidence distributed across files. In existing methods, individual agent typically needs to perform operations across multiple capabilities. Since single agent often struggles to sustain effective reasoning and reflection throughout long-horizon workflows that require coordinating diverse capabilities, its performance tends to be poor. To address this issue, we propose an MDocAQA framework called Sensemaker. Inspired by the model of expert sensemaking, which represents information analysis as an iterative process containing distinct information processing activities, Sensemaker organizes MDocAQA into three layers (i.e., task layer, capability layer, and tool layer) and explicitly defines five modules responsible for different information processing capabilities in the capability layer. During task execution, the task-layer agent dynamically coordinates these modules, each instantiated as a specialized agent equipped with dedicated tools. This explicit capability modularization reduces the workload on individual agent and makes its intermediate states easier to inspect. Extensive experimental results on various benchmarks show that Sensemaker outperforms representative MDocAQA methods, with up to a 29.71% relative improvement in average answer score over the strongest baseline method.
> [文本2]
> Emergent Computational Compatibility between Large Language Models
> 
> Plato's Key demonstrates that factual representations can transfer between independently trained large language models (LLMs) through one scaled rotation, and TransLatent shows that grafted models retain predictive capabilities. While these establish representational compatibility, they don't show computational compatibility, because successful predictions alone are blind to each model's contribution. Even under poor transfer or nearly incompatible preprocessing, simple predictions can succeed if a donor precomputes the answer before handoff or a recipient scavenges clues from the donor embeddings. Proving computational compatibility therefore requires showing that both LLMs contribute significantly, rather than one dominant model masking a weak transfer. We test this by grafting LLMs with a frozen affine transformation on unseen problems neither can solve alone. Across 20 pairings of 5 model families, we taught donors a number code via state matching (0.21% with output-only training) and recipients invented math operators. Together, they averaged 49.5% on unseen two-step problems, showing that both contributed distinct, task-essential computations in one forward pass. This result shows that the donor contributed meaningful preprocessing before the handoff, and the recipient interpreted enough of it to continue the problem midway and add its own contribution. Relaxing Plato's Key's scaled rotation (12.6%) to a full affine map fitted by weighted ridge regression (49.5%) sharply improved accuracy, showing that whole-prompt transfer benefits from greater alignment flexibility. Moreover, explicit state supervision proved unnecessary: training donors purely on prediction error through frozen partners with conflicting operator rules still achieved compatibility. This shows that independently trained LLMs can develop compatible computational structures.
> 
> ===== P2R31C009 =====
> [文本1]
> Auditing Prosodic Faithfulness in Audio-LLM Speech Emotion Explanations
> 
> Audio Large Language Models (Audio-LLMs) increasingly explain their speech-emotion predictions by citing vocal delivery such as tone or pitch. A fluent prosodic rationale, however, does not guarantee that prosody drove the prediction. We find that, in the models we audit, hearing emotional delivery, responding when its pitch and energy are flattened, and reporting it are different things. Our matched audit compares text-only input, original audio, prosody-preserving resynthesis, and pitch- and energy-flattened resynthesis, with controls for resynthesis artifacts and label order. First, apparent reliance depends on these controls. Without them, all five main-audit models measured on CREMA-D appear to rely on pitch and energy. With them, only Kimi-Audio shows a reliable effect on both IEMOCAP and CREMA-D. Second, recognizing emotion in the voice does not imply responding to its pitch and energy. The Qwen models reach 0.78-0.92 same-text accuracy on RAVDESS yet barely respond to flattening. Third, explanations and measured sensitivity diverge in both directions. On 32-47% of utterances, the Qwen models cite vocal delivery where flattening barely changes their answer, while Kimi-Audio responds to flattening yet cites the voice in 3% of its explanations. Qwen2-Audio even cites intonation for audio whose pitch is flat. Across models, including three newer ones, citing the voice does not track the effect of flattening. These findings concern sensitivity to a pitch-and-energy intervention, not every prosodic cue. Explanations are claims to verify against matched interventions, not a record of the cues a model used.
> [文本2]
> Improving Audio Grounding in Referring Audio-Visual Segmentation via Counterfactual Audio-Text Intervention
> 
> Referring Audio-Visual Segmentation (Ref-AVS) aims to segment object described by natural-language expressions in audio-visual scenes. A central challenge is audio grounding: even when expressions require acoustic evidence (e.g., the loudest sounding object), models may ignore audio by simply exploiting spurious visual-text correlations. To mitigate shortcut learning in Ref-AVS, we propose CATI, a data-centric counterfactual augmentation pipeline that re-pairs acoustic states with matched expressions via Counterfactual Audio-Text Intervention with three functional stages: isolating sound sources, intervening on acoustic attributes (e.g., volume), and recombining them with matched expressions to form counterfactual training samples. This process is designed to reduce reliance on spurious visual-text shortcuts by generating intervention-inspired training samples. To learn from the intervened data without sacrificing performance on standard tasks, we propose MISA, an audio-video MLLM-based segmentation framework. MISA aligns acoustic representations with language instructions, ensuring sensitivity to subtle acoustic cues in counterfactual scenarios while preserving robust multimodal behavior. To diagnose modality reliance, we introduce C-Ref-AVSBench, which splits test expressions into Audio-Centric, AV-Grounded, and Visual-Centric subsets. Experiments show that CATI and MISA consistently improve Audio-Centric performance, indicating more reliable use of the audio modality. Because a counterfactual pair requires several concurrent separable sources, the gains concentrate in the categories where such scenes are common, without degrading the other subsets. Project page: https://kyoyachuan.github.io/CATI/.

---

## 顾问答复

```json
[
  {
    "pid": "P2R31C006",
    "usable": true,
    "query": "CARE的自适应校准与高维高斯少样本检索中的信源权重选择在返回结果的取舍上有何不同？",
    "answer": "CARE通过损失监测触发重校准，并在线重加权候选集预测器，在提供有限样本效用风险保证的同时追求紧凑推荐集；高维高斯少样本检索则显示，信源权重可能在估计上最优却损害检索精度，且随返回列表长度与竞争阈值而变，处于两个阈值之间时较小的权重反而优于两个输入。因此 CARE 侧重在风险保证下控制推荐集紧凑度，而少样本检索需在估计收益与竞争造成的检索精度损失之间取舍。",
    "quote1": "promotes compact recommendation sets by dynamically reweighting candidate set predictors",
    "quote2": "In between, that weight hurts retrieval, yet a smaller one beats both inputs.",
    "note": ""
  },
  {
    "pid": "P2R31C003",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别研究内容来源视觉标识与3D人-物交互重建，缺少共同比较维度或互补关系"
  },
  {
    "pid": "P2R31C012",
    "usable": true,
    "query": "Sensemaker的层级能力模块化与经冻结仿射变换嫁接的LLM供体和受体在任务分工结构上有什么不同？",
    "answer": "Sensemaker把MDocAQA分为任务层、能力层和工具层，由任务层智能体动态协调五个能力模块，每个模块实例化为配备专用工具的专门智能体；经冻结仿射变换嫁接的LLM则让供体先完成有意义的预处理，由受体接续问题并加入自身贡献，二者在单次前向中承担不同且任务必需的计算。前者体现为显式、可检查的层级化模块协调，后者体现为供体与受体在融合模型内部的计算接续。",
    "quote1": "the task-layer agent dynamically coordinates these modules",
    "quote2": "both contributed distinct, task-essential computations in one forward pass",
    "note": ""
  },
  {
    "pid": "P2R31C009",
    "usable": true,
    "query": "Audio-LLM的匹配重合成审计与Ref-AVS中的CATI反事实增强在诊断声学模态依赖的实验设计上有何不同？",
    "answer": "匹配重合成审计并列比较纯文本、原始音频、保留韵律的重合成和压平音高与能量的重合成，并控制重合成伪影和标签顺序，以区分模型的口头解释与对声学干预的敏感性；CATI则隔离声源、干预音量等声学属性，再与匹配表达重组为反事实训练样本，配合MISA对齐声学表征与语言指令，并用C-Ref-AVSBench的Audio-Centric等子集诊断模态依赖。因此前者侧重以匹配干预核验解释，后者侧重以反事实数据和分项基准减少视觉—文本捷径。",
    "quote1": "prosody-preserving resynthesis, and pitch- and energy-flattened resynthesis",
    "quote2": "isolating sound sources, intervening on acoustic attributes (e.g., volume)",
    "note": ""
  }
]
```
