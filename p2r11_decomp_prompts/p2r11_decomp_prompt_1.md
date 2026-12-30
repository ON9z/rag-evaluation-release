你是比较型检索问题的分解器。下面每个条目给出一个中文比较型 query。请将每个 query 分解为恰好 2 个中文子查询 s1、s2：分别对应原 query 中**先提及**与**后提及**的被比较对象/方面（保持原 query 的首次提及顺序；s1 对应先提及的一侧，s2 对应后提及的一侧）。
严格规则：
1) 每个子查询必须是单一、自然、自包含的中文问句：恰好一个问号且位于句末，不得含句号/分号/换行；不得把两个子查询合并或重复。
2) 保留原 query 的实体专名、方法/模型/数据集名、比较维度与限定关系；不得使用“第一种/第二种/这两种/这两类/前者/后者”等依赖上下文或原文的指代；无法点名具体对象时保留原 query 已有的描述性对象名，不得编造或猜测新名称。
3) 不得点名原 query 中没有出现的方法/数据集/模型/名称；不得引入外部知识、事实、数字、结论、理由或证据；不得回答原问题；不得添加检索关键词、同义词、query expansion 或额外限定。
4) 只做分解，不输出解释。只输出一个 ```json 代码块，顶层数组；每个输入 pid 恰一个对象，顺序与输入一致；对象恰好 3 键：{"pid":"HQ01","s1":"...","s2":"..."}。不要输出其他文字。

下面是要分解的 query：
[
 {
  "pid": "HQ01",
  "query": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？"
 },
 {
  "pid": "HQ02",
  "query": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？"
 },
 {
  "pid": "HQ03",
  "query": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？"
 },
 {
  "pid": "HQ04",
  "query": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？"
 },
 {
  "pid": "HQ06",
  "query": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？"
 },
 {
  "pid": "HQ07",
  "query": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？"
 },
 {
  "pid": "HQ09",
  "query": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？"
 },
 {
  "pid": "HQ10",
  "query": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？"
 },
 {
  "pid": "HQ11",
  "query": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？"
 },
 {
  "pid": "HQ12",
  "query": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？"
 },
 {
  "pid": "HQ13",
  "query": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？"
 },
 {
  "pid": "HQ14",
  "query": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？"
 }
]
