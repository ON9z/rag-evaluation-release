# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及新语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于审计新语料是否泄漏旧结论，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 文本能完整回答旧 query 的核心问题，且答案与 gold_answer 的关键结论一致（不需要外部知识）；
> Partial：top10 文本包含与 gold_answer 相关的具体信息，但不足以完整回答/未覆盖关键结论；
> Not：top10 文本不能回答旧 query；
> 注意：不要仅因同主题/同术语就给 Partial；只有确实包含相关具体信息但不足时才 Partial。
> 只输出一个 ```json 代码块，数组，每项恰好 4 键：{"idx":0,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "idx": 135,
>   "query": "公告类学生评测第一路要达到什么成绩才算公平超越，不达标时怎么办？按异常处理与审计规范，约束不可判定或迭代超过 K=3 时应分别怎样处理，预注册哈希不一致时分析程序又如何？",
>   "gold_answer": "第一路用 announce/fintrace 两臂评测 150 条公告，只有超过 82% 且净提升至少 2σ 才算第一个公平超越，否则停止。约束不可判定时 fail closed，直接 REJECT/HALT；迭代超过 K=3 记失败、不静默接受；预注册哈希不一致时 analyze.py 拒绝出表，结果目录不可变。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "s in the frequency domain. This implies a crucial aspect of learning universal knowledge, one that has been overlooked by previous studies. Second, a novel Fourier knowledge attent"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributi"
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "dgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "vated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gain"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    }
>   ]
>  },
>  {
>   "idx": 136,
>   "query": "按既定方式运行 Qwen2.5-7B 学生评测时，臂与基座能否在开跑后更换，主要评测入口和输出文件是什么？若研究用到公告和指数数据，公告从何时开始有覆盖、此前状态如何，能否用记忆补，指数接口又覆盖哪些字段和标的？",
>   "gold_answer": "学生侧的臂与基座在开跑前写死，跑完不许更换；入口为 `exam_v4_student_eval.py`，使用 R_nf4 臂、指定 L0 的 adapter 和 Qwen2.5-7B-Instruct 快照，最大新生成 8192，输出到 `logs/tmp/_mc4/exam_v5_student_L0_s<seed>.json`。公告表 apocdata_announcements 只覆盖 2026-05-18 起，此前为 unknown，且不能用记忆补公告；指数接口覆盖 close、change_pct、pe、pb 且按 as_of，标的包括上证 000001 和创业板 399006。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "itly minimizes a novel notion of wall-time regret for each given query, corresponding to the empirical wall-time latency. Theoretical guarantees on the wall-time regret show that S"
>    },
>    {
>     "doc_id": "arxiv:2509.19244",
>     "text": "ration and editing tasks, seamlessly boosting generation quality with its understanding capabilities. Lavida-O achieves state-of-the-art performance on a wide range of benchmarks i"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "ReCoSplat: Autoregressive Feed-Forward Gaussian Splatting Using Render-and-Compare"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "ism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerativ"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "Code and data are available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2609.39839",
>     "text": "Dynamic LoRA-Experts and Prototype-Ensemble Matching for Class-Incremental Learning"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    }
>   ]
>  },
>  {
>   "idx": 137,
>   "query": "当行业一级分类有约两成多缺失、而策略又只在回测结束后按牛熊分别报告收益却不据此改变仓位时，中性化缺类和 regime 约束各应如何处理才不掩盖问题？",
>   "gold_answer": "行业字段缺失时不能静默丢弃，应把 NULL 单独作为一组参与中性化；regime 也不能只做事后分面，而应作为事前约束，例如把熊市空仓或减仓纳入进场条件，否则牛熊不对称造成的假阳性不会被提前排除。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.09113",
>     "text": "Benchmarking the Energy Savings with Speculative Decoding Strategies"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "e each task is a binary classification problem based on a discriminative pattern. We theoretically prove the effectiveness of task addition in simultaneously learning a set of irre"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "kes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama)"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "s biased estimates and thus leads to policies that can be harmful. To address this limitation, we employ causal sensitivity analysis and derive a semi-parametrically efficient esti"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "ly dismantles the decision region of the target class using the editing instructions, while the pull branch applies masked knowledge distillation to anchor the model's knowledge on"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    }
>   ]
>  },
>  {
>   "idx": 138,
>   "query": "在因子从观察状态迁移到接入再上线时为什么要重新接受当前市场状态和资金条件检验；另外，即便已固定行业名与标准波动率公式，若证据包含 21 根收盘却未说明哪 20 根用于波动率，会造成什么解释问题？",
>   "gold_answer": "每次状态迁移都要按当前 regime 和当前资金重新过约束，不能复用冻结时的静态快照。波动率窗口未写清是另一个层次的定义缺陷：在 21 根收盘的证据中未说明选用哪 20 根，相关代理误差主要来自窗口解释，不能直接归因于算错。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "rformance due to erroneous predictions in data-sparse regions. Here, we introduce and validate a fundamentally different paradigm of Physics-Informed Uncertainty, where the degree "
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2603.14271",
>     "text": "Toward Clinically Ready Foundation Models in Medical Image Analysis: Adaptation Mechanisms and Deployment Trade-offs"
>    }
>   ]
>  },
>  {
>   "idx": 139,
>   "query": "在 120 道拒答评测中，面对不可知题和格式错误样本应分别遵守什么规则，同时五项分析工具从被版本控制忽略的临时目录转为跟踪件这件事说明交付方式有何变化？",
>   "gold_answer": "不可知题必须严格输出 REFUSE，格式错误样本不能被剔除出统计；交付方面，五件工具已从被 gitignore 的临时目录提升为受版本控制的跟踪件。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summar"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "st discover acceptance criteria, data permissions, and hardware constraints in the discovery phase, then plan and execute a post-training recipe in the delivery phase. Across 15 mo"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    }
>   ]
>  },
>  {
>   "idx": 140,
>   "query": "当新旧两期覆盖矩阵不能直接相减、其差异只代表测量仪器变化时，如果 14 个构念中有 8 个的教师单票期望已经恰好等于 1，为什么整把尺的胜出上限只有约 0.43，而且学生接近满分时最可能打平？",
>   "gold_answer": "两期矩阵之差是仪器差而非系统差，不能当成系统进步。那 8 个构念上学生最好也只能达到 1.0，因此 Δ′≤0 恒成立；整把尺的正向只能来自剩余 6 个，并被 8 个零值稀释，所以理论上界为 6/14≈0.43，学生接近满分时最可能得到平局。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "al accuracy, while reasoning models reduce violations (13-26%) but systematically distort known facts to satisfy constraints and increase complete fabrication. This trade-off patte"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "Flash retains the \\mathcal{O}(1)\ndecoding time complexity of one-shot drafters by employing a two-stage approximation mechanism. TreeFlash achieves state-of-the-art performance acr"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "dgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    }
>   ]
>  },
>  {
>   "idx": 141,
>   "query": "采用可证等价的批处理方案时，行序、分组方式以及 loss 归一必须满足什么条件，且 k 应按什么顺序尝试；交易端等待成交和追价又受怎样的默认时长与次数限制？",
>   "gold_answer": "批处理方案要求行序与分组逐字不变，loss 按非 pad token 归一，从而与 batch=1 的 16 行均值数学等价；先试 k=2，只有 k=2 不 OOM 且显存有余时才考虑 k≥4。交易端默认等待 90 秒、最多重报价 1 次，即约 3 分钟。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Long-Context Drafting Does Not Require Long-Context Drafters"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "From Memorization to Reasoning in the Spectrum of Loss Curvature"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "t inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2512.03915",
>     "text": "ovide a theoretical framework for analyzing the Auxiliary-Loss-Free Load Balancing (ALF-LB) procedure -- proposed by DeepSeek's Wang et al. (2024) -- by casting it as a primal-dual"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "Mixture-of-Experts (MoE) models typically fix the number of activated experts k at both training and inference. However, real-world deployments often face heterogeneous hardware, f"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "cratic, narrowly-used structures involved in solving tasks like math and fact retrieval."
>    }
>   ]
>  },
>  {
>   "idx": 142,
>   "query": "构造需真实执行、不能手写中间参数的金标工具链时，若工具返回空结果，这类题如何处理；另外系统列出的学习器具体有哪五个？",
>   "gold_answer": "空返回的题必须当场丢弃并计数，不能留在分母里。列出的五个学习器是 trade_learner、sina_learner、web_learner、ant_learner 和 bilibili_learner。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "This paper introduces AdaServe, the first LLM serving system to support SLO customization through fine-grained speculative decoding. AdaServe leverages the logits of a draft model "
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "e dimensions that cannot be decoupled. We formalize this as structured skill composition: given a task and a skill library, predict an executable skill plan that jointly specifies "
>    }
>   ]
>  },
>  {
>   "idx": 143,
>   "query": "在决定是否继续尝试批大小优化前，中块推理速度应满足哪条预先写死的可证伪预测，若仍高于 30 ms/token 又该停止什么、转做什么实验；同时 v5 为什么不能只替换数字而要把题改成多步且有规则交互的程序？",
>   "gold_answer": "预测要求 F2′ 后中块在 Σn≈8k 时回到约 9 ms/token；若仍高于 30 ms/token，应停止继续堆优化，改做同块、两状态、各 20 步的受控实验。v5 之所以必须改变题型，是因为修掉工具性失败后教师真失败仅约 0.5%，可赢题太少而结构上无法测出超越，且原 8 个构念只是读表做一次算术，难度主要来自取整偶然性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "across multiple recursive draft steps. By integrating language-aware dynamic vocabulary compression into the MTP head, we further reduce computational overhead in the drafting proc"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "As large language models (LLMs) become increasingly powerful, the sequential nature of autoregressive generation creates a fundamental throughput bottleneck that limits the practic"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "Continual model merging integrates independently fine-tuned models sequentially without access to original training data, providing a scalable and efficient solution to continual l"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    }
>   ]
>  },
>  {
>   "idx": 144,
>   "query": "按建仓日索引的前向 h 日超额收益在给消费方使用时应平移多少，为什么不能像已经确定的已实现损益那样只平移一期；同时成本对等评测为何用教师三票均值作参考量，而不采用多数票？",
>   "gold_answer": "前向 h 日超额收益在 t 时尚未实现，要到 t+h 才确定，因此应使用 shift(h)，使所用窗口在 t 收盘时刚好走完；已实现损益当期已知，才用 shift(1)。成本评测用均值是为了给教师参考量降噪，而不是给被评对象加票；若改用多数票，测的就变成降噪能力，且会让单次调用的学生因方差吃亏。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "al accuracy, while reasoning models reduce violations (13-26%) but systematically distort known facts to satisfy constraints and increase complete fabrication. This trade-off patte"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "ewly fine-tuned models, serving as teachers of old and new knowledge, through parameter-level merging that eliminates the need for historical data. To mitigate interference, we app"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "s biased estimates and thus leads to policies that can be harmful. To address this limitation, we employ causal sensitivity analysis and derive a semi-parametrically efficient esti"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    }
>   ]
>  },
>  {
>   "idx": 145,
>   "query": "在 batch=1 时只按长度给样本分桶为什么不会改变总耗时、不能算真正干预；另外环境变量 FINAGENT_LLM_LIMIT 默认按什么口径把调用限制为多少次？",
>   "gold_answer": "batch=1 时每个前向只处理一行，总时间是各行耗时的求和，与行序无关；分桶只改变每步时长的方差，不改变总和，而且不存在跨行耦合，所以不是有效干预。FINAGENT_LLM_LIMIT 默认值为 10,3600，按每个 key/IP 对模型调用限流。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "tions, a process that introduces the risk of semantic information loss and unfaithful interpretation, an issue compounded by LLMs' challenges in capturing critical logical structur"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "Recent LLM agents benefit from skills for solving complex tasks. Skills encapsulate modular packages of procedural knowledge and instructions for performing specialized tasks, such"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "XShare: Collaborative in-Batch Expert Sharing for Faster MoE Inference"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "em. While recent work to this end has displayed positive results, most works have limited their treatment of multivariate time series problems to several independent univariate tim"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    }
>   ]
>  },
>  {
>   "idx": 146,
>   "query": "v3 相对 v2 的记录里 N 从 39 调到了多少；如果要交付对应的 v3 稀疏 pilot 的 Word 论文稿，稿中应具备哪些结构、图表和结果要素？",
>   "gold_answer": "N 从 39 调到 42。该 Word 论文稿应包含封面、目录、页码、4 幅图和结果表，内容为 v3 稀疏 pilot；另还有对应的 Markdown 源文。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "the distinct nature of modalities - where text is strictly sequential and images are inherently hierarchical - we retain next-token prediction for text but adopt next-scale predict"
>    },
>    {
>     "doc_id": "arxiv:2508.07165",
>     "text": "tion, progression prediction, and report generation. These tasks were evaluated on 32 public datasets and 5 private cohorts. PRISM consistently outperformed both non-pretrained mod"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "n flight while earlier replies are still outstanding, and the cloud rejects stale requests before the target-model forward pass (the asynchronous schedule). At the query level, an "
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "nced paradigm, explicitly decomposing the process into planning, execution, and revision stages to identify and refine unsupported claims. It employs minimal task-routing prompts t"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "Speculative decoding accelerates generation by drafting candidates and verifying them in parallel, yet state-of-the-art drafters (e.g., EAGLE) still require N sequential passes to "
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "ty-ratio refitting yields exact empirical balancing over the learned basis space.\nWe establish non-asymptotic convergence guarantees for density ratio estimation, with convergence "
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    }
>   ]
>  },
>  {
>   "idx": 147,
>   "query": "当某日 qfq 表的 PE_TTM/PB 与对照值偏差超过多少就要隔离，一个因财务数据缺口被隔离的样本具体缺了哪期报告；为防止 logits_to_keep 被静默忽略，起跑前探针和训练每步分别要断言什么？",
>   "gold_answer": "偏差超过 0.5% 就要隔离；600519 在 2024-04-26 因 finance_pit 当时最新只有 2023Q3（公告于 2023-10-21）而缺 2023 年报被隔离。起跑前用同一输入分别以 R 和 0 跑一次，断言两次 loss 差小于 1e-5；训练每步断言 R 等于 lab_slice 长度，不能以 loss 在下降作为通过标准。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2509.23688",
>     "text": "male) in training and 6-79 y (mean 19+/-13 y; 55 percent male) in validation, show that training on 15 sites and testing on 19 unseen sites yields superior cross-site generalizatio"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training procedures. Further analysis shows that LogicReward enhances reasoning faithfulness, i"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "Although LLMs exhibit strong reasoning capabilities, existing training methods largely depend on outcome-based feedback, which can produce correct answers with flawed reasoning. Pr"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    }
>   ]
>  },
>  {
>   "idx": 148,
>   "query": "本周若要决定是否换用更小模型，为什么不能仅凭参数少就认定更快、必须先测 3B 的哪些指标；而在一致性审计中哪一项虽数值一致却被指出把率写成了计数？",
>   "gold_answer": "必须先在本语料上测 3B 的 ms/token 和 K 层基线，不能凭“小模型更快”直接替换；方案是用 3B 做筛查臂、7B 做确认臂的两段式。被指出记号混用的是 C07：corrupt 为 53/80=66%，但原始记录写成 corrupt 66，数值一致却把率写成了计数。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "ir data suits TSFM approaches or whether simpler, cheaper models suffice. We demonstrate that \\Omega stratifies model performance predictably, offering a practical first-pass filte"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT-Eval benchmark. We find that large time series foundation models (TSFMs) systema"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2505.21930",
>     "text": "e fine-tuning performances of dataset combinations since methods like LoRA stay close to the base model. Hence, we use the gradients of the base model to estimate its behavior duri"
>    },
>    {
>     "doc_id": "arxiv:2501.17901",
>     "text": "ntation aims to provide richer information than purely sequence-based models and better efficiency than structural ones. Across 132 datasets, including LRGB and five other peptide "
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "n be executed at variable widths. This enables conditional computation not only over which experts are activated, but also over how much of each expert is utilized. Consequently, a"
>    }
>   ]
>  },
>  {
>   "idx": 149,
>   "query": "在文档清单中，哪份条目记载了 R1–R4 的模型剖析和 10 题、30 条 trace 的旧模型实验，哪份 36 格详细审计因体积大而需按节读且未列入本轮哈希表；另外，训练里能够使用 logits_to_keep 的唯一结构性依据是什么？",
>   "gold_answer": "前者是 docs/mc4-anatomy-r-20261212.md；后者是 docs/research/anatomy-thoroughness-audit-20261126.md。唯一结构性依据是 encode() 把监督段放在末尾连续区间，因此切最后 R 个位置恰好覆盖监督标签。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "se to propose ModHiFi, an algorithm for model modification that requires no training data or loss function access. ModHiFi-P, for structured pruning, achieves an 11% speedup over t"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "Open weight models, which are ubiquitous, rarely provide access to their training data or loss function. This makes modifying such models for tasks such as pruning or unlearning co"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "ward, a novel reward system that guides model training by enforcing step-level logical correctness with a theorem prover. We further introduce Autoformalization with Soft Unificati"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "nd records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to $\\theta = 0.70$, we obtain five evolutionary generations, two new template famil"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":135,"label":"Not","evidence":"候选均为无关论文片段，未涉及公告评测、异常处理或哈希校验规则。","doc_ids":[]},
  {"idx":136,"label":"Not","evidence":"候选未涉及Qwen学生评测入口、输出路径、公告覆盖期或指数接口。","doc_ids":[]},
  {"idx":137,"label":"Not","evidence":"候选未涉及行业缺失中性化，也未涉及牛熊regime事前约束。","doc_ids":[]},
  {"idx":138,"label":"Not","evidence":"候选未涉及因子状态迁移复核，也未涉及21根收盘与20根波动率窗口歧义。","doc_ids":[]},
  {"idx":139,"label":"Not","evidence":"候选未涉及拒答评测REFUSE、格式错误保留及五工具转跟踪件。","doc_ids":[]},
  {"idx":140,"label":"Not","evidence":"候选未涉及覆盖矩阵仪器差、8个构念或6/14上界及平局条件。","doc_ids":[]},
  {"idx":141,"label":"Not","evidence":"候选未涉及批处理行序分组、loss归一、k尝试顺序或交易等待限制。","doc_ids":[]},
  {"idx":142,"label":"Not","evidence":"候选未涉及金标工具链空返回处理，也未列出五个学习器。","doc_ids":[]},
  {"idx":143,"label":"Not","evidence":"候选未涉及中块推理9/30 ms预测、受控实验或v5题型改造原因。","doc_ids":[]},
  {"idx":144,"label":"Not","evidence":"候选未涉及前向h日收益shift、已实现损益或教师均值与多数票比较。","doc_ids":[]},
  {"idx":145,"label":"Not","evidence":"候选未涉及batch=1分桶耗时论证，也未涉及FINAGENT_LLM_LIMIT默认限流。","doc_ids":[]},
  {"idx":146,"label":"Not","evidence":"候选未涉及v3的N从39到42，也未涉及v3稀疏pilot Word论文稿要素。","doc_ids":[]},
  {"idx":147,"label":"Not","evidence":"候选未涉及qfq偏差隔离、财务缺口样本或logits_to_keep断言。","doc_ids":[]},
  {"idx":148,"label":"Not","evidence":"候选未涉及3B的ms/token与K层基线，也未涉及C07率与计数混淆。","doc_ids":[]},
  {"idx":149,"label":"Not","evidence":"候选未涉及两份文档条目、R1–R4旧实验或encode末尾监督段依据。","doc_ids":[]}
]
```
