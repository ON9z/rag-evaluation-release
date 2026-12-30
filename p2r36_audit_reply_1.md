# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R36C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R36C001",
>   "文本1": "Distinct Semantic IDs for Generative Retrieval via Collision Separation with Stage-Aware Quantized Residuals\n\nGenerative retrieval and recommendation models decode semantic IDs (SIDs), short code sequences produced by a residual-quantized autoencoder (RQ-VAE). An RQ-VAE can assign the same SID to several items, including items unseen during training. These collisions can substantially hurt retrieval, because even a correctly generated SID cannot identify the intended item. We propose Direct SID Collision Separation (DSCS), an RQ-VAE training objective that pushes apart the encodings of items sharing an SID. At high strength on the original path, DSCS reduces collisions but lowers reconstruction quality and retrieval on most catalogs. Where retrieval falls, the right SID is generated less often. One possible explanation is that the collision loss moves item encodings while the codebooks stay fixed between refits. We therefore propose Stage-Aware Quantized Residuals (SAQR), where each codebook learns by gradient from its own residual and so moves with the encodings. With SAQR, DSCS at low strength reduces collisions while preserving much of SAQR's reconstruction gain. Across five public datasets spanning four retrieval task types, DSCS+SAQR yields an average relative improvement of 20% in strict retrieval recall@10 over the original RQ-VAE.",
>   "文本2": "N-best Verifier for Semantic-ID Generative Retrieval\n\nSemantic-ID (SID) generative retrieval is trained by teacher-forced next-token prediction (NTP), yet serving returns ranked items after finite beam search and SID-to-item grounding, often with several relevant items per history. NTP therefore does not generally optimize the multi-positive item-ranking objective that serving ultimately requires. For a fixed candidate pool, the two objectives are equal only when there is only one positive candidate and each SID corresponds to exactly one candidate item---conditions broken by SID collisions and invalid or unretrieved routes. This paper presents the \\emph{$N$-best Verifier} (NBV), a parameter-efficient, serving-aligned post-training method. A frozen generator produces its implemented $N$-best item pool; NBV then uses frozen history states, candidate SID embeddings, and sequence scores to increase the aggregate probability assigned to relevant in-pool items over the generator's own distractors. In the OpenOneRec experiments, only a 3.23--4.82M-parameter ranker---0.06--0.19\\% of the corresponding generator---is trained; generation, search, and grounding remain fixed. Across four released OpenOneRec backbones, NBV improves Short Video Rec Recall@32 by 13.7--14.6\\% and Pass@32 by 14.2--16.2\\% over likelihood ranking on the identical pool, and substantially improves Ads Rec. A parameter-matched DIN adaptation retains most of these gains but trails NBV on 14 of 16 task--backbone--metric comparisons. This matched control isolates scoring architecture while holding frozen generator representations, pool-matched supervision, and parameter count fixed. On YaMBDa-5B, fixed and daily NBV improve mean R@100 by 7.35\\% and 9.39\\%, respectively, over RQ-NTP.",
>   "query": "DSCS+SAQR与NBV在SID生成检索中干预的环节有何不同？",
>   "answer": "DSCS+SAQR在RQ-VAE训练阶段把共享同一SID的物品编码推开，并让码本随各自残差学习，以减少SID碰撞并改善重建与召回；NBV则在生成后对冻结生成器产生的N-best候选池进行轻量后训练，利用历史状态、候选SID嵌入和序列分数提高相关候选的聚合概率，同时保持生成、搜索和接地不变。",
>   "quote1": "an RQ-VAE training objective that pushes apart the encodings of items sharing an SID",
>   "quote2": "increase the aggregate probability assigned to relevant in-pool items"
>  },
>  {
>   "pid": "P2R36C002",
>   "文本1": "Retrieving Surgical Experience: Video Foundation Models for Similar-Case Robotic Surgical Assistance\n\nVideo-to-video retrieval in robotic surgery is a challenging yet potentially valuable capability for surgical education, preoperative preparation, and intraoperative decision support. By retrieving relevant segments from previously recorded procedures, surgeons can access reference cases exhibiting similar operative phases, steps, or anatomical situations. However, retrieval from large-scale surgical video archives remains difficult. Existing medical retrieval systems have primarily focused on text-based queries over clinical reports or image-based queries over preoperative imaging, while video-based retrieval remains comparatively underexplored despite video being the primary source of visual information during minimally invasive and robotic procedures. In this work, we present a training-free framework for efficient robotic surgical video retrieval. Our approach leverages foundation video encoders to extract semantic representations of surgical clips and uses FAISS-based similarity search for efficient nearest-neighbor retrieval, enabling real-time querying without task-specific model training. The framework is integrated into \\textbf{SurgiMatch}, a web-based platform that manages surgical videos and their associated feature representations and supports both offline video queries and live-stream-based retrieval. We evaluate the proposed approach on three datasets: two public surgical video datasets, Cholec80 and MultiByPass140, and a private dataset of robotic urological procedures acquired with the daVinci Single-Port system, including prostatectomy and nephrectomy cases. The results demonstrate that foundation video representations enable meaningful retrieval across different surgical procedures and datasets without task-specific training, highlighting the potential of the proposed framework as a generalizable and real-time solution for surgical video retrieval.",
>   "文本2": "Adaptive Multimodal Video Retrieval under Resource Constraints for Known-Item Search\n\nInteractive known-item search seeks an exact video moment under time and hardware constraints. Visual retrieval alone can miss text, speech, and actions, while additional models increase memory use and latency. We present two retrieval strategies over shared visual, caption, OCR, and ASR indexes. Hardware Adaptive Multimodal Retrieval (HAMR) supports CPU and GPU configurations with optional vision-language reranking. LLM Managed Sparse Dense Retrieval (LMSDR) uses a hosted language model to rewrite queries, select channels, and set fusion weights while retaining one local dense encoder. Offline evaluation on TKIS, QA, and TRAKE queries from the Ho Chi Minh City AI Challenge 2026 shows task-dependent effectiveness--latency trade-offs: CPU Lite achieves synthetic KIS MRR of 0.334 versus 0.328 for GPU, while reranking improves audited KIS and TRAKE at increased latency. Our team, MLIoT_GPUOverHeat, scored 79.1/86 points in the qualifying round and received an overall assessment of Good in the final round across 35 TKIS, QA, TRAKE, and VKIS queries.",
>   "query": "SurgiMatch 与 HAMR 在控制检索计算开销上分别依赖什么策略？",
>   "answer": "SurgiMatch 用基础视频编码器提取语义表征，并通过 FAISS 相似度搜索进行高效最近邻检索，从而无需任务特定训练即可实时查询；HAMR 则支持 CPU 和 GPU 配置，并可选择启用视觉-语言重排，以适配时间和硬件约束下的效果与延迟权衡。",
>   "quote1": "enabling real-time querying without task-specific model training",
>   "quote2": "supports CPU and GPU configurations with optional vision-language reranking"
>  },
>  {
>   "pid": "P2R36C003",
>   "文本1": "Recovering Affective Signals in Baroque Opera: A Comparative Evaluation of Human and LLM Annotation\n\nWe investigate whether affective annotations of 18th-century opera aria texts can be predicted from symbolic musical features beyond chance-level. Leveraging the Metastasian repertoire, in which single libretti were set by dozens of composers, we analyse 1,668 distinct musical settings across 85 aria texts. Evaluating 19 conditions, we contrast human expert annotations against zero-shot LLM labelling (Gemma 3, Phi-4) over three label space types: human-defined, historically motivated (Descartes' taxonomy of passions), and LLM-proposed. Classification skill is assessed using symbolic music features under aria-grouped cross-validation, normalised against a stratified dummy baseline. While human schemes yield statistically significant but modest predictive signal (skill=0.024-0.045), Gemma 3 re-annotation more than doubles this performance. Notably, the best-performing conditions across historically motivated and LLM-proposed taxonomies achieve skill comparable to human schemes, suggesting that composers' choices reflect textual affect under multiple taxonomy designs with capable annotation. Negative silhouette coefficients across all conditions indicate that affective categories do not form geometrically coherent clusters, suggesting that Baroque composers realised the same affect through musically heterogeneous strategies. However, the significant recovery of text-derived labels indicates that affective distinctions encoded in Metastasio's aria texts remain detectable across diverse musical settings despite compositional variance.",
>   "文本2": "Evaluating and Improving Search Relevance in Two-sided Marketplaces with Human-Aligned Multimodal LLMs\n\nSearch relevance in large e-commerce marketplaces is difficult to optimize using engagement signals alone: clicks and purchases are sparse, delayed, and biased toward popular or highly exposed items, while semantic relevance is often subjective and multimodal. We present an end-to-end, production-deployed system for improving search relevance in Etsy's two-sided marketplace using human-aligned multimodal large language models (LLMs). We first align an LLM annotator to expert relevance judgments with curated examples, reasoning-based prompting, and self-consistent inference, enabling scalable relevance labeling in a subjective domain. We then train a multimodal offline teacher on LLM-annotated data and distill its semantic knowledge into a low-latency three-tower student model for online retrieval-stage filtering. Across offline experiments, multimodal signals and rationale supervision consistently improve relevance classification, with gains concentrated on partially relevant and irrelevant cases. In online A/B tests on live production traffic, the deployed student model significantly reduces candidate irrelevance at the retrieval stage and enhances downstream search conversion when leveraged in ranking. These results demonstrate a practical, end-to-end path for integrating aligned multimodal LLMs into industrial search systems under strict real-time serving constraints.",
>   "query": "Gemma 3 零样本情感标注与 Etsy 搜索相关性多模态 LLM 标注器在人工监督环节上有何差异？",
>   "answer": "Gemma 3 以零样本方式产生情感标注，并与人工专家标注在不同标签空间下对照，不由专家样例对齐；Etsy 则先用精选样例、推理式提示和自洽推断将 LLM 标注器对齐到专家相关性判断，再进行可扩展标注。",
>   "quote1": "we contrast human expert annotations against zero-shot LLM labelling (Gemma 3, Phi-4)",
>   "quote2": "We first align an LLM annotator to expert relevance judgments"
>  },
>  {
>   "pid": "P2R36C004",
>   "文本1": "BenchSage: Building Executable Agent Benchmarks from Plain-Language Requests\n\nEvaluating AI agents requires testing how they act in real environments, which are costly to build and verify by hand. Existing automated methods either generate static question--answer sets or rely on agents to design and check tasks from scratch, which often yields unreliable tests. We introduce BenchSage, an autonomous pipeline that turns a plain-language request into a verified agent benchmark. BenchSage distills 1167 existing benchmark papers and repositories across 15 domains into 269 reusable skills. It pairs this library with a four-role pipeline where independent agents review the plan before construction and verify the finished tasks through execution. We evaluate $14$ solver models across $30$ benchmarks constructed for Coding and Scientific Discovery. Baseline methods produce easy tasks where most models score above 81% and ranking reliability drops near zero. BenchSage instead achieves the highest task discrimination, split-half reliability, and LLM-judged validity. Inspecting solver trajectories on the BenchSage benchmarks further reveals where agents fail. On Coding, agents often stop as soon as existing tests pass, so their changes fail on edge cases or break existing functionality. On Scientific Discovery, scripts run cleanly, yet agents fail silently when they skip data cleaning or state conclusions that contradict their own output. We hope BenchSage makes it practical to build reliable benchmarks on demand and identify where agents fall short as they move into new domains.",
>   "文本2": "EvolvingResearch Benchmark: How Well Do Deep Research Agents Adapt to Evolving User Requirements?\n\nUsers working with deep research agents may revise their requirements as research progresses, yet most existing benchmarks evaluate single-turn tasks with fixed requirements, leaving adaptation to these changes insufficiently assessed. We introduce EvolvingResearch, a multi-turn benchmark that supports fair, turn-by-turn comparisons of deep research agents' ability to adapt to evolving user requirements across 4 scenarios motivated by real-world research needs. Building on DRACO tasks and their original rubrics, we structure task requirements and apply predefined update rules to construct 150 multi-turn research tasks spanning 543 annotated turns, covering (1) deepening, (2) requirement withdrawal, (3) direction switching, and (4) mixed scenarios. Each task pairs a predefined user-query sequence shared across agents with turn-specific criteria for evaluating each complete report along 3 dimensions: (1) continuing requirement satisfaction, (2) newly applicable requirement satisfaction, and (3) scope compliance. Experiments with 5 frontier models in a shared ReAct harness reveal incomplete and uneven adaptation. Model strengths vary across scenarios and evaluation dimensions, while scope compliance is a shared weakness, particularly in direction switching. Turn-level analyses further show that satisfaction of continuing requirements can decline as tasks change, and previously satisfied requirements may go unmet when users return to them. We make EvolvingResearch and its evaluation code available at https://github.com/zjukg/EvolvingResearch to support systematic analysis of adaptation failures that single-turn evaluation alone does not readily reveal.",
>   "query": "BenchSage与EvolvingResearch在揭示智能体失败所依托的评测设置上有何不同？",
>   "answer": "BenchSage通过四角色流水线在构建前审查计划，并以执行验证已完成任务，在Coding和Scientific Discovery的可执行智能体基准上考察求解模型；EvolvingResearch则依据预定义的需求更新规则构造多轮研究任务，沿持续需求满足、新增需求满足和范围合规三个维度逐轮评测深度研究智能体的适应情况。",
>   "quote1": "a four-role pipeline where independent agents review the plan before construction",
>   "quote2": "a multi-turn benchmark that supports fair, turn-by-turn comparisons"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R36C001",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然比较问句；回答需两文分别说明训练期碰撞分离与生成后N-best校验；query未泄漏答案；两文均涉及SID生成检索中的干预环节，引文逐字支撑核心回答。"
  },
  {
    "pid": "P2R36C002",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句；需两文分别说明SurgiMatch免任务训练的实时检索与HAMR的硬件自适应及重排策略；未泄漏答案；两文均涉及视频检索计算开销控制，引文逐字支撑回答。"
  },
  {
    "pid": "P2R36C003",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然比较问句；需两文分别说明零样本标注与对齐专家判断的监督方式；未泄漏完整答案或引文；两文均涉及LLM标注中的人工监督差异，引文逐字支撑回答。"
  },
  {
    "pid": "P2R36C004",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句；需两文分别说明可执行基准构建与多轮需求演化评测设置；未泄漏答案；两文均为智能体评测基准并涉及失败揭示，引文逐字支撑核心设置。"
  }
]
