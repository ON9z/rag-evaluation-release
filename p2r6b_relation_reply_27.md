# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是论文配对关联审查员。下面每条给出同一检索主题下的两篇论文标题与摘要。请判断这两篇论文之间是否存在**具体的、可核验的研究关联**，足以自然地提出一个必须同时使用两篇摘要事实才能完整回答的单一问题。
> 判定 standard：
> - related=true 仅当两篇共享同一具体任务/问题/方法机制/评价对象，且能说清一个实质性连接（例如：解决同一问题的不同机制、同一任务上的互补方法、同一评测对象的不同诊断、彼此直接比较/对比）。
> - related=false 若只是同属一个大领域/宽泛主题（如都关于多模态、RAG、长文本、LLM评估），或仅共享通用术语/模型名，或只能机械并列成“两篇各自做了什么”，或一篇文章只是另一篇的背景/动机。
> - 不要因为都使用大模型、都做评测、都提同一模型名就判 true；必须有具体技术连接。
> - connection 用一句话（<=80中文）说明实质连接；related=false 时写“无具体连接”。
> 只输出一个 ```json 代码块，数组对象：{"pair_id":"P2R2C0001","related":true/false,"connection":"...","reason":"<=50字"}。不要输出解释或代码块外文字。
> 
> 下面是被审 pair：
> ===== P2R2C1023 =====
> [TITLE1] JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval
> [TEXT1]
> JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval
> 
> Typed decision models predict probability distributions over a specified answer set given an input state and a question. This makes them a natural fit for reranking in information retrieval, where these probabilities can provide relevance scores and candidate preferences. However, suitable ranking formulations and their effectiveness remain underexplored. In this paper, we introduce JevRerank with three formulations: pointwise relevance scoring, pairwise document comparison, and listwise ranking through windowed candidate selection. Experiments with Jev 1.13 (Jev) in the pointwise and listwise formulations show that it improves upon both BM25 and BGE-base-en-v1.5 retrieval baselines and achieves competitive ranking quality at substantially lower standardized reranking API cost than proprietary LLMs. In particular, pointwise Jev shows a clear advantage over the evaluated proprietary pointwise LLMs on reasoning-intensive retrieval tasks. These findings establish Jev as a viable reranker, with its effectiveness depending on both the ranking formulation and the retrieval scenario.
> 
> [TITLE2] B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> [TEXT2]
> B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> 
> Recommender systems (RS) research is dominated almost entirely by Business-to-Consumer (B2C) benchmarks, such as e-commerce and media streaming, partly because of the wide availability of public datasets in these domains. The Business-to-Business (B2B) domain remains comparatively unexplored, largely because inter-and intra-company transactional data are highly proprietary and no comparable public datasets exist. To support the development of RS tailored to the B2B setting, we introduce B2B-Parts-Rec, the first publicly available large-scale dataset of real-world B2B industrial procurement transactions, comprising 24,512 orders with 285,919 order lines collected over six years from a global network of industrial companies operating in the food and beverage manufacturing sector. After a rigorous anonymization process, we release an analysis pipeline that characterizes the domain's distinctive statistical properties, including a strong popularity skew, marked seasonality, and a pronounced dominance of repeat purchases over item discovery. Furthermore, we provide a reproducible evaluation framework for sequential recommendation models, including a repeat-aware baseline, considering two complementary evaluation protocols. To demonstrate that our dataset indeed contains features suitable for designing novel B2B recommendation models, we conduct experiments with a two-stage hybrid re-ranking approach, FASER (Feature-Augmented Sequential Ranking). FASER combines SASRec with LightGBM and serves as a proof of concept showing that explicitly encoding B2B-specific contextual features, such as machine compatibility and purchase recency, can lead to marked performance gains over existing sequential baselines. All code is publicly available at this https URL, and the dataset is archived on Zenodo at this https URL.
> 
> ===== P2R2C1024 =====
> [TITLE1] Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction
> [TEXT1]
> Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction
> 
> Conversion rate (CVR) prediction is a core signal for ranking and billing in industrial recommenders. Current CVR models are supervised inside the click space, yet on multi-entry platforms a click is not a prerequisite for conversion: a user may skip the exposing entry and still buy the item via search, recommendation, or a detail page. We call such an order a \emph{cross-entry order}; it reflects genuine purchase intent, but click-space losses truncate it to a negative. We propose \textsc{Ceos}, which extends supervision beyond the click space while keeping the serving score inside it. On a shared backbone, an auxiliary head trained on un-clicked exposures is coupled to the click path by a decomposition-consistency loss, so un-clicked orders become positive supervision for the first time; the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving score on business~A (HoME), CEOS lifts pCVR AUC from 0.7812
> to 0.7874 and cuts its calibration deviation from 2.43\% to 1.48\%; a one-week online A/B test lifts revenue by 2.3--4.1\% and attributed GMV by 3.8--6.6\% across three businesses.
> 
> [TITLE2] Exploiting Complementary Item Information for Generative Recommendation
> [TEXT2]
> Exploiting Complementary Item Information for Generative Recommendation
> 
> Semantic IDs (SIDs) compress continuous item representations into discrete codes for generative recommendation. However, relying solely on a single SID limits the information available for prediction in two respects: a single SID space struggles to capture diverse item relationships, and quantization obscures fine-grained item information. To address these limitations, we introduce multiple independently constructed SID views to capture different types of item relationships and dense representations to supplement information lost during quantization. Yet richer input information does not necessarily translate into better recommendation performance. We propose CVGR^2, a Complementary-View Generative Recommendation and Re-Ranking framework that jointly models multiple SID views through interleaved temporal-view interaction while retaining independent prediction spaces and incorporating dense refinement. Its reranker further exploits multi-view predictions by combining generation evidence with directly learned item-level relevance. In both generation and re-ranking, we observe that joint training may favor readily exploitable signals, limiting the utilization of other complementary pathways. To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy that first establishes complementary predictive capabilities before introducing more readily exploitable signals for refinement. Extensive controlled experiments demonstrate the benefits of multi-view modeling, dense refinement, history-aware re-ranking, and LBF. Across ten public datasets, CVGR^2 improves mean Recall@10 by 23.06% over the strongest baseline.
> 
> ===== P2R2C1025 =====
> [TITLE1] DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation
> [TEXT1]
> DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation
> 
> A detail that varies little across product descriptions can determine what a user chooses next. Sequential recommenders that compress text embeddings before learning from behavior risk losing such details, especially for rare items with few interactions. We introduce DualSpec, which learns directed item relations before compression. A linear teacher uses the same coefficients to predict the next item and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, the remaining components alone outperform the leading 128 on rare targets. Across three Amazon categories, combining student and teacher scores improves NDCG@10 by 71.6% to 89.5% over the strongest baseline in each category. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets. This explains why the student achieves the highest NDCG while the combined model achieves the highest recall. Code is available at this https URL.
> 
> [TITLE2] Exploiting Complementary Item Information for Generative Recommendation
> [TEXT2]
> Exploiting Complementary Item Information for Generative Recommendation
> 
> Semantic IDs (SIDs) compress continuous item representations into discrete codes for generative recommendation. However, relying solely on a single SID limits the information available for prediction in two respects: a single SID space struggles to capture diverse item relationships, and quantization obscures fine-grained item information. To address these limitations, we introduce multiple independently constructed SID views to capture different types of item relationships and dense representations to supplement information lost during quantization. Yet richer input information does not necessarily translate into better recommendation performance. We propose CVGR^2, a Complementary-View Generative Recommendation and Re-Ranking framework that jointly models multiple SID views through interleaved temporal-view interaction while retaining independent prediction spaces and incorporating dense refinement. Its reranker further exploits multi-view predictions by combining generation evidence with directly learned item-level relevance. In both generation and re-ranking, we observe that joint training may favor readily exploitable signals, limiting the utilization of other complementary pathways. To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy that first establishes complementary predictive capabilities before introducing more readily exploitable signals for refinement. Extensive controlled experiments demonstrate the benefits of multi-view modeling, dense refinement, history-aware re-ranking, and LBF. Across ten public datasets, CVGR^2 improves mean Recall@10 by 23.06% over the strongest baseline.
> 
> ===== P2R2C1027 =====
> [TITLE1] Post-Training Loops Work in Hybrid LLMs
> [TEXT1]
> Post-Training Loops Work in Hybrid LLMs
> 
> Looped Transformers spend more compute per token by reusing layers. Can a pretrained model learn to reason better by running its middle layers twice? We show that post- training alone is enough on 9B and 27B hybrid models. We train the shared middle layers, freeze the surrounding layers, and use a small gate to control what the first pass sends to the second. On math and science problems where both runs use exactly 1,024 thinking tokens, looping beats matched single-pass models by 4.8 percentage points on 9B and 4.7 on 27B. With a 65K generation budget, our 27B model scores 88.3% across math,... and code, up from 86.0% for the pretrained model, with 50% fewer thinking tokens on average. On 9B, keeping separate recurrent states but sharing one attention cache preserves 91% of the second-pass gain at equal thinking length, with no retraining and no extra attention KV memory per token
> 
> [TITLE2] BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation
> [TEXT2]
> BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation
> 
> From-scratch data synthesis has emerged as a promising approach for training Text-to-SQL models, yet a critical Synthesis-Execution Gap persists: existing pipelines produce structurally rich schemas and candidate queries but often lack sufficiently informative populated databases, limiting execution-grounded data curation and training. We propose BridgeSQL, a pipeline-agnostic, execution-grounded framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. BridgeSQL introduces two core mechanisms: (1) Code-Driven Database Population, which transforms empty schemas into realistic, large-scale databases via LLM-generated code, and (2) Execution-Grounded Peer Review, which uses multi-model agreement over execution results to screen candidates and construct training targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Reinforcement Learning from Verifiable Rewards. Using the same SFT recipe on a 7B model, BridgeSQL-48k achieves 60.1% average execution accuracy across seven cross-domain benchmarks, surpassing the 58.2% achieved by SynSQL-2.5M; GRPO-based RLVR further raises its performance to 61.7%.

---

## 顾问答复

```json
[
  {
    "pair_id": "P2R2C1023",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅同涉重排，IR文档重排与B2B推荐数据集任务不同"
  },
  {
    "pair_id": "P2R2C1024",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅同属推荐系统，CVR监督与生成式重排无具体连接"
  },
  {
    "pair_id": "P2R2C1025",
    "related": true,
    "connection": "均针对推荐系统压缩物品表示造成的细粒度信息损失，分别以语言嵌入重构蒸馏、多SID视图与稠密表示补偿。",
    "reason": "同一信息压缩损失问题，机制互补且均用于推荐"
  },
  {
    "pair_id": "P2R2C1027",
    "related": false,
    "connection": "无具体连接",
    "reason": "仅同属LLM训练应用，推理循环与Text-to-SQL数据策展无具体连接"
  }
]
```
