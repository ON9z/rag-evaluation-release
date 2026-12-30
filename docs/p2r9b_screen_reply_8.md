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
>   "idx": 105,
>   "query": "这个量化系统顶层由哪些 fetcher 分别负责融券、北向和期货基差；其因子回测默认入场路径又用收盘才知的哪项全日涨跌来判断涨停买不进，本应改用哪项开盘即知指标？",
>   "gold_answer": "融券由 margin_fetcher 负责，北向由 northbound_fetcher/northbound_deal 负责（24/8 停披露），期货基差由 futures 负责。默认的 entry_lag=1 路径用 entry_chg——入场日 t+1 的全日涨跌幅、收盘才知——判断涨停买不进；本应改用已经算好的开盘即知指标 entry_gap = open/pre_close − 1，而它此前只在 entry_lag=0 分支使用。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2506.12597",
>     "text": "rmance on common instruction-tuning benchmarks while maintaining an optimal performance-compute trade-off compared to all baselines."
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "TreeFlash: Parallel AR-Approximation for Faster Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    }
>   ]
>  },
>  {
>   "idx": 106,
>   "query": "一次面数复核把对旧版的改动定成几处而不是两处；按既有预注册标准，high 层还需满足哪些检查、经济下限冻结为多少并登记到哪里，而一份仍是裸 markdown 的冻结条款为何没有强制力？",
>   "gold_answer": "对旧版是 6 处订正，不是 2 处。既有预注册标准要求 tier，high 层还需 construct_data_check、oos_lock 和 power，经济下限冻结为 0.6%/年，并登记到 docs/v3-preregistry.jsonl 哈希链登记簿。当前文档仍是裸 markdown、无哈希、无 tier，所以该冻结条款不在自动通路上，没有任何东西强制它。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "ModHiFi: Identifying High Fidelity predictive components for Model Modification"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "upport long sequences, we propose a hybrid KV cache compression strategy combining early-layer truncation with chunk-level selective retention, reducing the KV cache size by over 9"
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "Augmented Projection Pursuit for Debiased High-Dimensional Causal Inference"
>    },
>    {
>     "doc_id": "arxiv:2511.12304",
>     "text": "priors for real-time and high-fidelity re-simulation on public urban roads. Specifically, we introduce a controllable LiDAR generation model conditioned on coarsely extrapolated re"
>    },
>    {
>     "doc_id": "arxiv:2506.23611",
>     "text": "3D Gaussian Splatting (3DGS) is a powerful alternative to Neural Radiance Fields (NeRF), excelling in complex scene reconstruction and efficient rendering. However, it relies on hi"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2601.21702",
>     "text": "if one can somehow identify a one-dimensional representation corresponding to a high-level concept, the linear representation hypothesis enables linear operations on this concept v"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    }
>   ]
>  },
>  {
>   "idx": 107,
>   "query": "一次跨实现相减把列口径差报成多少、真值是多少，修复时怎样保证分解的两半可比；在已经有同语料、同适配器、贪心解码且样本数为 203 的量化对照后，真正尚未核清的是哪些方面，为什么不应重跑 96 题对照？",
>   "gold_answer": "跨实现混比把列口径差报成 3,089，真值是 3,090；修复要求分解的每一半都在同一实现内计算，并断言两套实现算出的列口径差必须相同。量化方面真正未核的是单 seed、单量级以及是否泛化；96 题对照不应重跑，因为 bf16 对 nf4 的对照已经在 N=203 上做过。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "idates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdic"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    }
>   ]
>  },
>  {
>   "idx": 108,
>   "query": "策略扫描中选股比例被固定成多少，只测过哪两端而还有哪些分位或权重方案没扫；数据审核里老师批量照抄哪两个自报字段、出现多少条自报不实，使 i问财 fast 不能用作哪类训练数据？",
>   "gold_answer": "选股比例固定为 0.10，只测过 top/bottom 10%，遗漏了 top 5%、top 20%、市值权和逆波动率权。老师仍照抄 weights_sum:100、dates_after_cutoff:0，共出现 10 条 self_report_false；严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "nd records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to $\\theta = 0.70$, we obtain five evolutionary generations, two new template famil"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "sentative applications demonstrates that RETROFIT consistently mitigates forgetting while maintaining adaptability. In malware detection under temporal drift, it substantially impr"
>    },
>    {
>     "doc_id": "arxiv:2602.13140",
>     "text": "ng, which fuses cutoff, neighbor gather, filter multiplication, and reduction to avoid materializing edge tensors in HBM; (3) flash aggregation, which reformulates scatter-add via "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "that unlearning by design enables fast, deployment-oriented unlearning while preserving predictive performance."
>    }
>   ]
>  },
>  {
>   "idx": 109,
>   "query": "引用式微调后，代码算子的 calc final 与错上下文弃答分别从多少提升到多少；抗遗忘判定改用哪五项题自身字段，并已核出 1095 题中 pair 和 sub_axis 各有多少桶、多少题为空？",
>   "gold_answer": "calc final 从 20% 升到 100%，错上下文弃答从 0% 升到 93.3%。抗遗忘判定改用 type、id_family、pair、sub_axis、has_slot 五项题自身字段（无槽题 has_slot=false 也在其中）；在 1095 行中，pair 和 sub_axis 各有 18 桶，146 题为 None。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "Assimilative Causal Inference"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "tions show that HaluNet improves answer-level risk ranking across in-domain and out-of-domain settings. On a 300-example human evaluation, HaluNet achieves 0.874 AUROC and 0.869 AU"
>    }
>   ]
>  },
>  {
>   "idx": 110,
>   "query": "当某方面没有判决件而被列为 N/A 时，能否据此认定它不成立？在过程级差距评估中，人工金标与 LLM-judge 如何分工，低于 15 个百分点应改作什么检验？",
>   "gold_answer": "不能；N/A 不等于不成立，没有判决件只是 (B) 无从对拍，与“对拍了但没过”是两件事。过程级差距的真实金标为人工双标、裁决加 κ，LLM-judge 仅作盲化、校准、交叉等辅助；小于 15pp 时作等效性或非劣检验并报告 CI。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "om one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-state information, allowing probabilistic, distributional, and semantic evidence to"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2504.10331",
>     "text": "ian. Compared to state-of-the-art NeRF-based methods, LL-Gaussian achieves up to 2,000 times faster inference and reduces training time to just 2%, while delivering superior recons"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "by 82%. FastMTP requires only lightweight training and seamlessly integrates with existing inference frameworks, offering a practical and rapidly deployable solution for accelerati"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "LLM coding agents can increasingly automate model post-training, but whether they can act as forward-deployed engineer (FDE) agents, discovering customer requirements and turning t"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 111,
>   "query": "已经通过 PIT 硬门禁的 25 题、459 条 step_records 属于哪一种 D1 口径？为什么当前 70 个样本不能算作这种 CoT，且这类口径只在哪个字段计损失？",
>   "gold_answer": "属于 D1-CoT，即 S1–S11 step_records，而不是 D1-schema 字段块。当前 70 个样本只是 5 条 memo 字段块，不是 CoT，pilot 仅属 smoke；损失只在 target_step 计入。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.21336",
>     "text": "n on 70 internal and 14 external datasets demonstrated the state-of-the-art performance of UniBiomed in diverse biomedical tasks, including image segmentation, disease recognition,"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "Embodied Chain-of-Thought (CoT) reasoning has significantly enhanced Vision-Language-Action (VLA) models, yet current methods rely on rigid templates to specify reasoning primitive"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "dels for challenging fluid dynamics problems. We also demonstrate that PiT-PO empowers small-scale models to outperform closed-source giants, democratizing access to high-performan"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    }
>   ]
>  },
>  {
>   "idx": 112,
>   "query": "在说明与旧结论的关系时，哪个例外只在流动品种上成立？同时，在老师条件准确率 0.95 的情况下，为什么六个 session 中至少五个命中且 p 值低于 0.05 的符号检验在结构上难以达到？",
>   "gold_answer": "唯一例外是 E10 在流动品种上通过。该符号检验在 n=6 时只有六个 session 全部命中才能通过，因为 2/64=0.031；而在条件准确率 0.95 的现实下，任何一个饱和 session 都会带来一个负分，所以该判据结构上不可达。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ions arrive in sessions apart from their verdicts, Tether's downstream unsafe publication rate rises to 9.4-22.1%, and a weak writer that misses edges loses safety in the same way."
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "Large language models (LLMs) currently suffer from parameter entanglement, where general reasoning capabilities (logic) and specific factual knowledge (facts) exist in a superposit"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    }
>   ]
>  },
>  {
>   "idx": 113,
>   "query": "八个因子只使用当月及之前的信息、以次月收益为标签时，每月横截面如何处理？另外，在 v5 预注册实验中，老师跑完后的准确率仍高于多少，结果会被直接判作废且不得再解释成学生不够强？",
>   "gold_answer": "每月横截面做 1%/99% winsor 处理并做 z 标准化；同时所有因子仅用当月及以前信息，next_ret 是次月收益。若 v5 跑完后老师准确率仍高于 0.99，就判为 VOID，且不得再解释成学生不够强。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2504.16918",
>     "text": "izes multi-agent collaboration, and our experiments confirm that combining diverse models leads to performance gains. Our approach attains 88.1% accuracy on the NLP4LP dataset and "
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learnin"
>    },
>    {
>     "doc_id": "arxiv:2603.29943",
>     "text": "4% Counting accuracy, compared with human performance of 78.57% and 82.97%, respectively. Our analyses show that counting errors are rarely isolated arithmetic mistakes: Enumeratio"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    }
>   ]
>  },
>  {
>   "idx": 114,
>   "query": "跨文件统计时为什么面数不能简单相加？在检查上下文轴时，闸自报的 manifest 份数与树里的实际份数分别是多少，为什么输出上看不出“闸对但分母不对”这两件事的差别？",
>   "gold_answer": "因为跨文件计数与分母不同，出现 15、16、23 面等情况，不能相加。闸自报 19 份 manifest，树里有 129 份；这是“做了没接”，即闸本身对但分母不对，输出无法区分两者差别，且相关判据件不在自动通路上。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "ivation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore m"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Block-diffusion drafters have recently shown strong potential for speculative decoding by predicting multiple future-token distributions in a single forward pass. To exploit these "
>    }
>   ]
>  },
>  {
>   "idx": 115,
>   "query": "在把老师输出作为比较对象之前，其版本、提示、工具和日期必须先处理到何种状态？而把单一大模型扩展为简化多智能体乃至完整七角色后，是否换来了收益增量或回撤下降？",
>   "gold_answer": "必须先冻结老师版本、提示、工具和日期，才能比较。增加架构复杂度没有带来收益增量；可追溯性虽有提升，但没有减少回撤。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "Soup to go: mitigating forgetting during continual learning with model averaging"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "y reduction across various DiT-based image and video generation models, while incurring negligible quality degradation."
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Diffusion Transformers (DiT) have emerged as a widely adopted backbone for high-fidelity image and video generation, yet their iterative denoising process incurs high computational"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "Continued pretraining enables language models to adapt to new domains and knowledge, but often at the cost of forgetting previously acquired capabilities. Replay can mitigate this "
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "In continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced "
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    }
>   ]
>  },
>  {
>   "idx": 116,
>   "query": "既然改用基准只会让结果小幅变化、完全不用基准仍约 4.23%，且前期动量分三档也不塌，这类发现能否在 v3 实验中被写成最终确证？为什么？",
>   "gold_answer": "不能。v3 只是稀疏 pilot，不是 5 日步长全量确认性实验；本章不把 pilot 写成最终确证。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "and semi-synthetic experiments, we demonstrate the utility of our proposed method."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Benchmarking Testing in Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "refixes to enhance pass rates under constrained sampling passes. Experiments on miniF2F and ProofNet demonstrate that our EconProver achieves comparable performance to baseline met"
>    }
>   ]
>  },
>  {
>   "idx": 117,
>   "query": "发布 ModelScope 的 Docker 创空间时，在设置 Secrets、点击上线并查看构建日志之后，应打开什么形式的地址检查？而 schema 拆分文件里训练集和开发集各有多少样本，为什么该划分不算正式盲测？",
>   "gold_answer": "应打开 `https://modelscope.cn/studios/<user>/<studio>` 检查。拆分文件里 train 269、dev 66 个样本，按 record/question_id 每 5 个取一个；其 note 明确写着 pilot split, not formal blind，所以不是正式盲测。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "Text-to-image diffusion models can generate prohibited content, which motivates concept erasure through machine unlearning. Most erasure methods intervene at the text interface, th"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations"
>    },
>    {
>     "doc_id": "arxiv:2612.41086",
>     "text": "Machine learning has driven much of the recent progress in materials science, from experimental characterization to in silico property prediction. A key limitation, however, is poo"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "tomated and unified pipeline. Extensive experiments on 12 diverse datasets across 11 critical segmentation categories show that CLAPS achieves performance on par with specialized e"
>    },
>    {
>     "doc_id": "arxiv:2509.03800",
>     "text": "3D achieves state-of-the-art performance on zero-shot disease classification, report retrieval, and medical visual question answering, while transferring well to organ segmentation"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "Code and data are available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "Continual model merging integrates independently fine-tuned models sequentially without access to original training data, providing a scalable and efficient solution to continual l"
>    }
>   ]
>  },
>  {
>   "idx": 118,
>   "query": "按预注册筛选标准为何没有因子进入候选池，vol12 具体差在哪一项？另外，构造跨年二阶梯度的意外信号时，常规情况与第 1 季度分别需要几个历史点？",
>   "gold_answer": "没有因子能全部通过标准；vol12 仅方向稳定且分组单调，但 LS t=0.71，过不了 LS NW |t|>2，因此候选池为空，后续组合检验改用全部因子等权或 Agent 权重作对照。跨年二阶差分信号常规需要四点，q=1 时只需两点。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "In many time series forecasting settings, the target time series is accompanied by exogenous covariates, such as promotions and prices in retail demand; temperature in energy load;"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "Accelerating Time Series Foundation Models with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "nstrained environments. In response to this growing tension between versatility and affordability, we propose SEMPO, a novel lightweight foundation model that requires pretraining "
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "Flash retains the \\mathcal{O}(1)\ndecoding time complexity of one-shot drafters by employing a two-stage approximation mechanism. TreeFlash achieves state-of-the-art performance acr"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "spired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending "
>    }
>   ]
>  },
>  {
>   "idx": 119,
>   "query": "在冒烟只覆盖前 3,000 个按 code 排序的有偏事件子集、尚未跑主口径结果时，为什么要补写脏值规则的作用域澄清？同一批审查里，哪个脚本中的什么判断被指全仓无出处，而且没有进入自身的 11/11 自测？",
>   "gold_answer": "因为冒烟对账抓到了一处预注册未覆盖的歧义。被指出的是 `_exam_band_judge_20261023.py:336` 中的 `n_used < 6`，它全仓无出处，而且不在该脚本自己的 11/11 自测里。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memor"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "idates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdic"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":105,"label":"Not","evidence":"top10均为投机解码等无关论文，无fetcher、entry_chg或entry_gap信息。","doc_ids":[]},
  {"idx":106,"label":"Not","evidence":"top10未涉及面数复核、high层检查、0.6%下限或哈希登记。","doc_ids":[]},
  {"idx":107,"label":"Not","evidence":"top10无3,089/3,090、列口径修复或203题量化对照信息。","doc_ids":[]},
  {"idx":108,"label":"Not","evidence":"top10未涉及选股比例、分位权重方案或i问财自报不实。","doc_ids":[]},
  {"idx":109,"label":"Not","evidence":"top10无calc final/错上下文提升数据，也无pair、sub_axis桶信息。","doc_ids":[]},
  {"idx":110,"label":"Not","evidence":"top10未说明N/A含义、人工金标与LLM-judge分工或等效检验。","doc_ids":[]},
  {"idx":111,"label":"Not","evidence":"仅泛泛提及CoT，未涉及D1-CoT、step_records或target_step损失。","doc_ids":[]},
  {"idx":112,"label":"Not","evidence":"top10无E10流动品种例外，也未讨论n=6符号检验不可达。","doc_ids":[]},
  {"idx":113,"label":"Not","evidence":"top10无winsor/z标准化处理，也无v5老师准确率0.99作废规则。","doc_ids":[]},
  {"idx":114,"label":"Not","evidence":"top10未涉及跨文件面数、manifest 19/129或自动通路问题。","doc_ids":[]},
  {"idx":115,"label":"Not","evidence":"top10无冻结老师版本提示工具日期，也无多智能体收益/回撤结论。","doc_ids":[]},
  {"idx":116,"label":"Not","evidence":"top10未涉及v3稀疏pilot、基准变化或4.23%等结论。","doc_ids":[]},
  {"idx":117,"label":"Not","evidence":"top10无ModelScope Docker检查地址，也无269/66或pilot blind信息。","doc_ids":[]},
  {"idx":118,"label":"Not","evidence":"top10未涉及预注册筛选、vol12的LS t值或跨年二阶差分点数。","doc_ids":[]},
  {"idx":119,"label":"Not","evidence":"top10无脏值规则作用域、相关脚本判断或11/11自测信息。","doc_ids":[]}
]
```
