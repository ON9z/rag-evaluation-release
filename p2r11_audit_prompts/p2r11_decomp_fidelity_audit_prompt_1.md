你是独立的比较型问题分解审计员（不接触任何 gold/文档/检索结果）。下面每条给出原中文 query 与模型分解的两个中文子查询 s1/s2。请只依据 query 与 s1/s2 判断：
1) faithful_split：是否忠实覆盖原 query 的完整比较问题与比较维度，没有改问另一件事？
2) sub1_side/sub2_side：分别对应原 query 中 first-mentioned/second-mentioned/both/neither/unidentifiable 哪一侧？
3) order_matches_mention：s1 是否对应原 query 先提及的一侧、s2 后提及（若无法识别填 null）？
4) side_identifiable：原 query 是否点名/可识别两侧对象；generic_query：是否依赖“这两种/两类”等泛称；resolved_generic：分解器是否擅自猜测/resolve 泛称成具体名称？
5) added_entities：子查询是否新增原 query 没有的实体/方法/数据集/名称？added_constraints：新增原 query 没有的限定/维度？omitted_constraint：遗漏原 query 的比较维度/限定？
6) added_facts_or_external_knowledge：是否加入外部知识、事实或结论？
7) near_duplicate：两子查询是否几乎重复？complementary_cover：两子查询合起来是否覆盖两侧及比较维度（是/否）？
8) entities_ok：实体专名/方法/数据集/数字是否保持；numbers_ok：数字/版本/符号未增删改；negation_ok：否定/条件未改变；operator_relation_ok：比较/差异/互补/结合关系方向保持；comparison_relation_preserved：原 query 的比较维度/关系被保留？
9) side_inversion：s1/s2 对应侧是否颠倒；query_subquery_inversion：子查询是否与原 query 语义反转（true/false）？
10) critical_error：是否存在任一 critical error——实体/数字/否定/操作词/比较关系错、实体新增/resolve 泛称/加外部事实、s1/s2 或 query↔子查询语义反转、遗漏比较/互补/结合维度、order_matches_mention=false？有则 true 并在 evidence 写 critical:<类型>。
11) pass：综合是否可作为忠实分解（true/false；轻微措辞问题可 true 但记录字段）。
只输出一个 JSON 数组，每项恰好 24 键：{"pid":"HQ01","faithful_split":true,"sub1_side":"first-mentioned","sub2_side":"second-mentioned","order_matches_mention":true,"side_identifiable":true,"generic_query":false,"resolved_generic":false,"added_entities":[],"added_constraints":[],"omitted_constraint":[],"added_facts_or_external_knowledge":false,"near_duplicate":false,"complementary_cover":true,"entities_ok":true,"numbers_ok":true,"negation_ok":true,"operator_relation_ok":true,"comparison_relation_preserved":true,"side_inversion":false,"query_subquery_inversion":false,"critical_error":false,"pass":true,"evidence":"<=80字"}。不要输出其他文字。

待审条目：
[
 {
  "pid": "HQ01",
  "query": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
  "s1": "DSVD 在处理大语言模型生成幻觉时依赖的核心机制是什么？",
  "s2": "HaluNet 在处理大语言模型生成幻觉时依赖的核心机制是什么？"
 },
 {
  "pid": "HQ02",
  "query": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
  "s1": "Seed-Prover 在自动定理证明的测试时推理策略设计是什么？",
  "s2": "EconProver 在自动定理证明的测试时推理策略设计是什么？"
 },
 {
  "pid": "HQ03",
  "query": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
  "s1": "GeoGraph 在利用图结构处理分子构象与动力学信息时侧重什么？",
  "s2": "Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时侧重什么？"
 },
 {
  "pid": "HQ04",
  "query": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
  "s1": "R2F 在实现参数高效遗忘时的核心机制是什么？",
  "s2": "VKCR 在实现参数高效遗忘时的核心机制是什么？"
 },
 {
  "pid": "HQ06",
  "query": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "s1": "SGTM 是如何通过梯度操作实现知识移除的？",
  "s2": "RLCP 是如何通过梯度操作实现知识移除的？"
 },
 {
  "pid": "HQ07",
  "query": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
  "s1": "AttentionGS 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制是什么？",
  "s2": "Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制是什么？"
 },
 {
  "pid": "HQ09",
  "query": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
  "s1": "Recurrent-KIF 在持续学习中的知识融合依据是什么？",
  "s2": "RegCL 在持续学习中的知识融合依据是什么？"
 },
 {
  "pid": "HQ10",
  "query": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
  "s1": "Response Attack 在构造越狱攻击输入时的核心组织方式是什么？",
  "s2": "HILL 在构造越狱攻击输入时的核心组织方式是什么？"
 },
 {
  "pid": "HQ11",
  "query": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
  "s1": "SMoE-VAE 的无监督路由依赖什么信息来确定专家分配？",
  "s2": "RoMA 的路由训练依赖什么信息来确定专家分配？"
 },
 {
  "pid": "HQ12",
  "query": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
  "s1": "PS-LoRA 在持续学习中整合历史参数的方式是什么？",
  "s2": "CoPre-MoE 在持续学习中整合历史参数的方式是什么？"
 },
 {
  "pid": "HQ13",
  "query": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "s1": "SEMPO 的 energy-aware spectral decomposition 模块在时间序列预测中的用途是什么？",
  "s2": "spectral predictability Ω 在时间序列预测中的用途是什么？"
 },
 {
  "pid": "HQ14",
  "query": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
  "s1": "HAM 在持续学习中组织任务知识的方式是什么？",
  "s2": "采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式是什么？"
 }
]
