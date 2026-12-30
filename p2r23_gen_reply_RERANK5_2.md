# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ36",
>   "question": "MedVista3D与COLIPRI在处理放射学报告文本差异方面采用何种不同机制？",
>   "ref": [
>    "MedVista3D: Vision-Language Modeling for Reducing Diagnostic Errors in 3D CT Disease Detection, Understanding and Report\nwith precise localized detection, global volume-level reasoning, and semantically consistent natural language reporting. However, existing 3D vision-language models are unable to meet all three needs jointly, lacking local-global understanding for spatial reasoning and struggling with the variability and noise of uncurated radiology reports. We present MedVista3D, a multi-scale semantic-enriched vision-language pretraining framework for 3D CT analysis. To enable joint disease detection and holi",
>    "MedVista3D: Vision-Language Modeling for Reducing Diagnostic Errors in 3D CT Disease Detection, Understanding and Report\nvision-language pretraining framework for 3D CT analysis. To enable joint disease detection and holistic interpretation, MedVista3D performs local and global image-text alignment for fine-grained representation learning within full-volume context. To address report variability, we apply language model rewrites and introduce a Radiology Semantic Matching Bank for semantics-aware alignment. MedVista3D achieves state-of-the-art performance on zero-shot disease classification, report retrieval, and",
>    "Comprehensive language-image pre-training for 3D medical image understanding\nadditional supervision via a report generation objective and combining vision-language with vision-only pre-training, allowing us to leverage both image-only and paired image-text 3D datasets. Further, we propose a novel loss that addresses the domain shift between long reports and short textual prompts. Through these additional objectives, paired with best practices of the 3D medical imaging domain, we develop the Comprehensive Language-Image Pre-training (COLIPRI) encoder family. Our COLIPRI",
>    "Comprehensive language-image pre-training for 3D medical image understanding\nain, we develop the Comprehensive Language-Image Pre-training (COLIPRI) encoder family. Our COLIPRI encoders achieve state-of-the-art performance in report generation, semantic segmentation, classification probing, and zero-shot classification.\nThe model weights and inference code are freely available at this https URL.",
>    "MedVista3D: Vision-Language Modeling for Reducing Diagnostic Errors in 3D CT Disease Detection, Understanding and Report\nMedVista3D: Vision-Language Modeling for Reducing Diagnostic Errors in 3D CT Disease Detection, Understanding and Reporting"
>   ]
>  },
>  {
>   "pid": "HQ38",
>   "question": "GTM与MIRA在应对时间分辨率差异方面采用了何种不同机制？",
>   "ref": [
>    "MIRA: Medical Time Series Foundation Model for Real-World Health Data\ndiverse medical corpus comprising over 454 billion time points collect from publicly available datasets, MIRA achieves reductions in forecasting errors by an average of 10% and 7% in out-of-distribution and in-distribution scenarios, respectively, when compared to other zero-shot and fine-tuned baselines. We also introduce a comprehensive benchmark spanning multiple downstream clinical tasks, establishing a foundation for future research in medical time series modeling.",
>    "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data\nries analysis for the first time, leading to a generative tasks agnostic pre-training strategy. To this end, we develop the General Time-series Model (GTM), a unified MTS foundation model that addresses the limitation of contemporary time series models, which often require token, pre-training, or model-level customizations for downstream tasks adaption. Fourth, extensive experiments show that GTM outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecas",
>    "MIRA: Medical Time Series Foundation Model for Real-World Health Data\non models struggle to handle medical time series data due to their inherent challenges, including irregular intervals, heterogeneous sampling rates, and frequent missing values. To address these challenges, we introduce MIRA, a unified foundation model specifically designed for medical time series forecasting. MIRA incorporates a Continuous-Time Rotary Positional Encoding that enables fine-grained modeling of variable time intervals, a frequency-specific mixture-of-experts layer that routes comp",
>    "MIRA: Medical Time Series Foundation Model for Real-World Health Data\nMIRA: Medical Time Series Foundation Model for Real-World Health Data",
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult"
>   ]
>  },
>  {
>   "pid": "HQ39",
>   "question": "J2攻击者与LogiBreak在突破LLM安全限制的策略上有何不同？",
>   "ref": [
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nDespite substantial advancements in aligning large language models (LLMs) with human values, current safety mechanisms remain susceptible to jailbreak attacks. We hypothesize that this vulnerability stems from distributional discrepancies between alignment-oriented prompts and malicious prompts. To investigate this, we introduce LogiBreak, a novel and universal black-box jailbreak method that leverages logical expression translation to circumvent LLM safety systems. By converting harmful natural",
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nrages logical expression translation to circumvent LLM safety systems. By converting harmful natural language prompts into formal logical expressions, LogiBreak exploits the distributional gap between alignment data and logic-based inputs, preserving the underlying semantic intent and readability while evading safety constraints. We evaluate LogiBreak on a multilingual jailbreak dataset spanning three languages, demonstrating its effectiveness across various evaluation settings and linguistic co",
>    "Jailbreaking to Jailbreak\nRefusal training on Large Language Models (LLMs) prevents harmful outputs, yet this defense remains vulnerable to both automated and human-crafted jailbreaks. We present a novel LLM-as-red-teamer approach in which a human jailbreaks a refusal-trained LLM to make it willing to jailbreak itself or other LLMs. We refer to the jailbroken LLMs as $J_2$ attackers, which can systematically evaluate target models using various red teaming strategies and improve its performance via in-context learning fr",
>    "Jailbreaking to Jailbreak\nable approach to strategic red teaming, drawing inspiration from human red teamers, but also highlights jailbreaking-to-jailbreak as an overlooked failure mode of the safeguard. Specifically, an LLM can bypass its own safeguards by employing a jailbroken version of itself that is willing to assist in further jailbreaking. To prevent any direct misuse with $J_2$, while advancing research in AI safety, we publicly share our methodology while keeping specific prompting details private.",
>    "Faithful and Robust LLM-Driven Theorem Proving for NLI Explanations\n, this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) explicitly use logical expressions to guide LLMs in generating structured proof sketches, and (4) increase LLMs' capacity of interpreting TP's feedback for iterative refinement. Our empirical results on e-SNLI, QASC and WorldTree using different LLMs demonstrate that the proposed strategies yield significant improvemen"
>   ]
>  },
>  {
>   "pid": "HQ40",
>   "question": "Bastion与PASTree在控制树状候选验证成本方面采用了何种不同机制？",
>   "ref": [
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ncored tree-based speculative decoding framework that scores tree nodes with this approximate probability. On the system side, we find that higher acceptance lengths do not directly translate into speedup in production serving frameworks due to non-negligible tree verification overhead. PASTree therefore also optimizes the two key verification operations, attention and gated delta net, by exploiting the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets,",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ng the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets, and hardware platforms. In our main evaluation, it achieves 1.17x and 1.14x average speedup over the state-of-the-art chain- and tree-based baselines, respectively, by both improving acceptance length and reducing verification overhead with tree-aware kernels.",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\noptimal, since the ranking of candidates at each position remains the same regardless of the preceding token. We observe that recent block diffusion drafters include modules that score adjacent token pairs, and these scores can serve as a first-order approximate conditional probability that ranks candidates more accurately. Based on this observation, we propose PASTree, a training-free, pairwise-scored tree-based speculative decoding framework that scores tree nodes with this approximate probabi",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\nPASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters",
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nBastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ36",
    "answer": "MedVista3D主要通过对报告进行语言模型改写，并引入放射学语义匹配库进行语义感知对齐，来应对未整理放射学报告的变异性和噪声；COLIPRI则通过增加报告生成目标，并提出一种新损失来缓解长报告与短文本提示之间的领域偏移。前者侧重报告改写与语义匹配，后者侧重生成监督与长报告/短提示的损失对齐。"
  },
  {
    "pid": "HQ38",
    "answer": "MIRA针对不规则间隔、异质采样率等挑战，采用连续时间旋转位置编码细粒度建模可变时间间隔，并使用频率特定的混合专家层进行路由；关于GTM在应对时间分辨率差异方面采用的具体机制，参考信息未提供，我无法确认。"
  },
  {
    "pid": "HQ39",
    "answer": "J2攻击者采用“越狱以实施越狱”的红队方式：先由人类越狱一个拒绝训练的LLM，使其愿意越狱自身或其他LLM，再用多种红队策略系统评估目标模型并通过上下文学习改进；LogiBreak则是通用黑盒方法，将有害自然语言提示转换为形式逻辑表达式，利用对齐数据与逻辑输入之间的分布差异绕过安全约束，同时保留语义意图和可读性。"
  },
  {
    "pid": "HQ40",
    "answer": "PASTree通过利用树拓扑优化注意力和门控Delta Net这两项关键验证操作，并使用树感知内核降低树验证开销；Bastion的参考信息仅显示其是预算感知的、采用树状块扩散起草的推测解码方法，未给出其控制候选验证成本的具体机制，我无法确认。"
  }
]
