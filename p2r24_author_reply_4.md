
多文档问答出题人角色设定



你是多文档问答出题人...
﻿

23:08


WorkBuddy
已完成 2m15s
json

[
  {
    "pid": "P2R24C015",
    "usable": true,
    "query": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
    "answer": "离线策略学习采用因果敏感性分析，推导半参数有效的价值函数紧界估计量，避开基于逆倾向加权结果的不稳定极小极大优化，并给出最优抗混杂策略；反事实保形预测则在目标人群仅测得部分混杂因素时，利用去偏机器学习构建预测区间，达到所需覆盖率且收敛更快。二者的有效性保证分别落在策略价值紧界与策略最优性、以及反事实结果的区间覆盖上。",
    "quote1": "derive a semi-parametrically efficient estimator for a sharp bound on the value function",
    "quote2": "the resulting prediction intervals achieve desired coverage rates with faster convergence",
    "note": ""
  },
  {
    "pid": "P2R24C008",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇仅宽泛同属因果推断主题，缺乏共同评价维度与可验证对照或互补关系"
  },
  {
    "pid": "P2R24C009",
    "usable": true,
    "query": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
    "answer": "3DINO-ViT把自监督学习方法适配到三维数据，在涵盖十多个器官约十万例扫描的多模态三维医学影像上预训练，从而支持跨模态、跨器官乃至分布外任务；Hybrid Tuning则冻结预训练视觉主干，嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声，在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型。两者分别以大规模三维自监督预训练与冻结主干下的轻量适配来应对影像差异。",
    "quote1": "We present 3DINO, a cutting-edge SSL method adapted to 3D datasets",
    "quote2": "HT freezes the visual backbone and integrates a specialized lightweight adapter",
    "note": ""
  },
  {
    "pid": "P2R24C010",
    "usable": true,
    "query": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
    "answer": "EMoE针对推理时增加激活专家数反而导致性能迅速退化的问题，通过同时训练专家在多种组合下协作并提升路由器选择质量，使单一模型可弹性调整激活专家数并将有效扩展范围提升至训练时k的2至3倍；MoSE则为每个专家引入可窄化的嵌套结构以支持可变宽度执行，结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡并以更少FLOPs改进Pareto前沿。二者分别调节激活专家的数量与单个专家的执行宽度。",
    "quote1": "EMoE significantly expands the effective scaling range to 2-3\\times the training-time k",
    "quote2": "each expert has a nested, slimmable structure that can be executed at variable widths",
    "note": ""
  }
]







已消耗
0
Hy4.1 flash
23:11

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






