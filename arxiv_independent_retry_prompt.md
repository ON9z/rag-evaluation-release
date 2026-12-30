你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts支持旧gold_answer全部关键answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分key unit或泛结论但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的chunk_id；若full/partial但找不到明确支持chunk，改not。
只输出一个 ```json 代码块，数组对象：{"jid":"IAX1","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "jid": "IAX1",
  "query": "记录 analyst_upside 的 buggy/fixed 及按年拆分的文件是哪一个？在约束随 regime 动态的方案里，哪些选择、阈值和分面要接入市场状态日表的宽度维度，因子要在什么条件下才算 PASS？",
  "gold_answer": "记录该内容的是 data/combined_rerun_20260904.json。动态方案要把 selection、COVERAGE_MIN 和 regime 分面接入 market_state_daily 的宽度维度，并在指数失真时降权；因子必须在每个 regime 桶里都净正才 PASS，否则降级为只在特定 regime 部署的条件因子。",
  "contexts": [
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 387,
    "text": "momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD separation: at a fixed token budget, SGD is inefficient compared to Adam when common batch size values are used; however, while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime, drastically shrinking the gap. Interestingly, SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing expla"
   },
   {
    "chunk_id": 366,
    "text": "t under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.\nIn a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented on"
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 365,
    "text": "We study a constrained training regime for decoder-only Transformers in which the token interface is fixed, previously trained dense blocks are not reopened, and the active trainable parameter set is kept approximately constant as depth grows. Starting from a shallow model, we stack new blocks and train only the newest blocks and the LM head; optional LoRA phases provide limited global readjustment under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whethe"
   },
   {
    "chunk_id": 730,
    "text": "Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction"
   },
   {
    "chunk_id": 655,
    "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
   },
   {
    "chunk_id": 109,
    "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
   }
  ]
 },
 {
  "jid": "IAX2",
  "query": "核验清单里哪两条脚本因评测入口缺少参数而未真正运行、退出码是多少，要真正核实需补做什么；另外，COMEX 的哪一级历史数据拿不到，因而使哪项现象无法检验？",
  "gold_answer": "C152 和 C153 未真正运行，原因是 evals/run.py 缺参数、退出码为 2；要真核必须带参数跑一次评测，但本轮不做。COMEX 拿不到分钟级历史，只有日线，因此“夜盘内漂移”测不了。",
  "contexts": [
   {
    "chunk_id": 1406,
    "text": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
   },
   {
    "chunk_id": 1409,
    "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
   },
   {
    "chunk_id": 343,
    "text": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
   },
   {
    "chunk_id": 299,
    "text": "ble portion of samples in the widely used factuality benchmarks are outdated, leading to unreliable assessments of LLM factuality. We hope our work can provide a testbed to assess the reliability of a benchmark for LLM factuality evaluation and inspire more research on the benchmark aging issue. Codes are available in this https URL."
   },
   {
    "chunk_id": 1224,
    "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 1425,
    "text": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking"
   }
  ]
 }
]
