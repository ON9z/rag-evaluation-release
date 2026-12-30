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
>   "idx": 150,
>   "query": "哪些情况属于必须判红的坏样本，例如缺 S9、空答截断、伪造工具记录和未解决冲突？既然教师三票多数只比单票高 1.12 个百分点却付出约三倍推理成本，为什么还要单独考察同成本下学生是否不输？",
>   "gold_answer": "必须判红的情况包括未来 data_date、编造 EID、伪造工具记录、weights/prior≠100、缺 S9、空答或截断、context_dirty=1、fake visible_trace、把未解决冲突当事实，以及旧阈值或旧错误百分比。三票多数相对单票的 1.12 个百分点增益以三倍推理成本为代价；主判决 VOID 由教师列决定，学生再强也改不了，因此“同等成本下学生是否不输”是一个独立的成本轴问题。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "ied. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal articles in computer science) to examine the effect of reasoning across multiple "
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "ures the dynamic interplay of variables, where their roles as causes and effects can shift repeatedly over time. Second, a mathematically justified objective criterion determines t"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2605.04515",
>     "text": "Video Large Language Models (Video-LLMs) excel in general video understanding but often base physical judgments on event expectations rather than observations. We find that they no"
>    },
>    {
>     "doc_id": "arxiv:2504.10331",
>     "text": "ian. Compared to state-of-the-art NeRF-based methods, LL-Gaussian achieves up to 2,000 times faster inference and reduces training time to just 2%, while delivering superior recons"
>    },
>    {
>     "doc_id": "arxiv:2512.09923",
>     "text": "Splatent: Splatting Diffusion Latents for Novel View Synthesis"
>    }
>   ]
>  },
>  {
>   "idx": 151,
>   "query": "当A1的收益前提被一次当场证伪时，究竟改的是A1本身，E1–E5与噪声带是否动过？另外，一份原始记录读到200行，而v1.6文档提到70样本、5份memo，这两者能不能当作同一版本，后续该查什么？",
>   "gold_answer": "改动只落在A1的动作上，E1–E5和噪声带口径完全没有动。原始记录为200行，但它与框架v1.6所说的70样本、5份memo并非同一快照或版本，需要回查历史。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.03365",
>     "text": "When Good Sounds Go Adversarial: Jailbreaking Audio-Language Models with Benign Inputs"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "ion turns memory into a liability: in long simulated chats, an agent reading a memory of atomic facts publishes 62% of the objects whose failure lies upstream, each backed by a rec"
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "Temporal Contrastive Decoding: A Training-Free Method for Large Audio-Language Models"
>    },
>    {
>     "doc_id": "arxiv:2612.32203",
>     "text": "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ce across Gaussian budgets, with especially strong gains under tight primitive constraints where efficient placement is crucial."
>    },
>    {
>     "doc_id": "arxiv:2612.32203",
>     "text": "earance, and scene text while aiming to preserve unrelated content. We evaluate models before and after fine-tuning on the original video-question-answer examples, using both the o"
>    },
>    {
>     "doc_id": "arxiv:2612.37717",
>     "text": "Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    }
>   ]
>  },
>  {
>   "idx": 152,
>   "query": "已知阈值分母会随参数在3与5之间变化，已被认定为缺陷，但2/3还是2/5尚未裁定；既然当前覆盖率、容量、成本、选股比例等约束都是静态常量，系统会陷入怎样的问题，设计上应转向什么？",
>   "gold_answer": "判据是绝对数2，而分母随参数在3和5之间变化，于是同一证据会变成2/3=67%或2/5=40%，少给一个参数反而判得更严；分母漂移已定为缺陷，但取2/3还是2/5仍未裁。现有约束全为静态常量，等价于在固定环境里挑赢家，不能支持因子持续证明自己，因此提案转向从易到难的三层动态约束。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "Recent advancements in foundation models, such as the Segment Anything Model (SAM), have significantly impacted medical image segmentation, especially in retinal imaging, where pre"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "Physics-Informed Uncertainty Enables Reliable AI-driven Design"
>    },
>    {
>     "doc_id": "arxiv:2502.13022",
>     "text": "s biased estimates and thus leads to policies that can be harmful. To address this limitation, we employ causal sensitivity analysis and derive a semi-parametrically efficient esti"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2507.12297",
>     "text": "favorable continual learning performance across multiple downstream datasets, validating its effectiveness in dynamic scenarios."
>    }
>   ]
>  },
>  {
>   "idx": 153,
>   "query": "系统研究层已有25因子、10闸门回测和研究员化组件，为什么评测盘点说服务化/观测这一面缺的不是HTTP通路而是一个计时器，它在哪里，HTTP客户端又在哪？",
>   "gold_answer": "研究层包含 factor_library 的25因子、factor_backtester 的10闸门和 factor_researcher 研究员化，并被称为唯一活 alpha 杠杆。服务化/观测面列有 evals/run_p3.py 里的一个计时器，但状态是没做，缺的是计时器而不是通路；HTTP 客户端在 :491。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2509.25080",
>     "text": "assessing the trustworthiness of AI-based scientific predictions. Our code is publicly available at this https URL"
>    },
>    {
>     "doc_id": "arxiv:2507.14501",
>     "text": "Advances in Feed-Forward 3D Reconstruction and View Synthesis: A Survey"
>    },
>    {
>     "doc_id": "arxiv:2508.10404",
>     "text": "mechanisms, revealing persistent vulnerabilities in current NLP this http URL, the method's effectiveness varies across prompts and layers, and its generalizability to other archit"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "Large Language Model (LLM) agents with tool use can behave inconsistently across independent runs from identical states. They may call different tools, produce contradictory output"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    }
>   ]
>  },
>  {
>   "idx": 154,
>   "query": "工具调用题出现3条失败、DeepSeek选股首轮只有22%命中、评分器又出现0重叠时，怎样区分题面或金标错误、推理预算耗尽和格式归一化问题，各自怎么处理？",
>   "gold_answer": "3条失败全是题面缺陷、零真错：v1的TSLA和0700.HK只写“某只股票”且题面未限定A股，调用query_market_data可由题面推出，修法是在全部tool_call题面写覆盖范围，不能只写进不调用的题面；v2中get_latest_policies(limit=10)与工具描述一致，两个工具都成立，应让tools接受两者并只钉limit=10。DeepSeek首轮22%不是老师弱，而是reasoning吃光300 token导致content为空，修预算后98%。评分器0重叠来自裸码与带后缀金标不匹配，归一化后31/50；新评分器须先用已知坏样本自证。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.03915",
>     "text": "ovide a theoretical framework for analyzing the Auxiliary-Loss-Free Load Balancing (ALF-LB) procedure -- proposed by DeepSeek's Wang et al. (2024) -- by casting it as a primal-dual"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "wise supervision to mitigate error accumulation. Coupled with a constrained draft tree that preserves lossless verification cost, FastEagle delivers substantial wall-clock speedups"
>    },
>    {
>     "doc_id": "arxiv:2601.10810",
>     "text": "rom O(1) recall to O(N) reasoning). While the causal mechanism underlying this behavioral shift requires further investigation, our findings provide a dynamic weight-level counterp"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "om the current state, providing a consistency score at each turn without requiring the full trajectory to complete. When used as a reward signal for fine-tuning, RSD reduces AUC co"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "different deployment settings. The proposed method, namely XShare, requires no retraining and dynamically adapts to each batch by maximizing the total gating score of selected expe"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "Alpaca), FastEagle consistently outperforms EAGLE-3 in speedup under both greedy and stochastic decoding, with comparable average acceptance lengths. These results indicate that re"
>    }
>   ]
>  },
>  {
>   "idx": 155,
>   "query": "评测/课程面虽有four_arm_verdict却被称为有路没人走，这条唯一调用路径是什么？而确认电池里pe_premium与dupont等失分为何触发闸门FAIL，瓶颈真在算子算术吗，对强推理代理的结论又是什么？",
>   "gold_answer": "评测/课程面被标为有路但没人走，唯一调用者是_chain_four_arms.sh:175。确认电池中dupont仅5/30、pe_premium为18/30、peg为28/30，对应b=0、c=47、Δ=−0.313、McNemar p≈0，闸门FAIL，vol学生错2/30也超限；失分集中在选错行或选不全，不是算子算术错。当前7B瓶颈是指认实体/选行；对强推理代理并无超越，所谓计算面超越只能作为相对i问财产品的描述性结论。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.12597",
>     "text": "rmance on common instruction-tuning benchmarks while maintaining an optimal performance-compute trade-off compared to all baselines."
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
>     "doc_id": "arxiv:2506.14262",
>     "text": "ntified by using the natural-gradient mismatch. We present many examples demonstrating how machines can learn to adapt quickly by using posterior correction."
>    },
>    {
>     "doc_id": "arxiv:2601.18638",
>     "text": "tification in machine-learning-driven inverse design for high-dimensional problems, and establish physics-informed uncertainty as a viable alternative to quantifying uncertainty in"
>    },
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2602.06448",
>     "text": "Large Language Model (LLM)-based scientific agents have accelerated scientific discovery, yet they often suffer from significant inefficiencies due to adherence to fixed initial pr"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2612.36245",
>     "text": "nable second-order control of nuisance-induced bias. This yields root-$n$ normality and semiparametric efficiency without sample splitting, together with valid multiplier-bootstrap"
>    }
>   ]
>  },
>  {
>   "idx": 156,
>   "query": "实验与复核模块同时管7臂、哈希校验和跨臂任务集对齐时，开卷面30题实际采用哪三臂，判分容差与strict怎么定，什么情况下算memorized？",
>   "gold_answer": "实验与复核模块负责7臂、指标、重算summary、预注册及代码和config哈希校验、跨臂task_id集一致性以及JSON/CSV结果。开卷面30题的实际三臂是闭卷、开卷（DB行渲染）和错上下文（同形状换内容）；判分为0.5%容差并按题面“保留N位”要求strict；开卷答对且错上下文也答对时记为memorized。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2602.16052",
>     "text": ". Experiments across multiple model scales and datasets show that this method yields 10--30\\% higher throughput than state-of-the-art speculative decoding baselines (EAGLE-3) at co"
>    },
>    {
>     "doc_id": "arxiv:2510.16411",
>     "text": "owcasing its applicability in fine-tuning tasks for large-scale systems."
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "regardless of whether those individual datapoints are memorized. We support this by showing a correspondence between task data's activation strength with low curvature components t"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "diagnostic testbed that bridges symbolic reasoning with geometric reconstruction, enabling principled benchmarking of progress in compositional generalization, data-driven scientif"
>    },
>    {
>     "doc_id": "arxiv:2510.24256",
>     "text": "We characterize how memorization is represented in transformer models and show that it can be disentangled in the weights of both language models (LMs) and vision transformers (ViT"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2506.10335",
>     "text": "ers through two lightweight multi-layer perceptrons (MLPs) for final rendering. Extensive experiments on diverse benchmarks demonstrate that our method significantly outperforms Ne"
>    },
>    {
>     "doc_id": "arxiv:2511.10833",
>     "text": "Equation discovery from data is a core challenge in machine learning for science, requiring the recovery of concise symbolic expressions that govern complex physical and geometric "
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    }
>   ]
>  },
>  {
>   "idx": 157,
>   "query": "打包应用未实际构建Docker镜像，却在本机回环用打包目录启动时，健康检查、邀请码登录和面板读取分别验到了什么？这套应用所用的约束适配层又如何组合原有下单校验与新增硬闸，费用为何放在仿真里而不参与校验？",
>   "gold_answer": "本机未装Docker，因此没有执行docker build；Dockerfile只做CMD JSON、端口、无DB/secret的静态检查。回环以--from-env启动后，FINAGENT_BETA_API_KEY对应/api/v1/health返回200，邀请码使/login返回302，页面和API可正常读取bundle内panel/*.json。约束层复用validate_order、T+1、涨跌停、ST、整手及卖出手数检查，并新增交易时段、集合竞价、tick、停牌、参与率等硬闸，由adapter组合并按gate_id去重；费用只在paper_sim中计算，不参与校验，也不写不存在的pretrade.check。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.10293",
>     "text": "DeepDRR datasets indicate superior SSIM and LPIPS performance, while runtime assessments confirm its viability for interactive applications. Disentangled360 facilitates mixed-reali"
>    },
>    {
>     "doc_id": "arxiv:2509.06467",
>     "text": "e, whose powerful visual features can serve as a robust prior for multiple medical tasks. This opens promising future directions, such as leveraging its features to enforce multivi"
>    },
>    {
>     "doc_id": "arxiv:2509.21413",
>     "text": "Null-Space Filtering for Data-Free Continual Model Merging: Preserving Stability, Promoting Plasticity"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "a roadmap for leveraging neural rendering not only for image synthesis but also for perception, interaction, and content creation across real and virtual environments."
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "truction Proxy (WMDP) dataset within gemma-2-2b internals and use feature steering to reduce the model's ability to answer harmful questions while retaining its performance on harm"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "CLAPS: A CLIP-Unified Auto-Prompt Segmentation for Multi-Modal Retinal Imaging"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "Retrofit: Continual Learning with Bounded Forgetting for Security Applications"
>    },
>    {
>     "doc_id": "arxiv:2509.21413",
>     "text": "ally, NUFILT achieves state-of-the-art performance with minimal forgetting on both vision and NLP benchmarks, improving average accuracy by 4-7% over OPCM and WUDI-Merging, while n"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    }
>   ]
>  },
>  {
>   "idx": 158,
>   "query": "这份汇总39轮工作、并声明旧文档冲突时以它为准的最终交付，若复现工具注册查询，为什么必须先说明Python解释器？哪个环境带有structlog，裸python会怎样，注册表中共有多少个工具？",
>   "gold_answer": "该交付被声明为唯一权威汇总，其他60多份文档只是过程留痕，冲突时以它为准。get_tool_registry需要structlog；只有指定虚拟环境中的Python 3.11.9具备，裸python 3.14.6会报ModuleNotFoundError，所以报告rc前必须先说明所用解释器。工具注册表共有13个工具。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2508.07165",
>     "text": "tion, progression prediction, and report generation. These tasks were evaluated on 32 public datasets and 5 private cohorts. PRISM consistently outperformed both non-pretrained mod"
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "One of the major challenges in machine learning is maintaining the accuracy of the deployed model (e.g., a classifier) in a non-stationary environment. The non-stationary environme"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "ntify four bottlenecks in this engagement: (1) incomplete discovery, with 40% of withheld requirements missing or misrepresented; (2) unreliable execution; (3) underused compute bu"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "Can LLM Agents Be Forward-Deployed Engineers? Requirement Discovery and Delivery for Enterprise Text-to-SQL"
>    },
>    {
>     "doc_id": "arxiv:2504.08626",
>     "text": "ts highlight the benefits of the proposed method. The source code is available at this https URL."
>    }
>   ]
>  },
>  {
>   "idx": 159,
>   "query": "为避免用覆盖子集冒充全市场因子、并把脏数据当信号，因子闸门对覆盖率、缺失机制和数据契约各有什么要求？又与当前评测预注册文档的版本和所含条款如何对应，该文档存在什么候选不一致？",
>   "gold_answer": "覆盖率哨兵要求覆盖不低于20%；缺失机制须随机，覆盖子集不能在市值、行业或ST上有系统偏倚；数据契约要求时点宇宙、价格健全、因子有限，任一违反即视为数据bug。配套的docs/mc4-eval-preregistration-20261216.md为v1.5、时间02:20，包含样本量、阈值和judge条款，但有候选不一致。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "Large Language Models increasingly possess capabilities that carry dual-use risks. While data filtering has emerged as a pretraining-time mitigation, it faces significant challenge"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "Federated learning protocols face a structural trilemma: canonical server-based aggregation~\\cite{mcmahan2017} creates a single point of failure and gradient inversion risk; decent"
>    },
>    {
>     "doc_id": "arxiv:2501.04409",
>     "text": "ction. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to enhance gradient protection as much as possible but without loss of DFL model pr"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "Accurate univariate forecasting remains a pressing need in real-world systems, such as energy markets, hydrology, retail demand, and IoT monitoring, where signals are often intermi"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "rors compared to both data filtering and a previously proposed instantiation of Gradient Routing. Unlike shallow unlearning approaches that can be quickly undone through fine-tunin"
>    }
>   ]
>  },
>  {
>   "idx": 160,
>   "query": "同一行token总量为8086的块在第0轮用72秒、第1轮却用520秒，短块却没变慢，这怎样否证步时只由token数决定的幂律上界？方法学上同期对照E24和双版本对照E34分别得到什么结果？",
>   "gold_answer": "原先按每步=Σb·n^3给出的k=2约1.9倍、k=4约3.6倍只是上界；同一8086行token块从72秒变520秒，而短块仍为30秒，说明步时并非token数的单一函数，而是token数乘以随时间或显存状态漂移的费率，幂律只是拟合并掩盖了两个簇的阶梯。同期对照中同期t为+19~+45、属机械关系，真滞后约0，故没有lead-lag；双版本对照A为4.13、B为3.04，说明陷阱存在但未触发。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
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
>     "doc_id": "arxiv:2612.32635",
>     "text": "ivation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore m"
>    },
>    {
>     "doc_id": "arxiv:2604.15383",
>     "text": "ing method for unified LALMs that mitigates this effect at inference time. TCD constructs a temporally blurred slow-path view by smoothing the input waveform and re-encoding it, th"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "ntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconR"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "ation and computes attention only over these entries when drafting subsequent tokens. This not only improves the draft token acceptance rate but also incurs low KV selection overhe"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "gorously enforces hierarchical physical validity while simultaneously applying fine-grained, token-level penalties to suppress redundant structures. Consequently, PiT-PO aligns LLM"
>    }
>   ]
>  },
>  {
>   "idx": 161,
>   "query": "在ModelScope上线检查中，页面状态和健康端点该看到什么，平台占用Authorization及注入Bearer时网关要怎样避免站内请求401？研究上又为什么禁止把单样本尺子的离谱结果当结论、以及挑选方向与预注册相反的p值立项？",
>   "gold_answer": "上线检查要求/healthz为200、根路径需邀请码登录、/api/v1/health带X-FinAgent-Key返回200；页面应出现as_of、paper_pending、live=0、WEAK_PASS，且无8888/8899/8900链接。平台占用Authorization，Docker创空间不要用Bearer；平台还会注入自己的Bearer，网关只把fak_开头的Bearer当应用key，其余忽略并回落cookie，否则站内对话或设置会401 unauthorized_malformed。研究上，单样本尺子的“好得离谱”结果本窗口已抓出5次，不能当结论；方向与预注册相反者即使p≈0.0002~0.0015也被多次拒绝，不得拿来挑p值立项。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2602.18093",
>     "text": "on. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2601.20334",
>     "text": "h for robotics systems to leverage actively maintained agent infrastructure and benefit directly from ongoing advances in frontier models. Code is available at this https URL"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2511.18463",
>     "text": "arameter scales and has the best data efficiency. Our code, models, and datasets are released on: this https URL."
>    }
>   ]
>  },
>  {
>   "idx": 162,
>   "query": "用10道闸门加防自欺机器判因子生死时，为什么任一闸门不过就等于整体失败？而判断系统能力时，问答对、单列排序取前10、同文复述、末位算术和老师错一题为何都不算？",
>   "gold_answer": "十闸门体系以“任一闸门不过=整体FAIL”为核心，避免只盯test超额这类单指标的爬榜式自欺，并吸取AAR几何平均计分的教训。系统能力也不等于问答分数或决策后果；单列排序取前10只是代码该做的仪器；同文阅读复述不等于事件影响；末位算术或舍入不是能力；老师答错一题的集合只是题面构造，不是系统能力。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.14262",
>     "text": "ntified by using the natural-gradient mismatch. We present many examples demonstrating how machines can learn to adapt quickly by using posterior correction."
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "One-shot block drafters for speculative decoding generate the full draft in a single forward pass, achieving strong throughput by eliminating sequential token generation. However, "
>    },
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "K_g{=}\\lceil N/2\\rceil gossip passes, and cosine-annealed self-retention calibration. We establish a convergence rate bound and three supporting propositions governing normalisatio"
>    },
>    {
>     "doc_id": "arxiv:2507.23534",
>     "text": "jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature space near decision boundaries, leading to more stable and robust continual learnin"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "In this work, we question whether multiple adapters are necessary. We show that a substantial part of the forgetting of a single adapter that keeps learning stems from classifier o"
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?"
>    },
>    {
>     "doc_id": "arxiv:2607.08122",
>     "text": "eric workloads often retain an advantage for point RMSE as privacy relaxes. The broader lesson is a tradeoff: distributional fidelity can help point accuracy, but valid causal infe"
>    },
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2612.32635",
>     "text": "g no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning  in activated-expert count, recovering the fit to $\\Rsq\\approx0.90$-- on all three"
>    }
>   ]
>  },
>  {
>   "idx": 163,
>   "query": "开源回测组件为什么不能脱离FinAgent一键运行，真正公开的是什么？同时beta API key怎样列出或吊销，服务端保存什么，key可见次数以及失效、缺少read权限时返回什么状态码？",
>   "gold_answer": "factor_backtester和factor_library依赖pandas、numpy及本地SQLite市场数据库，不能脱离FinAgent独立运行，数据也不在仓库里，所以公开的是标准和结论，而非可一键跑通的独立回测器。API key可用py -3.11 -m scripts.beta_setup --list-api-keys列出，用--revoke-api-key <id>吊销；服务端只存SHA256，key只打印一次；revoked为真或过期后立即401，没有read scope返回403。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "of the agent's plan during execution, and an explicit experiment-environment specification covering hardware, budget scope, and production checks."
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "Rethinking Machine Unlearning: Models Designed to Forget via Key Deletion"
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "and model merging without prescribing a replay allocation in advance. Replay concentrates on sources that are more vulnerable to forgetting and dynamically increases and redistribu"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "lts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2506.08849",
>     "text": "e explicitly modeling ultrasound-specific noise is key to unlocking foundational intelligence in automated ultrasound diagnosis. The source code is available at this https URL."
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2603.15033",
>     "text": "ng data. This creates a mismatch with real deployment scenarios where unlearning requests can be anticipated, revealing a fundamental limitation of post-hoc approaches. We propose "
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    }
>   ]
>  },
>  {
>   "idx": 164,
>   "query": "默认服务端 LLM 配置里模型名和接口基址分别是什么？R1–R4 可复算金融计算实验比较了哪两种模型设置，且金标由什么产生、明确不把什么当作金标？",
>   "gold_answer": "默认模型名是 deepseek-flash，接口基址是 https://api.deepseek.com/v1。R1–R4 实验比较的是 Qwen2.5-7B-Instruct 4-bit（base）与 trace pilot adapter（30 条/1 epoch）；金标由代码复算，老师答案不被当作金标。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "to enhance the efficiency and adaptability of LLM deployments across varied application scenarios."
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2610.33012",
>     "text": "Recursive Semantic Divergence for LLM Agent Consistency"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "Generative Skill Composition for LLM Agents"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "ails to update the model's internal representations based on search feedback, often yielding physically inconsistent or mathematically redundant expressions. In this work, we propo"
>    },
>    {
>     "doc_id": "arxiv:2509.18362",
>     "text": "FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction"
>    },
>    {
>     "doc_id": "arxiv:2602.08607",
>     "text": "VocalNet-MDM: Accelerating Streaming Speech LLM via Self-Distilled Masked Diffusion Modeling"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization"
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
  {"idx":150,"label":"Not","evidence":"候选仅涉及误批控制、定理证明等，无判红清单或三票成本结论","doc_ids":["arxiv:2605.30329","arxiv:2509.12603","arxiv:2611.32710"]},
  {"idx":151,"label":"Not","evidence":"候选无A1、E1–E5、噪声带或200行与70样本版本信息","doc_ids":["arxiv:2508.03365","arxiv:2610.25123","arxiv:2612.32203"]},
  {"idx":152,"label":"Not","evidence":"候选无2/3与2/5分母漂移，也无静态约束转动态三层方案","doc_ids":["arxiv:2511.06810","arxiv:2504.06419","arxiv:2512.23448"]},
  {"idx":153,"label":"Not","evidence":"候选未提25因子、十闸门、evals/run_p3计时器或HTTP客户端","doc_ids":["arxiv:2511.10833","arxiv:2610.33012","arxiv:2509.08729"]},
  {"idx":154,"label":"Not","evidence":"候选仅泛谈DeepSeek负载均衡、解码等，无三条失败、22%或0重叠处理","doc_ids":["arxiv:2512.03915","arxiv:2610.33012","arxiv:2611.03551"]},
  {"idx":155,"label":"Not","evidence":"候选无four_arm_verdict调用路径，也无pe_premium、dupont及闸门数据","doc_ids":["arxiv:2506.12597","arxiv:2612.38495","arxiv:2610.25123"]},
  {"idx":156,"label":"Not","evidence":"候选虽谈记忆，但无7臂、开卷30题三臂、0.5%容差或strict规则","doc_ids":["arxiv:2510.24256","arxiv:2602.16052","arxiv:2511.10833"]},
  {"idx":157,"label":"Not","evidence":"候选无Docker未构建、回环健康/邀请码检查或约束适配层内容","doc_ids":["arxiv:2512.10293","arxiv:2509.08618","arxiv:2511.11439"]},
  {"idx":158,"label":"Not","evidence":"候选无39轮权威汇总、structlog解释器差异或13个工具信息","doc_ids":["arxiv:2611.03551","arxiv:2610.25123","arxiv:2602.07265"]},
  {"idx":159,"label":"Not","evidence":"候选无20%覆盖率、缺失机制、数据契约或v1.5预注册候选不一致","doc_ids":["arxiv:2512.05648","arxiv:2509.12603","arxiv:2508.17515"]},
  {"idx":160,"label":"Not","evidence":"候选虽涉token计数与投机解码，但无8086块72/520秒及E24、E34对照","doc_ids":["arxiv:2612.32635","arxiv:2606.03819","arxiv:2610.20865"]},
  {"idx":161,"label":"Not","evidence":"候选无ModelScope上线检查、Authorization/Bearer处理或预注册反向p值规则","doc_ids":["arxiv:2611.06545","arxiv:2602.18093","arxiv:2502.06957"]},
  {"idx":162,"label":"Not","evidence":"候选无十闸门任一失败即整体FAIL，也无系统能力不计项清单","doc_ids":["arxiv:2611.36251","arxiv:2607.08122","arxiv:2612.32635"]},
  {"idx":163,"label":"Not","evidence":"候选无回测组件依赖、beta API key列出吊销、SHA256或401/403规则","doc_ids":["arxiv:2603.15033","arxiv:2511.09539","arxiv:2610.25123"]},
  {"idx":164,"label":"Not","evidence":"候选无deepseek-flash基址，也无R1–R4的Qwen设置与代码复算金标","doc_ids":["arxiv:2511.14460","arxiv:2610.33012","arxiv:2501.12162"]}
]
```
