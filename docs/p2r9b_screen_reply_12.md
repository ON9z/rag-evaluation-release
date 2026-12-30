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
>   "idx": 165,
>   "query": "财报红旗进入条件 go 对最小案例数和 rubric 有什么要求，未来可用什么做前向核验？另外，为什么没有后果的测试只能依赖 rubric，关键词覆盖实测说明了什么，有后果测试的金标又应来自哪里？",
>   "gold_answer": "财报红旗的条件 go 要求先建最小 50 例候选池并冻结 rubric，rubric 需预注册，前向核验可用后续公告/ST。没有后果的测试没有金标，只能靠 rubric；而 rubric 可被关键词刷分，mc4_strategy_v1 中 DeepSeek/Hy4 的 20/20 只是关键词覆盖仪器，不代表策略能力。有后果时金标是前向结果，刷分空间被成本、执行、容量封住。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "Benchmarking Testing in Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2501.05559",
>     "text": "Soup to go: mitigating forgetting during continual learning with model averaging"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2508.03365",
>     "text": "count for both acoustic and linguistic information."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    }
>   ]
>  },
>  {
>   "idx": 166,
>   "query": "分阶段四角色闭环依次包括哪四个环节？文件清单里，承担“约束校验”的 constraints_adapter.py 对应哈希值是什么？",
>   "gold_answer": "四角色闭环依次是信息提取、候选生成、约束校验、反馈修正。constraints_adapter.py 对应的哈希值是 bc560fa91a56b7101d1c46528eaf10f1978e4537172c4675e499aa70d208630f。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "HAM: Hierarchical Adapter Merging for Scalable Continual Learning"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "Distortion Instead of Hallucination: The Effect of Reasoning Under Strict Constraints"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "that hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarit"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2511.08916",
>     "text": "nced paradigm, explicitly decomposing the process into planning, execution, and revision stages to identify and refine unsupported claims. It employs minimal task-routing prompts t"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "es complexity and increases the potential for interference. In this paper, we introduce Hierarchical Adapters Merging (HAM), a novel framework that dynamically combines adapters fr"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "rgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT)"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "l three benchmarks, with one forward pass instead of one per task and about 11x less energy consumption. Finally, a controlled study shows that isolating knowledge in separate adap"
>    },
>    {
>     "doc_id": "arxiv:2511.02826",
>     "text": "PLUTO-4: Frontier Pathology Foundation Models"
>    }
>   ]
>  },
>  {
>   "idx": 167,
>   "query": "赛制总分由哪五项指标的百分位排名均值构成？文中在噪声口径下把“8 格里 1 格过 OOS”解释成什么，并给出了多高的相应频率？",
>   "gold_answer": "总分由收益率、净值、净利、最大回撤、费效比五项百分位排名的均值构成。相应噪声口径下，“≥1 格过 §二-②”的频率是 70.2%；因此“8 格里 1 格过 OOS”完全可解释为多重比较，判据 A 仍稳。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2504.10331",
>     "text": "ian. Compared to state-of-the-art NeRF-based methods, LL-Gaussian achieves up to 2,000 times faster inference and reduces training time to just 2%, while delivering superior recons"
>    },
>    {
>     "doc_id": "arxiv:2510.19710",
>     "text": "nstrained environments. In response to this growing tension between versatility and affordability, we propose SEMPO, a novel lightweight foundation model that requires pretraining "
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "sequences; 3) It compiles the resulting plan into behavior trees for reactive control. The framework supports dynamically sized heterogeneous robot teams via a shared blackboard me"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2606.05121",
>     "text": "ross 8 benchmarks, Audio-Interaction preserves competitive performance on mainstream audio tasks while unlocking capabilities inaccessible to offline LALMs, including real-time ASR"
>    },
>    {
>     "doc_id": "arxiv:2603.29943",
>     "text": "4% Counting accuracy, compared with human performance of 78.57% and 82.97%, respectively. Our analyses show that counting errors are rarely isolated arithmetic mistakes: Enumeratio"
>    },
>    {
>     "doc_id": "arxiv:2606.05121",
>     "text": "-respond loop end to end, from data to training to deployment, through streaming-native data construction, comprehension-aware training, and asynchronous low-latency inference for "
>    },
>    {
>     "doc_id": "arxiv:2602.06448",
>     "text": "refine their theoretical worldview. Evaluation across four benchmarks demonstrates that PiEvo (1) achieves an average solution quality of up to 90.81%~93.15%, representing a 29.7%~"
>    },
>    {
>     "doc_id": "arxiv:2605.29727",
>     "text": "GPU platforms, our method achieves up to a 6.93\\times wall-clock speedup over standard autoregressive decoding. This corresponds to approximately 40% higher speedup than Dflash, th"
>    }
>   ]
>  },
>  {
>   "idx": 168,
>   "query": "制定可落成判据的测试件时，流程里引用了哪些模型或统计方法（包含 t 阈值和交叉验证方式）？当前组合层依据什么阈值判定不得部署方向性仓位，并把没有边归结为哪三件事？",
>   "gold_answer": "流程引用了 Bailey/López de Prado 的 DSR/PBO/MinBTL、Harvey/Liu/Zhu 的 t≥3，以及 purged/embargo CV。当前组合层没有任何口径达到 |t| ≥ 3.2，因此不得部署任何方向性仓位；没有边不是没有信号，而是摩擦吃光、层与层互相抵消、近段环境在变。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "t inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "Continual model merging integrates independently fine-tuned models sequentially without access to original training data, providing a scalable and efficient solution to continual l"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2610.39180",
>     "text": "Experience can help embodied agents turn high-level plans into grounded actions, but transferring it across tasks remains challenging: previously effective strategies may be inappl"
>    },
>    {
>     "doc_id": "arxiv:2510.13080",
>     "text": "s a hand image with six fingers, despite such patterns being absent from the training data. To this end, we construct a dataset suite CountHalluSet, with well-defined counting crit"
>    },
>    {
>     "doc_id": "arxiv:2505.11883",
>     "text": "d tasks, while the latter hinders effective adaptation to new tasks. To address these, we propose MINGLE, a novel framework for test-time continual model merging, which leverages t"
>    }
>   ]
>  },
>  {
>   "idx": 169,
>   "query": "回测器顶部有哪些不随 regime、资金规模或时间变化的一刀切约束常量？自检中用“写死代码 rebind 0/20”和“写死日期 date StopIteration”作为保留依据的是哪一项验证？",
>   "gold_answer": "写死的常量包括 COVERAGE_MIN=0.20、CAPACITY_MIN_AMOUNT=1e7、BASE_COST/ILLIQ_COST/COST_CAP、ROUNDTRIP_COST、PERM_T_THRESHOLD、N_PERM。以写死代码 rebind 0/20、写死日期 date StopIteration 等自检结果为保留依据的是“五关+四面仪器验证”，该项成立并作为自检保留。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Long-Context Drafting Does Not Require Long-Context Drafters"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "kes, discontinuities, or regime and phase changes in the target series. Most current time series foundation models (e.g., Chronos, Sundial, TimesFM, TimeMoE, TimeLLM, and LagLlama)"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "In many time series forecasting settings, the target time series is accompanied by exogenous covariates, such as promotions and prices in retail demand; temperature in energy load;"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "shift leaves the drafter's computation exactly unchanged, and decompose acceptance into two measurable gaps with sharp bounds. Whatever speedup a frozen drafter delivers at short c"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    }
>   ]
>  },
>  {
>   "idx": 170,
>   "query": "对信号族、组合算子等大量维度做穷尽检验时，全部否证采用的年化收益和回撤门槛是什么？因哪八个构念的教师单票期望恰为 1，相关指标的理论上界被算成多少？",
>   "gold_answer": "全部否证所采用的门槛是“年化 >6% 且回撤 ≤6%”，穷尽检验中无一能同时通过。八个构念是 K03、K04、K06、K07、K08、K12、K13、K14；它们上 Δ′ ≤ 0 恒成立，WIN 只能来自剩下 6 个正向并被 0 稀释，因此理论上界为 6/14 ≈ 0.43。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice"
>    },
>    {
>     "doc_id": "arxiv:2510.17480",
>     "text": "l correlated noise that outperforms existing methods on synthetic and real-world graphs."
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2602.06448",
>     "text": "refine their theoretical worldview. Evaluation across four benchmarks demonstrates that PiEvo (1) achieves an average solution quality of up to 90.81%~93.15%, representing a 29.7%~"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "and semi-synthetic experiments, we demonstrate the utility of our proposed method."
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "ificing practical deployability."
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    }
>   ]
>  },
>  {
>   "idx": 171,
>   "query": "记录 analyst_upside 的 buggy/fixed 及按年拆分的文件是哪一个？在约束随 regime 动态的方案里，哪些选择、阈值和分面要接入市场状态日表的宽度维度，因子要在什么条件下才算 PASS？",
>   "gold_answer": "记录该内容的是 data/combined_rerun_20260904.json。动态方案要把 selection、COVERAGE_MIN 和 regime 分面接入 market_state_daily 的宽度维度，并在指数失真时降权；因子必须在每个 regime 桶里都净正才 PASS，否则降级为只在特定 regime 部署的条件因子。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "refixes to enhance pass rates under constrained sampling passes. Experiments on miniF2F and ProofNet demonstrate that our EconProver achieves comparable performance to baseline met"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2506.12597",
>     "text": "rmance on common instruction-tuning benchmarks while maintaining an optimal performance-compute trade-off compared to all baselines."
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    }
>   ]
>  },
>  {
>   "idx": 172,
>   "query": "主样本外只有 45 个月（不足 60 个月）这一限制，与检验段不足 60 日时三支命令全部返回 rc=3、零统计量如何分别处理？同时说明 mom250 的 IC t 和净 10 读数，以及 mom120 与另外两支的置换 p 差异。",
>   "gold_answer": "主样本外 45 个月不足 60，改用 69 个月滚动前推替代但更差；检验段不足 60 日时 slowband、mom120、mom250 三支全部 rc=3、零统计量，保持检验段干净。mom250 的 IC t 为 +4.02、净 10 为 +8.12%，三段全正且无 2020–23 负段；mom120 是三者中唯一过置换闸的，p=0.0005，而 slow 与 mom250 的置换 p 分别为 0.0370、0.0255，说明 IC t 不等于置换 p。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summar"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": "thods reduce speculation depth when MoE verification becomes expensive. We propose MoE-Spec, a training-free verification-time expert budgeting method that decouples speculation de"
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "transformer that decouples instance-specific memorization from model weights. Here, unlearning corresponds to removing the instance-identifying key, enabling direct zero-shot forge"
>    },
>    {
>     "doc_id": "arxiv:2503.09675",
>     "text": "tly speeds up sampling in text-to-image and text-to-video synthesis while maintaining competitive sample quality. Specifically, LTC-Accel achieves a speedup of 1.67-fold in Stable "
>    },
>    {
>     "doc_id": "arxiv:2612.34595",
>     "text": "solution of 540\\times960."
>    }
>   ]
>  },
>  {
>   "idx": 173,
>   "query": "关于构念准入与师生比预算，哪些规则保持不变，双方必须满足哪些同预算条件？部署面改为复合面记账后，下一轮应以多少面作分母，旧的五数快照如何处理？",
>   "gold_answer": "准入规则 c ≥ 3 与判分口径保持不变，已落盘读数不需重打分；面级须达到 ≥6/8 构念准入才算一把尺，T1/T2 不计入分子。老师和学生必须同预算，包括 max_tokens、max_turns、temperature=0、同工具集，且老师的 n_required 与学生同式。部署面改为复合面后，下一轮以 T15=15 面为分母，2026-11-01 读数缺口为 10，并单列部署面；旧数字 12·3·0·10·11 原样保留为 2026-11-01 快照，不删不重算。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "In this work, we question whether multiple adapters are necessary. We show that a substantial part of the forgetting of a single adapter that keeps learning stems from classifier o"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2602.04870",
>     "text": "o MoE with EP, Multi-Head LatentMoE with HP trains up to 1.61\\times faster while having identical performance. With doubled granularity, it achieves higher overall performance whil"
>    },
>    {
>     "doc_id": "arxiv:2602.06154",
>     "text": "nsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs."
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    }
>   ]
>  },
>  {
>   "idx": 174,
>   "query": "一套新旧审计字段并行方案中，13 维权重与 S6 的 prior_weight 经适配器互校出现不一致时要怎样处理；另外，功效表中 p_t=0.85 和 p_t=0.93 对应的 P(c<3) 两格逐位重算后，各应改成多少？",
>   "gold_answer": "不一致时应 quarantine（隔离）；逐位复算后两格分别应为 1.83% 和 33.8%。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "Which Weights Should Change, and by How Much? Machine Unlearning with Language Agents"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "gonal gradient projection to consolidate multiple concepts. Experiments on SD v1.5, SDXL, and Flux 1.0 across object, explicit-content, and artistic-style unlearning show that AVCE"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "Large language models (LLMs) currently suffer from parameter entanglement, where general reasoning capabilities (logic) and specific factual knowledge (facts) exist in a superposit"
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "nable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap"
>    }
>   ]
>  },
>  {
>   "idx": 175,
>   "query": "在清单治理与判决统计的安排里，统计判决使用哪些检验/门槛、采用什么登记方式；而在按 C0 到 C3 逐级追加约束的契约阶梯中，某构念在 C3 达到哪一比例就会被判为 CONTRACT_FIXES_IT，从而不能再作靶子？",
>   "gold_answer": "统计判决采用 McNemar、净≥2σ、三值，并做预注册；某构念在 C3 达到 0.95 及以上时判为 CONTRACT_FIXES_IT，不再作靶子。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "Data-driven decision making frequently relies on predicting counterfactual outcomes. In practice, researchers commonly train counterfactual prediction models on a source dataset to"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding"
>    }
>   ]
>  },
>  {
>   "idx": 176,
>   "query": "近段 2024–26 的 IC t、净10 和逐品种比例分别是多少；若要看盲 holdout 的可执行净超额，必须把哪些交易约束和成本容量算进去、并且允许调整几次？",
>   "gold_answer": "近段三项分别是 IC t +0.55、净10 +10.37%、逐品种 55.1%；可执行净超额须包含 T+1、涨跌停、停牌、退市、成本、容量，且只动一次。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2603.29943",
>     "text": "4% Counting accuracy, compared with human performance of 78.57% and 82.97%, respectively. Our analyses show that counting errors are rarely isolated arithmetic mistakes: Enumeratio"
>    },
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2512.03915",
>     "text": "ovide a theoretical framework for analyzing the Auxiliary-Loss-Free Load Balancing (ALF-LB) procedure -- proposed by DeepSeek's Wang et al. (2024) -- by casting it as a primal-dual"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Large Language Models increasingly possess capabilities that carry dual-use risks. While data filtering has emerged as a pretraining-time mitigation, it faces significant challenge"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "outer delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud."
>    }
>   ]
>  },
>  {
>   "idx": 177,
>   "query": "一次结构核查为何得到 NOT_IDENTIFIABLE，epochs=1 的对照又证明了配对机器具有什么性质；把口语行业名转换为申万一级名的语义映射臂应把什么名称传入工具调用，且不能回显什么？",
>   "gold_answer": "原因是容量轴没有任何可归因的配置对，epochs=1 对照证明配对机器不是恒零；语义映射臂应把申万一级名称以 SW 名传入工具调用，且不能回显口语别名。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2611.06168",
>     "text": "ning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preservin"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2508.02912",
>     "text": "Communicating Plans, Not Percepts: Scalable Multi-Agent Coordination with Embodied World Models"
>    },
>    {
>     "doc_id": "arxiv:2503.03149",
>     "text": "ificing practical deployability."
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "te that PTE achieves an excellent balance between unlearning effectiveness and model utility across multiple general and industrial benchmarks such as CWRU and SCUT-FD."
>    },
>    {
>     "doc_id": "arxiv:2508.02912",
>     "text": "ARL agents to enable active, goal-driven coordination."
>    }
>   ]
>  },
>  {
>   "idx": 178,
>   "query": "为什么某收益被说成不是研报洞察而是小市值动量的马甲，需列出 2016、2017 与 2021–2025 的关键数值；期货七环节实证里，参数存在性闸通过了几项，又修掉了闸自己加的哪个选项？",
>   "gold_answer": "2016 为 +0.121、2017 为 +0.229，而 2021–2025 全为负，2024 为 −0.035、t=−7.6，因此被指为小市值动量的马甲；参数存在性闸 7/7 通过，并修掉闸自己加的 --json。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    },
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "tent screening. We compare an LLM agent that iteratively updates its hypotheses using experimental feedback to a zero-shot baseline that relies solely on pretraining knowledge retr"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    }
>   ]
>  },
>  {
>   "idx": 179,
>   "query": "CTP 柜台拒单时给出的逐字理由是什么，为何即使成交也不能算有效交易日；已知坏对照中，首 token 指标对哪类“改数字但首 token 不变”的题没有区分度，问题出在哪里？",
>   "gold_answer": "柜台的逐字理由是“缺少有效的柜台原始交易日，暂不能计入正式比赛”，且明确暂不能计入正式比赛，所以即使成交也不算有效交易日；首 token 指标对改数字但首 token 不变的题无区分度（R1/R3/R4），属于指标限制并已如实标注。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "shift leaves the drafter's computation exactly unchanged, and decompose acceptance into two measurable gaps with sharp bounds. Whatever speedup a frozen drafter delivers at short c"
>    },
>    {
>     "doc_id": "arxiv:2612.38485",
>     "text": "optimal, since the ranking of candidates at each position remains the same regardless of the preceding token. We observe that recent block diffusion drafters include modules that s"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "t inference performance and limiting the size of the draft model. Furthermore, once a single token in the candidate sequence is rejected during the drafting process, all subsequent"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "ivation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore m"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":165,"label":"Not","evidence":"候选均为无关论文片段，未含50例、rubric、前向核验或关键词覆盖结论","doc_ids":[]},
  {"idx":166,"label":"Not","evidence":"候选未提及四角色闭环，也无constraints_adapter.py哈希","doc_ids":[]},
  {"idx":167,"label":"Not","evidence":"候选未含五项百分位总分、OOS或70.2%频率信息","doc_ids":[]},
  {"idx":168,"label":"Not","evidence":"候选未提及DSR/PBO、t≥3或|t|≥3.2部署阈值","doc_ids":[]},
  {"idx":169,"label":"Not","evidence":"候选未含回测约束常量、rebind或五关四面验证内容","doc_ids":[]},
  {"idx":170,"label":"Not","evidence":"候选未提及年化6%/回撤6%门槛、八个构念或6/14上界","doc_ids":[]},
  {"idx":171,"label":"Not","evidence":"候选未含combined_rerun文件、regime宽度维度或PASS条件","doc_ids":[]},
  {"idx":172,"label":"Not","evidence":"候选未含45个月、rc=3、mom250 IC t或置换p读数","doc_ids":[]},
  {"idx":173,"label":"Not","evidence":"候选未含构念准入、同预算条件、T15分母或旧快照处理","doc_ids":[]},
  {"idx":174,"label":"Not","evidence":"候选未提及13维权重、quarantine或1.83%/33.8%复算值","doc_ids":[]},
  {"idx":175,"label":"Not","evidence":"候选未含McNemar、预注册、C3 0.95或CONTRACT_FIXES_IT","doc_ids":[]},
  {"idx":176,"label":"Not","evidence":"候选未含近段IC t、净10、55.1%或交易约束成本清单","doc_ids":[]},
  {"idx":177,"label":"Not","evidence":"候选未提及NOT_IDENTIFIABLE、epochs=1对照或申万名称映射","doc_ids":[]},
  {"idx":178,"label":"Not","evidence":"候选未含2016/2017数值、2024负收益、7/7闸或--json","doc_ids":[]},
  {"idx":179,"label":"Not","evidence":"候选未含CTP逐字拒单理由、有效交易日或首token区分度","doc_ids":[]}
]
```
