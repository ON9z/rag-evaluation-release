# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts**能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts支持旧gold_answer全部关键answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分key unit或泛结论但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的chunk_id；若full/partial但找不到明确支持chunk，改not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AP01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "WorkBuddy 的 v2d 允许调用 data_fund_flow，但结果只作丢弃处理，不得用于评分、结论或阻塞冲突，且 10 条候选未人工签字前不得训练。若某候选据此声称能带来稳健收益或低回撤，按铁律应先把它视为什么，只有哪两类来源才可例外判为结构性？",
>   "gold_answer": "应先默认视作 regime 顺风，直到证明它是结构性的。可判为结构性的只有国债负相关（债券避险是制度性的）和现金 0 回撤（定义性的）。",
>   "contexts": [
>    {
>     "chunk_id": 416,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 395,
>     "text": "communication-efficient pre-training framework, DEPT. Our method decouples embeddings from the transformer body while simultaneously training the latter on multiple data sources without requiring a shared vocabulary. DEPT can: (1) train robustly and effectively under significant data heterogeneity, (2) minimize token embedding parameters to only what the data source vocabulary requires, while cutting communication costs in direct proportion to both the communication frequency and the reduction"
>    },
>    {
>     "chunk_id": 1334,
>     "text": "Large language models (LLMs) are increasingly being used to extract structured knowledge from unstructured financial text. Although prior studies have explored various extraction methods, there is no universal benchmark or unified evaluation framework for the construction of financial knowledge graphs (KG). We introduce FinReflectKG - EvalBench, a benchmark and evaluation framework for KG extraction from SEC 10-K filings. Building on the agentic and holistic evaluation principles of FinReflectKG"
>    },
>    {
>     "chunk_id": 1068,
>     "text": "Program synthesis methods, whether formal or neural-based, lack fine-grained control and flexible modularity, which limits their adaptation to complex software development. These limitations stem from rigid Domain-Specific Language (DSL) frameworks and neural network incorrect predictions. To this end, we propose the Chain of Logic (CoL), which organizes the synthesis process into an activity flow and provides heuristic control to guide the process. Furthermore, by integrating neural networks wi"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ared three state-of-the-art methods: Latent Dirichlet Allocation (LDA), Top2Vec, and BERTopic. Our findings reveal that LDA with 20 topics produces the most interpretable results for human users and demonstrates higher robustness in topic assignments when the number of topics varies, while Top2Vec shows superior classification performance. Second, we establish a novel quantitative framework linking document sentiment to fund performance, transforming qualitative information traditionally requiri"
>    },
>    {
>     "chunk_id": 430,
>     "text": "Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs"
>    },
>    {
>     "chunk_id": 64,
>     "text": "LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 1145,
>     "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
>    },
>    {
>     "chunk_id": 1298,
>     "text": "Unveiling Hedge Funds: Topic Modeling and Sentiment Correlation with Fund Performance"
>    },
>    {
>     "chunk_id": 1157,
>     "text": "the observed optimization results for interpretation of the discovered extrema in terms of their role in achieving the desired flow-field.\nBy a sequence of local optimized parameter changes around intermediate CFD simulations acting as ground truth, it is possible to speed up the global optimization if (a) the local neighbourhoods of the parameters in which the changed parameters must reside are sufficiently large to compete with the grid-sized steps and its large number of simulations, and (b)"
>    }
>   ],
>   "jid": "AP09"
>  },
>  {
>   "query": "一个候选因子要满足“可归因”，需要满足什么增量与中性化后的条件？配套的功效/样本量脚本在本轮自测通过后，MDE 为 0.15 与 0.10 的评估对分别是多少，其中 0.15 含 20% 余量时又是多少？",
>   "gold_answer": "可归因要求它不能是别的因子的马甲，即组合增量要大于 0，且中性化后仍存活。功效/样本量脚本自测给出 MDE 0.15 时评估对为 84.8，含 20% 余量为 107；MDE 0.10 时为 193.8。",
>   "contexts": [
>    {
>     "chunk_id": 188,
>     "text": "ers accordingly. Experiments demonstrate that models considering conditions before answering improve answer accuracy by 11.75%, with an additional 7.15% gain when conditions are explicitly provided. These results highlight that apparent hallucinations may stem from inherent query ambiguity rather than model failure, and demonstrate the effectiveness of condition reasoning in QA, providing researchers with tools for rigorous evaluation."
>    },
>    {
>     "chunk_id": 932,
>     "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
>    },
>    {
>     "chunk_id": 220,
>     "text": "ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness."
>    },
>    {
>     "chunk_id": 53,
>     "text": "ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%."
>    },
>    {
>     "chunk_id": 650,
>     "text": "d demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL"
>    },
>    {
>     "chunk_id": 1257,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 1501,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 719,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 1344,
>     "text": "decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after training on 2000-2017, the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks. Key contributions include scalable cross-modal integration, a hierarchical RL structure for enhanced stability, and open-source reproducibility."
>    },
>    {
>     "chunk_id": 69,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    }
>   ],
>   "jid": "AP10"
>  },
>  {
>   "query": "在复核 `sam_guard13` 的 `s20261013_evalcf6.json` 应落到哪个 Windows 目录时，也不能把档 C 的“没数据”等同于“测过为零”：对 USDCNY 重新取数后返回什么形态、含哪项、覆盖到哪段日期？",
>   "gold_answer": "`s20261013_evalcf6.json` 对应的 Windows 目录是 `C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`。档 C 的“没数据”不等于“测过为零”，该轴必须复核取数；USDCNY 被记为档 C 是因取数失败，但复测通过 `ak.currency_boc_sina('美元', …)` 能取得 `(3,193, 6)`，含央行中间价，覆盖 2015-01-29 至 2026-10-16。",
>   "contexts": [
>    {
>     "chunk_id": 416,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 1429,
>     "text": "n entity-aware retrieval."
>    },
>    {
>     "chunk_id": 88,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 486,
>     "text": "59 dataset. Our code is available at this https URL."
>    },
>    {
>     "chunk_id": 1010,
>     "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
>    },
>    {
>     "chunk_id": 434,
>     "text": "imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora."
>    },
>    {
>     "chunk_id": 1373,
>     "text": "idates. Our experiments test multiple models with three scoring functions on two retrieval datasets to demonstrate that HPS dramatically reduces tie-induced instability, and TRM accurately recovers expected metric values. This combination enables a more consistent and reliable evaluation system for lower-precision retrievals."
>    },
>    {
>     "chunk_id": 1257,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 974,
>     "text": ". We release the open-source framework and dataset at this https URL."
>    },
>    {
>     "chunk_id": 625,
>     "text": "c programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in"
>    }
>   ],
>   "jid": "AP11"
>  },
>  {
>   "query": "当新旧两期覆盖矩阵不能直接相减、其差异只代表测量仪器变化时，如果 14 个构念中有 8 个的教师单票期望已经恰好等于 1，为什么整把尺的胜出上限只有约 0.43，而且学生接近满分时最可能打平？",
>   "gold_answer": "两期矩阵之差是仪器差而非系统差，不能当成系统进步。那 8 个构念上学生最好也只能达到 1.0，因此 Δ′≤0 恒成立；整把尺的正向只能来自剩余 6 个，并被 8 个零值稀释，所以理论上界为 6/14≈0.43，学生接近满分时最可能得到平局。",
>   "contexts": [
>    {
>     "chunk_id": 719,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 387,
>     "text": "momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD separation: at a fixed token budget, SGD is inefficient compared to Adam when common batch size values are used; however, while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime, drastically shrinking the gap. Interestingly, SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing expla"
>    },
>    {
>     "chunk_id": 1056,
>     "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
>    },
>    {
>     "chunk_id": 1418,
>     "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
>    },
>    {
>     "chunk_id": 368,
>     "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
>    },
>    {
>     "chunk_id": 705,
>     "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
>    },
>    {
>     "chunk_id": 96,
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
>    },
>    {
>     "chunk_id": 177,
>     "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
>    },
>    {
>     "chunk_id": 235,
>     "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
>    },
>    {
>     "chunk_id": 1517,
>     "text": "Independently digitized literary texts can differ in numbering and segmentation, making verse identifiers unreliable keys for parallel corpus construction. We present a Marathi--English resource with 8,824 human-resolved verse-to-passage links, occurrence-specific target identifiers, and explicit coverage labels. We evaluate how numbering, query representation, and alignment procedure affect correspondence recovery. With shared Qwen embeddings, global dynamic programming (DP) and restricted Veca"
>    }
>   ],
>   "jid": "AP12"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "AP09",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文均为无关主题，未提及WorkBuddy、regime、国债或现金0回撤。"
  },
  {
    "jid": "AP10",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文未涉及可归因、中性化、MDE 0.15/0.10或样本量数值。"
  },
  {
    "jid": "AP11",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文未出现目标Windows目录、USDCNY取数形态或日期覆盖。"
  },
  {
    "jid": "AP12",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文未涉及14构念、8个零值、6/14上界或平局条件。"
  }
]
```
