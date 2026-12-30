# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R27C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R27C001",
>   "文本1": "Socially inspired Adaptive Coalition and Client Selection in Federated Learning\n\nFederated Learning (FL) enables privacy-preserving collaborative model training, but its effectiveness is often limited by client data heterogeneity. We introduce a client-selection algorithm that (i) dynamically forms nonoverlapping coalitions of clients based on asymptotic agreement and (ii) selects one representative from each coalition to minimize the variance of model updates. Our approach is inspired by social-network modeling, leveraging homophily-based proximity matrices for spectral clustering and techniques for identifying the most informative individuals to estimate a group's aggregate opinion. We provide theoretical convergence guarantees for the algorithm under mild, standard FL assumptions. Finally, we validate our approach by benchmarking it against three strong heterogeneity-aware baselines; the results show higher accuracy and faster convergence, indicating that the framework is both theoretically grounded and effective in practice.",
>   "文本2": "FedDAPL: Toward Client-Private Generalization in Federated Learning\n\nFederated Learning (FL) trains models locally at each research center or clinic and aggregates only model updates, making it a natural fit for medical imaging, where strict privacy laws forbid raw data sharing. A major obstacle is scanner-induced domain shift: non-biological variations in hardware or acquisition protocols can cause models to fail on external sites. Most harmonization methods correct this shift by directly comparing data across sites, conflicting with FL's privacy constraints. Domain Generalization (DG) offers a privacy-friendly alternative - learning site-invariant representations without sharing raw data - but standard DG pipelines still assume centralized access to multi-site data, again violating FL's guarantees. This paper meets these difficulties with a straightforward integration of a Domain-Adversarial Neural Network (DANN) within the FL process. After demonstrating that a naive federated DANN fails to converge, we propose a proximal regularization method that stabilizes adversarial training among clients. Experiments on T1-weighted 3-D brain MRIs from the OpenBHB dataset, performing brain-age prediction on participants aged 6-64 y (mean 22+/-6 y; 45 percent male) in training and 6-79 y (mean 19+/-13 y; 55 percent male) in validation, show that training on 15 sites and testing on 19 unseen sites yields superior cross-site generalization over FedAvg and ERM while preserving data privacy.",
>   "query": "基于谱聚类的客户端选择方法与FedDAPL在应对联邦学习客户端数据异质性和站点域偏移上的核心机制有何不同？",
>   "answer": "基于同质性邻近矩阵谱聚类的客户端选择方法动态组成不重叠客户端联盟并选出代表，以降低模型更新方差来应对客户端数据异质性；FedDAPL把领域对抗神经网络嵌入联邦学习，并用近端正则稳定客户端间的对抗训练，以应对扫描仪导致的域偏移并提升未见站点泛化。",
>   "quote1": "forms nonoverlapping coalitions of clients based on asymptotic agreement",
>   "quote2": "proximal regularization method that stabilizes adversarial training among clients"
>  },
>  {
>   "pid": "P2R27C003",
>   "文本1": "Assimilative Causal Inference\n\nCausal inference determines cause-and-effect relationships between variables and has broad applications across disciplines. Traditional time-series methods often reveal causal links only in a time-averaged sense, while ensemble-based information transfer approaches detect the time evolution of short-term causal relationships but are typically limited to low-dimensional systems. In this paper, a new causal inference framework, called assimilative causal inference (ACI), is developed. Fundamentally different from the state-of-the-art methods, ACI uses a dynamical system and a single realization of a subset of the state variables to identify instantaneous causal relationships and the dynamic evolution of the associated causal influence range (CIR). Instead of quantifying how causes influence effects as done traditionally, ACI solves an inverse problem via Bayesian data assimilation, thus tracing causes backward from observed effects with an implicit Bayesian hypothesis. Causality is determined by assessing whether incorporating the information of the effect variables reduces the uncertainty in recovering the potential cause variables. ACI has several desirable features. First, it captures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines the CIR without empirical thresholds. Third, ACI is scalable to high-dimensional problems by leveraging computationally efficient Bayesian data assimilation techniques. Finally, ACI applies to short time series and incomplete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness of ACI is demonstrated by complex dynamical systems showcasing intermittency and extreme events.",
>   "文本2": "Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference\n\nHigh-dimensional causal inference is often complicated by nuisance estimation errors that propagate into first-order bias in the target estimator. Density ratio estimation is central to many weighting-based causal and semiparametric procedures, but is typically optimized on its own, without accounting for how its estimation error affects the downstream inferential target.\nWe propose Augmented Projection Pursuit Density Ratio Estimation (APPDRE), an outcome-augmented density-ratio learning framework tailored to causal inference. APPDRE adopts an additive projection-pursuit representation and jointly uses density-ratio and outcome information to select projection directions and basis functions relevant to downstream causal estimation. Its orthogonal greedy learning strategy with global density-ratio refitting yields exact empirical balancing over the learned basis space.\nWe establish non-asymptotic convergence guarantees for density ratio estimation, with convergence exponents governed by the effective coordinate dimension rather than the ambient dimension and bounded away from zero. Under suitable conditions, outcome-guided score approximation and exact empirical balancing jointly enable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap inference for both mean- and quantile-based causal targets.",
>   "query": "ACI与APPDRE实现高维因果推断的核心策略有何不同？",
>   "answer": "ACI以动力系统和状态变量子集的单次实现为基础，用贝叶斯数据同化求解逆问题并反向追踪原因，同时借助高效同化扩展到高维；APPDRE采用结果增强的加性投影追踪密度比学习，联合密度比与结果信息选择投影方向和基函数，通过正交贪心与全局重拟合实现经验平衡，并以有效坐标维度控制收敛、二阶减小干扰偏差。",
>   "quote1": "ACI solves an inverse problem via Bayesian data assimilation",
>   "quote2": "uses density-ratio and outcome information to select projection directions"
>  },
>  {
>   "pid": "P2R27C004",
>   "文本1": "Unlearning through Knowledge Overwriting: Reversible Federated Unlearning via Selective Sparse Adapter\n\nFederated Learning is a promising paradigm for privacy-preserving collaborative model training. In practice, it is essential not only to continuously train the model to acquire new knowledge but also to guarantee old knowledge the right to be forgotten (i.e., federated unlearning), especially for privacy-sensitive information or harmful knowledge. However, current federated unlearning methods face several challenges, including indiscriminate unlearning of cross-client knowledge, irreversibility of unlearning, and significant unlearning costs. To this end, we propose a method named FUSED, which first identifies critical layers by analyzing each layer's sensitivity to knowledge and constructs sparse unlearning adapters for sensitive ones. Then, the adapters are trained without altering the original parameters, overwriting the unlearning knowledge with the remaining knowledge. This knowledge overwriting process enables FUSED to mitigate the effects of indiscriminate unlearning. Moreover, the introduction of independent adapters makes unlearning reversible and significantly reduces the unlearning costs. Finally, extensive experiments on three datasets across various unlearning scenarios demonstrate that FUSED's effectiveness is comparable to Retraining, surpassing all other baselines while greatly reducing unlearning costs.",
>   "文本2": "Erase or Hide? Suppressing Spurious Unlearning Neurons for Robust Unlearning\n\nLarge language models trained on web-scale data can memorize private or sensitive knowledge, raising significant privacy risks. Although some unlearning methods mitigate these risks, they remain vulnerable to \"relearning\" during subsequent training, allowing a substantial portion of forgotten knowledge to resurface. In this paper, we show that widely used unlearning methods cause shallow alignment: instead of faithfully erasing target knowledge, they generate spurious unlearning neurons that amplify negative influence to hide it. To overcome this limitation, we introduce Ssiuu, a new class of unlearning methods that employs attribution-guided regularization to prevent spurious negative influence and faithfully remove target knowledge. Experimental results confirm that our method reliably erases target knowledge and outperforms strong baselines across two practical retraining scenarios: (1) adversarial injection of private data, and (2) benign attack using an instruction-following benchmark. Our findings highlight the necessity of robust and faithful unlearning methods for safe deployment of language models.",
>   "query": "FUSED与Ssiuu在参数更新方式上有何不同？",
>   "answer": "FUSED先为对知识敏感的层构建稀疏遗忘适配器，并在不改动原始参数的情况下训练适配器，用剩余知识覆盖需遗忘的知识；Ssiuu则采用归因引导正则化，抑制虚假的负向影响，从而忠实移除目标知识。",
>   "quote1": "the adapters are trained without altering the original parameters",
>   "quote2": "employs attribution-guided regularization to prevent spurious negative influence"
>  },
>  {
>   "pid": "P2R27C005",
>   "文本1": "Continual Knowledge Consolidation LORA for Domain Incremental Learning\n\nDomain Incremental Learning (DIL) is a continual learning sub-branch that aims to address never-ending arrivals of new domains without catastrophic forgetting problems. Despite the advent of parameter-efficient fine-tuning (PEFT) approaches, existing works create task-specific LoRAs overlooking shared knowledge across tasks. Inaccurate selection of task-specific LORAs during inference results in significant drops in accuracy, while existing works rely on linear or prototype-based classifiers, which have suboptimal generalization powers. Our paper proposes continual knowledge consolidation low rank adaptation (CONEC-LoRA) addressing the DIL problems. CONEC-LoRA is developed from consolidations between task-shared LORA to extract common knowledge and task-specific LORA to embrace domain-specific knowledge. Unlike existing approaches, CONEC-LoRA integrates the concept of a stochastic classifier whose parameters are sampled from a distribution, thus enhancing the likelihood of correct classifications. Last but not least, an auxiliary network is deployed to optimally predict the task-specific LoRAs for inferences and implements the concept of a different-depth network structure in which every layer is connected with a local classifier to take advantage of intermediate representations. This module integrates the ball-generator loss and transformation module to address the synthetic sample bias problem. Our rigorous experiments demonstrate the advantage of CONEC-LoRA over prior arts in 4 popular benchmark problems with over 5% margins.",
>   "文本2": "Retrofit: Continual Learning with Bounded Forgetting for Security Applications\n\nModern security analytics are increasingly powered by deep learning models, but their performance often degrades as threat landscapes evolve and data representations shift. While continual learning (CL) offers a promising paradigm to maintain model effectiveness, many approaches rely on full retraining or data replay, which are infeasible in data-sensitive environments. Moreover, existing methods remain inadequate for security-critical scenarios, facing two coupled challenges in knowledge transfer: preserving prior knowledge without old data and integrating new knowledge with minimal interference.\nWe propose RETROFIT, a data retrospective-free continual learning method that achieves bounded forgetting for effective knowledge transfer. Our key idea is to consolidate previously trained and newly fine-tuned models, serving as teachers of old and new knowledge, through parameter-level merging that eliminates the need for historical data. To mitigate interference, we apply low-rank and sparse updates that confine parameter changes to independent subspaces, while a knowledge arbitration dynamically balances the teacher contributions guided by model confidence. Our evaluation on two representative applications demonstrates that RETROFIT consistently mitigates forgetting while maintaining adaptability. In malware detection under temporal drift, it substantially improves the retention score, from 20.2% to 38.6% over CL baselines, and exceeds the oracle upper bound on new data. In binary summarization across decompilation levels, where analyzing stripped binaries is especially challenging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization.",
>   "query": "在持续学习中，CONEC-LoRA与RETROFIT分别通过什么方式协调知识迁移与遗忘控制？",
>   "answer": "CONEC-LoRA在任务共享LoRA与任务专用LoRA之间进行知识整合，并借助随机分类器、预测任务专用LoRA的辅助网络和带局部分类器的不同深度结构来提升推断与分类；RETROFIT把已训练模型与新微调模型作为旧、新知识教师，通过参数级合并、局限于独立子空间的低秩稀疏更新以及按模型置信度进行的知识仲裁，在无需历史数据的情况下限制遗忘并保持适应能力。",
>   "quote1": "consolidations between task-shared LORA to extract common knowledge",
>   "quote2": "parameter-level merging that eliminates the need for historical data"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R27C001",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，需结合两篇论文才能比较客户端选择与FedDAPL的核心机制；未泄漏答案或逐字引文，两篇同属联邦学习异质性问题且具可比性，quote1、quote2均逐字来自对应文本并支撑答案要点。"
  },
  {
    "pid": "P2R27C003",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较ACI与APPDRE需两篇内容；未泄漏具体策略，两篇均涉及因果推断及高维可扩展性，具有真实可比关系，两条引文均逐字来自对应文本并支撑答案中的核心策略。"
  },
  {
    "pid": "P2R27C004",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，需两篇分别说明FUSED与Ssiuu的更新或正则化方式；未泄漏答案，两篇均属于知识遗忘方法且可比较参数处理差异，quote1、quote2均逐字出现于对应文本并支撑答案。"
  },
  {
    "pid": "P2R27C005",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，回答需同时涉及CONEC-LoRA与RETROFIT的持续学习机制；未泄漏答案或引文，两篇均围绕持续学习中的知识迁移与遗忘控制，quote1、quote2均逐字来自对应文本并支撑各自机制描述。"
  }
]
