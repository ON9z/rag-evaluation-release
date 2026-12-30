# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R31C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R31C001",
>   "文本1": "Towards Measuring Secure Agent Deployment In The Indian Institutional Context\n\nAgentic benchmarks are based on multi-turn QA framework for assessing model capabilities under agentic workload. Current benchmarks are primarily designed with tool-call-user interaction as the primary modality while neglecting subtle contextual, task-specific requirements, and linguistic differences for workflows. These limitations translate to an underestimation of the downside risk of large- scale deployment of agentic systems in digital public infrastructure. We present three proof-of-concept Inspect environments covering a range of specific Indian institutional use cases (Govt. welfare eligibility, UPI dispute triage, and IRCTC rail booking) and present validation baseline metrics on a set of five LLMs. We built a deterministic oracle-based evaluator, reporting per-step success in the agentic loop instead of aggregate success/failure metrics across more than 300 instances. We also introduced a probe for measuring model response to new rules in presence of prior seen stale rules. On our validation set, we could pinpoint the exact failure step in the pipeline due to the detailed environment design. We believe our environments will serve as a framework for future development of high-fidelity agentic environments focused on the needs of the user and provide a more trustworthy evaluation proxy to inform governance policies and vendors for the large-scale deployment of such systems while mitigating harm. The code repo can be found here.",
>   "文本2": "Understanding and Improving the Reliability of Completion Claims in Agentic Program Repair\n\nLLM-based coding agents are increasingly deployed for repository-level program repair, and developers act on their completion claims to decide whether to review a patch, schedule another attempt, or close the issue. However, a passing patch and a trustworthy completion claim are different outcomes: agents can report success after nearly every attempt, and evaluations that score only patch acceptance cannot reveal how much a success claim tells a developer. To address this limitation, we propose an evidence-carrying evaluation framework that treats each delivery as a patch paired with a claim and explicitly separates the reporting decision from patch generation and from the evidence supporting each recorded outcome. Holding submitted patches fixed, we replay reporting policies on 1,296 archived assignments, screen direct repairs with new issue-specific behavioral checks that the agents unseen, and audit patch and execution identity behind every label, thereby isolating what a check filters from what a revision changes. We validate the framework on 24 SWE-bench Verified issues across twelve agent--model configurations and three repair workflows. We show that the direct success signal retains only 263 passing patches against 261 expected under uniform selection (at most 269 attainable), while an independent behavioral check raises claim precision from 43.5\\% to 54.3\\% without losing any supported claim. Furthermore, a provenance audit of 2,341 executions reveals that five official-gate claims remain unverified. These results demonstrate that reliable repair evaluation must establish what a check filters, what a revision changes, and which execution supports the reported outcome.",
>   "query": "Inspect 环境中的 oracle 评估器与证据携带评测框架衡量代理表现的核心依据有何不同？",
>   "answer": "oracle 评估器按多轮工具调用循环逐步报告成功，并可定位流水线中的具体失败步骤；证据携带评测框架把每次交付视为补丁与声明的配对，并将报告决策与补丁生成及支持结果的证据分开审查。前者关注代理执行步骤是否成功，后者关注完成声明是否可信及证据从何而来。",
>   "quote1": "deterministic oracle-based evaluator, reporting per-step success in the agentic loop",
>   "quote2": "separates the reporting decision from patch generation and from the evidence supporting each"
>  },
>  {
>   "pid": "P2R31C002",
>   "文本1": "Which Object Comes First? How Vision-Language Models Follow Action Order in Robot Instructions\n\nWhen an instruction puts two actions in order, vision-language models (VLMs) often mark the wrong object in a photograph. For 73 photographs we write 584 instructions such as \"Select the middle bear before selecting the right bear\" and ask which object to select first and which second. Five VLMs with 2B to 32B parameters get both objects right for only 13.77% of the instructions on average, and the 32B model for only 23.97%. For both questions they tend to mark the object that follows \"select\". Existing work tests the order of actions with text alone or assigns reading and acting to different components, so it does not show why a single VLM fails. We find that misreading explains only part of the failure. Even for instructions that the models read correctly from text alone, they get both objects right for only 21.46% when the photograph is added. We therefore let the same model first copy the description of the object and then look for it. Without further training, this raises the share with both objects correct from 13.77% to 48.73%, and every model improves. Reading first also helps in cluttered robot-arm scenes, where accuracy rises from 7.83% to 15.41%.",
>   "文本2": "The Same Action in Every Country: Measuring Cultural Etiquette in Language Model Planners for Humanoid Robots\n\nLanguage models increasingly plan the actions of robots, including humanoids that work in homes. There, the polite action depends on the country: a gift is usually opened in front of the giver in Germany and put aside in China. We test whether the country changes the action that a model selects for a robot. We collect 142 documented country-norm pairs in five families of etiquette and evaluate seven open-weight models with 7 to 8 billion parameters. We introduce country sensitivity, which measures how well a model's preference ranks countries with a documented norm above other countries (0.5 is chance). It is 0.69 on average when models are asked about a custom, but 0.41 when they select the next action. In 92% of the scenes, a model selects the same action for all 75 countries. Naming the country first in the prompt raises country sensitivity from 0.46 to 0.56 for the one wording tested, but the action still rarely changes. Stating the norm in the prompt raises the share of norm-consistent actions from 54.4% to 92.1%. Evaluations of robot planners should therefore vary the country and report whether the action changes.",
>   "query": "视觉语言模型处理机器人顺序取物指令与语言模型规划需区分国家的人形机器人礼仪动作时，各自会呈现怎样的选择倾向？",
>   "answer": "视觉语言模型在含先后顺序的机器人取物指令中倾向标记紧随“select”的对象，而不是按指令顺序稳定区分两个目标；语言模型在人形机器人礼仪规划中则有92%的场景对全部75个国家选择同一动作，表现出忽视国家差异的默认倾向。",
>   "quote1": "they tend to mark the object that follows \"select\"",
>   "quote2": "In 92% of the scenes, a model selects the same action for all 75 countries"
>  },
>  {
>   "pid": "P2R31C004",
>   "文本1": "Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents\n\nLong-term LLM agents should recover and combine evidence distributed across extended interaction histories. Existing memory systems reduce storage and retrieval costs by grouping and compressing interaction histories. However, these operations can weaken cross topic associations and fail to preserve temporal or entity connections, leaving multi-step queries with incomplete evidence chains. We propose Super-Mem, a structure-preserving framework for memory parsing, organization, and retrieval. Super-Mem first fuses overlapping text regions into coherent memory units. Then, it applies uncertainty-aware overlapping assignment to retain ambiguous memories in a limited number of related clusters, followed by constrained cluster integration that preserves essential contextual and evidential information. To quantify structural changes introduced by compression, we develop the Structural Fidelity Score, which compares cluster transition patterns before and after integration. During retrieval, Super-Mem adaptively retrieves complementary memories when the initial context is insufficient. Experiments on LoCoMo and LongMemEval-S demonstrate consistent improvements across multiple models. On LoCoMo, Super-Mem achieves the best overall BLEU under all evaluated models, outperforming the strongest baseline by up to 6.95 points. On LongMemEval-S, it achieves the highest accuracy under evaluated models, outperforming the strongest baseline by up to 7.60 percentage points. Ablation and perturbation analyses further identify relational organization as the primary contributor to these gains and reveal a consistent decline in answer quality as structural drift increases. These results demonstrate the effectiveness of structure preservation in building compact and reliable long-term agent memory.",
>   "文本2": "MemVista: Domain-Adaptive User Memory Evolution for LLM Recommendation Agents\n\nWhen a compact user memory discards useful history, improving the downstream recommendation policy cannot directly recover that evidence. We study whether memory facets, instructions about which historical distinctions to retain, are a useful target of recommendation learning. Which historical distinctions are worth preserving depends on the domain, even after matching profile token budget and the total size of banks of domain-specific facets. We introduce MemVista to learn memory facets automatically from recommendation errors. Facets configure evidence extraction and profile synthesis, while the recommendation prompt remains fixed and never receives them. Evaluation covers twelve domains and six backbones. With GLM, MemVista outperforms Facets from pooled errors by 4.4 percentage points and Shuffled facets with matched total storage by 5.8 points. Target-aware diagnosis improves over Adaptive facets w/o correctness by 10.7 percentage points and Adaptive facets w/o target by 9.0 points. Frozen facets also improve direct summarization and an existing hierarchical memory manager without further search. A blinded, length-controlled exchange with strong reference memories directly tests the value of the additional retained evidence. Together, these results establish the empirical value of supervised content selection beyond domain priors, memory architecture, and ranking-policy adaptation.",
>   "query": "Super-Mem与MemVista在确定记忆保留内容时分别采用什么机制？",
>   "answer": "两者都面对压缩记忆可能丢掉有用历史证据的问题。Super-Mem先融合重叠文本形成记忆单元，以不确定性感知的重叠分配把有歧义记忆保留在少量相关簇中，并通过受限簇整合保存上下文与证据，检索不足时再自适应补充；MemVista则把应保留哪些历史区分作为记忆分面，从推荐错误中学习这些分面，用其配置证据抽取与画像合成，而推荐提示不接收分面。",
>   "quote1": "Super-Mem first fuses overlapping text regions into coherent memory units.",
>   "quote2": "We introduce MemVista to learn memory facets automatically from recommendation errors."
>  },
>  {
>   "pid": "P2R31C005",
>   "文本1": "Hearing Where It Is Seen: Training-free Joint Generation of 360-degree Video and Object-level Spatial Audio for Virtual Reality\n\nThe increasing demand for immersive VR environments has heightened the need for 360-degree video in which every sound comes from where, and when, its source is seen. However, 360-degree video generators produce no audio or only non-spatial audio, video-to-ambisonics methods require an existing video and paired training data, and training-free cascades rely on external segmenters and video-to-audio models that estimate the location and timing of each sound apart from the generation. We propose OmniEnv360, a training-free method that generates a looping 360-degree video together with object-level first-order ambisonics (FOA) from text with a single pretrained joint audio-video diffusion model (LTX-2.3). Our key observation is that, for generated content, the generator itself knows where and when each object sounds. We read the video-to-text attention of the model and aggregate it on the sphere, obtaining masks of the sounding objects without a detector. We then introduce in-generation object audio branches, in which the audio of each object attends through video-to-audio attention only to its own video tokens, so that every track follows the timing of its object while the video stays bit-identical; each track is encoded into FOA toward the direction where its object is seen. We also extend the latent shift of Mobius to both stages and to audio with a common physical time, and make every other module whose receptive field crosses the loop boundary periodic, so that the video and the FOA loop with the same 5-second period. Experiments show that our masks locate sounding objects with 42% lower error than a segmenter, and that our FOA lowers the direction error of OmniAudio by 41% and its audio-video desynchronization by 35%, and the desynchronization of a segmenter-based cascade by 21%, offering a training-free solution for immersive audio-visual scene creation.",
>   "文本2": "Where Does the Video Go? Tracing and Steering Visual Evidence Flow for Hallucination Mitigation in VideoLLMs\n\nVideo Large Language Models (VideoLLMs) remain prone to spatial and temporal hallucinations. Existing methods often treat these two types of hallucination in isolation, steering model decoding through spatial or temporal perturbations. However, spatial and temporal understanding jointly emerge from a unified causal encoding process through which visual evidence propagates within the language model. By analyzing this process, we uncover a coarse-to-fine visual evidence pathway: the model first organizes and broadly integrates video information within and across frames, then selectively retrieves query-relevant evidence, and finally consolidates it into answer representations. Building on this finding, we propose Retrieval-Head Contrastive Decoding (RHCD), a training-free method that dynamically identifies query-relevant retrieval heads based on changes in visual attention induced by query conditioning. RHCD contrasts normal decoding with a counterfactual branch that suppresses the visual readout of these heads, thereby strengthening predictions supported by visual evidence. Experiments on video hallucination and general video understanding benchmarks demonstrate that RHCD effectively improves visual faithfulness without additional training or perturbing the input video.",
>   "query": "OmniEnv360 与 RHCD 在利用模型注意力信号方面有何不同？",
>   "answer": "OmniEnv360 读取模型视频到文本的注意力并聚合到球面，从而得到发声对象掩码，再让对象音频支路只关注对应的视频 token；RHCD 根据查询条件引起的视觉注意力变化动态识别检索头，并在抑制这些头视觉读出的反事实分支中与正常解码对比。前者把注意力用于建立声画对象对应，后者用于筛选并强化有视觉证据支持的预测。",
>   "quote1": "We read the video-to-text attention of the model and aggregate it on the sphere",
>   "quote2": "a counterfactual branch that suppresses the visual readout of these heads"
>  },
>  {
>   "pid": "P2R31C006",
>   "文本1": "Adaptive Calibration for Reliable Recommendations\n\nModern recommender systems are typically trained offline and deployed with parameters held fixed between periodic refreshes, yet user behavior can evolve substantially during deployment. This can cause ranking utility to degrade over time and makes it difficult to provide formal guarantees about recommendation quality. We propose CARE, an adaptive calibration framework that wraps an arbitrary backbone recommender and outputs variable-size recommendation sets with finite-sample performance guarantees over interaction streams. CARE combines (i) a loss-based monitoring module that localizes behavioral changes and triggers threshold recalibration, and (ii) an online aggregation rule that promotes compact recommendation sets by dynamically reweighting candidate set predictors. We provide theoretical results establishing finite-sample guarantees for utility-based risk control and bounds on the expected set size relative to the best constituent predictor. Experiments across multiple datasets and backbone models demonstrate that CARE improves robustness and maintains compact recommendation sets while preserving the desired statistical guarantees.",
>   "文本2": "When Combining Sources Improves Estimation but Hurts Retrieval\n\nCombining a few relevant examples with an independent source can improve our estimate of what to look for yet leave us with fewer relevant results. We study few-shot retrieval in a high-dimensional Gaussian model. In the large-pool limit, we show when competition from irrelevant records creates two thresholds in the fraction returned. Below the first, the examples alone maximize precision, while the weight best for estimation helps only above the second. In between, that weight hurts retrieval, yet a smaller one beats both inputs. The precision-optimal source weight never decreases as the list grows. We observe estimation gains carrying over to image retrieval and trace precision losses to competition in text and EEG retrieval. In EEG-based image retrieval, adding a detector trained on two categories to 16 examples from one improves estimation. All 28 held-out participants show the predicted reversal relative to the examples alone. Mean precision falls 6.8 percentage points in the top five and rises 5.0 in the top fifty. Removing the competing category turns the loss into a gain. Removing as many background images does not.",
>   "query": "CARE的自适应校准与高维高斯少样本检索中的信源权重选择在返回结果的取舍上有何不同？",
>   "answer": "CARE通过损失监测触发重校准，并在线重加权候选集预测器，在提供有限样本效用风险保证的同时追求紧凑推荐集；高维高斯少样本检索则显示，信源权重可能在估计上最优却损害检索精度，且随返回列表长度与竞争阈值而变，处于两个阈值之间时较小的权重反而优于两个输入。因此 CARE 侧重在风险保证下控制推荐集紧凑度，而少样本检索需在估计收益与竞争造成的检索精度损失之间取舍。",
>   "quote1": "promotes compact recommendation sets by dynamically reweighting candidate set predictors",
>   "quote2": "In between, that weight hurts retrieval, yet a smaller one beats both inputs."
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R31C001",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query 为单一比较问句且答案必须结合两篇评测框架；未泄漏答案；两者均属代理评测框架，具有可比性；两处引文均逐字来自对应文本并支撑核心差异。"
  },
  {
    "pid": "P2R31C002",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query 是单一自然问句，需结合两篇分别回答选择倾向；未泄漏具体倾向；两篇均考察模型在机器人情境中的动作或对象选择，具有可比性；引文逐字来自文本并支撑答案。"
  },
  {
    "pid": "P2R31C004",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query 为单一机制比较问句且必须综合两篇；未泄漏具体机制；两篇均涉及 LLM 代理记忆的保留内容选择，关系真实；引文分别支撑 Super-Mem 与 MemVista 的核心机制。"
  },
  {
    "pid": "P2R31C005",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query 是单一自然问句，答案需两篇分别说明注意力信号用法；未泄漏具体做法；两者均为免训练方法并利用模型注意力，具有可比性；引文逐字来自对应文本并支撑答案。"
  },
  {
    "pid": "P2R31C006",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query 为单一比较问句且必须结合两篇；未泄漏答案细节；两篇均讨论推荐或检索结果的取舍，具有可比性；两条引文均逐字来自对应文本并支撑核心回答。"
  }
]
