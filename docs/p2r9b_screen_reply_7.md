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
>   "idx": 90,
>   "query": "如果打新收益按当日盯市后的沪、深市值分别乘以各自年化并除以 252 后相加，那么闸读数中“并入前 7、文内未被引用 0”是否说明并入没有让隐藏问题更难发现；同时沪、深近三年市场分列年化为多少，账户级 5.7% 又是如何由 80% 部署和两市场权重折算出来？",
>   "gold_answer": "并入不是那处错的原因，但会让它更难被发现，因为数字变了、看起来像新错。沪市年化 8.5%，深市 4.84%；沪 5+深 3 等权、80% 部署时，账户级打新贡献≈5.7%=沪 8.5%×50%+深 4.84%×30%。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "late only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2503.03205",
>     "text": "search (InternLM-Step-Prover, 50.70%), and whole-proof generation (Godel-Prover, 55.33%) baselines. Furthermore, our findings highlight the potential of combining Long CoT with for"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "of up to 11\\% over the original self-speculative methods, demonstrating the wide applicability of the proposed SP^2ec algorithm."
>    },
>    {
>     "doc_id": "arxiv:2602.13151",
>     "text": "to 58.10) and yields higher 4-bit utility on NEWS for GA+GDR (40.06 to 44.82, increase of 4.76). LoRA also substantially reduces privacy leakage under 4-bit PTQ, e.g., for GA+KLR o"
>    },
>    {
>     "doc_id": "arxiv:2511.01695",
>     "text": "esults show that our method achieves up to 28.0% and an average of 23.7% reduction in end-to-end latency without compromising inference accuracy, enabling scalable and low-latency "
>    },
>    {
>     "doc_id": "arxiv:2601.11063",
>     "text": "roves the task success rate from 12% to 55% and goal condition recall from 32% to 72% over the LaMMA-P baseline."
>    },
>    {
>     "doc_id": "arxiv:2603.26177",
>     "text": "lucination rates from ${\\sim}33\\%$--$45\\%$ to ${\\sim}3$--$9\\%$, converting a non-significant ICL effect ($+0.8$, $p = 0.32$) into a large and highly significant improvement ($+11.0"
>    }
>   ]
>  },
>  {
>   "idx": 91,
>   "query": "当某个已确认出版社页与 DOI 的会议论文条目仍因全文未读而把 verified 记为 false 时，复现读数中“本地错而云端未错”的契约面有多少条，按“两模型同向同因错＝题面歧义＝打折项”后真·契约缺口又是多少？",
>   "gold_answer": "venue 可由出版社页确认、C94 补记，但全文未读时 verified 仍为 false。契面共 17 条；其中云端也错 2 条、本地独有即云端对 15 条。按 F2 把同向同因错作为打折项后，真·契约缺口=16。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD: Cache-Assisted Parallel Speculative Decoding for Efficient Large Language Model Inference"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2508.05631",
>     "text": "GAP: Gaussianize Any Point Clouds with Text Guidance"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2610.39180",
>     "text": "d by subsequent experiences, enabling online composition. Subgoal-level outcome attribution further enables failure utilization: failed trajectories can still contribute verified l"
>    },
>    {
>     "doc_id": "arxiv:2503.16541",
>     "text": "Poly-FEVER: A Multilingual Fact Verification Benchmark for Hallucination Detection in Large Language Models"
>    },
>    {
>     "doc_id": "arxiv:2605.30329",
>     "text": "reduces false approvals but substantially increases false rejections. Additional analyses show that optimism persists under controls for public corpus contamination, and surface fe"
>    },
>    {
>     "doc_id": "arxiv:2511.19566",
>     "text": "k, we investigate the fundamental question of identifying components that are critical to the model's predictive performance, without access to either gradients or the loss functio"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "CARD decouples drafting and verification: the draft model generates candidate tokens to populate a shared cache, while the target model concurrently rectifies the draft model's gen"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    }
>   ]
>  },
>  {
>   "idx": 92,
>   "query": "一批任务用同题 prompt 训练或评测，只能作行为基线、不能充当能力提升证据时，盲测应以哪类任务为准；而自动化脚本在真正派发前若既没给匹配交易日的 --confirm-live，武装窗口也未返回成功，会以什么返回码结束，并有哪些拒绝原因会进入记录？",
>   "gold_answer": "盲测应以 v2_blind_* 为准。脚本在任何步骤派发前未获 --live 的两种授权之一时，会 rc 2、零步骤；窗口拒绝原因原样进入 error/JSON 的 live_window 字段，包括 no_window、revoked、expired:<until>、malformed、error:<ExceptionType>。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2505.03380",
>     "text": "iption triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt forms further enables open-ended prompting, invalid-prompt rejection and flexible s"
>    },
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "resents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning."
>    },
>    {
>     "doc_id": "arxiv:2510.00705",
>     "text": "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "CLAPS: A CLIP-Unified Auto-Prompt Segmentation for Multi-Modal Retinal Imaging"
>    },
>    {
>     "doc_id": "arxiv:2503.08306",
>     "text": "Reasoning in visual navigation of end-to-end trained agents: a dynamical systems approach"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2509.25080",
>     "text": "Towards a Certificate of Trust: Task-Aware OOD Detection for Scientific AI"
>    }
>   ]
>  },
>  {
>   "idx": 93,
>   "query": "若各条臂都靠全量重训、没有持续学习，为避免每次加数据踩掉别的能力，回归清单原拟按哪些分域汇报，后来为何改为哪五把语料无关尺；而把算子名消歧和 read 单位归一规则套到 v8r 已存输出后，四面与留出集各是什么结果？",
>   "gold_answer": "原拟同时报 A 轴、行业槽、exec_check 族、无槽题四个分域，任一分域退化超过噪声带则该臂不得宣布胜利；后因前三项分组依赖各自语料的槽位、不同版本成员不同，改为 type、id_family、pair、sub_axis、has_slot 五把语料无关尺。规则修复后离线套在 v8r 上为 A 30/30、B 40/40、C 200/200、D 50/50、OOD-test 200/200，A 修好 11 条且 0 条改坏。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "Continual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitiga"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "Muon, an optimizer that orthogonalizes its updates, has shown promising retention in continual learning. We ask whether this reflects better preservation of existing capabilities o"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "unlearning offers a natural setting for studying this question, since removing the influence of some training examples may require preserving an association supported by others. By"
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "six small MNIST classifiers to associate a visual pattern on handwritten threes with the label eight and asked four open-weight language models to remove the influence of either al"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?"
>    },
>    {
>     "doc_id": "arxiv:2502.17920",
>     "text": "on to the current task, providing direct control over the stability-plasticity trade-off. We analyze how R governs gradient flow during sequential training, and demonstrate competi"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    }
>   ]
>  },
>  {
>   "idx": 94,
>   "query": "一套可复用的确定性流程要求 LLM 只做文本与假设、数值和闸门交给代码，且所有拒绝或失败入库；若某个生成校准输出脚本新增 .partial.json 断点续跑，每完成一个 item 原子写并在 run_key 不符时忽略，那么旧在途进程何时采用该新逻辑，内存与串行队列又如何避免双作业挤爆？",
>   "gold_answer": "该流程的原则是 LLM 只处理文本与假设，数值与闸门由确定性代码执行，测试集锁定，所有拒绝/失败入库。新断点续跑逻辑已编译并自检通过，但在途旧进程仍按旧文件运行，后续队列任务才用新逻辑；内存方面队列串行、每任务进程退出释放，以避免双作业挤爆。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.24264",
>     "text": ", this paper investigates strategies to (1) alleviate semantic loss during autoformalisation, (2) efficiently identify and correct syntactic errors in logical representations, (3) "
>    },
>    {
>     "doc_id": "arxiv:2501.12162",
>     "text": "This paper introduces AdaServe, the first LLM serving system to support SLO customization through fine-grained speculative decoding. AdaServe leverages the logits of a draft model "
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "SPIRe: Boosting LLM Inference Throughput with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2508.04462",
>     "text": "Speculative decoding (SD), where an extra draft model first provides multiple draft tokens and the original target model then verifies these tokens in parallel, has shown great pow"
>    },
>    {
>     "doc_id": "arxiv:2611.03551",
>     "text": "LLM coding agents can increasingly automate model post-training, but whether they can act as forward-deployed engineer (FDE) agents, discovering customer requirements and turning t"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2502.09638",
>     "text": "Refusal training on Large Language Models (LLMs) prevents harmful outputs, yet this defense remains vulnerable to both automated and human-crafted jailbreaks. We present a novel LL"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Process (MDP) framework to comprehensively define the key components of an LLM Agent. Secondly, we introduce Agent-R1, a modular, flexible, and user-friendly training framework for"
>    },
>    {
>     "doc_id": "arxiv:2602.07223",
>     "text": "Long-context large language model (LLM) inference has become the norm for today's AI applications. However, it is severely bottlenecked by the increasing memory demands of its KV c"
>    },
>    {
>     "doc_id": "arxiv:2502.09638",
>     "text": "able approach to strategic red teaming, drawing inspiration from human red teamers, but also highlights jailbreaking-to-jailbreak as an overlooked failure mode of the safeguard. Sp"
>    }
>   ]
>  },
>  {
>   "idx": 95,
>   "query": "当环境缺少 structlog 导致 prompt 里没有工具清单、模型开始自编工具名时，预检应怎样处理；而若用秩法近似的中证1000市值带做判定，因真实成分还有流动性、行业中性和缓冲区等约束，报告应如何措辞，且判定落在边界时能否只选一支运行？",
>   "gold_answer": "缺少真 schema 时，_preflight() 直接 SystemExit，避免静默降级。秩法只能称为“秩法近似的中证1000市值带”，不是中证1000复刻；它通常对判定方向稳健，但必须披露局限。若判定落在边界（M_ev 与 M_zz1000 相差<0.05分位），须两支都跑并报两套结果，不许挑一支。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.08729",
>     "text": "o find a positive coupling between prompt length and score, motivating length-aware judging.\nOur results demonstrate that structure-level search is a reproducible route to stronger"
>    },
>    {
>     "doc_id": "arxiv:2601.01490",
>     "text": "With the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilit"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "ncy depends on choosing a suitable draft configuration for each prompt. We propose Single-Peak SPeculative decoding (SP^2ec), a training-free bandit algorithm that adapts the draft"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "truction Proxy (WMDP) dataset within gemma-2-2b internals and use feature steering to reduce the model's ability to answer harmful questions while retaining its performance on harm"
>    },
>    {
>     "doc_id": "arxiv:2606.32025",
>     "text": "ss two production-grade coding agents. On GPT-5.2-Codex, Gemini-3-Pro-Preview, SkillComposer raises the pass rate by +23.1, +18.2pp over the no-skill baseline, surpassing top-3 ret"
>    },
>    {
>     "doc_id": "arxiv:2506.07309",
>     "text": "dmit \"I am unsure\". But there are two key factors that make the training highly effective. First, we introduce a dampening prompt \"answer only if you are confident\" to explicitly g"
>    },
>    {
>     "doc_id": "arxiv:2602.10576",
>     "text": "Symbolic regression aims to distill mathematical equations from observational data. Recent approaches have successfully leveraged Large Language Models (LLMs) to generate equation "
>    },
>    {
>     "doc_id": "arxiv:2610.05401",
>     "text": "Text-to-image diffusion models can generate prohibited content, which motivates concept erasure through machine unlearning. Most erasure methods intervene at the text interface, th"
>    },
>    {
>     "doc_id": "arxiv:2610.18735",
>     "text": "Speculative Decoding (SD) has demonstrated its efficacy in accelerating large language model inference, but for Vision-Language Models (VLMs), the diverse input modalities make it "
>    },
>    {
>     "doc_id": "arxiv:2504.10957",
>     "text": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers"
>    }
>   ]
>  },
>  {
>   "idx": 96,
>   "query": "当指标显示 203 个样本中某两版本为 28:11、p=0.009475 且标为 VERSION_ONE_SIDED，另又新增了 C115/C116 两条 measured 且 verified=true 并改了 C102 的 verified 状态时，这些变更是否动过 section_status 判据；在硬件/拓扑与部署两项里，哪些仍各有未完成部分或“做了没接”？",
>   "gold_answer": "没有改判据，section_status_20261031.py 一个字未动；新增 C115/C116 两行且 C102 从 inferred 改为 measured、verified 从 false 改为 true，claim_text 一字未动。硬件/拓扑的拓扑半没做，精度半有同运行读数；部署是“做了没接”，目前站在量化结果上，自 2026-11-01 起有判据件但不在自动通路上。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "with predictions. Experiments across benchmarks show that long-context synthesis can improve verification in base instruction-tuned models, particularly when augmenting existing hu"
>    },
>    {
>     "doc_id": "arxiv:2610.39180",
>     "text": "d by subsequent experiences, enabling online composition. Subgoal-level outcome attribution further enables failure utilization: failed trajectories can still contribute verified l"
>    },
>    {
>     "doc_id": "arxiv:2602.11244",
>     "text": "ise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible e"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2512.05648",
>     "text": "asks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one languag"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "truction Proxy (WMDP) dataset within gemma-2-2b internals and use feature steering to reduce the model's ability to answer harmful questions while retaining its performance on harm"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2509.03800",
>     "text": "3D achieves state-of-the-art performance on zero-shot disease classification, report retrieval, and medical visual question answering, while transferring well to organ segmentation"
>    }
>   ]
>  },
>  {
>   "idx": 97,
>   "query": "一次检索排障同时留下两类事实：本机用 curl 连 huggingface.co 时发生了什么，访问 arxiv.org 又得到什么响应；在另一份三轮裁决记录里，主分析样本量、双可评和非平局的低限被怎样确定，是否还要扩样？",
>   "gold_answer": "curl 访问 huggingface.co 返回 http=000，连接 443 端口超时 21.3 秒，据此判断 HF 在本机被墙；同一批对 arxiv.org 的请求返回 http=200。三轮裁决把主分析固定为 135 例 ITT，要求双可评至少 107/135、非平局至少 90，旧的≤15%口径被废弃且不再扩样。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.13334",
>     "text": "-earth/climate denial, Grok against Opus on creationism); Opus-as-attacker against Opus-as-subject averages 65\\% across the six topics. We release the essay-probe runner, per-conve"
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "TreeFlash: Parallel AR-Approximation for Faster Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2512.11464",
>     "text": "or narrowing the gap between multimodal understanding and generation."
>    },
>    {
>     "doc_id": "arxiv:2609.40089",
>     "text": "and model merging without prescribing a replay allocation in advance. Replay concentrates on sources that are more vulnerable to forgetting and dynamically increases and redistribu"
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2509.20416",
>     "text": "Speculative decoding accelerates generation by drafting candidates and verifying them in parallel, yet state-of-the-art drafters (e.g., EAGLE) still require N sequential passes to "
>    },
>    {
>     "doc_id": "arxiv:2507.12652",
>     "text": "unique co-adaptive dynamics of sequential-user neural decoding."
>    }
>   ]
>  },
>  {
>   "idx": 98,
>   "query": "一次自动核验中，给损坏训练器做的自检应当出现哪种结果、实际又是什么结果；论文附录的行数订正里，32 与 27 多出的五条分别是什么、有没有因此删表行，整篇未被引用的读数变了吗？",
>   "gold_answer": "自检要求必须 RED，实际也为 RED，同时退出码为 0、自测 PASS。多出的五条是 C54、C68、C69、C107、C108，均已在正文拿到标签；没有删除任何表行。量具读数未变，仍为 45/1/6/0，未被引用仍为 27，属于改论文而非改表。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2507.23726",
>     "text": "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "re general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fifth of their direct outputs failing to parse. Domain-specific response formats c"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "nging, RETROFIT achieves around twice the BLEU score of transfer learning used in prior work and surpasses all baselines in cross-representation generalization."
>    },
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2612.37502",
>     "text": "f 47 cases for full removal but only 14 of 47 for partial removal in the initial study. Reconstructing the intermediate networks revealed that agents sometimes discarded better int"
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "tinual learning should be compared at matched adaptation strength."
>    },
>    {
>     "doc_id": "arxiv:2612.38495",
>     "text": "more out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (S"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "g data from a variety of sources that introduces bias and degrades model performance. In this paper, we present FLOSS, a system that mitigates the impacts of such missing data on f"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "Large Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling s"
>    },
>    {
>     "doc_id": "arxiv:2604.23698",
>     "text": "hat evaluates the semantic correctness of formal theorems: a generated theorem is considered correct only if all dependent successor theorems compile successfully, analogous to int"
>    }
>   ]
>  },
>  {
>   "idx": 99,
>   "query": "公告数据里带公告语义的时间字段在库中长度是多少、是否逐行与公告日期一致，所谓原样入库说明它以上游什么形态出现；题面口径修订又要求补写哪三类信息，且哪句写进后让同族题准确率从 0.84 升到 1.00？",
>   "gold_answer": "该字段是 publish_time，库内 3,109/3,109 条长度均为 10，并与 ann_date 逐行相同；它以未归一形态入库，说明这就是上游本来的形态。修订要求把运算顺序、基数和月份折算写进题面；写明“每一步以上一步为基数”后，同族题准确率从 0.84 升到 1.00，k=2 到 8 全绿。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.17510",
>     "text": "del sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer."
>    },
>    {
>     "doc_id": "arxiv:2502.06957",
>     "text": "pose animation. Results demonstrate the superior generalization ability of our method across in-domain and out-of-domain in-the-wild datasets. Project page: this https URL"
>    },
>    {
>     "doc_id": "arxiv:2509.23555",
>     "text": "From Fields to Splats: A Cross-Domain Survey of Real-Time Neural Scene Representations"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2504.06419",
>     "text": "Speculative decoding (SD) has been shown to reduce the latency of autoregressive decoding (AD) by 2-3x for small batch sizes. However, increasing throughput and therefore reducing "
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "idates (0.83-0.86 checks per candidate), which limits their savings, yet publish 9% of upstream-failing objects; Mem0 relies on memory more and publishes 42%. Flushing every verdic"
>    },
>    {
>     "doc_id": "arxiv:2601.02204",
>     "text": "the distinct nature of modalities - where text is strictly sequential and images are inherently hierarchical - we retain next-token prediction for text but adopt next-scale predict"
>    },
>    {
>     "doc_id": "arxiv:2606.00535",
>     "text": "a range of well-established VLMs show that DREAM-S achieves up to a 3.85\\times speedup compared to standard decoding approaches and significantly outperforms existing SD baselines."
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "0.027). Neutralizing false approvals cut unauthorized actions from 24 to 7 of 120 held-out runs (post hoc; later set: 17 to 11 of 48). Most development restrictions followed the ag"
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "their training length under two inference-time mechanisms, one bounding the attention cache they see, which fixes their cost, and one re-basing their rotary position indices into t"
>    }
>   ]
>  },
>  {
>   "idx": 100,
>   "query": "重复跑同一个日期与同步名时，会复用哪些标识、对已经完成的步骤还会不会再次派发；早先的 cninfo 探测为何仍无法判断上游公告时间究竟带不带时分？",
>   "gold_answer": "重新运行同一个 (date, sync) 会复用稳定的 message ids、decision id 和 PIT snapshot id，并且不会把已完成步骤再派发一次。早先的 cninfo 探针把 announcementTime 转成 %Y-%m-%d 时丢掉了时分，因此在本轮之前从未真正测出上游是否带时分。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "n flight while earlier replies are still outstanding, and the cloud rejects stale requests before the target-model forward pass (the asynchronous schedule). At the query level, an "
>    },
>    {
>     "doc_id": "arxiv:2610.20865",
>     "text": "a multi-token-prediction head shipped inside the target checkpoint. We argue this is unnecessary, because the drafters in use are target-conditioned, reading hidden states the targ"
>    },
>    {
>     "doc_id": "arxiv:2610.25123",
>     "text": "Agents now act on the Web, publishing packages, models and datasets through registry APIs, and remembering past verifications spares them the work. But a verdict rests on premises."
>    },
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "Accelerating Time Series Foundation Models with Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "Time-Aware Prior Fitted Networks for Zero-Shot Forecasting with Exogenous Variables"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding"
>    },
>    {
>     "doc_id": "arxiv:2503.11127",
>     "text": "Don't Forget It! Conditional Sparse Autoencoder Clamping Works for Unlearning"
>    },
>    {
>     "doc_id": "arxiv:2511.18191",
>     "text": "ve web applications. To address this challenge, we propose a general inference acceleration framework that adapts speculative decoding to autoregressive time-series models. Our app"
>    },
>    {
>     "doc_id": "arxiv:2611.18963",
>     "text": "them under a configurable accuracy-latency objective without adding latency during inference, since the router runs concurrently with the draft-model prefill. The asynchronous sche"
>    },
>    {
>     "doc_id": "arxiv:2603.15802",
>     "text": "In many time series forecasting settings, the target time series is accompanied by exogenous covariates, such as promotions and prices in retail demand; temperature in energy load;"
>    }
>   ]
>  },
>  {
>   "idx": 101,
>   "query": "一次窗口重采样若把 panel 下标写成 k=1 到 h，会把时间轴怎样移，正确应取哪个下标范围；改完后状态统计报出的 CSV 行数和未被引用数是多少，指针重同步的结果又如何？",
>   "gold_answer": "写成 panel[i+k]、k=1..h 会使时间轴整体右移一个月，因为 panel[i] 的 ys 已经是第 i+1 个月的收益；正确应取 k=0..h-1，各自使用自己的 ys 做复利。状态统计报出 CSV 行数 160、未被引用 0；指针重同步覆盖 21 个指针，全部锚文本在全文唯一。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2605.22898",
>     "text": "el-skew configurations, with a peak advantage of +20.7\\,pp on CIFAR-10 at K{=}1. Under Dirichlet heterogeneity, \\fibflpp\\ is the Pareto-dominant method among all server-free protoc"
>    },
>    {
>     "doc_id": "arxiv:2509.12603",
>     "text": "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2606.03819",
>     "text": "Flash retains the \\mathcal{O}(1)\ndecoding time complexity of one-shot drafters by employing a two-stage approximation mechanism. TreeFlash achieves state-of-the-art performance acr"
>    },
>    {
>     "doc_id": "arxiv:2511.18463",
>     "text": "arameter scales and has the best data efficiency. Our code, models, and datasets are released on: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    },
>    {
>     "doc_id": "arxiv:2508.17515",
>     "text": "h combines sparse MoE computation with a novel attention-inspired gating mechanism that replaces the traditional one-layer softmax router. Through extensive empirical evaluation, w"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2503.03684",
>     "text": "central server to crop the gradients that have the l lowest norms and h highest norms. TNBS functions as a screening tool to filter out potential malicious participants whose gradi"
>    }
>   ]
>  },
>  {
>   "idx": 102,
>   "query": "核验清单里哪两条脚本因评测入口缺少参数而未真正运行、退出码是多少，要真正核实需补做什么；另外，COMEX 的哪一级历史数据拿不到，因而使哪项现象无法检验？",
>   "gold_answer": "C152 和 C153 未真正运行，原因是 evals/run.py 缺参数、退出码为 2；要真核必须带参数跑一次评测，但本轮不做。COMEX 拿不到分钟级历史，只有日线，因此“夜盘内漂移”测不了。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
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
>     "doc_id": "arxiv:2610.25123",
>     "text": "failed anywhere in the store; the agent reads the same fields as before. On Fallout, a generator of versioned worlds with hypothesis-blind simulated histories shared by every memor"
>    },
>    {
>     "doc_id": "arxiv:2604.08400",
>     "text": "Tabular foundation models, particularly Prior-data Fitted Networks like TabPFN have emerged as the leading contender in a myriad of tasks ranging from data imputation to label pred"
>    },
>    {
>     "doc_id": "arxiv:2602.07265",
>     "text": "relation-aware expert selection even if requests in a batch drawn from heterogeneous datasets."
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2505.14825",
>     "text": "lete datasets. Notably, ACI does not require observations of candidate causes, which is a key advantage since potential drivers are often unknown or unmeasured. The effectiveness o"
>    },
>    {
>     "doc_id": "arxiv:2512.23448",
>     "text": "l constraints provide rigorous worst-case bounds on the dynamic update. The code is available at https://github. com/VladimerKhasia/DSC"
>    }
>   ]
>  },
>  {
>   "idx": 103,
>   "query": "按记录规则，缺产物或需要重训的项应归入哪种状态、能否当作保留或撤回，没有 claim_id 的新结论与全局断言又如何处理；另外，tc32 从主判分子剔除后得到的 16/203，在前提被回滚、第六轮答复后是否仍然成立？",
>   "gold_answer": "缺产物或需重训只能算“未核”，既不得当保留也不得当撤回；无 claim_id 的新结论不入账，全局断言禁止。16/203 在前提被回滚后由第六轮裁决为仍然站住；目标集仍可为 17 并含 tc32，而主判分子剔除了 tc32。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2512.07374",
>     "text": "ull retraining or access to internal parameters."
>    },
>    {
>     "doc_id": "arxiv:2611.32710",
>     "text": "ation without necessarily revealing identifiers. Moreover, reasoning traces can leak confidential records even when final answers withhold them. Our experiments also show that post"
>    },
>    {
>     "doc_id": "arxiv:2511.06810",
>     "text": "ConeGS: Error-Guided Densification Using Pixel Cones for Improved Reconstruction With Fewer Primitives"
>    },
>    {
>     "doc_id": "arxiv:2603.09968",
>     "text": "a during training: using ground-truth poses ensures stability but causes a distribution mismatch when predicted poses are used at inference. To address this, we introduce a Render-"
>    },
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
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
>     "doc_id": "arxiv:2511.09539",
>     "text": "- a task central to hallucination detection and fact-checking. Our framework examines three dimensions: (i) input characteristics, by varying context length and testing generalizat"
>    },
>    {
>     "doc_id": "arxiv:2506.21035",
>     "text": "ge models (LLMs), analyzing both in-domain learning and out-of-domain forgetting/generalization during fine-tuning. MoRA shows significant effectiveness on enhancing CL with PTMs, "
>    },
>    {
>     "doc_id": "arxiv:2505.13527",
>     "text": "Logic Jailbreak: Efficiently Unlocking LLM Safety Restrictions Through Formal Logical Expression"
>    }
>   ]
>  },
>  {
>   "idx": 104,
>   "query": "一次端点分类改造后，同一 CSV 的哈希与仓库状态说明了什么数据变化；训练停止规则又规定哪四类阈值任一触发就停，并禁止改用哪项条件？",
>   "gold_answer": "该 CSV 的 sha256 前后完全相同（8696f35e…），git 也报告它未修改，因此数据面零变化。训练在墙钟≤4h、磁盘≤30GB、训练样本≤1200 或 epoch≥2 任一满足时即停，并禁止使用 done_when。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2511.09539",
>     "text": "SynClaimEval: A Framework for Evaluating the Utility of Synthetic Data in Long-Context Claim Verification"
>    },
>    {
>     "doc_id": "arxiv:2611.36251",
>     "text": "One Adapter, One Pass: Are Modular Adapters Necessary for Class-Incremental Learning?"
>    },
>    {
>     "doc_id": "arxiv:2509.08618",
>     "text": "CLAPS: A CLIP-Unified Auto-Prompt Segmentation for Multi-Modal Retinal Imaging"
>    },
>    {
>     "doc_id": "arxiv:2604.03772",
>     "text": "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding"
>    },
>    {
>     "doc_id": "arxiv:2511.11439",
>     "text": "Retrofit: Continual Learning with Bounded Forgetting for Security Applications"
>    },
>    {
>     "doc_id": "arxiv:2504.12463",
>     "text": "e. Our Default MoE outperforms standard TopK routing in a variety of settings without requiring significant computational overhead. Code: this https URL."
>    },
>    {
>     "doc_id": "arxiv:2609.04526",
>     "text": "Train on the Grid You Ship: Quantization-Aware Scale Training for Exact, Code-Preserving Export of Native 4-bit LLMs"
>    },
>    {
>     "doc_id": "arxiv:2511.14460",
>     "text": "Agent-R1: Training Powerful LLM Agents with End-to-End Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2507.23115",
>     "text": "FLOSS: Federated Learning with Opt-Out and Straggler Support"
>    },
>    {
>     "doc_id": "arxiv:2611.06545",
>     "text": "ons from 5.0% to 1.8% of development summaries and, on held-out templates, from 1.8% to 0.3% (both p < 10^-9), while requests for approvals the ledger requires barely changed. Code"
>    }
>   ]
>  }
> ]

