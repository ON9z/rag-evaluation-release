# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ36",
>   "question": "MedVista3D与COLIPRI在处理放射学报告文本差异方面采用何种不同机制？",
>   "ref": [
>    "MedVista3D: Vision-Language Modeling for Reducing Diagnostic Errors in 3D CT Disease Detection, Understanding and Report\nvision-language pretraining framework for 3D CT analysis. To enable joint disease detection and holistic interpretation, MedVista3D performs local and global image-text alignment for fine-grained representation learning within full-volume context. To address report variability, we apply language model rewrites and introduce a Radiology Semantic Matching Bank for semantics-aware alignment. MedVista3D achieves state-of-the-art performance on zero-shot disease classification, report retrieval, and",
>    "Comprehensive language-image pre-training for 3D medical image understanding\nadditional supervision via a report generation objective and combining vision-language with vision-only pre-training, allowing us to leverage both image-only and paired image-text 3D datasets. Further, we propose a novel loss that addresses the domain shift between long reports and short textual prompts. Through these additional objectives, paired with best practices of the 3D medical imaging domain, we develop the Comprehensive Language-Image Pre-training (COLIPRI) encoder family. Our COLIPRI"
>   ]
>  },
>  {
>   "pid": "HQ38",
>   "question": "GTM与MIRA在应对时间分辨率差异方面采用了何种不同机制？",
>   "ref": [
>    "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data\ns in the frequency domain. This implies a crucial aspect of learning universal knowledge, one that has been overlooked by previous studies. Second, a novel Fourier knowledge attention mechanism is proposed to enable learning time granularity-aware representations from both the temporal and frequency domains. Third, an autoregressive blank infilling pre-training framework is incorporated to time series analysis for the first time, leading to a generative tasks agnostic pre-training strategy. To t",
>    "MIRA: Medical Time Series Foundation Model for Real-World Health Data\non models struggle to handle medical time series data due to their inherent challenges, including irregular intervals, heterogeneous sampling rates, and frequent missing values. To address these challenges, we introduce MIRA, a unified foundation model specifically designed for medical time series forecasting. MIRA incorporates a Continuous-Time Rotary Positional Encoding that enables fine-grained modeling of variable time intervals, a frequency-specific mixture-of-experts layer that routes comp"
>   ]
>  },
>  {
>   "pid": "HQ39",
>   "question": "J2攻击者与LogiBreak在突破LLM安全限制的策略上有何不同？",
>   "ref": [
>    "Jailbreaking to Jailbreak\nRefusal training on Large Language Models (LLMs) prevents harmful outputs, yet this defense remains vulnerable to both automated and human-crafted jailbreaks. We present a novel LLM-as-red-teamer approach in which a human jailbreaks a refusal-trained LLM to make it willing to jailbreak itself or other LLMs. We refer to the jailbroken LLMs as $J_2$ attackers, which can systematically evaluate target models using various red teaming strategies and improve its performance via in-context learning fr",
>    "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression\nrages logical expression translation to circumvent LLM safety systems. By converting harmful natural language prompts into formal logical expressions, LogiBreak exploits the distributional gap between alignment data and logic-based inputs, preserving the underlying semantic intent and readability while evading safety constraints. We evaluate LogiBreak on a multilingual jailbreak dataset spanning three languages, demonstrating its effectiveness across various evaluation settings and linguistic co"
>   ]
>  },
>  {
>   "pid": "HQ40",
>   "question": "Bastion与PASTree在控制树状候选验证成本方面采用了何种不同机制？",
>   "ref": [
>    "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting\nisting tree-based approaches typically rely on fixed tree topologies or static verification budgets, even though the best budget depends on the local draft distribution, context length, target model, and hardware runtime. We propose a system-aware adaptive tree framework for block-diffusion speculative decoding. At each decoding cycle, our method builds a tree toward high-probability draft paths and selects the verification budget that maximizes an online speedup estimate. This estimate combines",
>    "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters\ncored tree-based speculative decoding framework that scores tree nodes with this approximate probability. On the system side, we find that higher acceptance lengths do not directly translate into speedup in production serving frameworks due to non-negligible tree verification overhead. PASTree therefore also optimizes the two key verification operations, attention and gated delta net, by exploiting the tree topology. We implement PASTree in SGLang and evaluate it across various models, datasets,"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ36","answer":"MedVista3D主要通过语言模型改写报告并引入 Radiology Semantic Matching Bank 进行语义感知对齐来应对报告变异；COLIPRI则采用报告生成目标、结合视觉-语言与纯视觉预训练，并用新损失处理长报告与短文本提示之间的领域偏移。"},
  {"pid":"HQ38","answer":"GTM通过傅里叶知识注意力机制，从时域和频域学习时间粒度感知表示；MIRA采用连续时间旋转位置编码建模可变时间间隔，并配合频率特定的混合专家层，面向不规则间隔和异构采样率。"},
  {"pid":"HQ39","answer":"J2攻击者先由人类越狱一个拒绝训练的LLM，使其愿意越狱自身或其他LLM，并以LLM作为红队者系统评估目标、通过上下文学习改进；LogiBreak则将有害自然语言提示转换为形式逻辑表达式，利用对齐数据与逻辑输入之间的分布差异绕过安全限制。"},
  {"pid":"HQ40","answer":"Bastion在每次解码周期构建偏向高概率草稿路径的树，并选择使在线加速估计最大的验证预算，以自适应控制成本；PASTree指出更高接受长度不必然带来加速，转而利用树拓扑优化注意力与门控delta net这两项验证操作来降低验证开销。"}
]
