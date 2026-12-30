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
>   "idx": 195,
>   "query": "思考样本达到什么长度条件会被硬过滤？理由是什么？",
>   "gold_answer": "思考超过 2000 token 或超过 3× 答案长度即剔除；8GB/seq 2048 装不下，截断会制造假样本。",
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
>     "doc_id": "arxiv:2503.03149",
>     "text": "ificing practical deployability."
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "task orders."
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "d tasks, while the latter hinders effective adaptation to new tasks. To address these, we propose MINGLE, a novel framework for test-time continual model merging, which leverages t"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2512.03915",
>     "text": "s to a logarithmic expected regret bound under certain step-size choices. Additionally, we present real experiments on 1B-parameter DeepSeekMoE models to complement our theoretical"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "ir data suits TSFM approaches or whether simpler, cheaper models suffice. We demonstrate that \\Omega stratifies model performance predictably, offering a practical first-pass filte"
>    }
>   ]
>  },
>  {
>   "idx": 196,
>   "query": "三个结构性结论里，哪种资产被看作唯一真正能分散风险的品种？",
>   "gold_answer": "国债是唯一真正的分散器。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.38572",
>     "text": "at AdaTree consistently outperforms both chain-based and static tree-based speculative decoding across diverse serving conditions."
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "cratic, narrowly-used structures involved in solving tasks like math and fact retrieval."
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "Bastion: Budget-Aware Speculative Decoding with Tree-structured Block Diffusion Drafting"
>    },
>    {
>     "doc_id": "arxiv:2503.03684",
>     "text": "privacy, and robustness in trustworthy FL."
>    },
>    {
>     "doc_id": "arxiv:2612.38485",
>     "text": "Block diffusion drafters have emerged as the state of the art for speculative decoding due to their low drafting overhead, but extending them to tree-structured candidates is non-t"
>    },
>    {
>     "doc_id": "arxiv:2510.16077",
>     "text": "ignificant drops in accuracy, while existing works rely on linear or prototype-based classifiers, which have suboptimal generalization powers. Our paper proposes continual knowledg"
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2611.38572",
>     "text": "AdaTree: Serving-Aware Adaptive Tree Construction for Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model "
>    }
>   ]
>  },
>  {
>   "idx": 197,
>   "query": "桌面端冒烟测试的那条样本为何被隔离，而没进入 D1 训练？",
>   "gold_answer": "因存在未解决价格冲突：工具 close 1420.66 与台账 raw 1555.0 不一致，qfq 参数疑似未生效。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Benchmarking Testing in Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2607.09287",
>     "text": "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "d tasks, while the latter hinders effective adaptation to new tasks. To address these, we propose MINGLE, a novel framework for test-time continual model merging, which leverages t"
>    },
>    {
>     "doc_id": "arxiv:2605.30992",
>     "text": "Eigenvectors of Experts are Training-free Non-collapsing Routers"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "Text-to-image diffusion models can generate prohibited content, which motivates concept erasure through machine unlearning. Most erasure methods intervene at the text interface, th"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "MINGLE: Mixtures of Null-Space Gated Low-Rank Experts for Test-Time Continual Model Merging"
>    }
>   ]
>  },
>  {
>   "idx": 198,
>   "query": "复盘那次02:35平仓定时器时，为什么不能只看日志里有没有到点记录就断定它没响？另外，按后续安排，选股面最少要做多少例，并且三老师同信息基线是否使用前报额度？",
>   "gold_answer": "那夜02:35的平仓定时器实际已到点执行：两次独立采样中两个PID都消失，账户保证金为0且L1–L6+L8全过，所以判据应是PID消失加账户/风控闸，日志缺“到点”行不等于没响；空仓平仓是无操作，流水Δ0字节属正常。后续选股面最小做50例，并由三老师同信息基线使用前报额度。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "Accelerating Time Series Foundation Models with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memor"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "nullify the effect of these adversarial weight additions, forcing it to maintain its safety alignment. We validate this approach against a diverse suite of 52 red-teaming attacks, "
>    }
>   ]
>  },
>  {
>   "idx": 199,
>   "query": "当DSR结果贴着可翻转区间时，必须把哪一项试验数口径和什么量一起披露？如果C3层上八个能力构念里至少有六个的Wilson95上界越过某阈值，会触发什么处置？",
>   "gold_answer": "DSR@T落在很窄的可翻转区间时，报PASS必须同时写出所采用的T口径和DSR值；C3上8个构念若至少6个Wilson95上界≥0.95，就把多跳工具执行判死并记入负面结论普查，且不能靠加题量抢救。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.18417",
>     "text": "cally combines both pools without test-time task labels. Extensive experiments demonstrate that CoPre-MoE achieves superior performance while substantially reducing parameter overh"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "ificing practical deployability."
>    }
>   ]
>  },
>  {
>   "idx": 200,
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "hat evaluates the semantic correctness of formal theorems: a generated theorem is considered correct only if all dependent successor theorems compile successfully, analogous to int"
>    },
>    {
>     "doc_id": "arxiv:2606.16456",
>     "text": "SPRI improves average BLEU and COMET over fully fine-tuned dense models by 2.58 and 3.32 points, respectively, and outperforms the prior best MoE upcycling baseline by 3.39 BLEU an"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    }
>   ]
>  },
>  {
>   "idx": 201,
>   "query": "数据冻结时，除题日上限外还要校验哪些可得时间字段？遇到龙虎榜这类全宇宙覆盖率不足一半的事件，仪器应判成什么，正确做法是什么？",
>   "gold_answer": "除题日上限外还要校验pubDate不晚于as_of（盘后16:00后次日可得）以及ann_time/available_at；龙虎榜等事件类覆盖率低于50%时仪器判“不可测”，应改做事件条件子集单独测试，而不是断定没有alpha。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "kes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama)"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "MINGLE: Mixtures of Null-Space Gated Low-Rank Experts for Test-Time Continual Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "idates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdic"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables"
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "(unlike prior PFNs) and that natively incorporates exogenous covariates (unlike prior univariate forecasters). Our design introduces two major advances: (i) a synthetic data genera"
>    },
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "ve web applications. To address this challenge, we propose a general inference acceleration framework that adapts speculative decoding to autoregressive time-series models. Our app"
>    }
>   ]
>  },
>  {
>   "idx": 202,
>   "query": "回测执行中，t+1开盘买入遇涨停或停牌最多顺延几个交易日？每日巡检里allocator的no_eligible算合法还是异常，risk_gate默认会阻断吗？",
>   "gold_answer": "t+1开盘买入若遇涨停或停牌最多顺延3个交易日；每日巡检中allocator的no_eligible是合法状态，只有快照≥20且显式opt-in才可能分配；risk_gate默认处于shadow，只记录不阻断。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "Zero-shot Multivariate Time Series Forecasting Using Tabular Prior Fitted Networks"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "Federated learning protocols face a structural trilemma: canonical server-based aggregation~\\cite{mcmahan2017} creates a single point of failure and gradient inversion risk; decent"
>    }
>   ]
>  },
>  {
>   "idx": 203,
>   "query": "为什么说15%回撤降仓阈值对那套约7%波动的组合太松？权威金融面登记册在12月12日更正后，原始读数是否改动、判决应看哪份文档？",
>   "gold_answer": "15%阈值相对7%波动组合约等于2σ，因此被判定太松；登记册在2026-12-12更正后原始读数不改，读判决要看docs/mc4-face-corrections-20261212.md。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%) while exhibiting changes consistent with an emergent \"structural crystallization"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "ism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerativ"
>    },
>    {
>     "doc_id": "arxiv:2506.07584",
>     "text": "diverse medical corpus comprising over 454 billion time points collect from publicly available datasets, MIRA achieves reductions in forecasting errors by an average of 10% and 7% "
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    }
>   ]
>  },
>  {
>   "idx": 204,
>   "query": "只有45个月样本时，为什么不能仅凭p>0.05就断言策略绝对无效？复核记录里的rc=1究竟代表仪器故障还是判据跑通但该面未通过？",
>   "gold_answer": "45个月、α=0.05、power=0.8下MDE夏普为1.447，而策略夏普远低于该值，所以p>0.05不能证明绝对无效，但点估计也不支持存在Alpha；rc=1不是仪器故障，而是判据跑通但该面未过。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summar"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    }
>   ]
>  },
>  {
>   "idx": 205,
>   "query": "如果一臂同时改了两处，按单变量纪律还能进判决吗、应放到哪里？在标准踩坑回顾中，模型重训泄漏曾把评估指标从0.711压到哪个真值？",
>   "gold_answer": "一臂同时改两处就不能进判决，只能放入“观察池”；重训泄漏曾把AUC从0.711压到0.510这一真值。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.13247",
>     "text": "EMO: Frustratingly Easy Progressive Training of Extendable MoE"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "FastEagle: Cascaded Drafting for Accelerating Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "o MoE with EP, Multi-Head LatentMoE with HP trains up to 1.61\\times faster while having identical performance. With doubled granularity, it achieves higher overall performance whil"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    }
>   ]
>  },
>  {
>   "idx": 206,
>   "query": "按预注册窗口重跑的稀疏pilot，dev、test、holdout各有多少任务/臂？当同一模型输出含audit_extension时，会生成哪两个评分视图，什么条件下允许替换旧契约？",
>   "gold_answer": "dev/test/holdout分别完成120/90/40任务/臂；含audit_extension时生成canonical-only与audit-aware两个视图分别评分，只有用户或评审比较一致后才允许替换旧契约，否则并行。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "task orders."
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "No Concept Escapes the Audit: Auditing-Aware Unlearning for Verifiable Concept Erasure in Diffusion Models"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "nes and evaluate it across six tasks, including text-to-image generation, text/image-to-video generation, image/video editing, and in-context video generation, each requiring preci"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "MINGLE: Mixtures of Null-Space Gated Low-Rank Experts for Test-Time Continual Model Merging"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "LoRA with far fewer trainable parameters. Across dense and mixture-of-experts models up to 284B parameters, naive nearest-rounding export can lose much of the fine-tuning gain on f"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "(AVCE), a framework that grounds erasure in the model's latent representations. AVCE audits the embedding neighborhood of each concept and condenses the discovered vulnerable direc"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "Text-to-image diffusion models can generate prohibited content, which motivates concept erasure through machine unlearning. Most erasure methods intervene at the text interface, th"
>    }
>   ]
>  },
>  {
>   "idx": 207,
>   "query": "那套7角色多智能体的样本外年化、夏普和FDR显著数分别是多少？size因子的“小市值溢价”为何被说有一半是幸存者假象，机制是什么？",
>   "gold_answer": "完整7角色样本外年化为0.10%、夏普0.006，FDR校正后0项显著；size小市值溢价的一半源于幸存者假象，因为旧宇宙只取当前活跃票，注定退市的小盘输家从未进入样本。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "GAS: Generative Avatar Synthesis from a Single Image"
>    },
>    {
>     "doc_id": "arxiv:2509.16101",
>     "text": "Personalized Federated Learning with Heat-Kernel Enhanced Tensorized Multi-View Clustering"
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learnin"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "initializing their size according to the cone diameter. A pre-activation opacity penalty rapidly removes redundant Gaussians, while a primitive budgeting strategy controls the tota"
>    },
>    {
>     "doc_id": "arxiv:2604.14575",
>     "text": "dom labeling, GAI strictly improves asymptotic efficiency over human-data-only estimation whenever AI outputs are informative for true labels. Empirical studies on real-world datas"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "ss two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 ret"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "uided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain "
>    },
>    {
>     "doc_id": "arxiv:2605.13247",
>     "text": "Sparse Mixture-of-Experts (MoE) models offer a powerful way to scale model size without increasing compute, as per-token FLOPs depend only on k active experts rather than the total"
>    }
>   ]
>  },
>  {
>   "idx": 208,
>   "query": "在蒸馏目标的小规模试验里，trace目标与只训答案各自通过多少例？整套因子结果中，唯一达到那条预注册门槛的夜盘RV到次日日盘RV结论覆盖了多少品种？",
>   "gold_answer": "trace目标pilot不退化为7/10，answer-only退化为5/10，故蒸馏目标应是推理而非答案；唯一过预注册判据的夜盘RV到次日日盘RV覆盖14个品种（7/7、子期21/21、外复7/7）。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Benchmarking Testing in Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "FastEagle: Cascaded Drafting for Accelerating Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2512.24562",
>     "text": "tions show that HaluNet improves answer-level risk ranking across in-domain and out-of-domain settings. On a 300-example human evaluation, HaluNet achieves 0.874 AUROC and 0.869 AU"
>    },
>    {
>     "doc_id": "arxiv:2504.10331",
>     "text": "ian. Compared to state-of-the-art NeRF-based methods, LL-Gaussian achieves up to 2,000 times faster inference and reduces training time to just 2%, while delivering superior recons"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "to produce a final attack prompt that reliably triggers harmful responses from the target black-box MLLMs. Specifically, VisCo achieves a toxicity score of 4.78 and an Attack Succe"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    }
>   ]
>  },
>  {
>   "idx": 209,
>   "query": "做激活替换实验时，效应量要达到同件自换底板的多少倍，才允许声称该层承载可定位的运输？当前机制层唯一可用结论是什么，是否已迁移到金融语义？",
>   "gold_answer": "效应量须达到同件自换地板的5倍以上，才可说该层承载可定位的运输，否则保留NO_INSTRUMENT；当前机制层唯一可用结论是推理轨迹优于答案（compute面公平对照），且尚未迁移到金融语义。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2602.00604",
>     "text": "ataset. Our experiments show that pretraining with CLAP pseudo-labels is the primary performance driver. On the XACLE test set, our system reaches an SRCC of 0.632, significantly o"
>    },
>    {
>     "doc_id": "arxiv:2506.12597",
>     "text": "rmance on common instruction-tuning benchmarks while maintaining an optimal performance-compute trade-off compared to all baselines."
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "CLAPS: A CLIP-Unified Auto-Prompt Segmentation for Multi-Modal Retinal Imaging"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "SURFACEBENCH: Can Self-Evolving LLMs Find the Equations of 3D Scientific Surfaces?"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "GPU platforms, our method achieves up to a 6.93\\times wall-clock speedup over standard autoregressive decoding. This corresponds to approximately 40% higher speedup than Dflash, th"
>    },
>    {
>     "doc_id": "arxiv:2606.06399",
>     "text": "cts, separate model performance patterns, and reveal task-dependent effects of agent design."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":195,"label":"Not","evidence":"候选均为无关论文片段，未含硬过滤长度阈值及存储理由。","doc_ids":[]},
  {"idx":196,"label":"Not","evidence":"候选只涉推测解码、聚类等，未提国债或资产分散结论。","doc_ids":[]},
  {"idx":197,"label":"Not","evidence":"候选无桌面端冒烟样本、价格冲突或qfq隔离信息。","doc_ids":[]},
  {"idx":198,"label":"Not","evidence":"候选未涉及02:35平仓定时器、50例或前报额度安排。","doc_ids":[]},
  {"idx":199,"label":"Not","evidence":"候选无DSR翻转区间、T口径、Wilson阈值或处置信息。","doc_ids":[]},
  {"idx":200,"label":"Not","evidence":"候选未含软判断字段引用要求、107配对或135抽样计算。","doc_ids":[]},
  {"idx":201,"label":"Not","evidence":"候选未涉及pubDate/as_of校验、龙虎榜覆盖率或不可测判据。","doc_ids":[]},
  {"idx":202,"label":"Not","evidence":"候选无涨停停牌顺延3日、no_eligible或shadow风控说明。","doc_ids":[]},
  {"idx":203,"label":"Not","evidence":"候选未含15%回撤阈值、7%波动组合或12月12日更正文档。","doc_ids":[]},
  {"idx":204,"label":"Not","evidence":"候选虽出现p值但无45个月样本、MDE 1.447或rc=1解释。","doc_ids":[]},
  {"idx":205,"label":"Not","evidence":"候选未提单变量纪律、观察池或AUC从0.711压到0.510。","doc_ids":[]},
  {"idx":206,"label":"Not","evidence":"候选无稀疏pilot任务数、audit_extension双视图或契约替换条件。","doc_ids":[]},
  {"idx":207,"label":"Not","evidence":"候选未提7角色样本外年化夏普、FDR显著数或size幸存者偏差。","doc_ids":[]},
  {"idx":208,"label":"Not","evidence":"候选无trace/answer pilot通过例数或夜盘RV跨日结论覆盖品种。","doc_ids":[]},
  {"idx":209,"label":"Not","evidence":"候选未含5倍效应量门槛、机制层结论或金融语义迁移判断。","doc_ids":[]}
]
```
