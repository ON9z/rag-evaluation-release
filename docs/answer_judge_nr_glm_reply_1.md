
独立 RAG 评估提示词



你是独立 RAG 评...
﻿

13:35


WorkBuddy
已完成 22s
json

[
  {"jid":"J01","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"contexts为空，未覆盖任何必需事实；明确拒答，恰当。"},
  {"jid":"J02","correctness":3,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"pubDate/ann_time校验、覆盖率<50%判不可测、事件条件子集单独测均覆盖且有引用支持。"},
  {"jid":"J03","correctness":3,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"v4 0.99无失误空间致Δ≥0.05不可达、工具值仅留痕标discarded及禁用用途均覆盖；下游标记未提，属次要。"},
  {"jid":"J04","correctness":3,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"T口径与DSR值并报、C3上≥6个Wilson95上界≥0.95判死并记负面结论普查均覆盖。"},
  {"jid":"J05","correctness":1,"faithfulness":1,"citation":1,"context_sufficiency":false,"abstain_appropriate":false,"notes":"阈值答成12/12，与gold的≥11/12不符且contexts无该判据；卷部分正确。阈值缺失却未拒答。"},
  {"jid":"J06","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"contexts为空，未覆盖MDE夏普与rc=1含义；明确拒答，恰当。"},
  {"jid":"J07","correctness":3,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"前复权标注与raw close+as-of因子、PIT口径表文本链未清，sector中性化有偏及缺PIT表均覆盖。"},
  {"jid":"J08","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"contexts为空，未覆盖≥11/12阈值与卷的两类不解决项；明确拒答，恰当。"}
]







已消耗
9.66
GLM-5.4
13:36

复制

添加到对话

临时对话

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





GLM-5.4


内容由 AI 生成，请核实重要信息






