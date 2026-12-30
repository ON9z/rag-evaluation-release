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
>   "idx": 225,
>   "query": "保留的那份改稿前快照为何不能删除，能否进入正文或被引用？因子孵化准入中，哪些已被证伪的方向明确不能进入？",
>   "gold_answer": "该快照是改稿前状态的证据，删掉后只剩记忆，故不得删，且不进正文、不引用、不改mtime、不重新生成；已被证伪的momentum、量比、形态、异动、北向等方向不进孵化。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2505.19855",
>     "text": "ng where information is modified to a refusal or \"empty set\" $\\emptyset$ response, signifying its removal. This paper thus investigates if knowledge editing techniques are strong b"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "unlearning offers a natural setting for studying this question, since removing the influence of some training examples may require preserving an association supported by others. By"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "on, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous "
>    },
>    {
>     "doc_id": "arxiv:2506.14262",
>     "text": "ntified by using the natural-gradient mismatch. We present many examples demonstrating how machines can learn to adapt quickly by using posterior correction."
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "y reduction across various DiT-based image and video generation models, while incurring negligible quality degradation."
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents"
>    },
>    {
>     "doc_id": "arxiv:2606.06685",
>     "text": "and spikes. Proximity attention point rendering (PAPR) instead carries no per-primitive shape; each pixel is recomposed at render time from the deformed primitives' positions, so t"
>    }
>   ]
>  },
>  {
>   "idx": 226,
>   "query": "这批957条蒸馏理由语料为何只能称为已就绪而非蒸馏完成？迁移实验判定成立的门槛是什么？",
>   "gold_answer": "957条还没进过任何训练，四臂链语料不含理由字段，所以只是语料就绪而非蒸馏完成；迁移成立需A−A′≥15且A>208。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice"
>    },
>    {
>     "doc_id": "arxiv:2605.13247",
>     "text": "in part because current MoE training allocates too many experts from the beginning, even though early-stage data may not fully utilize such capacity. Motivated by this, we propose "
>    },
>    {
>     "doc_id": "arxiv:2612.09803",
>     "text": "ngs demonstrate the value of graph difficulty-based ordering while showing that easy-to-hard progression is not universally optimal."
>    },
>    {
>     "doc_id": "arxiv:2506.14262",
>     "text": "ntified by using the natural-gradient mismatch. We present many examples demonstrating how machines can learn to adapt quickly by using posterior correction."
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "nced paradigm, explicitly decomposing the process into planning, execution, and revision stages to identify and refine unsupported claims. It employs minimal task-routing prompts t"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "al accuracy, while reasoning models reduce violations (13-26%) but systematically distort known facts to satisfy constraints and increase complete fabrication. This trade-off patte"
>    }
>   ]
>  },
>  {
>   "idx": 227,
>   "query": "在严格主判口径下，学生与教师的分差集中在什么现象，双方口语名比例各是多少？工具失败或未授权时应输出什么，且禁止哪种检索方式？",
>   "gold_answer": "严格主判下学生为212/200/194、教师67，差异集中于口语名：教师60/240（25.0%），学生4/240（1.7%）；工具失败或无授权应写unknown，并禁止浏览器WorkBuddy/live无日期WebSearch。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.15389",
>     "text": "are abundant while paired speech-label data are limited. Results show that LALMs already achieve competitive performance with text-only fine-tuning, highlighting their strong gener"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2509.15389",
>     "text": "Large Audio Language Models (LALMs) have emerged as powerful tools for speech-related tasks but remain underexplored for fine-tuning, especially with limited speech data. To bridge"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "Text-to-image diffusion models can generate prohibited content, which motivates concept erasure through machine unlearning. Most erasure methods intervene at the text interface, th"
>    },
>    {
>     "doc_id": "arxiv:2505.17568",
>     "text": "Audio Language Models (ALMs) have made significant progress recently. These models integrate the audio modality directly into the model, rather than converting speech into text and"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2509.15389",
>     "text": "Exploring Fine-Tuning of Large Audio Language Models for Spoken Language Understanding under Limited Speech Data"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "failures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's outp"
>    }
>   ]
>  },
>  {
>   "idx": 228,
>   "query": "当前引用面级合计应指向哪份复核位置？真正写龙虎榜的代码文件和另一个端点分别是什么？",
>   "gold_answer": "当前面级合计应引§复核58（docs/lifecycle-face-census-20261018.md:4848）；真正的龙虎榜写者是src/data/market/dragon_tiger.py，使用另一个端点RPT_DAILYBILLBOARD_DETAILSNEW。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "This paper introduces AdaServe, the first LLM serving system to support SLO customization through fine-grained speculative decoding. AdaServe leverages the logits of a draft model "
>    },
>    {
>     "doc_id": "arxiv:2512.09923",
>     "text": "Splatent: Splatting Diffusion Latents for Novel View Synthesis"
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2509.26076",
>     "text": "e in an agentic framework with tools like web search for literature review and mathematical software such as SageMath. Our results show that current LLMs can already solve a signif"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "upport long sequences, we propose a hybrid KV cache compression strategy combining early-layer truncation with chunk-level selective retention, reducing the KV cache size by over 9"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    }
>   ]
>  },
>  {
>   "idx": 229,
>   "query": "当交易所涨跌停价字段为空时，校验边界如何按参考价计算、容差多少？语料版本到训练步数的换算为何只能算“有生产者无消费者”？",
>   "gold_answer": "字段为空时按round(ref×(1±幅度),2)现算边界，比较容差1e-6；预检闸对该符号0命中，现状是有生产者无消费者，并非已接入。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "ivation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore m"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Long-Context Drafting Does Not Require Long-Context Drafters"
>    }
>   ]
>  },
>  {
>   "idx": 230,
>   "query": "当Q3d被标为无法计算时，为什么最终闭行判断不受计划中两处相反口径影响？研究对流程贡献与Alpha贡献分别下了什么结论？",
>   "gold_answer": "因为另有硬门把Q3d=not_computable单列为不许闭行条件，所以两处口径冲突不影响最终不可闭；研究结论是流程贡献成立、Alpha贡献不成立。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "NextFlow: Unified Sequential Modeling Activates Multimodal Understanding and Generation"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "SURFACEBENCH: Can Self-Evolving LLMs Find the Equations of 3D Scientific Surfaces?"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "em. While recent work to this end has displayed positive results, most works have limited their treatment of multivariate time series problems to several independent univariate tim"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2509.03800",
>     "text": "3D achieves state-of-the-art performance on zero-shot disease classification, report retrieval, and medical visual question answering, while transferring well to organ segmentation"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summar"
>    }
>   ]
>  },
>  {
>   "idx": 231,
>   "query": "把零回撤满分当作验收为何被斥为规则套利，合理的A股长期回撤目标与≤5%闸有什么冲突？标准多因子流程评估时为何不能只看累计收益，而要看哪类归因后的选择alpha？",
>   "gold_answer": "空仓即可得85.82分（排名81/407），13.41%回撤只掉约19分，因此这是规则套利而非模型变强；现实目标约15–25%回撤，≤5%闸对A股long-only不切实际。评估要看因子调整后的选择alpha，而非累计收益，因为后者会把风格暴露算成能力。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2512.03915",
>     "text": "ovide a theoretical framework for analyzing the Auxiliary-Loss-Free Load Balancing (ALF-LB) procedure -- proposed by DeepSeek's Wang et al. (2024) -- by casting it as a primal-dual"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2510.16077",
>     "text": "every layer is connected with a local classifier to take advantage of intermediate representations. This module integrates the ball-generator loss and transformation module to addr"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2506.15566",
>     "text": "Compositionality is one of the fundamental abilities of the human reasoning process, that allows to decompose a complex problem into simpler elements. Such property is crucial also"
>    },
>    {
>     "doc_id": "arxiv:2512.01358",
>     "text": "Furthermore, in the G1 \"Pick Apple to Bowl\" task, our contact-augmented model achieves a success rate of 94%, significantly outperforming the 48% achieved by standard fine-tuning a"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    }
>   ]
>  },
>  {
>   "idx": 232,
>   "query": "这套字段化矩阵里的三值各表示什么？哪类不成立时必须判定实验设计坏了并重做，且不得解释成近似等价？",
>   "gold_answer": "recomputed为本轮重跑同数，reprinted为仅重印结论且无可跑命令，no为连账行都没有；若E1/E2/E5任一不成立，就必须判实验设计坏了重做，不得说近似等价。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Long-Context Drafting Does Not Require Long-Context Drafters"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "3D Gaussian Splatting (3DGS) achieves state-of-the-art image quality and real-time performance in novel view synthesis but often suffers from a suboptimal spatial distribution of p"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "ModHiFi: Identifying High Fidelity predictive components for Model Modification"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "performance of quantized models, but previous methods often optimize low-rank subspaces or quantization components separately, without considering their synergy. To address this, w"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "SURFACEBENCH: Can Self-Evolving LLMs Find the Equations of 3D Scientific Surfaces?"
>    }
>   ]
>  },
>  {
>   "idx": 233,
>   "query": "dt_inst_net在六个市场维度上到底是符号翻转还是衰减，哪些状态更强？候选晋级时，哪种连续拒绝会要求改假设而不是调闸？",
>   "gold_answer": "dt_inst_net是fading而非sign-flip，六个市场维度全净正，且在低波、浅回撤、牛市时更强；连续2个候选被同一闸拒绝时要求改假设，不调闸。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core"
>    },
>    {
>     "doc_id": "arxiv:2509.22263",
>     "text": "Erase or Hide? Suppressing Spurious Unlearning Neurons for Robust Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    }
>   ]
>  },
>  {
>   "idx": 234,
>   "query": "这套流水线的来源适配器是否只服务某一个问答来源，统一环节是什么？当前Docker镜像为何采用只读快照？",
>   "gold_answer": "来源适配器不是新发明一套，也不只服务i问财，而是现有raw→clean→audit→step_records→buckets流水线的补充，统一硬闸面向所有相关来源；Docker beta把panel/*.json烤进只读镜像，不必依赖/mnt/workspace持久卷。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "h questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities an"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "tomated and unified pipeline. Extensive experiments on 12 diverse datasets across 11 critical segmentation categories show that CLAPS achieves performance on par with specialized e"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "for future work, emphasizing the potential of feed-forward approaches to advance the state of the art in 3D vision."
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2509.06467",
>     "text": "e, whose powerful visual features can serve as a robust prior for multiple medical tasks. This opens promising future directions, such as leveraging its features to enforce multivi"
>    },
>    {
>     "doc_id": "arxiv:2509.06467",
>     "text": "as in whole-slide images (WSIs), electron microscopy (EM), and positron emission tomography (PET). Furthermore, we observe that DINOv3 does not consistently follow the scaling law "
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "that unlearning by design enables fast, deployment-oriented unlearning while preserving predictive performance."
>    },
>    {
>     "doc_id": "arxiv:2606.06685",
>     "text": "and spikes. Proximity attention point rendering (PAPR) instead carries no per-primitive shape; each pixel is recomposed at render time from the deformed primitives' positions, so t"
>    },
>    {
>     "doc_id": "arxiv:2512.10293",
>     "text": "DeepDRR datasets indicate superior SSIM and LPIPS performance, while runtime assessments confirm its viability for interactive applications. Disentangled360 facilitates mixed-reali"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "truction Proxy (WMDP) dataset within gemma-2-2b internals and use feature steering to reduce the model's ability to answer harmful questions while retaining its performance on harm"
>    }
>   ]
>  },
>  {
>   "idx": 235,
>   "query": "计算中证1000成分市值分位时为何缺少可用成分表，数据库里只有哪类概念表？mom120与慢复合分的正交性用什么指标衡量，相关值多少？",
>   "gold_answer": "market_data.db全库没有指数成分股表，只有概念成分快照concept_member_snapshot，index_daily也无成分名单；mom120与slow用逐日rank相关衡量，值仅+0.0073，近乎正交。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "MoE-Spec: Expert Budgeting for Efficient Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2510.13080",
>     "text": "s a hand image with six fingers, despite such patterns being absent from the training data. To this end, we construct a dataset suite CountHalluSet, with well-defined counting crit"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2501.17901",
>     "text": "ntation aims to provide richer information than purely sequence-based models and better efficiency than structural ones. Across 132 datasets, including LRGB and five other peptide "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "ir data suits TSFM approaches or whether simpler, cheaper models suffice. We demonstrate that \\Omega stratifies model performance predictably, offering a practical first-pass filte"
>    }
>   ]
>  },
>  {
>   "idx": 236,
>   "query": "外部复核意见规定，只有满足哪些条件才允许把PEAD升级为成立？本轮GATE PASS为何被判无效，在两个干净族上学生是否占优？",
>   "gold_answer": "只有重新预注册后的完整门满足PIT placebo绝对值小、NW≥2.5、聚类≥3，才可升级；GATE PASS因窗口题面缺陷贡献25条b而无效，两个干净族上学生不占优。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.19134",
>     "text": "sults highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgent need for more robust defences against cross-modal threats."
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2610.39180",
>     "text": "d by subsequent experiences, enabling online composition. Subgoal-level outcome attribution further enables failure utilization: failed trajectories can still contribute verified l"
>    },
>    {
>     "doc_id": "arxiv:2611.38572",
>     "text": "AdaTree: Serving-Aware Adaptive Tree Construction for Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "st discover acceptance criteria, data permissions, and hardware constraints in the discovery phase, then plan and execute a post-training recipe in the delivery phase. Across 15 mo"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "l three benchmarks, with one forward pass instead of one per task and about 11x less energy consumption. Finally, a controlled study shows that isolating knowledge in separate adap"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "HalluClean: A Unified Framework to Combat Hallucinations in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    }
>   ]
>  },
>  {
>   "idx": 237,
>   "query": "大模型作答之前，可复算任务里的代码要先产出多少只带结构化字段的候选？",
>   "gold_answer": "先按给定日期、股票池等做硬筛选，输出20–50只附结构化字段的候选。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT-Eval benchmark. We find that large time series foundation models (TSFMs) systema"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "d. We propose quantization-aware scale training (QAST), which rounds updated scales onto the format's native grid in every forward pass so that the exported checkpoint matches the "
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "st discover acceptance criteria, data permissions, and hardware constraints in the discovery phase, then plan and execute a post-training recipe in the delivery phase. Across 15 mo"
>    },
>    {
>     "doc_id": "arxiv:2505.13252",
>     "text": "s, we systematically evaluate 6 LLMs, including 4 large reasoning models with inference-time scaling, paired with 5 pipelines, including 2 types of formalism. We show that in zero-"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "nd records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to $\\theta = 0.70$, we obtain five evolutionary generations, two new template famil"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    }
>   ]
>  },
>  {
>   "idx": 238,
>   "query": "在所述月度配置里，按八成把握，能发现的最小真实 alpha 门槛是多少？",
>   "gold_answer": "约1.1%/期以上；更小的真alpha本仪器会漏。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "failures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's outp"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    },
>    {
>     "doc_id": "arxiv:2510.22008",
>     "text": "% AUROC, 79.16% accuracy). The framework also achieved 77.42% accuracy for enzyme classification and 86.04% accuracy for protein family classification. DPEB supports multiple graph"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2603.29943",
>     "text": "o counts. To support this analysis, we build EC-Bench, an evidence-annotated evaluation suite with 152 untrimmed videos longer than 30 minutes, 1,699 open-ended queries across six "
>    },
>    {
>     "doc_id": "arxiv:2504.16918",
>     "text": "izes multi-agent collaboration, and our experiments confirm that combining diverse models leads to performance gains. Our approach attains 88.1% accuracy on the NLP4LP dataset and "
>    },
>    {
>     "doc_id": "arxiv:2509.23688",
>     "text": "male) in training and 6-79 y (mean 19+/-13 y; 55 percent male) in validation, show that training on 15 sites and testing on 19 unseen sites yields superior cross-site generalizatio"
>    },
>    {
>     "doc_id": "arxiv:2606.00535",
>     "text": "a range of well-established VLMs show that DREAM-S achieves up to a 3.85\\times speedup compared to standard decoding approaches and significantly outperforms existing SD baselines."
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    }
>   ]
>  },
>  {
>   "idx": 239,
>   "query": "遇到那四条仍标为没做的旧记录时，后续接手人该看哪份材料？",
>   "gold_answer": "以本文件为准；旧结论页只插入引用块，未改动正文、数字和结论。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2508.03365",
>     "text": "count for both acoustic and linguistic information."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2612.38485",
>     "text": "PASTree: Pairwise-Scored Tree-Based Speculative Decoding for Block-Parallel Drafters"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    },
>    {
>     "doc_id": "arxiv:2506.05327",
>     "text": "Revisiting Depth Representations for Feed-Forward 3D Gaussian Splatting"
>    },
>    {
>     "doc_id": "arxiv:2601.08078",
>     "text": "Exploiting DINOv3-Based Self-Supervised Features for Robust Few-Shot Medical Image Segmentation"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "ReCoSplat: Autoregressive Feed-Forward Gaussian Splatting Using Render-and-Compare"
>    },
>    {
>     "doc_id": "arxiv:2501.08326",
>     "text": "Omni-RGPT: Unifying Image and Video Region-level Understanding via Token Marks"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":225,"label":"Not","evidence":"top10均为无关arXiv摘要，未涉及快照保留、引用限制或已证伪方向。","doc_ids":[]},
  {"idx":226,"label":"Not","evidence":"top10未提及957条语料、四臂链或A−A′≥15、A>208门槛。","doc_ids":[]},
  {"idx":227,"label":"Not","evidence":"top10无学生/教师判分与口语名比例，也无unknown及检索禁令。","doc_ids":[]},
  {"idx":228,"label":"Not","evidence":"top10未出现复核58、龙虎榜代码文件或另一端点信息。","doc_ids":[]},
  {"idx":229,"label":"Not","evidence":"top10未涉及涨跌停边界公式、1e-6容差或有生产者无消费者。","doc_ids":[]},
  {"idx":230,"label":"Not","evidence":"top10未提及Q3d、闭行硬门或流程/Alpha贡献结论。","doc_ids":[]},
  {"idx":231,"label":"Not","evidence":"top10未涉及零回撤评分、A股回撤目标或因子调整选择alpha。","doc_ids":[]},
  {"idx":232,"label":"Not","evidence":"top10未解释三值矩阵，也未提及E1/E2/E5重做规则。","doc_ids":[]},
  {"idx":233,"label":"Not","evidence":"top10未涉及dt_inst_net、fading或连续两次同闸拒绝。","doc_ids":[]},
  {"idx":234,"label":"Not","evidence":"top10未说明来源适配器、统一硬闸或Docker只读快照。","doc_ids":[]},
  {"idx":235,"label":"Not","evidence":"top10未提及中证1000、concept_member_snapshot或+0.0073。","doc_ids":[]},
  {"idx":236,"label":"Not","evidence":"top10未提及PEAD、GATE PASS、窗口缺陷或两个干净族。","doc_ids":[]},
  {"idx":237,"label":"Not","evidence":"top10未给出20–50只结构化字段候选的要求。","doc_ids":[]},
  {"idx":238,"label":"Not","evidence":"top10未涉及月度配置下约1.1%/期的alpha发现门槛。","doc_ids":[]},
  {"idx":239,"label":"Not","evidence":"top10未提及四条旧记录、引用块或应以本文件为准。","doc_ids":[]}
]
```
