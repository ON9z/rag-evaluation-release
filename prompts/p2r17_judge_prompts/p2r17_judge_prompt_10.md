你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索材料）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 7 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
[
 {
  "jid": "J109",
  "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
  "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
  "candidate_answer": "SMoE-VAE的无监督路由不依赖真值标签，依据数据内在子类结构与重构目标分配专家，能学到超越人工类别边界的结构；RoMA通过将嵌入模型的任务理解与MoE LLM的解答生成对齐来训练或微调路由器。"
 },
 {
  "jid": "J110",
  "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
  "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
  "candidate_answer": "PointGS先用立体基础模型估计相机位姿并重建稠密点云，再用该点云初始化3D Gaussian；AttentionGS则消除对高质量初始点云的依赖，从随机初始化直接进行3D重建，并借助结构注意力恢复场景结构。关键差异是：前者依赖稠密点云初始化，后者采用随机初始化和结构注意力。"
 },
 {
  "jid": "J111",
  "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
  "candidate_answer": "SGTM采用选择性梯度掩码，将选定梯度置零，使目标领域样本只更新其专用参数，从而在预训练阶段把目标知识局部化并可移除；RLCP是双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码。前者依赖梯度掩码隔离专用参数，后者依赖深层梯度反转的双流协议。"
 },
 {
  "jid": "J112",
  "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
  "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
  "candidate_answer": "给定材料显示，AttentionGS 旨在消除对高质量初始点云的依赖，采用随机初始化并通过结构注意力直接重建；但材料对 PointGS 仅给出标题，未说明其在 3DGS 初始化中如何使用点云，因此不足以确认两者的具体差异。"
 },
 {
  "jid": "J113",
  "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
  "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
  "candidate_answer": "Recurrent-KIF依据动态估计的参数重要性分布进行知识融合，通过内外循环、冗余知识剪枝与关键知识合并，并多轮迭代调整融合策略；给定材料未提供RegCL的相关信息，无法确认其知识融合依据，因而不能完整比较两者。"
 },
 {
  "jid": "J114",
  "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
  "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
  "candidate_answer": "LoRA 采用低秩适配，QLoRA 将低比特量化与 LoRA 结合以降低显存开销；Super 则通过一次校准计算 Wanda 式激活加权幅值分数，固定一个小的稀疏可训练支撑来适配；Supra 把这种稀疏更新与 LoRA 结合成混合适配器，并通过预算拆分保持与对照方法匹配的可训练参数量。关键差异是 LoRA/QLoRA 以低秩（及量化）适配为主，Super/Supra 以校准得到的稀疏支撑为主，Supra 再与 LoRA 混合。"
 },
 {
  "jid": "J115",
  "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
  "candidate_answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，分解并利用高能量以及低能量但信息丰富的频率信号，以提高预训练数据利用和预测能力；spectral predictability Ω是信号处理指标，用来按模型族性能分层并进行快速可靠性评估/模型选择。前者是预测模型的特征建模组件，后者是模型选择诊断指标。"
 },
 {
  "jid": "J116",
  "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
  "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
  "candidate_answer": "训练无关不确定性引导位于现成 MLLM 的推理/候选输入选择环节，按响应不确定性给候选视觉输入打分，促使其关注信息量更大的数据；堆叠时间注意力则嵌入视觉编码器内部，在视觉 token 送入 LLM 前显式建模帧间动作进展与时序关系。"
 },
 {
  "jid": "J117",
  "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
  "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
  "candidate_answer": "无材料回答：Response Attack通常先围绕目标回复构造或优化响应内容，再反推/诱导模型生成该响应，攻击输入由目标响应组织；HILL更偏分层、多步组织，把有害目标拆成层级子任务或隐蔽上下文并分步拼接以绕过拒绝。"
 },
 {
  "jid": "J118",
  "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
  "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
  "candidate_answer": "无材料回答：PS-LoRA更偏把不同阶段学到的低秩增量投影/合并到共享参数子空间，以参数融合方式保持历史知识；CoPre-MoE更偏用专家化/混合专家模块保存历史参数，并通过路由在持续预训练中按输入调用旧专家。"
 },
 {
  "jid": "J119",
  "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
  "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
  "candidate_answer": "PS-LoRA 先通过双正则化使更新在优化子空间内对齐，惩罚冲突方向并约束幅度偏差以保持与旧知识一致，再用基于幅度的合并策略把顺序训练的多适配器合并为单一表示，且无需重训练。CoPre-MoE 为每个任务学习任务特定 MoE，并通过共享—私有专家架构评估功能重叠，将重叠专家选择性地合并到固定容量的通用专家池，再把其余任务特定专家分解为共享投影基和紧凑任务核心。"
 },
 {
  "jid": "J120",
  "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
  "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
  "candidate_answer": "HAM为每个任务训练低秩适配器和重要性标量，按适配器相似度动态分组，在组内剪枝、缩放并合并适配器，以层级方式整合新适配器并促进相关任务迁移；给定材料未提供采用closed-form drift compensation的单适配器方案，无法确认其任务知识组织方式，故不能完整比较。"
 }
]
