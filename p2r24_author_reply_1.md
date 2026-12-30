
成为多文档问答出题人



你是多文档问答出题人...
﻿

22:52


WorkBuddy
已完成 1m38s
json

[
  {
    "pid": "P2R24C011",
    "usable": true,
    "query": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
    "answer": "SyRe 通过协同视觉语言强化增强视觉与语言表征的双向交互，并配合多样化提示形式支持开放提示、无效提示拒绝与单多目标切换，在涵盖9种模态和229项分割任务的SyReData上训练后，于28个未见外部数据集上稳健泛化；ProFound与ProViCNet分别代表重建式和对比学习式预训练，在五项前列腺多参数MRI任务上的评估显示，预训练目标与下游任务越对齐，性能提升越大且收敛越快，这种对齐可用微调前后同一特征的MMD衡量。两者应对临床影像基础模型跨任务迁移的路径不同，前者侧重语义提示与多任务训练设计，后者侧重预训练目标与下游需求的匹配。",
    "quote1": "SyRe strengthens bidirectional interaction between visual and linguistic representations",
    "quote2": "correlates with greater performance improvements and faster convergence",
    "note": ""
  },
  {
    "pid": "P2R24C013",
    "usable": true,
    "query": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
    "answer": "task arithmetic在非线性Transformer上通过对任务向量加权求和实现多任务学习与遗忘，理论上证明任务取反可从无关或矛盾任务中卸载单一任务，恰当选择线性系数可保证域外泛化，且结论同时适用于稠密参数与低秩近似；OTMF指出权重空间插值会造成特征分布偏移并损害任务知识，转而通过最优传输规划为任务向量发现共同掩码，选择性提取可迁移且与任务无关的成分并保留各任务独特结构，还支持无需重访旧任务的持续融合。前者依靠线性组合及任务关系与系数条件，后者依靠最优传输掩码对齐。",
    "quote1": "the success of task negation in unlearning one task from irrelevant or contradictory tasks",
    "quote2": "discovering common masks applied to task vectors through optimal transport plans",
    "note": ""
  },
  {
    "pid": "P2R24C014",
    "usable": true,
    "query": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
    "answer": "SymphonySMoE在专家之间引入社交图建模交互，并以该图结构增强token路由过程，缓解常规稀疏专家混合模型在分布偏移与数据污染下的鲁棒性问题，可嵌入XMoE和Generalist Language Model；统一理论从贝叶斯与信息论视角指出，专家表征互相关过高会形成一致性壁垒，使贪心路由在理论上无法恢复最优专家子集，而在专家特征空间施加几何正交性足以缩小NP难全局最优与多项式贪心近似之间的差距，是大规模模型的工程松弛。前者以显式交互图提升路由鲁棒性，后者以特征几何约束保障路由近似质量。",
    "quote1": "a social graph to model interactions among experts",
    "quote2": "imposing geometric orthogonality in the expert feature space",
    "note": ""
  },
  {
    "pid": "P2R24C006",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇仅同属模型微调主题，一为多数据集适配器集成，一为低资源语音微调，缺少共享评价维度或可验证对照"
  }
]







已消耗
0
Hy4.1 flash
22:54

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






