你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "在说明与旧结论的关系时，哪个例外只在流动品种上成立？同时，在老师条件准确率 0.95 的情况下，为什么六个 session 中至少五个命中且 p 值低于 0.05 的符号检验在结构上难以达到？",
  "gold_answer": "唯一例外是 E10 在流动品种上通过。该符号检验在 n=6 时只有六个 session 全部命中才能通过，因为 2/64=0.031；而在条件准确率 0.95 的现实下，任何一个饱和 session 都会带来一个负分，所以该判据结构上不可达。",
  "contexts": [
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 843,
    "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
   },
   {
    "chunk_id": 1500,
    "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin"
   },
   {
    "chunk_id": 1418,
    "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
   },
   {
    "chunk_id": 811,
    "text": "ly depend on context, producing reliable effects in forced-choice tasks but limited influence in open-ended generation or when additional context is present in the prompt."
   },
   {
    "chunk_id": 311,
    "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
   },
   {
    "chunk_id": 1400,
    "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
   },
   {
    "chunk_id": 1006,
    "text": "Temporal reasoning over long, multi-session dialogues is a critical capability for conversational agents. However, existing works and our pilot study have shown that as dialogue histories grow in length and accumulate noise, current long-context models struggle to accurately identify temporally pertinent information, significantly impairing reasoning performance. To address this, we introduce Memory-T1, a framework that learns a time-aware memory selection policy using reinforcement learning (RL"
   },
   {
    "chunk_id": 96,
    "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
   },
   {
    "chunk_id": 957,
    "text": "Toward Multi-Session Personalized Conversation: A Large-Scale Dataset and Hierarchical Tree Framework for Implicit Reasoning"
   }
  ],
  "jid": "IA65"
 }
]
