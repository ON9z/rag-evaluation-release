# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
> 规则：
> 1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
> 2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
> 3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
> 4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"id":"P2R24C003","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待翻译条目：
> [
>  {
>   "id": "P2R27C001",
>   "text": "基于谱聚类的客户端选择方法与FedDAPL在应对联邦学习客户端数据异质性和站点域偏移上的核心机制有何不同？"
>  },
>  {
>   "id": "P2R27C003",
>   "text": "ACI与APPDRE实现高维因果推断的核心策略有何不同？"
>  },
>  {
>   "id": "P2R27C004",
>   "text": "FUSED与Ssiuu在参数更新方式上有何不同？"
>  },
>  {
>   "id": "P2R27C005",
>   "text": "在持续学习中，CONEC-LoRA与RETROFIT分别通过什么方式协调知识迁移与遗忘控制？"
>  },
>  {
>   "id": "P2R27C007",
>   "text": "WISE与PTE在遗忘任务中所要达成的目标状态有何不同？"
>  },
>  {
>   "id": "P2R27C009",
>   "text": "用于IoT僵尸网络检测的轻量联邦学习方案与FIRMA在联邦聚合的隐私保护机制上有何不同？"
>  },
>  {
>   "id": "P2R27C012",
>   "text": "MoE-Spec与基于验证成本模型选择推测树形状的方法在控制MoE推测解码的验证开销时有何不同？"
>  },
>  {
>   "id": "P2R27C014",
>   "text": "Disentangled360 与 360-GeoGS 对 360 度场景质量的关注重点有何不同？"
>  },
>  {
>   "id": "P2R27C016",
>   "text": "TreeFlash与AdaTree在提升树状推测解码效率时分别采用了什么机制？"
>  },
>  {
>   "id": "P2R27C018",
>   "text": "MACF与CollabSim围绕LLM多智能体协作的核心设计有何不同？"
>  },
>  {
>   "id": "P2R27C019",
>   "text": "MIRAGE 与 VersaMammo 在评测任务覆盖范围上有何不同？"
>  },
>  {
>   "id": "P2R27C020",
>   "text": "MINGLE和NUFILT在持续模型合并中利用零空间机制平衡旧任务与新任务时有何不同？"
>  }
> ]

---

## 顾问答复

[
  {
    "id": "P2R27C001",
    "text_en": "How does the core mechanism of the spectral clustering-based client selection method differ from that of FedDAPL in addressing client data heterogeneity and site domain shift in federated learning?"
  },
  {
    "id": "P2R27C003",
    "text_en": "How do the core strategies of ACI and APPDRE for achieving high-dimensional causal inference differ?"
  },
  {
    "id": "P2R27C004",
    "text_en": "How do FUSED and Ssiuu differ in their parameter update methods?"
  },
  {
    "id": "P2R27C005",
    "text_en": "In continual learning, through what means do CONEC-LoRA and RETROFIT respectively coordinate knowledge transfer and forgetting control?"
  },
  {
    "id": "P2R27C007",
    "text_en": "How do the target states that WISE and PTE aim to achieve in forgetting tasks differ?"
  },
  {
    "id": "P2R27C009",
    "text_en": "How does the lightweight federated learning scheme for IoT botnet detection differ from FIRMA in the privacy protection mechanism of federated aggregation?"
  },
  {
    "id": "P2R27C012",
    "text_en": "How do MoE-Spec and the method of selecting speculative tree shapes based on a verification cost model differ in controlling the verification overhead of MoE speculative decoding?"
  },
  {
    "id": "P2R27C014",
    "text_en": "How do Disentangled360 and 360-GeoGS differ in their focus regarding 360-degree scene quality?"
  },
  {
    "id": "P2R27C016",
    "text_en": "What mechanisms do TreeFlash and AdaTree respectively adopt to improve the efficiency of tree-based speculative decoding?"
  },
  {
    "id": "P2R27C018",
    "text_en": "How do the core designs of MACF and CollabSim around LLM multi-agent collaboration differ?"
  },
  {
    "id": "P2R27C019",
    "text_en": "How do MIRAGE and VersaMammo differ in the coverage of evaluation tasks?"
  },
  {
    "id": "P2R27C020",
    "text_en": "How do MINGLE and NUFILT differ in using null-space mechanisms to balance old and new tasks in continual model merging?"
  }
]
