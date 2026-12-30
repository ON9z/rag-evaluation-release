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
> ===== P2R31C010 =====
> [文本1]
> Agentic Glossing with Intuition and Lookup at the Field Matters 2027 Shared Task
> 
> To produce interlinear glossed text, a standard format in language documentation, linguists typically use both intuition for the language and lookups in existing documentation. Automatic glossing models, however, mostly rely on only one of these two sources of information. For the Field Matters 2027 shared task, we built an open-weight LLM agent that does both through tool use: it searches the training corpus with string matching and learned retrieval (lookup), and calls a fine-tuned sequence-to-sequence glosser (intuition). On the main track it reaches a test morpheme error rate of .201, third of twelve teams, and makes fewer errors than the sequence-to-sequence glosser alone on all five languages. For the other tracks, whose languages mostly lack training data, we use a single-prompt RAG system. Our analysis shows that corpus search mainly improves stem glosses while the fine-tuned sequence-to-sequence model improves grammatical labels. A linguist's analysis also shows that some gold glosses are themselves wrong or inconsistent, so a correct prediction can count as an error. Overall, our results suggest that glossing systems, like documentary linguists, benefit from combining intuition and lookup.
> [文本2]
> Reason, Complete, Verify: A Feedback-Driven Agent for One-to-Many Point Cloud Completion
> 
> A partial point cloud may admit several completions that differ in the shape of a missing part or even in object category. We present Reason, Complete, Verify (RCV), an agent that infers these alternatives from a single scan. For each hypothesis, RCV describes how the missing parts attach to the observed surface and synthesizes an image of the complete object. We fine-tune the sparse structure generator of TRELLIS.2 on point clouds, descriptions, and images. At each attachment site, the generator gives greater weight to the words describing the connection. The agent checks the same connection in the image and the mesh to decide whether to revise the hypothesis, edit the image, or adjust the 3D constraints. It retains verified candidates that differ in the missing region. On Redwood, RCV reduces mean Chamfer distance (CD) and approximate Earth Mover's distance (EMD) by 13.6% and 22.0% relative to SymmCompletion. On 120 ScanNet objects, it ranks first in mean unidirectional CD and second in mean unidirectional Hausdorff distance. On Omni-Comp, RCV achieves the lowest mean CD and EMD under all three missing patterns. Geometric revisions reduce mean CD for 28 of the 30 objects.
> 
> ===== P2R31C019 =====
> [文本1]
> Healing Without Forgetting: Uncovering and Mitigating Catastrophic Forgetting in Multilingual and Low Resource Medical Language Models
> 
> Multiple-choice question answering (MCQA) dominates the evaluation of medical Large Language Models (LLMs), yet general-purpose and medically adapted models often score similarly, and medical adaptation risks catastrophic forgetting, degrading instruction following and multilingual abilities. We introduce Med2DBench, a two-dimensional evaluation framework. Its first dimension, Adversarial MCQA, evaluates each dataset under a relaxed reference setting and three adversarial settings requiring strict answer formats. Its second dimension is a Medical Arena, where models generate the hidden correct answer and are ranked through pairwise battles judged by string similarity and scored with Elo. We also propose two metrics, the instruction-following gap (IFgap) and Catastrophic Forgetting Degradation (CFD), which quantify the accuracy lost under format requirements. Our results show that relaxed MCQA accuracy hides large differences between models, and that continued pretraining with general instructions and model merging preserves instruction following capabilities. Following this principle, we develop a Qwen-3.5-based family of multilingual medical LLMs comprising 4B- and 27B-parameter variants. These models establish a new state of the art across medical Basque, English, Spanish, and Chinese, while preserving strong instruction-following capabilities and outperforming larger models.
> [文本2]
> Many-to-Many Relationship between Semantics and Hyperspectral Reflectance
> 
> Humans understand scenes through semantic concepts, and computer vision has long studied semantic understanding from RGB images. Hyperspectral reflectance (HSR) images, which record a dense reflectance spectrum at every pixel, have instead been used to analyze material properties without relying on semantics. Semantic concepts and HSR are related many-to-many---a concept exhibits diverse spectra, and a spectrum may correspond to several concepts---yet their relation remains largely unexplored, especially in the wild. To study this semantic--HSR relation, we introduce a dataset, an analysis framework, and a library built from them. The dataset consists of 871 outdoor scenes captured with a portable snapshot hyperspectral platform, each with hyperspectral reflectance and radiance images and an illumination spectrum, along with capture metadata. The framework retrieves the HSRs of image regions described by text and, conversely, finds regions whose spectra resemble an input spectrum, together with their semantic labels. Applying this framework to the dataset, with human verification, we build a semantic--HSR library of 1,884 spectral groups (spectrally uniform regions), each stored with its semantic label, pseudo-material label, and representative HSR. Analyzing this library, we find that this many-to-many relation is closely tied to material. The dataset, library, and framework support research on spectrum-aware open-vocabulary segmentation, material-aware scene understanding, and spectral retrieval.
> 
> ===== P2R31C014 =====
> [文本1]
> PaceKV: Progressive Coding of Shared Activations for Autoregressive Video Diffusion
> 
> In autoregressive video diffusion, a fixed key-value (KV) cache budget leaves less space per block as history grows. Higher precision in early reads can improve the fidelity of later frames even after the extra bits are discarded. On Self Forcing, delaying four-bit quantization at fixed peak cache size reduces LPIPS to the BF16 reference by 43.8% over the 84 frames in which both schedules read four-bit history. PaceKV retains the shared input to the key and value projections at full precision while space permits, then encodes each version of a block once and progressively truncates its bitstream. The leading bits account for most of the cross-frame prediction gain, which varies by channel. For each channel, PaceKV selects how many leading bits to encode jointly across frames. Subsequent bits refine each frame independently. Given a byte budget, PaceKV requires no training, target-model calibration, or advance knowledge of video length. Across three backbones, PaceKV-D reduces LPIPS by 56.4-62.8% relative to XQuant-2 at matched peak cache sizes. PaceKV-C uses 67.4-83.1% less peak cache memory than VAR-Q-6 while improving PSNR by 4.07-5.18 dB.
> [文本2]
> RT-B: Bidirectional Neural Video Compression Towards Real-Time Decoding
> 
> Recent advances in neural video compression (NVC) have enabled real-time operation in low-delay settings, but efficient random-access (RA) coding remains challenging. Longer reference intervals introduce large inter-frame displacements that existing NVC flow estimators can struggle to capture accurately, while dense motion representations incur substantial decoding overhead. Conventional codecs pair sophisticated encoder-side motion search with block-level vectors, suggesting that accurate motion guidance need not require a dense representation. Inspired by this principle, we propose RT-B, a bidirectional neural video codec that combines accurate encoder-side motion estimation with motion coding on a coarse spatial grid. At the encoder, point tracking exploits intermediate frames to improve long-range alignment, while an ensemble of trackers and a pairwise flow estimator provide complementary motion candidates. Native-pool fusion selects reliable vectors directly from their native grids, retaining accurate motion guidance on the coarse grid while reducing motion decoding complexity. Evaluated on 1080p datasets using complete bitstreams, RT-B achieves an average BD-rate of \(-2.74\%\) relative to VTM-17.0 RA at matched YUV-PSNR, with a decoding throughput of 57.68~FPS and an inter-frame decoding complexity of 224.4~kMACs/pixel. The code is available at https://github.com/ihuixiang/RT-B.
> 
> ===== P2R31C007 =====
> [文本1]
> Right Paper, Wrong Answer: Evidence Use and Computational Intelligence in Scientific Question Answering
> 
> Retrieval-augmented systems often find the right scientific paper and still answer wrongly. The IEEE CIS Technical Challenge requires every team to use the same model, Olmo-3.1-32B-Instruct. In our entry, the needed fact was already in the prompt for most wrong answers, so we treated the task as a problem of evidence use, not evidence search. Our submitted system fuses keyword and semantic search, trusts a named paper only when the search results confirm it, keeps passages in page order and uses the challenge's short starter prompt. It scored 64.76 on the public test and reached the top 20 in the final ranking. We also tested computational intelligence (CI) methods on the same problem: fuzzy aggregation, selection by self-certainty and a Choquet integral, a genetic algorithm, and low-rank adaptation (LoRA). None gave a confirmed gain, and each failed on an assumption that we could measure. The council's decider changed its choice when the answers were reordered, confidence rewarded fluent copying of wrong evidence, retrieval had little room to improve, and the adapters copied the form of their training answers. For each method, we report its assumption and how we checked it.
> [文本2]
> Show, Don't Just Attribute: Grounding Interpretability Scores in Human Edits
> 
> Token attribution methods assign importance scores to individual words to explain model predictions, and their heatmaps are increasingly trusted to guide downstream decisions, yet researchers rarely test whether these scores mirror actual human decision-making. In the context of complexity prediction, we introduce a behavioral benchmark using observed-edit plausibility to evaluate whether feature attributions prioritize words that humans naturally simplify over unedited text. Using a large collection of sentence pairs across four languages, we derive binary reference labels from edits observed between human-written Wikipedia and Vikidia versions instead of subjective annotator rationales. We compare Integrated Gradients (IG), SHAP, and Attention-aware LRP (AttnLRP). Evaluated via Average Precision across four languages, SHAP (AP 0.664-0.712) and AttnLRP (AP 0.667-0.737) consistently outperform language-specific edit frequency baselines (the share of edited tokens) by 5.1-9.7 percentage points. Conversely, IG performance depends heavily on baseline choices: a padding baseline performs 3.3-3.5 points below simple edit frequencies, while [MASK] or zero baselines reach only 0.3-2.1 points above them, still 3.4-5.8 points behind SHAP. Part-of-speech diagnostics reveal that SHAP and AttnLRP gain more predictive power than IG on content words and on almost every other word class, whereas IG captures these patterns only weakly. An explanation can thus pass internal sanity checks and still point away from what humans change: grounding evaluation in natural edit behavior provides a behavioral test of whether model explanations deserve that trust.

---

## 顾问答复

```json
[
  {
    "pid": "P2R31C010",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇为语言行间标注智能体，一篇为点云补全智能体，仅“智能体”主题泛重，缺少共同评价维度或互补事实。"
  },
  {
    "pid": "P2R31C019",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇关注医学大模型遗忘与指令遵循评测，一篇研究高光谱与语义多对多关系，主题与任务无交集。"
  },
  {
    "pid": "P2R31C014",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇压缩自回归视频扩散的KV缓存，一篇做双向神经视频编解码，任务与指标不同，仅视频泛主题重合。"
  },
  {
    "pid": "P2R31C007",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇研究科学问答中的证据使用与CI方法，一篇评估复杂度预测的词元归因，仅AI评估泛主题重合。"
  }
]
```
