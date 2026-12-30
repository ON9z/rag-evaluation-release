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
>   "idx": 120,
>   "query": "一个候选因子要满足“可归因”，需要满足什么增量与中性化后的条件？配套的功效/样本量脚本在本轮自测通过后，MDE 为 0.15 与 0.10 的评估对分别是多少，其中 0.15 含 20% 余量时又是多少？",
>   "gold_answer": "可归因要求它不能是别的因子的马甲，即组合增量要大于 0，且中性化后仍存活。功效/样本量脚本自测给出 MDE 0.15 时评估对为 84.8，含 20% 余量为 107；MDE 0.10 时为 193.8。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2510.22008",
>     "text": "% AUROC, 79.16% accuracy). The framework also achieved 77.42% accuracy for enzyme classification and 86.04% accuracy for protein family classification. DPEB supports multiple graph"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    }
>   ]
>  },
>  {
>   "idx": 121,
>   "query": "候选信号即使满足条件被提名回主书，为什么也不能直接上线，而要怎样重新验证？另外，哪个自测脚本 4/4 通过却只检验标签、不检验产生 p 值的统计量？",
>   "gold_answer": "提拔比十道闸门更严，全部满足后才提名回主书，而且必须再跑一遍十道闸门；晋升等于重新回测，不是直接上线。该脚本是 `version_face_reading.py`，其 4/4 自测只咬标签不咬数，因为每个用例直接把 p 当字面量喂给 judge，产生 p 的统计量从未被坏样本碰到。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "f pretraining knowledge, we introduce a random feedback control in which hit/miss labels are permuted. Under this control, the performance gain disappears, indicating that the obse"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    }
>   ]
>  },
>  {
>   "idx": 122,
>   "query": "提供 20+ API 端点的 Web 服务里列出了哪些端点；配套的每月组合规则中，多空仓位和权重怎样设置，月度成本、换月成本和杠杆上限各是多少？",
>   "gold_answer": "列出的端点包括 health、daemon、scheduler、trades、portfolio×2、briefing、dashboard、pipeline、search、memory_audit、miaoxiang 等。每月末按复合得分做多空各 20% 分位、等权、双向持仓；成本为 18bp/月，换月计 2bp 成本，杠杆上限 2.0，日频模拟时为 2.5。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "Modern web applications--from real-time content recommendation and dynamic pricing to CDN optimization--increasingly rely on time-series forecasting to deliver personalized experie"
>    },
>    {
>     "doc_id": "arxiv:2602.01126",
>     "text": "Large Language Models (LLMs) increasingly underpin intelligent web applications, from chatbots to search and recommendation, where efficient specialization is essential. Low-Rank A"
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "ific computing, and academic search. Unlike prior API-based benchmarks, each MCP server provides a set of complementary tools designed to work together, enabling the construction o"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "them under a configurable accuracy-latency objective without adding latency during inference, since the router runs concurrently with the draft-model prefill. The asynchronous sche"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "We introduce MCP-Bench, a benchmark for evaluating large language models (LLMs) on realistic, multi-step tasks that demand tool use, cross-tool coordination, precise parameter cont"
>    },
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "ve web applications. To address this challenge, we propose a general inference acceleration framework that adapts speculative decoding to autoregressive time-series models. Our app"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "sentative applications demonstrates that RETROFIT consistently mitigates forgetting while maintaining adaptability. In malware detection under temporal drift, it substantially impr"
>    }
>   ]
>  },
>  {
>   "idx": 123,
>   "query": "学生做开卷评测时读数能全对、比较多跳也接近全对，算术却无论开卷闭卷都只对三成，这说明主要瓶颈是什么？若据此评价红利底仓组合，组合层用哪个指标回答“值不值得配”，它如何计算？",
>   "gold_answer": "主要瓶颈是算术而非数据：算术在开卷与闭卷下都只有 30%，参数记忆为 0，开卷增益来自读数与比较。判断是否值得配置应看相对沪深 300 的超额，即组合 CAGR 减基准 CAGR。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "Continual Learning with Synthetic Boundary Experience Blending"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    }
>   ]
>  },
>  {
>   "idx": 124,
>   "query": "一项评估既想避免把回测幻觉当成系统有效性，又要守住训练题复用闸门：策略层指标在什么前提下才能作辅助？如果闸门漏掉实际用于训练学生的语料目录，修补后分母与题量会怎样变化，复核结果又如何？",
>   "gold_answer": "收益、Sharpe、回撤等策略指标只能辅助，且必须先通过 PIT、交易摩擦与 DSR/PBO 门槛。补齐漏扫目录后，分母由 14 个增至 18 个、题干由 5424 条增至 10272 条，并新增 arms_L0、L16、L31、L48；复核得到 id_overlap=0、input_overlap=0、复用旧题=0、最大覆盖率 0.130。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "ewly fine-tuned models, serving as teachers of old and new knowledge, through parameter-level merging that eliminates the need for historical data. To mitigate interference, we app"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "remain inadequate for security-critical scenarios, facing two coupled challenges in knowledge transfer: preserving prior knowledge without old data and integrating new knowledge wi"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "ighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator leads to the optimal confounding-robust policy. Finally, we extend our theory t"
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "Although LLMs exhibit strong reasoning capabilities, existing training methods largely depend on outcome-based feedback, which can produce correct answers with flawed reasoning. Pr"
>    }
>   ]
>  },
>  {
>   "idx": 125,
>   "query": "一次策略回测因把过去三个月价格比当作收益而得到极高月收益；同时直接拿主力合约两个月末价格相减会混入哪类干扰、季节性品种的幅度可达多少？这类交互要留档时应使用什么日志文件？",
>   "gold_answer": "脚本没有前向收益，却把过去三个月的价格比 mom 当成收益，所得“多空收益”只是所选品种过去动量的均值，是机械量且不可交易；主力合约两个月末价相减还会混入换月跳价，季节性品种可达 10%～30%，正是月均 +29.6074% 的来源。交互日志文件是 `agent_interaction_log.jsonl`。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "refixes to enhance pass rates under constrained sampling passes. Experiments on miniF2F and ProofNet demonstrate that our EconProver achieves comparable performance to baseline met"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2509.21892",
>     "text": "vated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gain"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    }
>   ]
>  },
>  {
>   "idx": 126,
>   "query": "在评测工具调用与结构化输出时，怎样防止候选回退冒充模型输出？三跑记录的 3 条失败最终应归因于题面还是模型，又靠哪些改动把总分补到满分？",
>   "gold_answer": "解析测试要求结构化结果从 `parsed` 读取，并兼容 `side`，防止回退候选冒充模型输出。3 条失败都是题面缺陷、零条真错；v2 把“仅覆盖 A 股”写进全部 36 条 tool_call 题面，使 must_call 降为 11/12、但 no_tool 达 24/24；v3 将金标改为接受两个等价工具，恢复 must_call 12/12，合计达到 72/72。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "wise supervision to mitigate error accumulation. Coupled with a constrained draft tree that preserves lossless verification cost, FastEagle delivers substantial wall-clock speedups"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2602.13140",
>     "text": "ng, which fuses cutoff, neighbor gather, filter multiplication, and reduction to avoid materializing edge tensors in HBM; (3) flash aggregation, which reformulates scatter-add via "
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "nd records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to $\\theta = 0.70$, we obtain five evolutionary generations, two new template famil"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "lanning framework that addresses these issues through a three-stage cascaded architecture: 1) It leverages an LLM to parse instructions and generate Planning Domain Definition Lang"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    }
>   ]
>  },
>  {
>   "idx": 127,
>   "query": "一套交易研究流程既要核对执行侧剧本，也要决定研究信号能否并列。剧本里的日志文件名能否凭记忆写，实测真名与剧本路径差在哪里？两个 SUE 口径在原始分子和标准化后的秩相关分别是多少，按给定阈值能否并列？",
>   "gold_answer": "写进剧本的路径、命令和参数必须当场核一手：剧本所写 `_fcup_journal*.jsonl` 实际不存在，真名是 `_fcup_trade_journal.jsonl`。原始分子与标准化后的 Spearman 相关分别为 0.7493 和 0.7423；二者都未超过 0.9，也未低于 0.7，题干所述规则没有给出中间区间的直接处置，不能据“低于 0.7”判为可并列。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2509.10025",
>     "text": "defined labels. Furthermore, our study on the impact of dataset size provides insights into the trade-offs between data quantity and expert specialization, offering guidance for de"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "ly dismantles the decision region of the target class using the editing instructions, while the pull branch applies masked knowledge distillation to anchor the model's knowledge on"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    }
>   ]
>  },
>  {
>   "idx": 128,
>   "query": "需要重新生成 v4 试卷并确认本机 FinAgent 计划任务数量：生成入口是什么？任务计数为何不能用常规命令行筛选，必须改用哪种 shell 和查询方式？",
>   "gold_answer": "生成入口是虚拟环境中的 Python 执行 `evals/_gen_exam_v4.py`，使用 `-X utf8`，生成过程包含语料与探针复用守卫。任务计数必须用 PowerShell 的 `Get-ScheduledTask` 按 TaskName 匹配 FinAgent 后取 Count，因为本机 `schtasks | grep` 实测会错误返回 0。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2508.20453",
>     "text": "MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "ss two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 ret"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "ration. We probe the planning capabilities of the agent, and find in its memory evidence for somewhat precise plans over a limited horizon. Furthermore, we show in a post-hoc analy"
>    },
>    {
>     "doc_id": "arxiv:2606.00535",
>     "text": "DREAM-S: Speculative Decoding with Searchable Drafting and Target-Aware Refinement for Multimodal Generation"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    }
>   ]
>  },
>  {
>   "idx": 129,
>   "query": "在首次跑完老师四臂当天做判定时，若单跳对照未达到 0.95 且理由里出现“没执行”类问题，应先把原因归为什么并采取什么动作？同一轮若要排查创空间页 iframe 被拒，网关默认的嵌入限制是什么，Docker bundle 又放宽允许哪些域名来源？",
>   "gold_answer": "单跳不成立意味着装置或量具出了问题，应先停止判老师，修复执行与回喂；本轮全部读动作作废。iframe 被拒是网关默认 CSP 的 `frame-ancestors 'none'` 禁止嵌入；Docker bundle 放宽为允许 self、modelscope.cn 及其子域、modelscope.ai 及其子域。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "outer delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud."
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2509.21413",
>     "text": "Null-Space Filtering for Data-Free Continual Model Merging: Preserving Stability, Promoting Plasticity"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "h questions that explain why 3DGS is increasingly displacing NeRF-based approaches: What technical advantages drive its adoption? How does it adapt to different input modalities an"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    }
>   ]
>  },
>  {
>   "idx": 130,
>   "query": "既然没有可证明的边际、空仓不扣分而亏损扣分，为验证目的开单时每笔往返成本约多少、会伤到哪两项？在做不去重稳健性复核时，为什么被登记为设计缺陷的那一臂不能用来支持结论，它因何与另一臂逐位相同？",
>   "gold_answer": "每笔往返费约 ¥21.80，会同时伤害净利与“收益率减手续费”。C 臂复用的 q5 只存在于保留样本，导致 76,876 行因 q5 缺失被剔除，因此 C 与 A 逐位相同、每格差值均为 0.0000，C 实际什么都没测，不能拿它的数支持结论。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "nable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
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
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ecting different allocations of the compliance-truthfulness trade-off. These findings challenge the assumption that reasoning universally improves reliability: reasoning models tra"
>    }
>   ]
>  },
>  {
>   "idx": 131,
>   "query": "一个面向榜单、只做执行验证的交易助手应使用哪些语言、数据源、数据库、模型、自然语言处理和命令行组件？既然收益项名次已较靠前，为什么不应为榜单加仓，而应重点减少实现亏损？",
>   "gold_answer": "技术栈是 Python 3.11+、akshare、SQLite（SQLAlchemy 2.0 ORM）、DeepSeek-V4/Qwen/GLM、jieba 加规则情感、Typer 加 Rich。收益项得分已较高、继续加收益的分位提升有限，而回撤项排名很差，少一次实现亏损带来的边际提升更大；加仓还会同时伤害回撤与费用，保持只做执行验证单更有利。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "Continual model merging integrates independently fine-tuned models sequentially without access to original training data, providing a scalable and efficient solution to continual l"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    }
>   ]
>  },
>  {
>   "idx": 132,
>   "query": "在预注册里冻结了中性化变量、市值分层基准、备选分子定义和去重规则后，为什么四项补跑只能标为“补完声明”而不能把不足的证据升级为成立？资金流/席位与 size 风格在因子审查中的最终状态又分别是什么？",
>   "gold_answer": "因为四项的参数都能在预注册中逐字找到，所以判为“补完声明”；但证据原本已判不足，补跑只能下调或维持强度，不能升级为成立。资金流/席位因子全部死亡，其中机构专用的 dt_inst_net 曾为正、09-04 转负；size 只是 β 而非 α，幸存者修正后转负。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2509.10025",
>     "text": "defined labels. Furthermore, our study on the impact of dataset size provides insights into the trade-offs between data quantity and expert specialization, offering guidance for de"
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "rection baits, yes/no verification, derived-value queries, reasoning leakage and authorisation checks. We also explore copyright attribution, historical misrepresentation and stere"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    }
>   ]
>  },
>  {
>   "idx": 133,
>   "query": "对 61 个因子做普查时，月度决策日数量与范围、分组权重、中性化口径和 t 窗口是什么？二阶段本应让 h=1 复现月度结果却出现偏差时，偏差比事前容忍大多少、触发什么动作；若没有这条自证，p=0.0060 可能被误读成什么？",
>   "gold_answer": "普查采用 34 个月度决策日（2024-01 至 2026-11）、Top 10% 等权、行业加规模代理中性化、T=61。h=1 的 rankIC 为 +0.0830，而应有 +0.0521，差异 0.031，远大于事前容忍 0.001，规则触发中止。若没有自证，p=0.0060 会被误认为从未见过的低 p，并可能据此判断慢频或逐月有效甚至调整策略；实际它是换样本后的错结果，且 0.0060 本就高于门槛 0.002。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "Causal inference determines cause-and-effect relationships between variables and has broad applications across disciplines. Traditional time-series methods often reveal causal link"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "Data-driven decision making frequently relies on predicting counterfactual outcomes. In practice, researchers commonly train counterfactual prediction models on a source dataset to"
>    },
>    {
>     "doc_id": "arxiv:2504.16918",
>     "text": "izes multi-agent collaboration, and our experiments confirm that combining diverse models leads to performance gains. Our approach attains 88.1% accuracy on the NLP4LP dataset and "
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    },
>    {
>     "doc_id": "arxiv:2501.17901",
>     "text": "Understanding peptide properties is often assumed to require modeling long-range molecular interactions, motivating the use of complex graph neural networks and pretrained transfor"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    }
>   ]
>  },
>  {
>   "idx": 134,
>   "query": "在评估学生事实引用分数的长度影响时，控制字数后的结论是什么，CI 下限带来什么限定？对事件组合做异常收益检验时，主窗口和防止重叠的保留规则是什么，标准化 SUE 分五组后的多空如何构造，权重口径又怎样并列报告？",
>   "gold_answer": "C01 有条件成立：控制长度后学生仍更高，说明不是长度驱动；但置信区间下界 0.045 贴线，且只限 31 条、单次及既定 facts_cited 定义。事件研究主窗口为交易日 [+1,+20]，稳健窗口为 [+1,+1]、[+1,+5]、[+1,+60]；同股 60 个交易日内只留首个事件，不去重版作稳健性。按标准化 SUE 分五组，多空为 Q5−Q1 且等权，等权与市值加权必须并列报告。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "on. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose"
>    },
>    {
>     "doc_id": "arxiv:2509.10025",
>     "text": "defined labels. Furthermore, our study on the impact of dataset size provides insights into the trade-offs between data quantity and expert specialization, offering guidance for de"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "al accuracy, while reasoning models reduce violations (13-26%) but systematically distort known facts to satisfy constraints and increase complete fabrication. This trade-off patte"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "ce. These results highlight the potential of our approach for practical time-series forecasting applications where both accuracy and computational efficiency are critical."
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":120,"label":"Not","evidence":"top10均为无关论文片段，无可归因条件、MDE评估对或样本量脚本信息。","doc_ids":[]},
  {"idx":121,"label":"Not","evidence":"top10未涉及十道闸门、主书提拔或version_face_reading.py自测。","doc_ids":[]},
  {"idx":122,"label":"Not","evidence":"top10为Web、LLM或工具基准论文，未列API端点及月度组合规则。","doc_ids":[]},
  {"idx":123,"label":"Not","evidence":"top10无开卷评测读数、算术瓶颈或沪深300超额指标信息。","doc_ids":[]},
  {"idx":124,"label":"Not","evidence":"top10无PIT/DSR门槛、语料目录漏扫、分母题量或复核结果。","doc_ids":[]},
  {"idx":125,"label":"Not","evidence":"top10的加速比与10–30%无关，未涉及换月跳价、动量机械量或日志文件。","doc_ids":[]},
  {"idx":126,"label":"Not","evidence":"top10无parsed/side防回退、三跑失败归因或v2/v3补分信息。","doc_ids":[]},
  {"idx":127,"label":"Not","evidence":"top10未出现交易日志真名、SUE两种口径或Spearman相关数值。","doc_ids":[]},
  {"idx":128,"label":"Not","evidence":"top10无_gen_exam_v4.py、PowerShell计划任务计数或FinAgent信息。","doc_ids":[]},
  {"idx":129,"label":"Not","evidence":"top10无单跳0.95判定、网关CSP或Docker iframe域名限制信息。","doc_ids":[]},
  {"idx":130,"label":"Not","evidence":"top10无往返成本¥21.80、C/A臂逐位相同或q5缺失剔除信息。","doc_ids":[]},
  {"idx":131,"label":"Not","evidence":"top10未给出Python/akshare/SQLite等技术栈及榜单收益回撤权衡。","doc_ids":[]},
  {"idx":132,"label":"Not","evidence":"top10无预注册四项补跑、资金流/席位或size风格最终状态。","doc_ids":[]},
  {"idx":133,"label":"Not","evidence":"top10无61因子普查、34个决策日、h=1偏差或p=0.0060误读信息。","doc_ids":[]},
  {"idx":134,"label":"Not","evidence":"top10无事实引用长度效应CI、事件研究窗口或SUE五分组多空规则。","doc_ids":[]}
]
```
