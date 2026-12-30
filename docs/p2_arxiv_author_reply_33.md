# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== AR449 =====
> [文本1]
> hem into Relation-Dependency Graphs (RDG), explicitly encoding compositional patterns with fewer edges than prior methods. A query-dependent attention mechanism is further developed to learn inductive representations for both relations and entities. Pre-training on diverse knowledge graphs, followed by minutes-level fine-tuning, enables effective generalization to unseen entities, relations, and entire graphs. Through comprehensive experiments on 31 diverse benchmarks spanning transductive, indu
> [文本2]
> input and retrieves translation examples based on syntactic coverage, along with Pivoted Fragment-Shot, an extension that enables translation without direct parallel data. We evaluate these methods using GPT-3.5, GPT-4o, o1-mini, LLaMA-3.3, and DeepSeek-R1 for translation between Italian and two Ladin variants, revealing three key findings: (1) Fragment-Shot Prompting is effective for translating into and between the studied low-resource languages, with syntactic coverage positively correlating
> 
> ===== AR450 =====
> [文本1]
> language test sets. Beyond standard translation, the HY-MT1.5 series supports advanced constraints, including terminology intervention, context-aware translation, and format preservation. Extensive empirical evaluations confirm that both models offer highly competitive, robust solutions for general and specialized translation tasks within their respective parameter scales.
> [文本2]
> RephQA: Evaluating Readability of Large Language Models in Public Health Question Answering
> 
> ===== AR451 =====
> [文本1]
> DEPT: Decoupled Embeddings for Pre-training Language Models
> [文本2]
> h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination.
> 
> ===== AR452 =====
> [文本1]
> FlawedFictionsMaker, a novel algorithm to controllably and carefully synthesize plot holes in human-written stories. Using this algorithm, we construct a benchmark to evaluate LLMs' plot hole detection abilities in stories -- FlawedFictions -- , which is robust to contamination, with human filtering ensuring high quality. We find that state-of-the-art LLMs struggle in accurately solving FlawedFictions regardless of the reasoning effort allowed, with performance significantly degrading as story
> [文本2]
> ting similarity scores on aggregated embeddings, we maintain individual token and entity representations throughout the ranking process, performing aggregation only at the final scoring stage - an approach we call "late aggregation." We first transform these fine-grained representations through learned attention patterns, then apply carefully chosen mathematical operations for precise matches. Experiments across five standard benchmarks show that QDER achieves significant performance gains, with
> 
> ===== AR453 =====
> [文本1]
> between thinking and instruct models, treating instruct models as the minimal-effort baseline. A systematic study across four thinking models and multiple benchmarks reveals two consistent patterns: (i) instruct models achieve higher efficiency overall, and (ii) problem difficulty affects efficiency, with thinking models wasting computation on easy problems but providing value on harder ones. Building on this insight, we propose COTHINK, a simple two-stage pipeline: an instruct model drafts a b
> [文本2]
> are evaluated, offering insights into their practical use in predictive analysis. Generally, we believe that existing LLMs still face considerable challenges in conducting predictive analysis. See \href{this https URL}{Github}.
> 
> ===== AR454 =====
> [文本1]
> ng models enhances explanatory strength and interpretability of the content of press releases. Stock prices fully reflect the content of press releases at market open. If press releases are leaked, it offers predictive advantage. Topic analysis reveals self-serving bias in managerial narratives. Our framework supports real-time return prediction through the integration of online learning, provides interpretability and reveals the nuanced role of language in price formation.
> [文本2]
> the weighting assigned to the cost value is increased or decreased if it exceeds or falls below the safety constraint value. This way the policy is encouraged to explore uncertain regions of the environment to discover high reward states whilst still satisfying the safety constraints. Our experimental results demonstrate that the ORAC approach prevents convergence to sub-optimal policies and improves significantly the reward-cost trade-off in various continuous control tasks such as Safety-Gymn
> 
> ===== AR455 =====
> [文本1]
> We introduce the first open-source model for translation between the vulnerable Chechen language and Russian, and the dataset collected to train and evaluate it. We explore fine-tuning capabilities for including a new language into a large language model system for multilingual translation NLLB-200. The BLEU / ChrF++ scores for our model are 8.34 / 34.69 and 20.89 / 44.55 for translation from Russian to Chechen and reverse direction, respectively. The release of the translation models is accompa
> [文本2]
> make it particularly suitable for resource constrained environments.
> 
> ===== AR456 =====
> [文本1]
> Sequential recommender systems use a user's interaction history, such as clicks, views or purchases, to predict what the user will interact with next. They are commonly trained with a softmax that scores the observed next item against every other item in the catalog. For large catalogs containing millions of items, computing this full softmax is very expensive, so these models are usually trained against a small sample of negative items, i.e., other catalog items that the model learns to rank be
> [文本2]
> ken in the cross-entropy loss computation. The proposed methodology is agnostic to architecture and decoding algorithms and orthogonal to other inference-time techniques to control the generation length. We tested it with encoder-decoder and modern GPT-style LLMs, and show that this method can control generation length, often without affecting the quality of the summary.
> 
> ===== AR457 =====
> [文本1]
> FinCoT: Grounding Chain-of-Thought in Expert Financial Reasoning
> [文本2]
> ly and theoretically show that ICL demonstrations alone are insufficient to teach LLMs the task language and format distributions for generation. We argue for explicit exposure to the task distributions and hypothesize that defining them by prompting enhances model performance. To this end, we present LongGuide, which efficiently generates two parallel streams of guidelines capturing task language and format properties: (i) Metric Guidelines (MGs) that instruct models to optimize self-evaluated
> 
> ===== AR458 =====
> [文本1]
> The Style-Authorship Trade-off: Stopping Contrastive Content-Robust Authorship learning before style degrades
> [文本2]
> VisualSimpleQA: A Benchmark for Decoupled Evaluation of Large Vision-Language Models in Fact-Seeking Question Answering
> 
> ===== AR459 =====
> [文本1]
> ms, that allows better sample efficiency. Empirically, we show that our objective effectively optimizes max@k metric in off-policy scenarios, aligning the model with the Best-of-N inference strategy.
> [文本2]
> . In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor first uses answer-containing sentences as fine-tuning targets, aiming to extract sufficient potential clues; (2) The reranker is trained to prioritize effective clues based on real LLM feedback; (3) The truncator uses the truncated text containing the minimum sufficient clues for answering the question as fine-tuning t
> 
> ===== AR460 =====
> [文本1]
> Bounds of Chain-of-Thought Robustness: Reasoning Steps, Embed Norms, and Beyond
> [文本2]
> ncertainty set diameter is controlled in a specific level. Empirical results in a grid-world environment validate the effectiveness of our approach, demonstrating that RRPO achieves robust and safe performance under model uncertainties while the non-robust method can violate the worst-case safety constraints.
> 
> ===== AR461 =====
> [文本1]
> With the widespread application of Large Language Models (LLMs) in various tasks, the mainstream LLM platforms generate massive user-model interactions daily. In order to efficiently analyze the performance of models and diagnose failures in their answers, it is essential to develop an automated framework to systematically categorize and attribute errors. However, existing evaluation models lack error attribution capability. In this work, we establish a comprehensive Misattribution Framework wit
> [文本2]
> Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent
> 
> ===== AR462 =====
> [文本1]
> Cropping outperforms dropout as an augmentation strategy for self-supervised training of text embeddings
> [文本2]
> ned with clinical reasoning logic, rather than superficially imitating patterns in existing dialogue data. Notably, we constructed MTMedDialog, the first English multi-turn medical consultation dataset capable of simulating patient interactions. Experiments demonstrate that DoctorAgent-RL outperforms existing models in both multi-turn reasoning capability and final diagnostic performance, demonstrating practical value in assisting clinical consultations. this https URL

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "一种借助关系依赖图的方法用哪种注意力机制来学习关系和实体的归纳表示，而针对意大利语和两种拉定语变体的翻译评估又使用了哪五个模型？",
    "answer": "前者使用查询依赖（query-dependent）注意力机制；后者使用了 GPT-3.5、GPT-4o、o1-mini、LLaMA-3.3 和 DeepSeek-R1 五个模型。",
    "quote1": "A query-dependent attention mechanism is further developed to learn inductive representations",
    "quote2": "We evaluate these methods using GPT-3.5, GPT-4o, o1-mini, LLaMA-3.3, and DeepSeek-R1"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "HY-MT1.5 系列在标准翻译之外支持哪三类高级约束，而 RephQA 考察的是大型语言模型在什么领域的问答可读性？",
    "answer": "HY-MT1.5 系列支持术语干预、语境感知翻译和格式保持三类高级约束；RephQA 考察大型语言模型在公共卫生问答中的可读性。",
    "quote1": "terminology intervention, context-aware translation, and format preservation",
    "quote2": "RephQA: Evaluating Readability of Large Language Models in Public Health Question Answering"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "名为 DEPT 的方法主要研究什么，而在 Qwen 上代码 F1 与 step AUROC 分别提升了多少点？",
    "answer": "DEPT 指 Decoupled Embeddings for Pre-training Language Models；在 Qwen 上，代码 F1 提升 29.8 点，step AUROC 仅提升 1.2 点。",
    "quote1": "DEPT: Decoupled Embeddings for Pre-training Language Models",
    "quote2": "On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "FlawedFictionsMaker 可控合成哪种存在于人工撰写故事中的缺陷，而 QDER 为让细粒度 token 和实体表示保留到最终打分阶段才聚合所采用的策略被称为什么？",
    "answer": "它合成人工撰写故事中的情节漏洞（plot holes）；QDER 的这种策略称为“late aggregation”。",
    "quote1": "FlawedFictionsMaker, a novel algorithm to controllably and carefully synthesize plot holes in human-written stories.",
    "quote2": "performing aggregation only at the final scoring stage - an approach we call \"late aggregation.\""
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "对四类 thinking 模型和多个基准的系统研究相对于 instruct 模型在整体效率上发现了什么，而现有大型语言模型又在哪类分析任务上仍面临相当大的挑战？",
    "answer": "instruct 模型整体效率更高；现有大型语言模型在开展预测分析时仍面临相当大的挑战。",
    "quote1": "instruct models achieve higher efficiency overall",
    "quote2": "existing LLMs still face considerable challenges in conducting predictive analysis."
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "在股价于开盘时充分反映新闻稿内容的前提下，新闻稿被泄露会带来什么预测上的好处，而 ORAC 又会如何根据成本值相对安全约束值的高低调整其权重？",
    "answer": "新闻稿若被泄露会带来预测优势；ORAC 在成本值超过安全约束值时提高其权重，低于时降低其权重。",
    "quote1": "If press releases are leaked, it offers predictive advantage.",
    "quote2": "the weighting assigned to the cost value is increased or decreased if it exceeds or falls below the safety constraint value."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "首个开源的车臣语—俄语翻译模型在俄译车臣与车臣译俄上分别取得怎样的 BLEU/ChrF++ 分数，而一种方案据称特别适合哪类环境？",
    "answer": "俄译车臣为 8.34/34.69，车臣译俄为 20.89/44.55；该方案据称特别适合资源受限环境。",
    "quote1": "8.34 / 34.69 and 20.89 / 44.55 for translation from Russian to Chechen and reverse direction, respectively",
    "quote2": "make it particularly suitable for resource constrained environments."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "当目录含数百万项目时，顺序推荐模型为何通常只抽取一小批负样本来训练，而一种可控制生成长度的方法又在哪两类模型上做过测试？",
    "answer": "因为计算完整 softmax 非常昂贵；该方法在编码器—解码器模型和现代 GPT 风格大语言模型上测试过。",
    "quote1": "computing this full softmax is very expensive, so these models are usually trained against a small sample of negative items",
    "quote2": "We tested it with encoder-decoder and modern GPT-style LLMs"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "FinCoT 把链式思维建立在哪个领域的专家推理之上，而 LongGuide 生成的两股并行指南流分别要捕捉任务的哪两类属性？",
    "answer": "FinCoT 将其建立在金融领域的专家推理之上；两股指南流分别捕捉任务语言和格式属性。",
    "quote1": "FinCoT: Grounding Chain-of-Thought in Expert Financial Reasoning",
    "quote2": "we present LongGuide, which efficiently generates two parallel streams of guidelines capturing task language and format properties"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "一项关于风格与作者身份权衡的研究提出，应在什么发生之前停止对比式内容鲁棒作者身份学习，而 VisualSimpleQA 用于在哪类问答中解耦评估大型视觉语言模型？",
    "answer": "应在风格退化前停止；VisualSimpleQA 用于事实寻求型问答中的解耦评估。",
    "quote1": "The Style-Authorship Trade-off: Stopping Contrastive Content-Robust Authorship learning before style degrades",
    "quote2": "VisualSimpleQA: A Benchmark for Decoupled Evaluation of Large Vision-Language Models in Fact-Seeking Question Answering"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "所提出的目标在离策略情境下有效优化哪个指标并与哪一种推理策略保持一致，而 CompSelect 的重排器又依据什么训练自己优先选择有效线索？",
    "answer": "它优化 max@k，并与 Best-of-N 推理策略保持一致；重排器依据真实 LLM 反馈进行训练。",
    "quote1": "effectively optimizes max@k metric in off-policy scenarios, aligning the model with the Best-of-N inference strategy.",
    "quote2": "The reranker is trained to prioritize effective clues based on real LLM feedback"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "探讨思维链鲁棒性界限的工作涉及哪些因素，而 RRPO 在网格世界实验中对模型不确定性表现出怎样的安全表现，非稳健方法又可能违反什么？",
    "answer": "该工作涉及推理步骤、嵌入范数等因素；RRPO 在模型不确定性下保持稳健且安全，而非稳健方法可能违反最坏情况下的安全约束。",
    "quote1": "Bounds of Chain-of-Thought Robustness: Reasoning Steps, Embed Norms, and Beyond",
    "quote2": "achieves robust and safe performance under model uncertainties while the non-robust method can violate the worst-case safety constraints."
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "为大规模用户与模型交互建立自动化错误归因时，现有评估模型缺少什么能力，而 Looped Transformers 又通过什么方法绕过指数依赖并高效进行上下文学习？",
    "answer": "现有评估模型缺少错误归因能力；Looped Transformers 通过多步梯度下降绕过指数依赖并实现上下文学习。",
    "quote1": "existing evaluation models lack error attribution capability.",
    "quote2": "Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "在文本嵌入的自监督训练中，哪种增强策略优于 dropout，而首个能够模拟患者互动的英文多轮医疗问诊数据集叫什么？",
    "answer": "裁剪（cropping）优于 dropout；该数据集名为 MTMedDialog。",
    "quote1": "Cropping outperforms dropout as an augmentation strategy for self-supervised training of text embeddings",
    "quote2": "we constructed MTMedDialog, the first English multi-turn medical consultation dataset capable of simulating patient interactions."
  }
]
