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
>   "idx": 210,
>   "query": "候选价以何时可知的价格为准，决策时间点又是几点？窗口轴自动链把预检前移后，缺件会返回哪个rc，剩余唯一手工点是什么？",
>   "gold_answer": "候选价用当日开盘价、09:30已知，缺失则回退前收盘，决策时间为10:00；窗口轴自动链把预检前移后，缺件立即返回rc=2而不再白等，剩余唯一手工点只是起跑。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "the time series context. We demonstrate that ApolloPFN achieves state-of-the-art results across benchmarks, such as M5 and electric price forecasting, that contain exogenous inform"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "ss two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 ret"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    }
>   ]
>  },
>  {
>   "idx": 211,
>   "query": "当聚合时采用的单位与判据所依据的单位不一致时，报告只能给出什么、还必须并列哪两个分母？在补跑四项此前已声明却未执行的稳健性对照后，原判决和新增的口径缺陷分别是什么？",
>   "gold_answer": "A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "sults highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgent need for more robust defences against cross-modal threats."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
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
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    }
>   ]
>  },
>  {
>   "idx": 212,
>   "query": "在一次架构实测中，哪项执行限制被认定为真正瓶颈，哪个计数为空？该论文项目的自检现在共有多少项全部通过，且曾因一次期望值写错把子节字数从多少改成了多少？",
>   "gold_answer": "A：真正瓶颈是 top-3 执行上限，`by_gate` 为空（`execution`=67）。B：自检 14 项全绿；曾把 100 字子节误期望为“骨架”，实际应为“空”，已改 250 字。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "outer delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "ng with problem complexity, which demonstrates that even the state-of-the-art LLMs have limited ability to generate solutions or formal programs. We present our detailed analysis a"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Long-Context Drafting Does Not Require Long-Context Drafters"
>    }
>   ]
>  },
>  {
>   "idx": 213,
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration"
>    },
>    {
>     "doc_id": "arxiv:2612.09803",
>     "text": "ngs demonstrate the value of graph difficulty-based ordering while showing that easy-to-hard progression is not universally optimal."
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "Flash retains the \\mathcal{O}(1)\ndecoding time complexity of one-shot drafters by employing a two-stage approximation mechanism. TreeFlash achieves state-of-the-art performance acr"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "truction Proxy (WMDP) dataset within gemma-2-2b internals and use feature steering to reduce the model's ability to answer harmful questions while retaining its performance on harm"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    }
>   ]
>  },
>  {
>   "idx": 214,
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2509.25080",
>     "text": "ut but also the regression model's prediction, providing a task-aware reliability score. Across numerous scientific datasets, including PDE datasets, satellite imagery and brain tu"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "Large language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermi"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "Large Language Models (LLMs) with extended context windows promise direct reasoning over long documents, reducing the need for chunking or retrieval. Constructing annotated resourc"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "M, an adaptive workload selector, and a noise-aware multiple-imputation (NA+MI) procedure for confidence intervals from DP synthetic data. Because the workload is released once, th"
>    }
>   ]
>  },
>  {
>   "idx": 215,
>   "query": "在 16 个面中实际已经测量了几个面，首层命中为多少？新脚本默认给两路模型分别配置了什么标识，最大新增长度默认设为多少？",
>   "gold_answer": "A：已量 7 面，第 1 层命中 0（其余 9 面接线未核）。B：默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot；max_new 默认 3000。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "LoRA with far fewer trainable parameters. Across dense and mixture-of-experts models up to 284B parameters, naive nearest-rounding export can lose much of the fine-tuning gain on f"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "nd records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to $\\theta = 0.70$, we obtain five evolutionary generations, two new template famil"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "d. We propose quantization-aware scale training (QAST), which rounds updated scales onto the format's native grid in every forward pass so that the exported checkpoint matches the "
>    },
>    {
>     "doc_id": "arxiv:2609.39839",
>     "text": "two-stage rehearsal-free framework. DLEPEM allocates a task-specific LoRA-Expert for each incremental task to reduce cross-task interference, then combines frozen pre-trained-model"
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "the distinct nature of modalities - where text is strictly sequential and images are inherently hierarchical - we retain next-token prediction for text but adopt next-scale predict"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    }
>   ]
>  },
>  {
>   "idx": 216,
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "Text-to-image diffusion models can generate prohibited content, which motivates concept erasure through machine unlearning. Most erasure methods intervene at the text interface, th"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "eventing developers from easily controlling model behavior and capabilities. The use of Sparse Autoencoders (SAEs) has recently emerged as a potential method of unraveling represen"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2510.17480",
>     "text": "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "Multimodal large reasoning models (MLRMs) integrate visual inputs with textual and parametric knowledge, allowing sensitive information to be accessed through cross-modal associati"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    }
>   ]
>  },
>  {
>   "idx": 217,
>   "query": "预注册要检验老师的推理轨迹在全剂量下能否向学生迁移什么？此前 107 条结果为什么不能外推到全剂量？对流动性因子 S1 得到怎样的切换价值结论，基差因子 S2 又为什么只是功效不足而不能判定？",
>   "gold_answer": "A：检验老师推理轨迹能否把“执行”迁移给学生；此前只 107 条，与 1803 条模板剂量混杂，不能推到全剂量。B：S1 两态都出现，无切换价值；S2 因半样本事件 12~17 低于下限 15/20，属功效问题不可判，不等于基差不影响。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "effects as done traditionally, ACI solves an inverse problem via Bayesian data assimilation, thus tracing causes backward from observed effects with an implicit Bayesian hypothesis"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    }
>   ]
>  },
>  {
>   "idx": 218,
>   "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
>   "gold_answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "dels for challenging fluid dynamics problems. We also demonstrate that PiT-PO empowers small-scale models to outperform closed-source giants, democratizing access to high-performan"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "nable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    }
>   ]
>  },
>  {
>   "idx": 219,
>   "query": "在需要提交的图表清单里，校准、拒答和反事实类应包含哪些曲线或指标？否定词表收窄前，曾把多少条包含普通判断词的句子错误归为否定？",
>   "gold_answer": "需要列入的包括校准曲线、拒答P/R曲线、能力/遗忘矩阵热图、反事实翻转率、多样性曲线和消融表等；否定词表收窄前，宽表把38,469条含“没有/不是”的普通句误列为否定。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "al accuracy, while reasoning models reduce violations (13-26%) but systematically distort known facts to satisfy constraints and increase complete fabrication. This trade-off patte"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "Can we teach Large Language Models (LLMs) to refrain from hallucinating factual statements? In this paper we present a fine-tuning strategy that we call ConfQA, which can reduce ha"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "ildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby primin"
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "vated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gain"
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "amic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability through real-time hallucination detection and efficient error correction. DSVD int"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "Contextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulne"
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "This study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses"
>    }
>   ]
>  },
>  {
>   "idx": 220,
>   "query": "一项金融智能体编排实验的预注册文件何时冻结、由哪个脚本校验哈希？主评价里哪些字段只起硬闸作用而不计入主分，目的是什么？",
>   "gold_answer": "预注册文件在2026-12-10冻结，由scripts/thesis/analyze.py校验哈希；JSON schema、权重和日期字段只作硬闸，不进主分，目的是防止格式刷分。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "hree languages, demonstrating its effectiveness across various evaluation settings and linguistic contexts."
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    }
>   ]
>  },
>  {
>   "idx": 221,
>   "query": "一次正则排查中，所谓4个“有代码”的金标题实际是从哪里匹配出来的？三票多数显示的高教师一致率，在单次调用口径下应如何折算，差额来自什么？",
>   "gold_answer": "那4个所谓“代码”是提示词模板自身里的10000/100000000等数字片段被正则误吞，并非金标题中真有代码；教师的99.80%中有1.12个百分点来自三票选举增益（单票98.68%），单次调用口径应视为98.7%的模型。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2509.21413",
>     "text": "ally, NUFILT achieves state-of-the-art performance with minimal forgetting on both vision and NLP benchmarks, improving average accuracy by 4-7% over OPCM and WUDI-Merging, while n"
>    },
>    {
>     "doc_id": "arxiv:2602.13140",
>     "text": "ng, which fuses cutoff, neighbor gather, filter multiplication, and reduction to avoid materializing edge tensors in HBM; (3) flash aggregation, which reformulates scatter-add via "
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "hat evaluates the semantic correctness of formal theorems: a generated theorem is considered correct only if all dependent successor theorems compile successfully, analogous to int"
>    }
>   ]
>  },
>  {
>   "idx": 222,
>   "query": "在逐层logit lens诊断中，判断答案位于中层的阈值是什么？用manifest校验现有schema pilot时，为何出现系统提示不一致的报错，元数据写成了哪套旧提示？",
>   "gold_answer": "答案在L<20时若比随机token高≥0.5 nat，则判为中层计算；报manifest_system_mismatch是因manifest的system_prompt仍写RAW_SYSTEM旧代码提示，与raw语料里的系统提示不一致。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2601.21702",
>     "text": "We consider representation misdirection (RM), a class of LLM unlearning methods that achieves forgetting by manipulating the forget-representations, that is, latent representations"
>    },
>    {
>     "doc_id": "arxiv:2502.19982",
>     "text": "to take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adv"
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    }
>   ]
>  },
>  {
>   "idx": 223,
>   "query": "这套编排器中的约束校验与反馈调度属于什么模块，模块名是什么？外部检索池复测出现了什么故障，并被升级为什么性质的问题？",
>   "gold_answer": "约束校验与反馈调度是确定性模块，对应constraints_adapter.py和feedback.py，并非额外LLM agent；检索池复测仍healthy=1/5且pool_collapsed，连Bing调用也dedup_kept为0，同一现象在两个时点重现，性质从一次性升为复发性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "RegCL: Continual Adaptation of Segment Anything Model via Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifi"
>    },
>    {
>     "doc_id": "arxiv:2612.34595",
>     "text": "through scene-aware probabilistic sampling. Given 3D anchors constructed from image features and estimated geometry, our sampling module jointly learns anchor selection and spatial"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "h questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities an"
>    }
>   ]
>  },
>  {
>   "idx": 224,
>   "query": "这轮学生对照教师的评测为何只能判为无效，而不是平局或失败？公开部署在账号、角色与租户方面又设了什么隔离？",
>   "gold_answer": "该轮评测真失败比例极低，判决只能为VOID而不是TIE/LOSS，拿它比较学生与教师都无效；公测只有一个安装和一个SQLite数据集，没有用户账号、角色或多租户隔离。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "Distortion Instead of Hallucination: The Effect of Reasoning Under Strict Constraints"
>    },
>    {
>     "doc_id": "arxiv:2501.04409",
>     "text": "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2502.09638",
>     "text": "able approach to strategic red teaming, drawing inspiration from human red teamers, but also highlights jailbreaking-to-jailbreak as an overlooked failure mode of the safeguard. Sp"
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "ildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby primin"
>    },
>    {
>     "doc_id": "arxiv:2503.03684",
>     "text": "central server to crop the gradients that have the l lowest norms and h highest norms. TNBS functions as a screening tool to filter out potential malicious participants whose gradi"
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "This study reveals a critical safety blind spot in modern LLMs: learning-style queries, which closely resemble ordinary educational questions, can reliably elicit harmful responses"
>    },
>    {
>     "doc_id": "arxiv:2509.14297",
>     "text": "nse methods. This work exposes significant vulnerabilities of safety measures against learning-style elicitation, highlighting a critical challenge of fulfilling both helpfulness a"
>    },
>    {
>     "doc_id": "arxiv:2507.12652",
>     "text": "Federated Learning in Offline and Online EMG Decoding: A Privacy and Performance Perspective"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":210,"label":"Not","evidence":"top10均为无关英文论文片段，未出现09:30、10:00、rc=2或手工点等内容。","doc_ids":[]},
  {"idx":211,"label":"Not","evidence":"top10未涉及候选集、题面n与事实n、D-6等具体结论。","doc_ids":[]},
  {"idx":212,"label":"Not","evidence":"top10无top-3上限、by_gate为空、14项自检或字数修正信息。","doc_ids":[]},
  {"idx":213,"label":"Not","evidence":"top10未涉及12行阈值、≥11/12或工作区卷休眠与唤醒问题。","doc_ids":[]},
  {"idx":214,"label":"Not","evidence":"top10无权威分工硬软判断，也无WorkBuddy或i问财复核状态。","doc_ids":[]},
  {"idx":215,"label":"Not","evidence":"top10未出现已量7面、首层命中0、模型标识或max_new=3000。","doc_ids":[]},
  {"idx":216,"label":"Not","evidence":"top10未涉及v4 0.99使v5闸门不可达或资金流工具留痕规则。","doc_ids":[]},
  {"idx":217,"label":"Not","evidence":"top10无推理轨迹迁移、107/1803剂量或S1/S2切换价值信息。","doc_ids":[]},
  {"idx":218,"label":"Not","evidence":"top10未涉及前复权口径链、PIT行业分类、sector闸门或历史表。","doc_ids":[]},
  {"idx":219,"label":"Not","evidence":"top10未列校准/拒答/反事实图表，也无38,469条误判数据。","doc_ids":[]},
  {"idx":220,"label":"Not","evidence":"top10无预注册冻结日期、analyze.py哈希校验或硬闸字段信息。","doc_ids":[]},
  {"idx":221,"label":"Not","evidence":"top10未涉及金标题正则误匹配或教师三票折算98.7%的结论。","doc_ids":[]},
  {"idx":222,"label":"Not","evidence":"top10无logit lens中层阈值、manifest_system_mismatch或旧提示信息。","doc_ids":[]},
  {"idx":223,"label":"Not","evidence":"top10未涉及constraints_adapter.py、feedback.py或检索池复测故障。","doc_ids":[]},
  {"idx":224,"label":"Not","evidence":"top10无VOID/TIE/LOSS判决依据，也无账号、角色或租户隔离内容。","doc_ids":[]}
]
```
