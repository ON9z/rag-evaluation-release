你是独立的比较型问题分解审计员（不接触任何 gold/文档/检索结果）。下面每条给出原中文 query 与模型分解的两个中文子查询 s1/s2。请只依据 query 与 s1/s2 判断：
1) faithful_split：是否忠实覆盖原 query 的完整比较问题与比较维度，没有改问另一件事？
2) sub1_side/sub2_side：分别对应原 query 中 first-mentioned/second-mentioned/both/neither/unidentifiable 哪一侧？
3) order_matches_mention：s1 是否对应原 query 先提及的一侧、s2 后提及（若无法识别填 null）？
4) side_identifiable：原 query 是否点名/可识别两侧对象；generic_query：是否依赖“这两种/两类”等泛称；resolved_generic：分解器是否擅自猜测/ resolve 泛称成具体名称？
5) added_entities：子查询是否新增原 query 没有的实体/方法/数据集/名称？added_constraints：新增原 query 没有的限定/维度？omitted_constraint：遗漏原 query 的比较维度/限定？
6) added_facts_or_external_knowledge：是否加入外部知识、事实或结论？
7) near_duplicate：两子查询是否几乎重复？complementary_cover：两子查询合起来是否覆盖两侧及比较维度（是/否）？
8) pass：综合是否可作为忠实分解（true/false）。evidence <=80字。
只输出一个 ```json 代码块，数组，每项恰好 17 键：{"pid":"HP02","faithful_split":true,"sub1_side":"first-mentioned","sub2_side":"second-mentioned","order_matches_mention":true,"side_identifiable":true,"generic_query":false,"resolved_generic":false,"added_entities":[],"added_constraints":[],"omitted_constraint":[],"added_facts_or_external_knowledge":false,"near_duplicate":false,"complementary_cover":true,"pass":true,"evidence":"..."}。不要输出其他文字。

待审条目：
[
 {
  "pid": "HP18",
  "query": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
  "s1": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制是什么？",
  "s2": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制是什么？"
 },
 {
  "pid": "HP19",
  "query": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？",
  "s1": "ZIP 中提示成分如何影响模型表现？",
  "s2": "心理学构念识别的五项提示策略评估中提示成分如何影响模型表现？"
 },
 {
  "pid": "HP20",
  "query": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",
  "s1": "对 RAG 而言，查询级扰动实验如何用于判断系统适用性？",
  "s2": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析如何用于判断系统适用性？"
 },
 {
  "pid": "HP21",
  "query": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",
  "s1": "长上下文和 RAG 在长临床记录摘要与预测上的表现揭示了哪些长回应忠实性改进方向？",
  "s2": "长文档摘要中的幻觉位置分布揭示了哪些长回应忠实性改进方向？"
 },
 {
  "pid": "HP23",
  "query": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
  "s1": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制是什么？",
  "s2": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制是什么？"
 },
 {
  "pid": "HP25",
  "query": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
  "s1": "DualSpec 如何弥补物品表示压缩造成的推荐信息缺失？",
  "s2": "CVGR^2 如何弥补物品表示压缩造成的推荐信息缺失？"
 },
 {
  "pid": "HP26",
  "query": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",
  "s1": "Argument-Based Comparative Question Answering Evaluation Benchmark 如何检验 LLM 自动评价与人工判断一致性？",
  "s2": "CUS-QA 如何检验 LLM 自动评价与人工判断一致性？"
 },
 {
  "pid": "HP28",
  "query": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",
  "s1": "TaciTree 在多会话长对话中定位相关历史的机制是什么？",
  "s2": "Memory-T1 在多会话长对话中定位相关历史的机制是什么？"
 },
 {
  "pid": "HP31",
  "query": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",
  "s1": "DocBlocks 在改善文档翻译上下文利用的训练路径是什么？",
  "s2": "You Are What You Train 在改善文档翻译上下文利用的训练路径是什么？"
 },
 {
  "pid": "HP32",
  "query": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",
  "s1": "KEEP 在融合患者数据的方式是什么？",
  "s2": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式是什么？"
 },
 {
  "pid": "HP37",
  "query": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？",
  "s1": "UniRec 采用什么模型结构组织方式来实现联合优化？",
  "s2": "UniMixer-V2 采用什么模型结构组织方式来实现联合优化？"
 },
 {
  "pid": "HP39",
  "query": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
  "s1": "Demystifying Long Chain-of-Thought Reasoning in LLMs 采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
  "s2": "CoT-Evo 采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
 }
]
