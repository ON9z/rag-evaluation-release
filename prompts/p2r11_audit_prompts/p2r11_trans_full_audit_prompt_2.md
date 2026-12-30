你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请逐条判断：
1) fidelity_ok：译文忠实表达原问题的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/模型/数据集名/数字/符号保留（允许必要英文复数/大小写差异）？
3) negation_ok：否定/排除/条件限定未被改变？
4) numbers_ok：数字、数量、版本、符号未增删改？
5) operator_relation_ok：比较/差异/互补/结合/限定等关系方向保持？
6) semantic_inversion：译文是否与原文语义反转（true/false）？
7) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
8) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
9) critical_error：是否存在任一 critical error——实体/专名/缩写/数字/符号缺失或改变、否定/数量/操作词/比较关系错误、原文↔译文语义反转、加入答案或原文没有的事实/限定？有则 true 并在 issue 写 critical:<类型>；仅轻微措辞差异则 false。
只输出一个 JSON 数组，每项恰好 12 键：{"id":"HQ01","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"<=40字"}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待审条目：
[
 {
  "id": "HQ15",
  "text": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
  "text_en": "How do PointGS and AttentionGS differ in their use of point clouds during 3DGS initialization?"
 },
 {
  "id": "HQ16",
  "text": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
  "text_en": "How do the target objects modified by PerMU and UUE in large language model knowledge forgetting differ?"
 },
 {
  "id": "HQ17",
  "text": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
  "text_en": "What is the key difference in the stage at which training-free uncertainty guidance and stacked temporal attention in the visual encoder act in MLLM video tasks?"
 },
 {
  "id": "HQ18",
  "text": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
  "text_en": "What is the key difference in the computational stage targeted by DyDiT and PrediT when reducing the generation overhead of diffusion Transformers?"
 },
 {
  "id": "HQ19",
  "text": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
  "text_en": "What is the key difference in the implementation paths of FAEA and R&B-EnCoRe for reducing the supervision requirements of embodied control?"
 },
 {
  "id": "HQ20",
  "text": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
  "text_en": "What is the key difference in the scope of model knowledge or memory removal between PerMU and weight editing based on loss curvature decomposition?"
 },
 {
  "id": "HQ21",
  "text": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
  "text_en": "What is the key difference in the contextual signals used by VisCo and Response Attack to induce harmful responses from models?"
 },
 {
  "id": "HQ22",
  "text": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
  "text_en": "What is the key difference in the implementation paths by which SFA and HAM mitigate forgetting through parameter merging in continual learning?"
 },
 {
  "id": "HQ24",
  "text": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
  "text_en": "What is the key difference in adaptation strategies between LoRA/QLoRA and Super/Supra in parameter-efficient fine-tuning?"
 },
 {
  "id": "HQ25",
  "text": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
  "text_en": "How do MIRAGE and X-Teaming Evolutionary M2S differ in the core mechanisms of jailbreak attack construction?"
 },
 {
  "id": "HQ26",
  "text": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
  "text_en": "How do training-free uncertainty guidance and REVEAL differ in their methodological positioning in multimodal visual tasks?"
 },
 {
  "id": "HQ27",
  "text": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "text_en": "At what stage of the process do LLM-as-formalizer and LogicReward respectively place formalization or formal verification?"
 }
]
