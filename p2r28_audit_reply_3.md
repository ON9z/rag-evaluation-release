# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R28C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R28C016",
>   "文本1": "LEND: Ultra-Long-Context Speculative Decoding Needs Only One Reader\n\nIn speculative decoding, a small drafter predicts several tokens ahead, and the target model checks them in one pass. On long inputs, attending to the whole input needs long-context training and a growing KV cache, while a sliding window drops the text before it. We find that the target, which has already read the whole input, can read for the drafter with one group of its attention heads: from 4K to 1M tokens, this group attends mostly to the sentence that holds the answer while the target writes it. From this finding, we build LEND (learn near, borrow far), in which draft layers attend to the latest tokens and borrow the far context through frozen copies of these heads, which read the target's KV cache. LEND leaves the training of parallel drafters such as DFlash and DSpark unchanged: trained only with inputs of up to 4K tokens, they handle up to 1M tokens, over 200 times longer, with this one group as their only reader and a KV cache of fixed size. With Qwen3.5-4B, LendSpark (DSpark on LEND) averages 4.91 tokens accepted per step over 20 long-input sets from 32K to 1M tokens, against 1.87 for DSpark and 3.73 with long-context training; at about 1M, it still gets 3.97-4.31, against 1.18-1.62 for DSpark. In SGLang, it decodes 3.1-3.4x as fast as the target alone from 32K to 1M. Our code is available at https://github.com/TUDa-HWAI/LEND.",
>   "文本2": "DSparse: Long-Context KV Retrieval for Parallel Speculative Decoding\n\nParallel speculative drafters condition on target hidden states to propose multiple tokens in a single forward pass. As sequences grow longer, caching and attending to the full history of hidden states becomes increasingly expensive. Restricting the drafter to a local window bounds both costs but can exclude earlier passages that recur later in generation. We show that a small subset of target attention heads preferentially attends to positions whose subsequent tokens match the upcoming continuation. This signal is available before drafting begins. Building on this observation, we introduce DSparse, a parallel speculative drafter that augments local hidden-state conditioning with sparse retrieval from the target model's existing key-value (KV) cache. Four attention heads selected offline locate contiguous KV spans. DSparse aligns the rotary positions of the retrieved keys with the upcoming draft slots, allowing each draft layer to attend jointly to its local context and at most 32 retrieved entries per round. Across three target models, DSparse improves greedy mean acceptance length over DFlash 2 by 14.9%-21.2% and single-request decode speedup by 11.5%-19.2%, averaged over six long-context and agentic benchmarks. Our analysis on Qwen3.5-9B shows that accuracy improves most when matching continuations occur exclusively beyond the local window.",
>   "query": "在长上下文并行投机解码中，LEND与DSparse利用目标模型KV缓存的机制有何差异？",
>   "answer": "LEND让草稿层关注最近词元，并通过目标模型注意力头的冻结副本读取其KV缓存中的远距离上下文；DSparse则用离线选择的四个目标模型注意力头定位连续的KV片段，并将检索到的键的旋转位置与即将生成的草稿位置对齐，使草稿层同时关注局部上下文和有限检索项。两者都借用目标模型注意力头补足局部草稿器，但LEND以冻结副本充当远端读者，DSparse采用按轮稀疏检索并显式对齐位置。",
>   "quote1": "borrow the far context through frozen copies of these heads",
>   "quote2": "Four attention heads selected offline locate contiguous KV spans"
>  },
>  {
>   "pid": "P2R28C019",
>   "文本1": "Decision Models in Web Crawling: A Case Study on Low-Resource Languages\n\nDecision models, also called System 1 models, return a calibrated probability for a typed question about a text, and they are increasingly used for zero-shot classification and ranking. A focused crawler faces such a question for every link it finds: does this link lead to a page that we want? We study where and why general decision models help a focused crawler for low-resource languages, and what a cheap link scorer misses. Web texts in these languages sit on a few small sites, mostly among pages in larger languages (on the Lezgian sites in our study, 7,347 of 54,351 pages are in Lezgian), and no data exist to train a link scorer. On GlotCrawl-60, our new web snapshots of sites in 60 languages, all crawlers replay the same crawl from the same seed URLs with the same request budget. On 40 test languages, the commercial decision model Jev finds 1.38 times as many target-language pages as a breadth-first (BFS) crawler and the open-weights Perplexity Decider 1.34 times, but a small zero-shot scorer that learns from its own fetches comes close with 1.33 times. A link-level analysis shows where the decision models gain: they rank links much better when the link address carries no code of the language and the link text is not in the language, where the cheap scorer has no direct signal. Most of their lead in harvest is a head start in the first tenth of the crawl, before the cheap scorer has learned from its fetches; after that, both find new pages at about the same rate. In the replay, each extra page that Jev finds costs about $0.002 in model fees. On a live crawl of five languages, the BFS crawler and the learning scorer reach 0.85 times the pages that the replay predicts (geometric mean), and the gain of the learning scorer over BFS is as large as in the replay (2.17 against 2.22 times), but on one language the order of the two crawlers reverses.",
>   "文本2": "Weaving the Web at Scale: A Data Probing Study on Document Relations for Long-Context and Beyond\n\nDocuments can be connected by authored references, such as hyperlinks and citations, or by shared content. Both kinds of connection have been used to build training sequences, but most studies examine them separately, leaving their relative value at scale unclear. We construct WebGraph from 593M quality-filtered, deduplicated web documents and their 8.7B in-corpus hyperlink occurrences, then compare it with a dense retrieval graph over the same document collection. An LLM judge with an overlap-aware rubric finds that most hyperlinks are semantic, yet only half of linked pairs offer genuinely complementary context. The rest add little or nothing. Retrieval neighbors are relevant but often near-duplicates, with 37% of top-3 pairs judged to have high overlap. To separate relevance from added information at corpus scale, we train an edge scorer on the judge's labels, reducing the share of high-overlap retrieval pairs to 14%. Our 128K annealing experiments suggest that mixing the two relation types gives the broadest gains. With path ordering, the mixed graph beats the best single-source result on each of the three 128K measures (RAG, ICL, and RULER) by 1.2 to 4.7 points. Across the two orderings we test, the mixed graph raises MMLU by 5.5 to 7.1 points over the unstitched baseline, compared with at most 2.4 points for either source alone.",
>   "query": "聚焦爬虫中的通用决策模型与WebGraph中基于LLM的链接判别在筛选有价值网页链接时有何不同？",
>   "answer": "通用决策模型在链接地址不含语言代码且链接文本不是目标语言时，对链接的排序提升最明显，弥补了廉价评分器没有直接信号的情形；WebGraph的LLM判别发现多数超链接具有语义相关性，却只有约一半提供真正互补的语境，并通过边评分器压低检索邻居中的高重叠。前者依靠在语言线索缺失时仍能判断链接指向目标语言页面，后者重在区分语义相关与额外信息价值。",
>   "quote1": "rank links much better when the link address carries no code of the language",
>   "quote2": "only half of linked pairs offer genuinely complementary context"
>  },
>  {
>   "pid": "P2R28C020",
>   "文本1": "Reelvolve: Recursively Self-Evolving Code-Video Agents\n\nCode-video agents use 3D programs to stage scenes and render proxy videos that guide video foundation models. However, collaboration between code and video models still faces the dual challenges of under-following and over-following. The generated video may deviate from the interaction timing specified in code while faithfully reproducing the proxy video's crude appearance. This makes it difficult to handcraft a general strategy for deciding what code should explicitly control, to what extent, and how to convey these constraints to the video model. Thus, we propose Reelvolve, a framework for recursively self-evolving code-video agents. Reelvolve extends the role of code from expressing creative intent for individual scenes to supporting controlled experiments on video generation and encoding evolvable production strategies shared across tasks. This allows the division of control between code and the video model to evolve with experience. Within a hierarchical program evolution space, the agent uses evidence from its own experiments to choose the granularity of its revisions. It can refine behavioral instructions, develop reusable tools, or restructure workflows to jointly improve scene construction and video conditioning. Through dual inheritance of programs and knowledge, Reelvolve preserves both validated production capabilities and insights gained during exploration. We further introduce CVRSI-Bench to evaluate recursive self-improvement in code-video agents. Experiments show that Reelvolve improves both spatiotemporal control and video quality through evolution. Its overall score exceeds that of the initial agent by 7.1% with MiniMax H3 and 6.0% with Seedance 2.5. Project page: https://reelvolve.github.io/",
>   "文本2": "Evo4D: Agentic Evolution of Seen & Unseen 4D Worlds for Video Generation\n\nCamera-controlled video generators simulate only what a camera sees. Once objects or ongoing actions leave the view, off-screen dynamics stall, breaking consistency across time and cameras. We trace this failure to state representation: these models passively cache past observations rather than modeling an underlying world, so unseen dynamics cannot progress coherently. We present Evo4D, an agentic framework that represents the world explicitly as an executable 4D scene program in Blender. Given a first frame and a prompt, a coding agent reconstructs the visible 3D scene, extends it into unseen regions, and evolves its dynamics over time through scripted motion and physics simulation. An independent critic agent audits the constructed scene and motion programs against rubrics derived from the inputs, routing failures back for closed-loop revision. Virtual cameras then render the verified 4D scene along target trajectories into proxy videos, which an off-the-shelf video model translates into photorealistic footage with faithful camera control. Because every camera observes one shared 4D world, off-screen events progress continuously in time and synchronized views agree across space. We also introduce GloMo-Bench, a benchmark for out-of-view world evolution under global object motion in single- and multi-view settings. Beyond static object permanence, it evaluates whether off-screen dynamics evolve coherently, requiring subjects that leave the frame to reach expected destinations while vacated regions remain empty. Using only off-the-shelf models, Evo4D achieves state-of-the-art performance, substantially improving task success on STEVO-Bench and the overall score on GloMo-Bench in both settings.",
>   "query": "Reelvolve与Evo4D用程序或代码约束视频生成的核心机制有何不同？",
>   "answer": "Reelvolve依靠分层程序进化，用自身实验证据决定修订粒度，并通过程序与知识的双重继承保留有效能力，使代码与视频模型之间的控制分工随经验演化；Evo4D把世界显式表示为可执行的4D场景程序，由编码智能体补全未见区域与动态、独立评论智能体审计并回送修正，再渲染代理视频供视频模型生成。",
>   "quote1": "the agent uses evidence from its own experiments to choose the granularity of its revisions",
>   "quote2": "represents the world explicitly as an executable 4D scene program"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R28C016",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，要求比较两篇论文中利用目标模型KV缓存的不同机制；回答需两篇内容，未泄漏答案；两文均涉及长上下文并行投机解码且可比较；两条quote逐字来自对应文本并分别支撑LEND与DSparse的机制描述。"
  },
  {
    "pid": "P2R28C019",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较两类链接价值判别方式；回答必须结合两文，query未泄漏具体答案；两文均讨论网页链接的相关性或价值判断，具有真实可比关系；两条quote均逐字出自对应文本并支撑answer中的差异。"
  },
  {
    "pid": "P2R28C020",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，询问两框架以程序或代码约束视频生成的机制差异；回答需两文共同支撑且未泄漏答案；两文均使用程序化场景与代理视频连接视频生成模型，关系真实；quote1、quote2逐字来自对应文本并分别支撑两者机制。"
  }
]
