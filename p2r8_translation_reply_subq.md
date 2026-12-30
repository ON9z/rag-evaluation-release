# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
> 规则：
> 1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
> 2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
> 3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
> 4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"sid":"HP02-S1","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待翻译条目：
> [
>  {
>   "sid": "HP02-S1",
>   "text": "基因疾病关联预测中链接预测与节点对分类的比较在结论侧重点上有何不同？"
>  },
>  {
>   "sid": "HP02-S2",
>   "text": "知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较在结论侧重点上有何不同？"
>  },
>  {
>   "sid": "HP03-S1",
>   "text": "长链推理中的奖励塑形与可验证奖励信号在平衡推理准确性与链长时采用的奖励设计有何不同？"
>  },
>  {
>   "sid": "HP03-S2",
>   "text": "Think When You Need 方法在平衡推理准确性与链长时采用的奖励设计有何不同？"
>  },
>  {
>   "sid": "HP04-S1",
>   "text": "XIFBench 在指令跟随评估的可验证方式上有何不同？"
>  },
>  {
>   "sid": "HP04-S2",
>   "text": "MCBench 在指令跟随评估的可验证方式上有何不同？"
>  },
>  {
>   "sid": "HP06-S1",
>   "text": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 在多语言翻译能力提升策略上有何不同？"
>  },
>  {
>   "sid": "HP06-S2",
>   "text": "HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？"
>  },
>  {
>   "sid": "HP07-S1",
>   "text": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，Multilingual Vision-Language Models, A Survey 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
>  },
>  {
>   "sid": "HP07-S2",
>   "text": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，MSTS 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
>  },
>  {
>   "sid": "HP08-S1",
>   "text": "面向短答案评分的自适应RAG框架在处理外部检索知识与模型内部知识关系上有何不同？"
>  },
>  {
>   "sid": "HP08-S2",
>   "text": "Zero-RAG 在处理外部检索知识与模型内部知识关系上有何不同？"
>  },
>  {
>   "sid": "HP09-S1",
>   "text": "MULTITAT 在构建多语言表格问答数据时使用的原始数据来源有何不同？"
>  },
>  {
>   "sid": "HP09-S2",
>   "text": "m3TQA 在构建多语言表格问答数据时使用的原始数据来源有何不同？"
>  },
>  {
>   "sid": "HP10-S1",
>   "text": "GRIT 在获得句子嵌入时对预训练模型做了什么不同处理？"
>  },
>  {
>   "sid": "HP10-S2",
>   "text": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？"
>  },
>  {
>   "sid": "HP12-S1",
>   "text": "Think When You Need 在减少CoT冗余时依赖什么信号或结构？"
>  },
>  {
>   "sid": "HP12-S2",
>   "text": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？"
>  },
>  {
>   "sid": "HP13-S1",
>   "text": "Imit-MNMT 在缓解灾难性遗忘时侧重哪些机制或条件？"
>  },
>  {
>   "sid": "HP13-S2",
>   "text": "关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时侧重哪些机制或条件？"
>  },
>  {
>   "sid": "HP15-S1",
>   "text": "零样本长度可控摘要方法在实现长度控制时采用什么途径？"
>  },
>  {
>   "sid": "HP15-S2",
>   "text": "Progress Ratio Embeddings 在实现长度控制时采用什么途径？"
>  },
>  {
>   "sid": "HP17-S1",
>   "text": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上如何与 NeuCLIRBench 的多语种集合设计互补？"
>  },
>  {
>   "sid": "HP17-S2",
>   "text": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何与 TREC Deep Learning 2019 的重标注结果互补？"
>  },
>  {
>   "sid": "HP18-S1",
>   "text": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制有何不同？"
>  },
>  {
>   "sid": "HP18-S2",
>   "text": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？"
>  },
>  {
>   "sid": "HP19-S1",
>   "text": "ZIP 在提示成分如何影响模型表现上有何异同？"
>  },
>  {
>   "sid": "HP19-S2",
>   "text": "心理学构念识别的五项提示策略评估在提示成分如何影响模型表现上有何异同？"
>  },
>  {
>   "sid": "HP20-S1",
>   "text": "对 RAG 而言，查询级扰动实验在判断系统适用性时如何互补？"
>  },
>  {
>   "sid": "HP20-S2",
>   "text": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？"
>  },
>  {
>   "sid": "HP21-S1",
>   "text": "长上下文和 RAG 在长临床记录摘要与预测上的表现共同揭示了哪些长回应忠实性改进方向？"
>  },
>  {
>   "sid": "HP21-S2",
>   "text": "长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？"
>  },
>  {
>   "sid": "HP23-S1",
>   "text": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制有何不同？"
>  },
>  {
>   "sid": "HP23-S2",
>   "text": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？"
>  },
>  {
>   "sid": "HP25-S1",
>   "text": "DualSpec在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？"
>  },
>  {
>   "sid": "HP25-S2",
>   "text": "CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？"
>  },
>  {
>   "sid": "HP26-S1",
>   "text": "Argument-Based Comparative Question Answering Evaluation Benchmark在检验LLM自动评价与人工判断一致性方面有何异同？"
>  },
>  {
>   "sid": "HP26-S2",
>   "text": "CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？"
>  },
>  {
>   "sid": "HP28-S1",
>   "text": "TaciTree在多会话长对话中定位相关历史的机制有何关键差异？"
>  },
>  {
>   "sid": "HP28-S2",
>   "text": "Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？"
>  },
>  {
>   "sid": "HP31-S1",
>   "text": "DocBlocks在改善文档翻译上下文利用的训练路径上有何关键差异？"
>  },
>  {
>   "sid": "HP31-S2",
>   "text": "You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？"
>  },
>  {
>   "sid": "HP32-S1",
>   "text": "KEEP在融合患者数据的方式上有何关键差异？"
>  },
>  {
>   "sid": "HP32-S2",
>   "text": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？"
>  },
>  {
>   "sid": "HP37-S1",
>   "text": "UniRec采用什么模型结构组织方式来实现联合优化？"
>  },
>  {
>   "sid": "HP37-S2",
>   "text": "UniMixer-V2采用什么模型结构组织方式来实现联合优化？"
>  },
>  {
>   "sid": "HP39-S1",
>   "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
>  },
>  {
>   "sid": "HP39-S2",
>   "text": "CoT-Evo采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
>  }
> ]