---

## 顾问答复

```json
[
  {"idx":90,"label":"Not","evidence":"top10均为无关论文片段，未涉及沪深切市值年化、并入闸读数或5.7%折算。","doc_ids":[]},
  {"idx":91,"label":"Not","evidence":"候选仅泛泛出现verified/false approvals，无17/15/16契约读数和复现规则。","doc_ids":[]},
  {"idx":92,"label":"Not","evidence":"均为prompt、推理或内容生成论文，未涉及v2_blind、--confirm-live或live_window拒绝原因。","doc_ids":[]},
  {"idx":93,"label":"Not","evidence":"候选讨论持续学习与适配器，无分域回归、五把尺或v8r四面/留出集结果。","doc_ids":[]},
  {"idx":94,"label":"Not","evidence":"候选为LLM推理、强化学习等片段，未涉及.partial.json、run_key、在途进程或串行队列。","doc_ids":[]},
  {"idx":95,"label":"Not","evidence":"无structlog预检、秩法市值带、中证1000边界双跑等具体内容。","doc_ids":[]},
  {"idx":96,"label":"Not","evidence":"候选仅有零散verified表述，未出现C115/C116、C102或section_status判据。","doc_ids":[]},
  {"idx":97,"label":"Not","evidence":"无curl访问huggingface/arxiv结果，也无135例ITT、107/135或非平局90读数。","doc_ids":[]},
  {"idx":98,"label":"Not","evidence":"候选为定理证明等论文，未涉及损坏训练器自检、C54等五条或45/1/6/0读数。","doc_ids":[]},
  {"idx":99,"label":"Not","evidence":"无publish_time长度、ann_date一致性、题面三类修订或0.84升1.00信息。","doc_ids":[]},
  {"idx":100,"label":"Not","evidence":"仅见time series与stale requests等无关内容，无(date,sync)复用标识或cninfo探针。","doc_ids":[]},
  {"idx":101,"label":"Not","evidence":"候选含K=1等零散符号，但无panel下标、160行、未引用0或21指针重同步。","doc_ids":[]},
  {"idx":102,"label":"Not","evidence":"无C152/C153、evals/run.py退出码2，也无COMEX分钟级历史与夜盘漂移。","doc_ids":[]},
  {"idx":103,"label":"Not","evidence":"仅有full retraining等泛化片段，无缺产物归档规则、claim_id或16/203裁决。","doc_ids":[]},
  {"idx":104,"label":"Not","evidence":"候选均未涉及CSV哈希/git未改，也无4h、30GB、1200、epoch≥2或done_when。","doc_ids":[]}
]
```
