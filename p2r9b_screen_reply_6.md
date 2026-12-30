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
>   "idx": 75,
>   "query": "预交易校验不通过时，执行报告里的成功标志、原因前缀和 detail 应如何填，会不会继续调用网关提交信号；另外，若状态工具一直把某事项报告为进行中，而该章节设计本就如此，这个读数是否应当视为正确？",
>   "gold_answer": "预交易校验失败时，执行报告应写成 `success:false`、`reason:\"pretrade:<code>\"`、`detail:\"...\"`，然后立即返回，绝不调用 `gateway_adapter.submit_signal`。若状态工具持续把事项报告为进行中，而该章节设计本来就如此，那么这个读数应当视为正确。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "his threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code a"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    }
>   ]
>  },
>  {
>   "idx": 76,
>   "query": "记录一次未通过的预注册检验时，实际观察到的方向与事先预测哪里相反、D3 与 D1 各有多少条记录表现为谓词给 `na` 而标注者看到了结构；生命周期表里哪些面算“实测”，两列为何不能相减，逐面日志在哪里？",
>   "gold_answer": "事先预计的是谓词与标注在 D1 上系统性单向分歧、且为谓词假阳；实际方向相反，是谓词返回 `na` 而标注者看到了结构，D3 有 32/41、D1 有 24/41。三个“实测”面是 `量化/压缩`、`评测/课程`、`持续学习`，另计 `设计` 的部分准入；两列不许相减，也不能把准入列件数填进第三列，因为第三列是 A5 的读数。逐面日志是 `logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`，整表日志是 `logs/tmp/_mc4/lifecycle_faces_20261030.log`。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "outperforms state-of-the-art (SOTA) methods across all generative tasks, including long-term forecasting, anomaly detection, and imputation."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "General Time-series Model for Universal Knowledge Representation of Multivariate Time-Series data"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations"
>    },
>    {
>     "doc_id": "arxiv:2506.07584",
>     "text": "modeling of variable time intervals, a frequency-specific mixture-of-experts layer that routes computation across latent frequency regimes to further promote temporal specializatio"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "on episodes in a real environment with a physical robot, where we analyze the type of reasoning emerging from end-to-end training. In particular, we study the presence of realistic"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "driving signals and the actual human subject, resulting in multi-view and temporal inconsistencies. Our approach bridges this gap by combining the reconstruction power of regressio"
>    }
>   ]
>  },
>  {
>   "idx": 77,
>   "query": "若月度统计只有 t=2.81、月频 Sharpe=0.248，要过 |t|≥3.2 的线还差多少有效月或需把 Sharpe 提到多少，为什么增加品种数不能补缺口；要让一次负向结论仍可清楚复核，运行前后哪些做法必须做到，证明事后未改动用的是什么时间戳证据？",
>   "gold_answer": "当前 `N_eff` 反解约 128.1；要满足 |t| ≥ 3.2 需 `N_eff ≥ 166.1`，尚缺 38 个有效月，约 3.2 年。另一条路是保持 `N_eff=128`，此时月频 Sharpe 至少需 0.2827，即年化 0.979，较基线 0.860 提升 13.9%；增加品种数不能补缺口，因为 `N_eff` 由横截面月数决定，不是品种数。可审计地呈现负向结果还要求判据先于运行确定、禁用措辞在结果未知时固定、事后不得增删或重加权任何行；证明最后一点靠 mtime，而不是 diff。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.13211",
>     "text": "t methods, particularly as the number of tasks increases."
>    },
>    {
>     "doc_id": "arxiv:2511.08884",
>     "text": "Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2504.06803",
>     "text": "s inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an architecture that \\emph{dynamically} adjusts its computation along both \\emph{timest"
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
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2504.16918",
>     "text": "izes multi-agent collaboration, and our experiments confirm that combining diverse models leads to performance gains. Our approach attains 88.1% accuracy on the NLP4LP dataset and "
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2502.03264",
>     "text": "s in the frequency domain. This implies a crucial aspect of learning universal knowledge, one that has been overlooked by previous studies. Second, a novel Fourier knowledge attent"
>    }
>   ]
>  },
>  {
>   "idx": 78,
>   "query": "域枚举的金融域必查项里，交易日历之外还要覆盖哪些与复权、停牌和退市有关的内容；核对预注册中公告日未分盘前盘后的风险时，为何说所引用的 P10 诊断悬空，最接近的替代检查是什么，勘误时能否改预注册文字？",
>   "gold_answer": "金融域必查项包括交易日历、前/后/不复权及复权因子校验、停牌/复牌、ST/退市/幸存者偏差等。预注册只有一处提到 §10 的 P10 诊断，但 §10 输出契约字段清单没有任何 P10 字段，只列出 `benchmark_used` 等至 `pit_audit_pass` 的字段，所以该缓解措施在契约里没有对应字段、引用悬空；最接近的是盘前/盘中/盘后分类检查。预注册不能改字，只能勘误留底，并要求 hash 不变及勘误块说明 §10 无 P10、§1.4 悬空且预注册未改。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "idates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdic"
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2512.18196",
>     "text": "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision"
>    }
>   ]
>  },
>  {
>   "idx": 79,
>   "query": "检验段尚不足 60 日时运行预注册验收脚本会发生什么，是否给出统计量；另外面对仓库中 D2 的两套编号，该表按哪一套解释、只把哪个面标为 `PENDING-D2`，若按另一套又涉及哪个面且它当前为何不是由 D2 造成？",
>   "gold_answer": "检验段不足 60 日时，脚本返回 `rc=3`，打印“未判定”，并说明本次运行不产生任何数、检验段保持干净，然后退出，连一个统计量都不给。仓库中的 D2 按训练臂 `D0/D1/D2/D3…` 这套理解，只把 `蒸馏` 标为 `PENDING-D2`；若按马拉松已知坏行那套，则 `评测/课程` 也要标，但它目前是缺数据的 `RUNTIME-BLOCKED`，不是 D2 引起。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2612.09803",
>     "text": "ngs demonstrate the value of graph difficulty-based ordering while showing that easy-to-hard progression is not universally optimal."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2602.00604",
>     "text": "ataset. Our experiments show that pretraining with CLAP pseudo-labels is the primary performance driver. On the XACLE test set, our system reaches an SRCC of 0.632, significantly o"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "Speculative decoding pairs a cheap drafter with parallel verification against the target. At ultra-long context it stops paying, because a drafter that attends over the full prefix"
>    },
>    {
>     "doc_id": "arxiv:2509.23688",
>     "text": "male) in training and 6-79 y (mean 19+/-13 y; 55 percent male) in validation, show that training on 15 sites and testing on 19 unseen sites yields superior cross-site generalizatio"
>    }
>   ]
>  },
>  {
>   "idx": 80,
>   "query": "在评估模型是否真的会计算时，常量作答基线全卷能得多少分、`S3_table` 与 `S4_count` 的众数作答各能达到多少，因而这两个构念要超过什么水平才说明会算；在交易执行默认参数下，被动限价最多等多久、最多挂几次、持仓风控多久轮询一次，而 close-all 超时未改又说明重试余量怎样？",
>   "gold_answer": "常量众数作答全卷得 31/384 = 0.081；`S3_table` 与 `S4_count` 各可到 0.167，众数分别为 0 和 21、各为 8/48。一个完全不计算的模型在这些构念上能拿 1/6，因此达到这里的胜利必须远超 0.167 才说明会算。执行默认值下，被动限价最多等 90 秒；`reprice` 默认为 1，循环 `range(reprice+1)`，所以最多挂 2 次；持仓风控每 5 秒轮询报价。`close-all timeout=120` 未动，18 次重试预算不变，安全余量没有被削弱。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2506.12597",
>     "text": "rmance on common instruction-tuning benchmarks while maintaining an optimal performance-compute trade-off compared to all baselines."
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2505.21930",
>     "text": "e fine-tuning performances of dataset combinations since methods like LoRA stay close to the base model. Hence, we use the gradients of the base model to estimate its behavior duri"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "ate that while state-of-the-art models achieve high compilation success, they perform significantly worse under our semantic metric. The best model, Claude-Sonnet-4.5, achieves onl"
>    },
>    {
>     "doc_id": "arxiv:2502.20709",
>     "text": "s demonstrate that FUSED's effectiveness is comparable to Retraining, surpassing all other baselines while greatly reducing unlearning costs."
>    },
>    {
>     "doc_id": "arxiv:2508.03365",
>     "text": "count for both acoustic and linguistic information."
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    }
>   ]
>  },
>  {
>   "idx": 81,
>   "query": "核对 V1/V2 落盘结果时，重算与落盘的最大绝对差是多少、CSV 行数怎样由两个版本天数构成；事件研究为何不能只改因子加载层、V1/V2/V3 必须怎样出现，看到结果后若要改文件又有什么限制？",
>   "gold_answer": "V2 与 V1 重算对落盘的最大绝对差都是 0.000e+00，V2 的 7 个字段全为 0；CSV 共 18,190 行，等于 5×（V2 的 1,785 天 + V1 的 1,853 天）。事件研究不改因子框架加载层，因为会污染全部因子、带来 PIT 前视和两套实现分叉，因此只写独立事件研究脚本；V1/V2/V3 三版都必须出现在输出里，不得删样本不报；看到结果后若要改文件，需另开 `-r2` 并声明是否已经看过结果。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "outer delivers 1.95x and 1.55x the throughput of the same baseline on SPROUT and OlympiadBench, respectively, while sending only 47% and 39% of the queries to the cloud."
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "gonal gradient projection to consolidate multiple concepts. Experiments on SD v1.5, SDXL, and Flux 1.0 across object, explicit-content, and artistic-style unlearning show that AVCE"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "a scarcity and distribution imbalance. We then leverage GroundingDINO to automatically generate spatial bounding box prompts by detecting local lesions. To unify tasks and resolve "
>    }
>   ]
>  },
>  {
>   "idx": 82,
>   "query": "准备以 seed 20261019、arm 为 `arms_L0_rat`、tag 为 `rat_r1` 运行之前，应预期原始明细落到哪里、相关目录是否已存在或会被静默跳过；同时读取上一交易日数据时，窗口覆盖或未覆盖该日对已武装状态和成交洁净判断分别怎样处理？",
>   "gold_answer": "应预期明细落到 `logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`；`rat_r1` 与 `rat_v6` 目录尚未落盘，且 `_ruler_runs/*rat*` 和 `_raw/*rat*` 都不存在，所以不会被 `:94` 静默跳过，但尚未实跑，跑后以实际落盘为准。上一交易日由注入日历用 `is_trading_day` 回退求得，并读 `days[0][\"clean\"]`；窗口覆盖该日则按该日已武装处理成交，使用 `allow_live_fills`，与 21:10 gate 一致；窗口未覆盖，例如今天才武装，则该日成交仍算 unclean。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2506.12597",
>     "text": "presenting a structurally sparse subset of the seed LLM's parameters that correspond to domain-specific knowledge within the data. SIMoE simultaneously learns an input-dependent ex"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2612.09803",
>     "text": "ngs demonstrate the value of graph difficulty-based ordering while showing that easy-to-hard progression is not universally optimal."
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "his threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code a"
>    },
>    {
>     "doc_id": "arxiv:2612.09803",
>     "text": "Beyond Easy-to-Hard: Investigating Tag-Entropy-Based Training Order in Graph Neural Networks"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "gh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feed"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "ectiveness of our proposed methods and framework."
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "Workload-based differentially private (DP) synthetic data methods privately measure aggregate queries and post-process the noisy answers into synthetic records. Generic workloads c"
>    }
>   ]
>  },
>  {
>   "idx": 83,
>   "query": "用 `--date` 重放改动前已部分跑过的历史日期时，步骤编号应如何查才不会错位，`preopen` 与 `decision` 的步数各变成多少；另外判断 WindowsApps 下的 `python.exe` 是否可用时，它的真身和版本是什么、该环境为何不是缺解释器而是缺什么库，Python311 环境里的 numpy 与 pandas 版本又是什么？",
>   "gold_answer": "重放改动前已部分跑过的历史日期，编号会像既往 append-only 历史日期一样错位，因此应按 agent 名查状态，不能写死 `step_no`；此次 `preopen` 由 8 步变 9 步，`decision` 由 5 步变 6 步。WindowsApps 下的 `python.exe` 实际指向 Python 3.14.6，不是桩解释器；该环境有 numpy 2.5.0 但没有 pandas，所以先前称它为桩不准确。Python311 环境则是 numpy 2.4.6、pandas 3.0.5。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "Continual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars bu"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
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
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "whole sentences replaced by neutral filler. Two AI readers, reading only rule-flagged held-out summaries, confirmed unsupported restrictions in 1.2% and 2.4% of all readable summar"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers"
>    }
>   ]
>  },
>  {
>   "idx": 84,
>   "query": "确认分钟缓存只是无人重跑而非损坏、并准备重跑后，应预期日期推进到哪一天而不是哪一天；重跑前还要留意工具说明里哪两处不主张等价的取舍，分别涉及缩尾处理和同业参照窗口？",
>   "gold_answer": "这份分钟缓存不是坏了，而是手动构建器没人重跑：缓存止于 2026-10-08，构建时分钟库只到该日，且无定时器或计划任务；夜盘最后可用日是 10-14，所以重跑会推进到 10-14，而不会到 10-15，修复明确且低风险。工具说明中的两处非等价取舍是：不做 winsorize，因为 PIT 的 1/99 会形成“参数依赖参数”的链；参照系用过去 12 个月同业，而不是本月同业。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables"
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "etworks, yet reproduced little of the difference in predictions between retained and excluded examples. Our findings suggest that locating the weights underlying a learned associat"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Memories That Outlive Their Reasons: Dependency-Tethered Memory for Tool-Using LLM Agents"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "Long-context large language model (LLM) inference has become the norm for today's AI applications. However, it is severely bottlenecked by the increasing memory demands of its KV c"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    }
>   ]
>  },
>  {
>   "idx": 85,
>   "query": "一套流程在评测阶段并列设置同题与盲测、规则金标加双盲人评（κ≥0.6）及 LLM-judge 控偏，并在交付阶段设置 stop_when 硬停或软停；当它要为“在领域内超越老师”做最终收口时，还必须明确哪三方面，而不能只是重述前面的测量数字？",
>   "gold_answer": "必须明确该说法在什么条件下成立、在什么条件下不成立、由谁判；不能以重述已有测量数字代替这一收口口径。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2508.03365",
>     "text": "count for both acoustic and linguistic information."
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "Long-running LLM agents compact their context, replacing most history with a summary. We ask whether handoff summaries state permissions or requirements the record does not support"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "When Do Summaries Become Instructions? Unsupported Policy in LLM Agents' Self-Written Handoff Summaries"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "cci-weighted neighbour blending and permanently private classification heads. 2) \\fibflp\\ augments this with accuracy-gated neighbour suppression, selectively down-weighting poorly"
>    },
>    {
>     "doc_id": "arxiv:2509.08000",
>     "text": "The release of open-weight large language models (LLMs) creates a tension between advancing accessible research and preventing misuse, such as malicious fine-tuning to elicit harmf"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "Autonomous AI research agents aim to speed up scientific discovery by automating the research pipeline from hypothesis generation to peer review. However, existing benchmarks rarel"
>    }
>   ]
>  },
>  {
>   "idx": 86,
>   "query": "WorkBuddy 的 v2d 允许调用 data_fund_flow，但结果只作丢弃处理，不得用于评分、结论或阻塞冲突，且 10 条候选未人工签字前不得训练。若某候选据此声称能带来稳健收益或低回撤，按铁律应先把它视为什么，只有哪两类来源才可例外判为结构性？",
>   "gold_answer": "应先默认视作 regime 顺风，直到证明它是结构性的。可判为结构性的只有国债负相关（债券避险是制度性的）和现金 0 回撤（定义性的）。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "Workload-Preserving Differentially Private Synthetic Data for Causal Inference via Maximum-Entropy Calibration"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "se to propose ModHiFi, an algorithm for model modification that requires no training data or loss function access. ModHiFi-P, for structured pruning, achieves an 11% speedup over t"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Large Language Models increasingly possess capabilities that carry dual-use risks. While data filtering has emerged as a pretraining-time mitigation, it faces significant challenge"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2509.21413",
>     "text": "Null-Space Filtering for Data-Free Continual Model Merging: Preserving Stability, Promoting Plasticity"
>    },
>    {
>     "doc_id": "arxiv:2507.05248",
>     "text": "his threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code a"
>    },
>    {
>     "doc_id": "arxiv:2511.09414",
>     "text": "te that PTE achieves an excellent balance between unlearning effectiveness and model utility across multiple general and industrial benchmarks such as CWRU and SCUT-FD."
>    }
>   ]
>  },
>  {
>   "idx": 87,
>   "query": "在核对某组评分输出时，如果某些 print 实际全在 main() 内，而看到的 21 行来自被导入脚本的自检块，应如何归类这类嫌疑；同时，按 strict 与 lenient 汇总中三口径的不同判定结果，哪一种口径组合呈现出 4/8 份学生件判定不同？",
>   "gold_answer": "这些 21 行来自被导入的唯一尺子脚本的自检块，属于误归属陷阱，不是缺陷。lenient 口径下 item、fact_maj、fact_all 的汇总为 6/2/0、6/2/0、2/6/0，RESULT: DISAGREE，并注明 4/8 份学生件三口径判定不同；strict 下只注明 3/8 份。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2505.03802",
>     "text": "el while maintaining the memory footprint of the 4-bit setting."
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
>     "doc_id": "arxiv:2509.20271",
>     "text": "ining data, limited model generalizability, and a lack of comprehensive evaluation across clinically relevant tasks. Here, we introduce VersaMammo, a versatile foundation model for"
>    },
>    {
>     "doc_id": "arxiv:2511.18463",
>     "text": "arameter scales and has the best data efficiency. Our code, models, and datasets are released on: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2507.02844",
>     "text": "to produce a final attack prompt that reliably triggers harmful responses from the target black-box MLLMs. Specifically, VisCo achieves a toxicity score of 4.78 and an Attack Succe"
>    }
>   ]
>  },
>  {
>   "idx": 88,
>   "query": "在簇级精确符号翻转检验中，若按三值规则由 p、T 和守卫 Δ₁ 决定 WIN、LOSS 或 TIE，那么当判定组合来自同一池子时，为避免构造层偏差，两项必达要求是什么，并凭什么决定不采纳？",
>   "gold_answer": "必须让两组合池子大小可比（或改用同池对照），并把置换零分布的中位数作为必检项；若中位数的绝对值偏离 0，就不予采纳。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.17901",
>     "text": "Understanding peptide properties is often assumed to require modeling long-range molecular interactions, motivating the use of complex graph neural networks and pretrained transfor"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "cratic, narrowly-used structures involved in solving tasks like math and fact retrieval."
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": "tions, a process that introduces the risk of semantic information loss and unfaithful interpretation, an issue compounded by LLMs' challenges in capturing critical logical structur"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "without catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "raining. Existing approaches address this by dynamically expanding the set of LoRA adapters, either maintaining a growing pool of task-specific modules or merging new adapters into"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "From Memorization to Reasoning in the Spectrum of Loss Curvature"
>    }
>   ]
>  },
>  {
>   "idx": 89,
>   "query": "当净改善 net=b−c、且 b≤16 时，要使 net≥16 在操作上意味着干净契约面必须 16/16 全修好，同时说明此时 p 门为何恒真；这些口径的关闭是否代表可以立即启动训练，还受什么条件阻挡？",
>   "gold_answer": "net≥16 等价于 c=0 且 b=16，即契约面必须 16/16 全修好；此时 p=P(Bin(16,.5)≥16)=1/65536≈1.526e-05<0.05，恒真，所以两门中 p 门冗余。关闭口径不等于启动训练，启动仍被单卡和四臂链挡着。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "Retrofit: Continual Learning with Bounded Forgetting for Security Applications"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2602.08167",
>     "text": "neck: without successful policies, we cannot verify reasoning quality; without quality reasoning, we cannot build robust policies. We introduce R&B-EnCoRe, which enables models to "
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "nable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "onal on the speculative cost per emitted token staying below the matched target-only cost."
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":75,"label":"Not","evidence":"10条均为无关arXiv论文片段，未涉及预交易校验报告字段或状态工具读数。","doc_ids":[]},
  {"idx":76,"label":"Not","evidence":"候选全为无关机器学习论文，未含预注册检验方向、D1/D3记录数或生命周期日志。","doc_ids":[]},
  {"idx":77,"label":"Not","evidence":"未出现t值、Sharpe、有效月缺口或负向结论审计流程等任何具体信息。","doc_ids":[]},
  {"idx":78,"label":"Not","evidence":"候选与金融域必查项、P10悬空及预注册勘误完全无关。","doc_ids":[]},
  {"idx":79,"label":"Not","evidence":"未涉及验收脚本rc=3、不足60日、D2编号或PENDING-D2判读。","doc_ids":[]},
  {"idx":80,"label":"Not","evidence":"候选未含常量基线得分、S3/S4众数或交易执行默认参数。","doc_ids":[]},
  {"idx":81,"label":"Not","evidence":"未出现V1/V2落盘差值、CSV行数或事件研究版本限制。","doc_ids":[]},
  {"idx":82,"label":"Not","evidence":"候选无关，未含seed路径落盘、静默跳过或交易日窗口处理信息。","doc_ids":[]},
  {"idx":83,"label":"Not","evidence":"未涉及--date重放步数、python.exe真身版本或numpy/pandas版本。","doc_ids":[]},
  {"idx":84,"label":"Not","evidence":"候选未提分钟缓存日期、winsorize取舍或过去12个月同业参照。","doc_ids":[]},
  {"idx":85,"label":"Not","evidence":"未出现“领域内超越老师”收口所需成立条件、不成立条件与判定者。","doc_ids":[]},
  {"idx":86,"label":"Not","evidence":"候选与WorkBuddy铁律、regime顺风或国债/现金例外完全无关。","doc_ids":[]},
  {"idx":87,"label":"Not","evidence":"未含main自检块误归属或strict/lenient三口径4/8判定信息。","doc_ids":[]},
  {"idx":88,"label":"Not","evidence":"候选未涉及精确符号翻转检验、同池要求或置换零分布中位数。","doc_ids":[]},
  {"idx":89,"label":"Not","evidence":"未出现net=b-c、16/16契约修复、p门或单卡四臂链条件。","doc_ids":[]}
]
```
