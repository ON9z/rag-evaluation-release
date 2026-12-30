你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
规则：
1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"id":"HQ01-S1","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待翻译条目：
[
 {
  "id": "HQ01-S1",
  "text": "DSVD 在处理大语言模型生成幻觉时依赖的核心机制是什么？"
 },
 {
  "id": "HQ01-S2",
  "text": "HaluNet 在处理大语言模型生成幻觉时依赖的核心机制是什么？"
 },
 {
  "id": "HQ02-S1",
  "text": "Seed-Prover 在自动定理证明的测试时推理策略设计是什么？"
 },
 {
  "id": "HQ02-S2",
  "text": "EconProver 在自动定理证明的测试时推理策略设计是什么？"
 },
 {
  "id": "HQ03-S1",
  "text": "GeoGraph 在利用图结构处理分子构象与动力学信息时侧重什么？"
 },
 {
  "id": "HQ03-S2",
  "text": "Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时侧重什么？"
 },
 {
  "id": "HQ04-S1",
  "text": "R2F 在实现参数高效遗忘时的核心机制是什么？"
 },
 {
  "id": "HQ04-S2",
  "text": "VKCR 在实现参数高效遗忘时的核心机制是什么？"
 },
 {
  "id": "HQ06-S1",
  "text": "SGTM 是如何通过梯度操作实现知识移除的？"
 },
 {
  "id": "HQ06-S2",
  "text": "RLCP 是如何通过梯度操作实现知识移除的？"
 },
 {
  "id": "HQ07-S1",
  "text": "AttentionGS 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制是什么？"
 },
 {
  "id": "HQ07-S2",
  "text": "Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制是什么？"
 },
 {
  "id": "HQ09-S1",
  "text": "Recurrent-KIF 在持续学习中的知识融合依据是什么？"
 },
 {
  "id": "HQ09-S2",
  "text": "RegCL 在持续学习中的知识融合依据是什么？"
 },
 {
  "id": "HQ10-S1",
  "text": "Response Attack 在构造越狱攻击输入时的核心组织方式是什么？"
 },
 {
  "id": "HQ10-S2",
  "text": "HILL 在构造越狱攻击输入时的核心组织方式是什么？"
 },
 {
  "id": "HQ11-S1",
  "text": "SMoE-VAE 的无监督路由依赖什么信息来确定专家分配？"
 },
 {
  "id": "HQ11-S2",
  "text": "RoMA 的路由训练依赖什么信息来确定专家分配？"
 },
 {
  "id": "HQ12-S1",
  "text": "PS-LoRA 在持续学习中整合历史参数的方式是什么？"
 },
 {
  "id": "HQ12-S2",
  "text": "CoPre-MoE 在持续学习中整合历史参数的方式是什么？"
 },
 {
  "id": "HQ13-S1",
  "text": "SEMPO 的 energy-aware spectral decomposition 模块在时间序列预测中的用途是什么？"
 },
 {
  "id": "HQ13-S2",
  "text": "spectral predictability Ω 在时间序列预测中的用途是什么？"
 },
 {
  "id": "HQ14-S1",
  "text": "HAM 在持续学习中组织任务知识的方式是什么？"
 },
 {
  "id": "HQ14-S2",
  "text": "采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式是什么？"
 },
 {
  "id": "HQ15-S1",
  "text": "PointGS在3DGS初始化中对点云的使用方式是什么？"
 },
 {
  "id": "HQ15-S2",
  "text": "AttentionGS在3DGS初始化中对点云的使用方式是什么？"
 },
 {
  "id": "HQ16-S1",
  "text": "PerMU在大语言模型知识遗忘中修改的目标对象是什么？"
 },
 {
  "id": "HQ16-S2",
  "text": "UUE在大语言模型知识遗忘中修改的目标对象是什么？"
 },
 {
  "id": "HQ17-S1",
  "text": "训练无关的不确定性引导在MLLM视频任务中的作用环节是什么？"
 },
 {
  "id": "HQ17-S2",
  "text": "视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节是什么？"
 },
 {
  "id": "HQ18-S1",
  "text": "DyDiT在降低扩散Transformer生成开销时针对的计算环节是什么？"
 },
 {
  "id": "HQ18-S2",
  "text": "PrediT在降低扩散Transformer生成开销时针对的计算环节是什么？"
 },
 {
  "id": "HQ19-S1",
  "text": "FAEA在降低具身控制监督需求上的实现路径是什么？"
 },
 {
  "id": "HQ19-S2",
  "text": "R&B-EnCoRe在降低具身控制监督需求上的实现路径是什么？"
 },
 {
  "id": "HQ20-S1",
  "text": "PerMU移除模型知识或记忆的范围是什么？"
 },
 {
  "id": "HQ20-S2",
  "text": "基于损失曲率分解的权重编辑移除模型知识或记忆的范围是什么？"
 },
 {
  "id": "HQ21-S1",
  "text": "VisCo在诱导模型产生有害响应时利用的上下文信号是什么？"
 },
 {
  "id": "HQ21-S2",
  "text": "Response Attack在诱导模型产生有害响应时利用的上下文信号是什么？"
 },
 {
  "id": "HQ22-S1",
  "text": "SFA在持续学习中通过合并参数缓解遗忘的实现路径是什么？"
 },
 {
  "id": "HQ22-S2",
  "text": "HAM在持续学习中通过合并参数缓解遗忘的实现路径是什么？"
 },
 {
  "id": "HQ24-S1",
  "text": "LoRA/QLoRA在参数高效微调中的适配策略是什么？"
 },
 {
  "id": "HQ24-S2",
  "text": "Super/Supra在参数高效微调中的适配策略是什么？"
 },
 {
  "id": "HQ25-S1",
  "text": "MIRAGE在越狱攻击构造上的核心机制是什么？"
 },
 {
  "id": "HQ25-S2",
  "text": "X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制是什么？"
 },
 {
  "id": "HQ26-S1",
  "text": "训练无关不确定性引导在多模态视觉任务中的方法定位是什么？"
 },
 {
  "id": "HQ26-S2",
  "text": "REVEAL在多模态视觉任务中的方法定位是什么？"
 },
 {
  "id": "HQ27-S1",
  "text": "LLM-as-formalizer将形式化或形式验证置于流程的什么环节？"
 },
 {
  "id": "HQ27-S2",
  "text": "LogicReward将形式化或形式验证置于流程的什么环节？"
 }
]
