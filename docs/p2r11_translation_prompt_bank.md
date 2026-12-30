你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
规则：
1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"id":"HQ01","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待翻译条目：
[
 {
  "id": "HQ01",
  "text": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？"
 },
 {
  "id": "HQ02",
  "text": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？"
 },
 {
  "id": "HQ03",
  "text": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？"
 },
 {
  "id": "HQ04",
  "text": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？"
 },
 {
  "id": "HQ06",
  "text": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？"
 },
 {
  "id": "HQ07",
  "text": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？"
 },
 {
  "id": "HQ09",
  "text": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？"
 },
 {
  "id": "HQ10",
  "text": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？"
 },
 {
  "id": "HQ11",
  "text": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？"
 },
 {
  "id": "HQ12",
  "text": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？"
 },
 {
  "id": "HQ13",
  "text": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？"
 },
 {
  "id": "HQ14",
  "text": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？"
 },
 {
  "id": "HQ15",
  "text": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？"
 },
 {
  "id": "HQ16",
  "text": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？"
 },
 {
  "id": "HQ17",
  "text": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？"
 },
 {
  "id": "HQ18",
  "text": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？"
 },
 {
  "id": "HQ19",
  "text": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？"
 },
 {
  "id": "HQ20",
  "text": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？"
 },
 {
  "id": "HQ21",
  "text": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？"
 },
 {
  "id": "HQ22",
  "text": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？"
 },
 {
  "id": "HQ24",
  "text": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？"
 },
 {
  "id": "HQ25",
  "text": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？"
 },
 {
  "id": "HQ26",
  "text": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？"
 },
 {
  "id": "HQ27",
  "text": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？"
 }
]
