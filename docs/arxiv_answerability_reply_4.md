# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "在严格主判口径下，学生与教师的分差集中在什么现象，双方口语名比例各是多少？工具失败或未授权时应输出什么，且禁止哪种检索方式？",
>   "gold_answer": "严格主判下学生为212/200/194、教师67，差异集中于口语名：教师60/240（25.0%），学生4/240（1.7%）；工具失败或无授权应写unknown，并禁止浏览器WorkBuddy/live无日期WebSearch。",
>   "contexts": [
>    {
>     "chunk_id": 1298,
>     "text": "n. We demonstrate that cultural background significantly affects multimodal hate speech annotation in our dataset. The average pairwise agreement among countries is just 74%, significantly lower than that of randomly selected annotator groups. Our qualitative analysis indicates that the lowest pairwise label agreement-only 67% between the USA and India-can be attributed to cultural factors. We then conduct experiments with 5 large VLMs in a zero-shot setting, finding that these models align more"
>    },
>    {
>     "chunk_id": 827,
>     "text": "Control Illusion: The Failure of Instruction Hierarchies in Large Language Models"
>    },
>    {
>     "chunk_id": 529,
>     "text": "trongly correlate with task accuracy at the language level, the sample-level alignment often fails to distinguish correct from incorrect predictions, exposing alignment as a necessary but insufficient condition for success."
>    },
>    {
>     "chunk_id": 739,
>     "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
>    },
>    {
>     "chunk_id": 410,
>     "text": "Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling"
>    },
>    {
>     "chunk_id": 1292,
>     "text": "perform well on textual equations, they fail on visually grounded counterparts. To understand this gap, we decompose the task into coefficient counting and variable recognition, and find that counting is the primary bottleneck, even when recognition is accurate. We also observe that composing recognition and reasoning introduces additional errors, highlighting challenges in multi-step visual reasoning. Finally, as equation complexity increases, symbolic reasoning itself becomes a limiting facto"
>    },
>    {
>     "chunk_id": 1454,
>     "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
>    },
>    {
>     "chunk_id": 1566,
>     "text": "Psychometrics measures people from their responses but usually describes the materials they respond to by experts' codes or word counts. Named scores derived from text embeddings describe each text on many named coordinates, yet the usual evidence, accurate prediction of item difficulty, reproducibility and correspondence with learners' responses, would remain unchanged if the names were reassigned. This study proposes a framework of three perspectives, Foundation, Interpretation and Application"
>    },
>    {
>     "chunk_id": 283,
>     "text": "on validation, and requirement-based evaluation using English requirements as semantic anchors across languages. Extensive experiments with various LLMs not only quantify performance disparities across resource levels but also provide detailed insights into how language resources, constraint categories, instruction complexity, and cultural specificity influence multilingual instruction-following. Our code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 488,
>     "text": "Languages Transferred Within the Encoder: On Representation Transfer in Zero-Shot Multilingual Translation"
>    }
>   ],
>   "jid": "AA25"
>  },
>  {
>   "query": "采用可证等价的批处理方案时，行序、分组方式以及 loss 归一必须满足什么条件，且 k 应按什么顺序尝试；交易端等待成交和追价又受怎样的默认时长与次数限制？",
>   "gold_answer": "批处理方案要求行序与分组逐字不变，loss 按非 pad token 归一，从而与 batch=1 的 16 行均值数学等价；先试 k=2，只有 k=2 不 OOM 且显存有余时才考虑 k≥4。交易端默认等待 90 秒、最多重报价 1 次，即约 3 分钟。",
>   "contexts": [
>    {
>     "chunk_id": 717,
>     "text": "k (UMNN), which can learn arbitrary monotonic functions with great modeling power. This approach significantly relaxes the constraints on the calibrator, improving its flexibility and expressiveness while avoiding excessively distorting the original predictions by requiring monotonicity. Furthermore, to optimize this highly flexible network for calibration, we introduce a novel additional loss function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achie"
>    },
>    {
>     "chunk_id": 705,
>     "text": "In recommendation systems, the traditional multi-stage paradigm, which includes retrieval and ranking, often suffers from information loss between stages and diminishes performance. Recent advances in generative models, inspired by natural language processing, suggest the potential for unifying these stages to mitigate such loss. This paper presents the Unified Generative Recommendation Framework (UniGRF), a novel approach that integrates retrieval and ranking into a single generative model. By"
>    },
>    {
>     "chunk_id": 568,
>     "text": "ken in the cross-entropy loss computation. The proposed methodology is agnostic to architecture and decoding algorithms and orthogonal to other inference-time techniques to control the generation length. We tested it with encoder-decoder and modern GPT-style LLMs, and show that this method can control generation length, often without affecting the quality of the summary."
>    },
>    {
>     "chunk_id": 733,
>     "text": "entary components. A candidate aggregation encoder summarizes offline candidate embeddings using K-means clustering and conditions the LLM on compact global candidate information; ranking then uses inner-product scores with cached candidate embeddings. A graph-based test-time scaling mechanism allocates additional inference computation to partition-conditioned query embeddings and ensembles their ranking scores. This separates the ability to score large candidate pools from the use of additional"
>    },
>    {
>     "chunk_id": 116,
>     "text": "ion over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces only a small number of parameters and operates on top-k blocks, keeping query-time overhead low. Experiments on long-document reranking benchmarks (TREC DL and MLDR-zh) show that block representations substantially improve over single-vector encoders, and TIR provides consistent additional gains over strong long-document reranking baselines while maintaining practical reranking latency. For examp"
>    },
>    {
>     "chunk_id": 1450,
>     "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
>    },
>    {
>     "chunk_id": 117,
>     "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
>    },
>    {
>     "chunk_id": 1160,
>     "text": "ms, that allows better sample efficiency. Empirically, we show that our objective effectively optimizes max@k metric in off-policy scenarios, aligning the model with the Best-of-N inference strategy."
>    },
>    {
>     "chunk_id": 394,
>     "text": "essively release all loss measurements and model checkpoints through our designated repository this https URL"
>    },
>    {
>     "chunk_id": 664,
>     "text": "mpute, but their development is not guaranteed, making reward shaping crucial for stabilizing CoT length growth; (3) Scaling verifiable reward signals is critical for RL. We find that leveraging noisy, web-extracted solutions with filtering mechanisms shows strong potential, particularly for out-of-distribution (OOD) tasks such as STEM reasoning; and (4) Core abilities like error correction are inherently present in base models, but incentivizing these skills effectively for complex tasks via RL"
>    }
>   ],
>   "jid": "AA26"
>  },
>  {
>   "query": "在复核 `sam_guard13` 的 `s20261013_evalcf6.json` 应落到哪个 Windows 目录时，也不能把档 C 的“没数据”等同于“测过为零”：对 USDCNY 重新取数后返回什么形态、含哪项、覆盖到哪段日期？",
>   "gold_answer": "`s20261013_evalcf6.json` 对应的 Windows 目录是 `C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`。档 C 的“没数据”不等于“测过为零”，该轴必须复核取数；USDCNY 被记为档 C 是因取数失败，但复测通过 `ak.currency_boc_sina('美元', …)` 能取得 `(3,193, 6)`，含央行中间价，覆盖 2015-01-29 至 2026-10-16。",
>   "contexts": [
>    {
>     "chunk_id": 441,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 445,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 1488,
>     "text": "n entity-aware retrieval."
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 515,
>     "text": "59 dataset. Our code is available at this https URL."
>    },
>    {
>     "chunk_id": 1048,
>     "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
>    },
>    {
>     "chunk_id": 463,
>     "text": "imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora."
>    },
>    {
>     "chunk_id": 1427,
>     "text": "idates. Our experiments test multiple models with three scoring functions on two retrieval datasets to demonstrate that HPS dramatically reduces tie-induced instability, and TRM accurately recovers expected metric values. This combination enables a more consistent and reliable evaluation system for lower-precision retrievals."
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 1012,
>     "text": ". We release the open-source framework and dataset at this https URL."
>    }
>   ],
>   "jid": "AA27"
>  },
>  {
>   "query": "在构造评估中，为什么题量、教师准确率和多数票参考会决定某些题轴提前饱和或免于可采纳门？与此同时，从清洗到评测的管线又设置了哪些与泄漏、序列长度、拒答比例和预注册有关的具体约束？",
>   "gold_answer": "在 48 项且教师接近 0.97 时，0.97^48 = 0.23，约四分之一构造会在考虑任何学生之前饱和。保留下来的轴是单调用对单调用成本比较；它没有可采纳门，因为其参考不是教师多数票。管线方面，清洗只在 train 上做，设置两层泄漏隔离（strict quarantine / repair-audit 池），权重归一保留 raw，重算 self_check，检查 Call1 与 CoT/跨师一致，并按 pubDate/statDate/修订做 DB-PIT，missing 走 refusal，还保留负池与 manifest。语料层把 D1-schema 完整 memo JSON/字段块与 D1-CoT step_records（S1–S11 按 target_step 计 loss）分开，回放 10–15%，负样本/拒答至少 15–20%，并有 prompt+target+system≤seq 的硬闸、按桶丢弃和分布/多样性/独立组统计。评测层要求协议预注册、同题对盲测、规则金标加人评且双盲 κ≥0.6。",
>   "contexts": [
>    {
>     "chunk_id": 946,
>     "text": "study also moderates the relative impact of various time encoding on GCN performance."
>    },
>    {
>     "chunk_id": 1003,
>     "text": "ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
>    },
>    {
>     "chunk_id": 881,
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "chunk_id": 643,
>     "text": "For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response."
>    },
>    {
>     "chunk_id": 886,
>     "text": "ight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured prompts not only improve performance and reduce inference costs but also yield more interpretable and expert-aligned reasoning traces."
>    },
>    {
>     "chunk_id": 100,
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
>    },
>    {
>     "chunk_id": 1493,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 101,
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
>    },
>    {
>     "chunk_id": 1170,
>     "text": "(i) heuristics that rely on reward-free information such as state visitation and partial value functions, and (ii) strategies pre-trained using auxiliary evaluative feedback. We find that critical subsets of rewards are those that (1) guide the agent along optimal trajectories, and (2) support recovery toward near-optimal behavior after deviations. Effective selection methods yield near-optimal policies with significantly fewer reward labels than full supervision, establishing reward selection a"
>    },
>    {
>     "chunk_id": 102,
>     "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
>    }
>   ],
>   "jid": "AA28"
>  },
>  {
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "contexts": [
>    {
>     "chunk_id": 621,
>     "text": "and numeric perturbation. We observe that while certain modifications severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by up to 35.3%, suggesting sensitivity not only to semantics but also to surface-level prompt dynamics. These findings expose the fragility and unpredictability of current reasoning systems, underscoring the need for more principles approaches to reasoning alignments and prompting robustness. We release our perturbation"
>    },
>    {
>     "chunk_id": 881,
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "chunk_id": 1225,
>     "text": "Performance Optimization of Ratings-Based Reinforcement Learning"
>    },
>    {
>     "chunk_id": 1142,
>     "text": "ng to performance decreases of up to 30 percentage points. We further demonstrate that LLMs prioritize semantically meaningful identifier names over formatting conventions, with language-specific preferences regarding identifier verbosity. Additionally, our investigation into ICL's potential for enhancing reflection and inference capabilities reveals that current LLMs struggle to extract generalizable problem-solving insights from similar code solutions, despite being capable of utilizing direct"
>    },
>    {
>     "chunk_id": 736,
>     "text": "to million-scale LLM ranking, with test-time computation providing an additional means of improving ranking effectiveness."
>    },
>    {
>     "chunk_id": 656,
>     "text": "te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in reasoning tasks. The code is publicly available at this https URL."
>    },
>    {
>     "chunk_id": 753,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 613,
>     "text": "ummarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summarization and substantial improvement of various metrics on QA. Code available at this https URL"
>    },
>    {
>     "chunk_id": 100,
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
>    },
>    {
>     "chunk_id": 688,
>     "text": "ecution, which promotes greater logical rigor by guiding LLMs to execute reasoning tasks as pseudo-programs. Evaluations on nine public datasets spanning three reasoning tasks reveal significant accuracy gains-ranging from 4.0% to 44.3%-over state-of-the-art methods. Furthermore, tests on four domain-specific datasets demonstrate exceptional accuracy and efficient execution, underscoring its practical applicability and scalability. Our code and data are available at https: //github.com/hustlfy12"
>    }
>   ],
>   "jid": "AA29"
>  },
>  {
>   "query": "这份汇总39轮工作、并声明旧文档冲突时以它为准的最终交付，若复现工具注册查询，为什么必须先说明Python解释器？哪个环境带有structlog，裸python会怎样，注册表中共有多少个工具？",
>   "gold_answer": "该交付被声明为唯一权威汇总，其他60多份文档只是过程留痕，冲突时以它为准。get_tool_registry需要structlog；只有指定虚拟环境中的Python 3.11.9具备，裸python 3.14.6会报ModuleNotFoundError，所以报告rc前必须先说明所用解释器。工具注册表共有13个工具。",
>   "contexts": [
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 173,
>     "text": "Rankify: A Comprehensive Python Toolkit for Retrieval, Re-Ranking, and Retrieval-Augmented Generation"
>    },
>    {
>     "chunk_id": 1188,
>     "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 441,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 445,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 468,
>     "text": "TransAlign: Machine Translation Encoders are Strong Word Aligners, Too"
>    },
>    {
>     "chunk_id": 1305,
>     "text": "ss 12 general datasets while using as low as half the total training tokens. We find that simply increasing sufficiently diverse text-only data enables transfer of instruction following ability and domain knowledge across modalities while being more efficient than the vision-language approach."
>    },
>    {
>     "chunk_id": 463,
>     "text": "imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora."
>    },
>    {
>     "chunk_id": 1080,
>     "text": "GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries"
>    }
>   ],
>   "jid": "AA30"
>  },
>  {
>   "query": "若各条臂都靠全量重训、没有持续学习，为避免每次加数据踩掉别的能力，回归清单原拟按哪些分域汇报，后来为何改为哪五把语料无关尺；而把算子名消歧和 read 单位归一规则套到 v8r 已存输出后，四面与留出集各是什么结果？",
>   "gold_answer": "原拟同时报 A 轴、行业槽、exec_check 族、无槽题四个分域，任一分域退化超过噪声带则该臂不得宣布胜利；后因前三项分组依赖各自语料的槽位、不同版本成员不同，改为 type、id_family、pair、sub_axis、has_slot 五把语料无关尺。规则修复后离线套在 v8r 上为 A 30/30、B 40/40、C 200/200、D 50/50、OOD-test 200/200，A 修好 11 条且 0 条改坏。",
>   "contexts": [
>    {
>     "chunk_id": 772,
>     "text": "ic, improves joint satisfaction across all six MIND dual-condition groups, and transfers across five backbones and two domains without retraining."
>    },
>    {
>     "chunk_id": 432,
>     "text": "With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can achieve low generalization error when tested on factual knowledge learned during pre-training but not reinforced during the fine-tuning, indicating successful knowledge extraction; 3) When the conditions are not satisfied, transformers exhibit high generalization loss, resulting in hallucinations. Our analysis includes both full fine-tuning and low-rank fine-tuning. Furthermore, our analysis offers"
>    },
>    {
>     "chunk_id": 1176,
>     "text": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
>    },
>    {
>     "chunk_id": 1171,
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
>    },
>    {
>     "chunk_id": 1167,
>     "text": "Which Rewards Matter? Reward Selection for Reinforcement Learning under Limited Feedback"
>    },
>    {
>     "chunk_id": 1215,
>     "text": "bound in the episodic setting of $\\tilde{\\Omega}(S^2)$ showcasing the near-optimality of our algorithm with respect to the state space $S$."
>    },
>    {
>     "chunk_id": 230,
>     "text": "ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness."
>    },
>    {
>     "chunk_id": 899,
>     "text": "somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art performances on entity- and relation prediction tasks on 54 KGs from diverse domains."
>    },
>    {
>     "chunk_id": 501,
>     "text": "CUTE: A Multilingual Dataset for Enhancing Cross-Lingual Knowledge Transfer in Low-Resource Languages"
>    },
>    {
>     "chunk_id": 454,
>     "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
>    }
>   ],
>   "jid": "AA31"
>  },
>  {
>   "query": "提供 20+ API 端点的 Web 服务里列出了哪些端点；配套的每月组合规则中，多空仓位和权重怎样设置，月度成本、换月成本和杠杆上限各是多少？",
>   "gold_answer": "列出的端点包括 health、daemon、scheduler、trades、portfolio×2、briefing、dashboard、pipeline、search、memory_audit、miaoxiang 等。每月末按复合得分做多空各 20% 分位、等权、双向持仓；成本为 18bp/月，换月计 2bp 成本，杠杆上限 2.0，日频模拟时为 2.5。",
>   "contexts": [
>    {
>     "chunk_id": 756,
>     "text": "three formulations: pointwise relevance scoring, pairwise document comparison, and listwise ranking through windowed candidate selection. Experiments with Jev 1.13 (Jev) in the pointwise and listwise formulations show that it improves upon both BM25 and BGE-base-en-v1.5 retrieval baselines and achieves competitive ranking quality at substantially lower standardized reranking API cost than proprietary LLMs. In particular, pointwise Jev shows a clear advantage over the evaluated proprietary point"
>    },
>    {
>     "chunk_id": 1343,
>     "text": "ared three state-of-the-art methods: Latent Dirichlet Allocation (LDA), Top2Vec, and BERTopic. Our findings reveal that LDA with 20 topics produces the most interpretable results for human users and demonstrates higher robustness in topic assignments when the number of topics varies, while Top2Vec shows superior classification performance. Second, we establish a novel quantitative framework linking document sentiment to fund performance, transforming qualitative information traditionally requiri"
>    },
>    {
>     "chunk_id": 752,
>     "text": "mmerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Recall@20 over tuned gBCE by 18% and 32%, respectively. When given the same matrix-multiplication cost per training step, it also outperforms top-k selection from the same pool. Compared with full softmax, it improves Recall@20 by 4--5% while using less than a quarter of its training time, with MRR@20 comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the class"
>    },
>    {
>     "chunk_id": 664,
>     "text": "mpute, but their development is not guaranteed, making reward shaping crucial for stabilizing CoT length growth; (3) Scaling verifiable reward signals is critical for RL. We find that leveraging noisy, web-extracted solutions with filtering mechanisms shows strong potential, particularly for out-of-distribution (OOD) tasks such as STEM reasoning; and (4) Core abilities like error correction are inherently present in base models, but incentivizing these skills effectively for complex tasks via RL"
>    },
>    {
>     "chunk_id": 78,
>     "text": "lysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications."
>    },
>    {
>     "chunk_id": 753,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 812,
>     "text": "with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings, consistently representing the majority of significant words; and (4) Word importance inversely correlates with model performance, indicating prompts have greatest impact where models struggle most. Beyond revealing these patterns, we establish the first ground-truth benchmark for prompt interpretability through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy ve"
>    },
>    {
>     "chunk_id": 1156,
>     "text": "os, underscoring the need for more targeted research in this space. Our benchmark and code are available at: this https URL."
>    },
>    {
>     "chunk_id": 454,
>     "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
>    },
>    {
>     "chunk_id": 1487,
>     "text": "eriments across five standard benchmarks show that QDER achieves significant performance gains, with improvements of 36% in nDCG@20 over the strongest baseline on TREC Robust 2004 and similar improvements on other datasets. QDER particularly excels on difficult queries, achieving an nDCG@20 of 0.70 where traditional approaches fail completely (nDCG@20 = 0.0), setting a foundation for future work in entity-aware retrieval."
>    }
>   ],
>   "jid": "AA32"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"AA25","verdict":"not","cited_chunk_ids":[],"reason":"上下文均不涉及教师学生口语名统计、unknown规则或检索禁令。"},
  {"jid":"AA26","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及批处理行序、loss归一、k顺序及交易等待追价规则。"},
  {"jid":"AA27","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及该Windows目录、档C复核或USDCNY取数日期与形态。"},
  {"jid":"AA28","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及题轴饱和、可采纳门或清洗评测管线约束。"},
  {"jid":"AA29","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及软判断引用字段要求、MDE配对或抽样量。"},
  {"jid":"AA30","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及structlog、Python解释器差异或13个工具注册表。"},
  {"jid":"AA31","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及分域回归清单、五把语料无关尺或v8r四面结果。"},
  {"jid":"AA32","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及所列API端点、多空组合权重、成本或杠杆上限。"}
]
```
