你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
[
 {
  "pid": "HQ32",
  "question": "AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？",
  "ref": [
   "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nand often unstable during downstream adaptation. We propose AME-TS, a structure-guided sparse time series foundation model that aligns expert routing with interpretable temporal structure. AME-TS first uses a lightweight regime predictor to estimate series-level descriptors, including forecastability, seasonality, trend, and sparsity, and maps them to a soft structural prior over experts. This series-level prior guides token-level routing during training, encouraging structure-aligned specializa",
   "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nle preference components from binary data and combining them to model individual preferences. Nevertheless, these components often fail to capture coherent and disentangled patterns, limiting their interpretability and effectiveness for personalization. In this work, we propose a sparse Mixture-of-Experts (MoE) reward model that encourages sparse routing and expert diversity during training on binary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable r"
  ]
 },
 {
  "pid": "HQ33",
  "question": "SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？",
  "ref": [
   "Can Large Audio Language Models Understand Audio Well? Speech, Scene and Events Understanding Benchmark for LALMs\neech and non-speech audio, with both independent and joint understanding settings for speech, scene, and events. Furthermore, we demonstrate that some LALMs tend to underperform on certain tasks in a joint understanding setting. To address this issue, we introduce Chain-of-Thought, which effectively improves LALMs' joint audio understanding performance by decomposing complex tasks into simpler reasoning steps.",
   "Temporal Contrastive Decoding: A Training-Free Method for Large Audio-Language Models\ning method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, then contrasts next-token logits from the original and slow-path views. The contrastive signal is applied as a token-level logit update restricted to a small candidate set. A self-normalized stability score sets the blur window and update scale, and a step-wise gate based on uncertainty and audio reliance activates the u"
  ]
 },
 {
  "pid": "HQ34",
  "question": "SFPF与HILL在生成越狱输入时所利用的信息有何不同？",
  "ref": [
   "Layer-Wise Perturbations via Sparse Autoencoders for Adversarial Text Generation\nion Framework (SFPF), a novel approach for adversarial text generation that utilizes sparse autoencoders to identify and manipulate critical features in text. After using the SAE model to reconstruct hidden layer representations, we perform feature clustering on the successfully attacked texts to identify features with higher activations. These highly activated features are then perturbed to generate new adversarial texts. This selective perturbation preserves the malicious intent while amplifyi",
   "A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nThis study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses. The learning-style queries are constructed by a novel reframing paradigm: HILL (Hiding Intention by Learning from LLMs). The deterministic, model-agnostic reframing framework is composed of 4 conceptual components: 1) key concept, 2) exploratory transformation, 3) detail-oriented inquiry, and optionally 4) hypothetic"
  ]
 },
 {
  "pid": "HQ35",
  "question": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",
  "ref": [
   "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables\nkes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama) ignore exogenous covariates and make forecasts solely from the numerical time series history, thereby limiting their performance. In this paper, we develop ApolloPFN, a prior-data fitted network (PFN) that is time-aware (unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate fo",
   "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks\nmodels. We achieve this by recasting the multivariate time series forecasting problem as a series of scalar regression problems which can then be solved zero-shot by any tabular foundation model with regression capabilities. We present results of our method using the TabPFN-TS backbone and compare performance with the current state of the art tabular methods."
  ]
 }
]
