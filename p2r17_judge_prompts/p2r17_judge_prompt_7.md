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
  "jid": "J073",
  "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
  "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
  "candidate_answer": "Hierarchical geometric deep learning侧重可扩展分析分子动力学轨迹：通过局部信息聚合缓解长程交互与大型图的内存和运行时间限制而不牺牲原子细节；GeoGraph侧重固有无序蛋白构象系综，将粗粒化分子动力学模拟特征化为残基级和序列级图描述符，并从序列预测残基接触图拓扑的系综平均统计量。"
 },
 {
  "jid": "J074",
  "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
  "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
  "candidate_answer": "Response Attack 用辅助大模型针对原恶意查询的改写版生成轻度有害回复，将其编入对话并接一个简短触发提示，利用前序回复对后续行为的情境启动效应；HILL 将攻击输入组织为简洁的结构化学习式提示，包含关键概念、探索性转换、细节化询问，并可选择加入假设性环节。前者是“引导性前序回复+触发提示”的对话组织，后者是分阶段话术的单提示组织。"
 },
 {
  "jid": "J075",
  "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
  "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
  "candidate_answer": "R2F 面向大语言模型遗忘，从 LoRA 重建全模型梯度方向，并可在代理模型上训练解码器后迁移到目标模型，无需全量重训或访问内部参数；VKCR 面向多模态推理模型的跨模态关联遗忘，先定位到紧凑的关联条件参数子空间，再降低目标支持并通过反事实重绑定引导非敏感替代，同时保留许可上下文中的知识。前者依据梯度重建与迁移，后者依据关联参数定位与输出行为反事实重绑定。"
 },
 {
  "jid": "J076",
  "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
  "candidate_answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，用于同时建模高能量和低能量但信息量大的频率信号，提高预训练数据利用；spectral predictability Ω是简单的信号处理指标，用于快速评估和分层模型表现并辅助模型选择，而非分解或增强预测信号。"
 },
 {
  "jid": "J077",
  "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
  "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
  "candidate_answer": "LoRA 以低秩适配矩阵进行微调，QLoRA 进一步结合低比特量化；Super 则基于校准得到的激活加权幅度分数固定一个小规模稀疏可训练支撑，属于稀疏 PEFT，Supra 在匹配可训练参数预算下将这种稀疏更新与 LoRA 结合为混合适配器。"
 },
 {
  "jid": "J078",
  "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
  "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
  "candidate_answer": "Seed-Prover 面向深度与广度推理设计三种测试时推理策略，并让引理式整体证明模型依据 Lean 反馈、已证引理和自我总结迭代修正证明。EconProver 更侧重降低测试时成本：用动态 Chain-of-Thought 切换减少不必要 token 消耗，并用带可训练前缀的多样化并行扩展强化学习在限定采样次数下提高通过率。简言之，前者强调证明深度/广度的搜索与精化，后者强调省 token、省采样次数的经济性扩展。"
 },
 {
  "jid": "J079",
  "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
  "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
  "candidate_answer": "无材料回答：Seed-Prover偏重验证器引导的多轮证明搜索与迭代修正，包括子目标分解、候选证明筛选和回溯；EconProver更强调成本/预算约束下的选择性搜索与提前停止，以减少无效推理。具体测试时策略细节不足以完全确认。"
 },
 {
  "jid": "J080",
  "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
  "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
  "candidate_answer": "PerMU 通过模拟对抗性遗忘样本，针对 logit 分布中与事实相关的 token 及所有答案相关 token 的概率进行扰动和抑制，以遗忘隐式关联知识；给定材料未提供 UUE 的修改目标，无法确认其与 PerMU 的具体差异。"
 },
 {
  "jid": "J081",
  "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
  "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
  "candidate_answer": "SMoE-VAE 的无监督路由不依赖真实标签，由无监督训练和重构目标学习专家分配，与按真实标签引导的监督基线相对；RoMA 仅微调路由器，使每个样本的路由权重接近其在任务嵌入空间中“成功邻居”（其路由能导致正确答案）的路由权重，从而对齐路由权重流形与任务嵌入流形。前者不以标签作为路由依据，后者依赖任务嵌入及成功样本的路由信息。"
 },
 {
  "jid": "J082",
  "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
  "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
  "candidate_answer": "无材料回答：R2F倾向通过低秩/参数化重写或投影，把遗忘更新限制在参数高效子空间并定向擦除；VKCR更偏向在知识表示/值空间做对比校准与约束，使遗忘知识与保留知识分离。具体更新式因材料缺失不能确认。"
 },
 {
  "jid": "J083",
  "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
  "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
  "candidate_answer": "训练无关不确定性引导是一种提升MLLM任务表现的方法：以响应不确定性对候选视觉输入评分，使模型主动聚焦最有信息量的数据，并用于视觉搜索、长视频理解和时序定位；REVEAL则是一个诊断性压力测试基准，用受控探针量化视频语言模型何时以及为何未充分利用视觉证据。关键差异是前者为无需训练的性能引导方法，后者为诊断评估基准。"
 },
 {
  "jid": "J084",
  "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
  "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
  "candidate_answer": "DSVD 的核心是在解码过程中进行实时幻觉检测与纠错：通过并行自验证持续评估生成质量，并用动态回滚机制针对出错部分恢复。HaluNet 则从一次生成的内部信号联合建模 token 似然、预测熵和隐藏状态，形成答案级幻觉风险分数，并用 LLM-as-a-Judge 标签作为弱监督；它侧重风险估计与排序，材料未表明其具备回滚纠错机制。"
 }
]
