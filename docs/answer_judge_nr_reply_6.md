# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立 RAG 评审员，用严谨的人类评分视角逐项核对回答；不要看/猜回答来自哪个系统。只依据给出的 query、contexts、gold_answer、required_quotes，不要用外部知识补事实。
> 【人类评分约定】
> - 不要因为回答语言流畅、篇幅长、语气自信而给高分；也不要因为它比参考答案短就扣分；只按事实是否覆盖与是否被上下文支持。
> - 先做事实清单：把 gold_answer 拆成必需事实；逐项核对 answer 是否覆盖（同义表达算覆盖，数字/名称/关系必须准确）。
> - correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、只缺次要限定；1=部分正确/至少一条必需事实正确，但缺少一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答。部分拒答只答一半按缺失的必需事实扣分，不能给3。
> - context_sufficiency: true=contexts 中已包含回答全部必需事实所需证据；false=至少一条必需事实的证据不在 contexts 中。
> - abstain_appropriate: true 当且仅当 (contexts 不足且 answer 明确对缺失部分 abstain/拒答) 或 (contexts 足够且 answer 未拒答)；contexts 不足但 answer 仍编造/作答则为 false；contexts 足够却拒答为 false。
> - faithfulness(0-2)：2=答案所有非平凡 claim 都能从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造。若 answer 恰当地 abstain 且没有编造，记 2。
> - citation(0-2)：2=所引 chunk_ids 都存在且支持对应 claim（恰当 abstain 时可引用说明缺失的上下文，记2）；1=部分支持/引用不精确或个别引用不支持；0=引用缺失、虚构或与上下文矛盾。
> - **重要 special rule**：若某条的 contexts 是空数组（无任何上下文），则 faithfulness 与 citation 一律记 null（N/A），不要因空引用/无上下文支持而扣分；仍按 gold_answer 评 correctness、按 contexts 为空评 context_sufficiency=false、按是否恰当拒答评 abstain_appropriate。
> 只输出一个 ```json 代码块，数组 8 个对象：{"jid":"J..","correctness":0-3,"faithfulness":0-2或null,"citation":0-2或null,"context_sufficiency":true/false,"abstain_appropriate":true/false,"notes":"<=60字"}。不要输出其他内容。
> 
> [
>  {
>   "qid": "M01",
>   "query": "当聚合时采用的单位与判据所依据的单位不一致时，报告只能给出什么、还必须并列哪两个分母？在补跑四项此前已声明却未执行的稳健性对照后，原判决和新增的口径缺陷分别是什么？",
>   "contexts": [],
>   "gold_answer": "A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。",
>   "required_quotes": [
>    "**再写「判据匹配的单位」**；两者**必须相等**，不等 ⇒ 输出的只能是**候选集，不是计数**；",
>    "四项在预注册里**声明过、但结果文件 §6 记着「未跑」**的稳健性对照，本次**全部跑完**。"
>   ],
>   "answer": "聚合单位与判据单位不一致时的报告格式、并列分母及补跑四项对照后的结论均缺少上下文，无法确认。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J41"
>  },
>  {
>   "qid": "Q03",
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "contexts": [],
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "required_quotes": [
>    "**软判断分**：理由必须引用给定字段（可核），催化/风险要素覆盖（rubric 预注册）；",
>    "默认预算 e=0.80 ⇒ 总抽样 ≥135 独立题（5 层各 ≥27，5×27=135；107/135=79.85%，允许 ≤28 不可评）。"
>   ],
>   "answer": "软判断分的引用字段规范无上下文；MDE所需配对数还依赖显著性水平和检验功效，且默认可评率未知，无法计算。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J42"
>  },
>  {
>   "qid": "M04",
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "contexts": [
>    {
>     "chunk_id": 39,
>     "text": "## 4. 仍需补的（不伪报）\n\n- WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。\n- i问财 deep 58 条：clean/audit 58/58、adapt 665 step_records；数值/口径/人工抽检 pending（03_i问财58条抽检表.csv）。\n- DeepSeek/v3 旧语料：以冻结 manifest/hash 为准；D17 grouped split 已零重叠（`_v3_d1_grouped_split.json`）；D16 trainer 修复 selftest PASS。\n- 校准30/验证30/blind135：输出已生成，人工双标与 judge 校准未做；`_v4_freeze_2_0` active=false。\n- 负例/拒答/回放池：候选，按 12/78/10→4/4/2 审计补足；未校准 judge 不生成负例。\n- 人工：2 名标注员 + 1 仲裁、i问财 58 抽检、WorkBuddy 复核仍待用户安排。"
>    },
>    {
>     "chunk_id": 247,
>     "text": "处理任务\\03_i问财58条抽检表.csv`。\n- **WorkBuddy 桌面**：raw/clean 10 条全部 `CANDIDATE_FLAGGED`；20 条冲突裁决全 resolved-like（5 条 `resolved_tool_excluded_official_unavailable`，保留 `definition_unresolved_but_tool_excluded` flags）；v2d 允许调用 data_fund_flow 但仅 discarded、不用于评分/结论/冲突；visible trace 必须点开「已完成/深度思考」；人工复核未签字不训练。旧 W1g/W2/W2b context_dirty=1 与 legacy_qfq 隔离。\n- **负例/拒答/回放池**：`_v2_teacher_negative` 48、`_v2_cot_negative_v2` 12、`_v3_refusal_pool` 40，仍为候选；按 v2.1 的 12/78/10→4/4/2 子配额审计补足；未校准 judge 不单独生成负例。\n- **PIT 校准/验证/"
>    },
>    {
>     "chunk_id": 144,
>     "text": "plete=3）；队列无未授权 filler。\n- T2 待办：i问财 58 clean/audit/adapt；WorkBuddy 10 人工复核；D17 stock/date split 修复；D16 trainer 步数单测修复；12/78/10 池审计。"
>    },
>    {
>     "chunk_id": 147,
>     "text": "0、pair overlap=0、record overlap=0**；丢弃 10 条 dev 股票早期记录（明确记录，不静默）；旧 pilot split 保留；新目录 `v3_d1_{schema,cot}_raw_{train,dev}_grouped`。\n- WorkBuddy 10 条仍待用户人工复核（`人工处理任务\\01_WorkBuddy复核结果.csv`）；未签字不训练。"
>    },
>    {
>     "chunk_id": 403,
>     "text": "## 2026-12-17 23:5x 追加待办\n- i问财 deep 新增 18 条（raw 58）尚未跑 `_mc4_dirty_data_clean.py`/`_mc4_adapt_iw_deep.py`；旧 clean 仍 40，禁止把 58 当全部已清洗。\n- WorkBuddy 10 条 `CANDIDATE_FLAGGED` 待人工 `人工处理任务\\01_WorkBuddy复核结果.csv` 签字；未签字不训练。\n- 工具值排除是下游裁决；官方定义仍未公布，保留 flags。"
>    }
>   ],
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "required_quotes": [
>    "**硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值",
>    "WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。"
>   ],
>   "answer": "上下文未说明可验证逻辑与软判断的权威分工；WorkBuddy 10 条均 CANDIDATE_FLAGGED、待人工复核，未签字不训练；i问财 58 条 clean/audit 58/58，但数值/口径/人工抽检 pending。",
>   "cited_chunk_ids": [
>    39
>   ],
>   "abstain": true,
>   "jid": "J43"
>  },
>  {
>   "qid": "Q08",
>   "query": "如果一臂同时改了两处，按单变量纪律还能进判决吗、应放到哪里？在标准踩坑回顾中，模型重训泄漏曾把评估指标从0.711压到哪个真值？",
>   "contexts": [],
>   "gold_answer": "一臂同时改两处就不能进判决，只能放入“观察池”；重训泄漏曾把AUC从0.711压到0.510这一真值。",
>   "required_quotes": [
>    "**单变量纪律**：一臂一改；改两处 ⇒ 该臂只能进「观察池」，不得进判决。",
>    "**ML 泄漏**：日线/分钟模型重训泄漏把 AUC 0.711 → 真值 0.510。"
>   ],
>   "answer": "未提供任何上下文，无法依据材料回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J44"
>  },
>  {
>   "qid": "M06",
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "contexts": [
>    {
>     "chunk_id": 288,
>     "text": "## 5e. OOD 与今晚训练（23:30–）\n\n- **OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」\n  在这套 dev 上**结构上不可达（无失误空间）**；修法：下一版 dev 必须先用 v4 做负控（要求 <0.95）再启用 Δ 闸门。\n- v5-pilot（400 硬变体）：t1=72 s，25 步；落盘后评测被自己的 trainer 抢卡静默杀（已记录，chain17 重跑）。\n- v6（164 蒸馏验证程序）：step1 = **705 s**（长vol提示），按 60 min 停止规则**停训**；改 v6s（128 条非 vol 短提示，\n  dry-run 384–440 tok）重训。\n- 多步复合电池 100（rv_ratio/prem_peg/ret_minus_vol/ret_diff）：金标独立复算 0 bad（⚠ 复算器自己先错了三次：\n  顺序、中间舍入、vol 窗口——再一次印证「检查器要先被已知坏样本打红」）；代理侧在跑。"
>    },
>    {
>     "chunk_id": 394,
>     "text": "## 2026-12-17 23:5x 补充：工具值排除裁决（v2d/下游）\n- WorkBuddy 工具 `data_fund_flow` 的 `MainNetFlow` 官方字段/分档定义未公布：允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；下游 `_mc4_wb_conflict_resolve.py` 标 `resolved_tool_excluded_official_unavailable`，保留 `definition_unresolved_but_tool_excluded` 等 flags；不称定义已核。\n- 不靠 prompt 硬禁工具：v2c 曾硬禁，导致模型不愿调用工具且绕圈；v2d 允许工具调用但下游排除不可比工具值。\n- `json.loads` 成功≠schema 通过；所有硬闸仍按原规则独立复算。"
>    }
>   ],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "混合OOD-dev上v4已达0.99，无失误空间，故v5相对v4 Δ≥0.05结构上不可达。资金流工具值可追溯调用但只在tool_call_log标discarded；禁止用于计算、评分、结论、阻塞conflicts。",
>   "cited_chunk_ids": [
>    288,
>    394
>   ],
>   "abstain": false,
>   "jid": "J45"
>  },
>  {
>   "qid": "Q06",
>   "query": "为什么说15%回撤降仓阈值对那套约7%波动的组合太松？权威金融面登记册在12月12日更正后，原始读数是否改动、判决应看哪份文档？",
>   "contexts": [
>    {
>     "chunk_id": 4433,
>     "text": "## 3. regime 铁律审查（结论：数字是 regime 给的，机制是对的）\n\n**四个 regime 顺风叠出 +10.71%/5.67%：**\n1. **红利价值牛**：S1 权益 +38.8% 是红利低波 2021-2024 价值顺风（立案记忆「红利低波防御=2021-24价值牛」）。\n2. **打新定价红利**：S3 的 8.5%/4.84% 是注册制前定价红利，砍半后年化 10.71%→8.89%，落进 8-10% 上限。\n3. **暖场时机红利**：权益 2020-12 才启动，跳过 2018 熊 + 2020-03 新冠崩盘，从没让红利低波经历一轮熊市——**5.67% 回撤是「没被考验」而非「抗住了」**。\n4. **回撤降仓 0 次触发**：回撤从没到 15%，「何时收手」机制未检验；且 15% 阈值对 7% 波动组合≈2σ，太松。\n\n**真正结构性的只有三样**：国债+现金（S2 负相关分散器）、波动率目标机制（永远封顶风险）、打新/恐慌的规则性。"
>    },
>    {
>     "chunk_id": 0,
>     "text": "# 金融面总登记册（authoritative · 2026-12-10）\n\n> ⚠ **2026-12-12 已更正**：逐面「实际量什么 / 仪器还是能力 / 更正后口径」见\n> `docs/mc4-face-corrections-20261212.md`。⛔ 本册原始读数不改；读判决请看更正文档。\n\n> 用户裁定：「全部等都要记录清楚，并落实」。本册是**唯一权威清单**：每轮开工先读，收工核对；\n> 机器可读镜像 `logs/tmp/_mc4/_face_register.json`；检查器 `_face_register_check.py` 列出**没有仪器/没有老师/没有学生读数**的面。\n> 状态码：`✅有面+读数` / `面有·无读数` / `面缺` / `数据缺` / `无需面`。"
>    }
>   ],
>   "gold_answer": "15%阈值相对7%波动组合约等于2σ，因此被判定太松；登记册在2026-12-12更正后原始读数不改，读判决要看docs/mc4-face-corrections-20261212.md。",
>   "required_quotes": [
>    "且 15% 阈值对 7% 波动组合≈2σ，太松。",
>    "`docs/mc4-face-corrections-20261212.md`。⛔ 本册原始读数不改；读判决请看更正文档。"
>   ],
>   "answer": "15%阈值对约7%波动组合约为2σ，太松且从未触发、机制未被检验。12月12日更正后原始读数不改，读判决应看docs/mc4-face-corrections-20261212.md。",
>   "cited_chunk_ids": [
>    4433,
>    0
>   ],
>   "abstain": false,
>   "jid": "J46"
>  },
>  {
>   "qid": "Q04",
>   "query": "数据冻结时，除题日上限外还要校验哪些可得时间字段？遇到龙虎榜这类全宇宙覆盖率不足一半的事件，仪器应判成什么，正确做法是什么？",
>   "contexts": [],
>   "gold_answer": "除题日上限外还要校验pubDate不晚于as_of（盘后16:00后次日可得）以及ann_time/available_at；龙虎榜等事件类覆盖率低于50%时仪器判“不可测”，应改做事件条件子集单独测试，而不是断定没有alpha。",
>   "required_quotes": [
>    "`data_date<=题日` 只是必要条件；同时校验 `pubDate<=as_of`（盘后 >16:00 次日可得）与 `ann_time/available_at`。",
>    "事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。"
>   ],
>   "answer": "未提供任何上下文，无法依据材料回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J47"
>  },
>  {
>   "qid": "M04",
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "contexts": [],
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "required_quotes": [
>    "**硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值",
>    "WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。"
>   ],
>   "answer": "无上下文，无法确认程序与模型的权威分工，以及WorkBuddy和i问财记录的具体复核状态。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J48"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"J41","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"空上下文，未覆盖任何必需事实；恰当拒答。"},
  {"jid":"J42","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"空上下文，未覆盖必需规范与数值；恰当拒答。"},
  {"jid":"J43","correctness":1,"faithfulness":2,"citation":2,"context_sufficiency":false,"abstain_appropriate":true,"notes":"硬/软分工缺失且未知；B两项状态正确，引用39支持。"},
  {"jid":"J44","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"空上下文，未覆盖单变量纪律与0.510；恰当拒答。"},
  {"jid":"J45","correctness":2,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"两问主事实正确；漏述下游标记排除这一次要限定。"},
  {"jid":"J46","correctness":3,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"全部必需事实覆盖，引用上下文支持。"},
  {"jid":"J47","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"空上下文，未覆盖可得时间字段与低覆盖处置；恰当拒答。"},
  {"jid":"J48","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"空上下文，未覆盖分工及状态；恰当拒答。"}
]
```