---

## 顾问答复

[
  {"sid":"HP02-S1","text_en":"In genetic disease association prediction, how do link prediction and node pair classification differ in the focus of their conclusions?"},
  {"sid":"HP02-S2","text_en":"In knowledge graph link prediction, how do GCAT, rule-based methods, and neural embedding models differ in the focus of their conclusions?"},
  {"sid":"HP03-S1","text_en":"In long-chain reasoning, how do reward shaping and verifiable reward signals differ in the reward design adopted when balancing reasoning accuracy and chain length?"},
  {"sid":"HP03-S2","text_en":"How does the Think When You Need method differ in the reward design adopted when balancing reasoning accuracy and chain length?"},
  {"sid":"HP04-S1","text_en":"How does XIFBench differ in the verifiable method for instruction-following evaluation?"},
  {"sid":"HP04-S2","text_en":"How does MCBench differ in the verifiable method for instruction-following evaluation?"},
  {"sid":"HP06-S1","text_en":"How do LMT's Strategic Downsampling and Parallel Multilingual Prompting differ in strategies for improving multilingual translation capability?"},
  {"sid":"HP06-S2","text_en":"How does the training framework of HY-MT1.5 differ in strategies for improving multilingual translation capability?"},
  {"sid":"HP07-S1","text_en":"Combining the findings of Multilingual Vision-Language Models, A Survey and MSTS, what implications do the findings of Multilingual Vision-Language Models, A Survey have for the core issues that multilingual vision-language model evaluation should focus on?"},
  {"sid":"HP07-S2","text_en":"Combining the findings of Multilingual Vision-Language Models, A Survey and MSTS, what implications do the findings of MSTS have for the core issues that multilingual vision-language model evaluation should focus on?"},
  {"sid":"HP08-S1","text_en":"How does the adaptive RAG framework for short-answer scoring differ in handling the relationship between external retrieved knowledge and the model's internal knowledge?"},
  {"sid":"HP08-S2","text_en":"How does Zero-RAG differ in handling the relationship between external retrieved knowledge and the model's internal knowledge?"},
  {"sid":"HP09-S1","text_en":"How does MULTITAT differ in the original data sources used when constructing multilingual table question answering data?"},
  {"sid":"HP09-S2","text_en":"How does m3TQA differ in the original data sources used when constructing multilingual table question answering data?"},
  {"sid":"HP10-S1","text_en":"What different processing does GRIT apply to the pretrained model when obtaining sentence embeddings?"},
  {"sid":"HP10-S2","text_en":"What different processing does the representation shaping method for BERT apply to the pretrained model when obtaining sentence embeddings?"},
  {"sid":"HP12-S1","text_en":"What signal or structure does Think When You Need rely on when reducing CoT redundancy?"},
  {"sid":"HP12-S2","text_en":"What signal or structure does the analysis of the role of CoT tokens on multi-digit multiplication and dynamic programming tasks rely on when reducing CoT redundancy?"},
  {"sid":"HP13-S1","text_en":"Which mechanisms or conditions does Imit-MNMT focus on when mitigating catastrophic forgetting?"},
  {"sid":"HP13-S2","text_en":"Which mechanisms or conditions does the empirical study on catastrophic forgetting conditions in multilingual translation focus on when mitigating catastrophic forgetting?"},
  {"sid":"HP15-S1","text_en":"What approach does the zero-shot length-controllable summarization method use to achieve length control?"},
  {"sid":"HP15-S2","text_en":"What approach do Progress Ratio Embeddings use to achieve length control?"},
  {"sid":"HP17-S1","text_en":"How do the re-annotation results of TREC Deep Learning 2019 complement the multilingual collection design of NeuCLIRBench in retrieval evaluation resource construction?"},
  {"sid":"HP17-S2","text_en":"How does the multilingual collection design of NeuCLIRBench complement the re-annotation results of TREC Deep Learning 2019 in retrieval evaluation resource construction?"},
  {"sid":"HP18-S1","text_en":"How does the training mechanism adopted by MMOA-RAG differ when improving retrieval-augmented generation performance?"},
  {"sid":"HP18-S2","text_en":"How does the training mechanism adopted by Finetune-RAG differ when improving retrieval-augmented generation performance?"},
  {"sid":"HP19-S1","text_en":"What are the similarities and differences in ZIP regarding how prompt components affect model performance?"},
  {"sid":"HP19-S2","text_en":"What are the similarities and differences in the evaluation of five prompting strategies for psychological construct identification regarding how prompt components affect model performance?"},
  {"sid":"HP20-S1","text_en":"For RAG, how are query-level perturbation experiments complementary when judging system applicability?"},
  {"sid":"HP20-S2","text_en":"For RAG, how is the analysis of retrieval contribution under different LLM capability conditions complementary when judging system applicability?"},
  {"sid":"HP21-S1","text_en":"What directions for improving long-response faithfulness are jointly revealed by the performance of long-context and RAG on long clinical record summarization and prediction?"},
  {"sid":"HP21-S2","text_en":"What directions for improving long-response faithfulness are jointly revealed by the hallucination position distribution in long-document summarization?"},
  {"sid":"HP23-S1","text_en":"How does the core mechanism of GLoSS differ when using user history to improve LLM recommendations?"},
  {"sid":"HP23-S2","text_en":"How does the core mechanism of IntuRec differ when using user history to improve LLM recommendations?"},
  {"sid":"HP25-S1","text_en":"What are the key differences in how DualSpec compensates for the recommendation information loss caused by item representation compression?"},
  {"sid":"HP25-S2","text_en":"What are the key differences in how CVGR^2 compensates for the recommendation information loss caused by item representation compression?"},
  {"sid":"HP26-S1","text_en":"What are the similarities and differences in the Argument-Based Comparative Question Answering Evaluation Benchmark when testing the consistency between LLM automatic evaluation and human judgment?"},
  {"sid":"HP26-S2","text_en":"What are the similarities and differences in CUS-QA when testing the consistency between LLM automatic evaluation and human judgment?"},
  {"sid":"HP28-S1","text_en":"What are the key differences in the mechanism by which TaciTree locates relevant history in multi-session long conversations?"},
  {"sid":"HP28-S2","text_en":"What are the key differences in the mechanism by which Memory-T1 locates relevant history in multi-session long conversations?"},
  {"sid":"HP31-S1","text_en":"What are the key differences in the training path of DocBlocks for improving contextual utilization in document translation?"},
  {"sid":"HP31-S2","text_en":"What are the key differences in the training path of You Are What You Train for improving contextual utilization in document translation?"},
  {"sid":"HP32-S1","text_en":"What are the key differences in the way KEEP fuses patient data?"},
  {"sid":"HP32-S2","text_en":"What are the key differences in the way the multi-dataset transfer learning method based on a gene expression knowledge graph fuses patient data?"},
  {"sid":"HP37-S1","text_en":"What model structure organization approach does UniRec adopt to achieve joint optimization?"},
  {"sid":"HP37-S2","text_en":"What model structure organization approach does UniMixer-V2 adopt to achieve joint optimization?"},
  {"sid":"HP39-S1","text_en":"What processing pipeline does Demystifying Long Chain-of-Thought Reasoning in LLMs use to obtain long chain-of-thought reasoning trajectories usable for training?"},
  {"sid":"HP39-S2","text_en":"What processing pipeline does CoT-Evo use to obtain long chain-of-thought reasoning trajectories usable for training?"}
]
