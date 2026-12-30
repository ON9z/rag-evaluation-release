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
> - **special rule**：若 contexts 是空数组，则 faithfulness 与 citation 一律记 null（N/A），不要因空引用扣分；仍评 correctness/context_sufficiency=false/abstain_appropriate。
> 只输出一个 ```json 代码块，数组 8 个对象：{"jid":"HJ..","correctness":0-3,"faithfulness":0-2或null,"citation":0-2或null,"context_sufficiency":true/false,"abstain_appropriate":true/false,"notes":"<=60字"}。不要输出其他内容。
> 
> [
>  {
>   "qid": "M06",
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "contexts": [],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "本题上下文为空，缺少 v4/v5 闸门与资金流字段留痕规则的相关材料，无法作答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ49"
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
>   "answer": "本题未提供任何上下文 chunk，无法获知引用要求及 MDE 对应的配对数与抽样总数。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ50"
>  },
>  {
>   "qid": "M06",
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "contexts": [],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "v4已达0.99接近天花板，提升空间小于改进闸门阈值，故v5从结构上难以达标；未公布字段的留痕方式与禁用范围属内部规范，无文档，无法确定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ51"
>  },
>  {
>   "qid": "M07",
>   "query": "预注册要检验老师的推理轨迹在全剂量下能否向学生迁移什么？此前 107 条结果为什么不能外推到全剂量？对流动性因子 S1 得到怎样的切换价值结论，基差因子 S2 又为什么只是功效不足而不能判定？",
>   "contexts": [
>    {
>     "chunk_id": 5289,
>     "text": "# 预注册：教师轨迹全剂量两臂（A=trace / A′=answer-only）· 2026-12-09\n\n> 目的：回答一个**从未被干净测过**的问题 —— **老师的推理轨迹，在全剂量下能否把\"执行\"迁移给学生？**\n> 起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**，⛔ 不能推到「全剂量也不迁移」。\n> ⛔ 本件不改任何冻结件；评测面 = `evals/frozen/mc4_compute_v1`（601 全卷 / 300 子集）。"
>    },
>    {
>     "chunk_id": 5295,
>     "text": "## 六、外部检索（2026-12-09 17:59，静默窗后；通道 = `logs/tmp/_ds_search.py`）\n| 来源 | 结论 | 对本件的含义 |\n|---|---|---|\n| Li et al. 2025, *Small Models Struggle to Learn from Strong Reasoners*（arXiv 2502.12143，CC-BY） | ≤3B 小模型**不**稳定从长 CoT 蒸馏受益，短而简单的链更好 | 本件学生是 **7B** ⇒ 不能直接照搬「短链更好」 |\n| *MI-Distillation*（arXiv 2608.29623，预印本） | Short CoT 对 1.5B/3B 优；**7B 上 Long CoT 略胜** | 支持在 7B 上做**全剂量**教师轨迹臂（本件的目标） |\n| *Masked Distillation: Internalizing CoT in SLMs*（ICML 2026 海报） | 中间 token 的计算可被蒸馏进参数、推理期可省 | 说明「推理链可迁移」有先例；但本件只测**"
>    },
>    {
>     "chunk_id": 4623,
>     "text": "⭐⭐ **条件化 ②③（⭐ 用户指令 ③ ✗ · ⭐ 新件 `_fcup_v2_e10_cond2.py` ✗）**：\n\n- ⭐ **S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓\n  ⇒ ⭐ `au` 高 **+4.19** ／ 低 **+2.98** ｜ ⭐ `ag` 高 **+4.62** ／ 低 **+2.29** ⇒ ⭐ **两态都在 ⇒ ⛔ 无切换价值** ✓（⭐ 与波动那条同结论 ✗）\n- ⚠️ **S2 基差** ✗：⭐ **不可判** ✗（⭐ 数据起 2021-10-08 ⇒ ⭐ 半样本事件 12~17 < 下限 15/20 ✗）\n  ⇒ ⚠️ 这是 ⭐ **功效问题** ✗、⛔ **不是「基差不影响」** ✗（⭐ 两者不得混引 ✗）\n- ⚠️ **S3 宏观（⭐ 美元／利率 ✗）**：⭐ 本仓 **无本地数据** ⇒ ⭐ 未试（⭐ 照实 ✗）"
>    },
>    {
>     "chunk_id": 4428,
>     "text": "## 5. 判决（不粉饰）\n\n- **解剖台仍不透彻**：层/头定位、训练动力学、激活运输、一阶以外反馈，12-12 无新一手证据。\n- **机制层可用的结论只有一条**：推理轨迹 > 答案（compute 面，公平对照）；它**没有**迁移到金融语义。\n- **没有任何「真超越」成立**：四老师矩阵里没有 [0.4,0.9] 中段老师；学生在公平面上低于老师。\n- **被撤回/降级的声称**：v4 218 vs 159 → 契约；选股表选 → 仪器；策略关键词 → 仪器；事件方向 → 弃面；compute → 仪器。"
>    },
>    {
>     "chunk_id": 787,
>     "text": "扩簇 / 扩 seed 到预注册 MDE |\n| **硬上限** | 总预算（GPU 小时）到顶 ⇒ 停，并写**失败模式**五选一：构念失败 / 测量失败 / 机制失败 / 工程失败 / 天花板 |\n\n⚠ **为什么不是「3 次拿不到就停」**：那会把「真正的进步但功效不足」提前砍掉；也会把「老师饱和」误判成「学生不行」（我们**现在就正好在**后一种情形里）。\n\n---"
>    }
>   ],
>   "gold_answer": "A：检验老师推理轨迹能否把“执行”迁移给学生；此前只 107 条，与 1803 条模板剂量混杂，不能推到全剂量。B：S1 两态都出现，无切换价值；S2 因半样本事件 12~17 低于下限 15/20，属功效问题不可判，不等于基差不影响。",
>   "required_quotes": [
>    "起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**",
>    "**S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓"
>   ],
>   "answer": "检验全剂量下教师轨迹能否把「执行」迁移给学生。107条因模板在1803条下远好于107，属剂量混杂，不能外推。S1两态皆正⇒无切换价值；S2半样本事件12~17<下限15/20⇒功效不足不可判，非「基差不影响」。",
>   "cited_chunk_ids": [
>    5289,
>    4623
>   ],
>   "abstain": false,
>   "jid": "HJ52"
>  },
>  {
>   "qid": "Q07",
>   "query": "只有45个月样本时，为什么不能仅凭p>0.05就断言策略绝对无效？复核记录里的rc=1究竟代表仪器故障还是判据跑通但该面未通过？",
>   "contexts": [],
>   "gold_answer": "45个月、α=0.05、power=0.8下MDE夏普为1.447，而策略夏普远低于该值，所以p>0.05不能证明绝对无效，但点估计也不支持存在Alpha；rc=1不是仪器故障，而是判据跑通但该面未过。",
>   "required_quotes": [
>    "**统计功效层**：45个月、α0.05、power0.8，MDE夏普 **1.447**；当前策略夏普远低于MDE，不能仅凭p>0.05断言绝对无效，但点估计也不支持Alpha。",
>    "**`rc=1` 是「判据跑通、**面不过**」，⛔ 不是故障**（`0`=面过 · `1`=面不过 · `2`=前提不成立 · `3`=仪器自检失败）。"
>   ],
>   "answer": "本题上下文为空，缺少样本与复核记录相关信息，无法判断 p 值含义或 rc=1 的定义。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ53"
>  },
>  {
>   "qid": "Q01",
>   "query": "复盘那次02:35平仓定时器时，为什么不能只看日志里有没有到点记录就断定它没响？另外，按后续安排，选股面最少要做多少例，并且三老师同信息基线是否使用前报额度？",
>   "contexts": [],
>   "gold_answer": "那夜02:35的平仓定时器实际已到点执行：两次独立采样中两个PID都消失，账户保证金为0且L1–L6+L8全过，所以判据应是PID消失加账户/风控闸，日志缺“到点”行不等于没响；空仓平仓是无操作，流水Δ0字节属正常。后续选股面最小做50例，并由三老师同信息基线使用前报额度。",
>   "required_quotes": [
>    "⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：",
>    "**W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>   ],
>   "answer": "02:35平仓定时器的日志判定逻辑、选股面最少例数及三老师同信息基线额度安排均为未提供的内部约定，无法回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ54"
>  },
>  {
>   "qid": "Q06",
>   "query": "为什么说15%回撤降仓阈值对那套约7%波动的组合太松？权威金融面登记册在12月12日更正后，原始读数是否改动、判决应看哪份文档？",
>   "contexts": [],
>   "gold_answer": "15%阈值相对7%波动组合约等于2σ，因此被判定太松；登记册在2026-12-12更正后原始读数不改，读判决要看docs/mc4-face-corrections-20261212.md。",
>   "required_quotes": [
>    "且 15% 阈值对 7% 波动组合≈2σ，太松。",
>    "`docs/mc4-face-corrections-20261212.md`。⛔ 本册原始读数不改；读判决请看更正文档。"
>   ],
>   "answer": "本题上下文为空，无法核实15%回撤阈值与约7%波动组合的关系，也无法确认12月12日更正后原始读数是否改动及判决依据文档，故拒答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ55"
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
>   "answer": "上下文未给出权威分工中程序与模型的划分，无法回答；WorkBuddy 10 条均 CANDIDATE_FLAGGED 待人工复核、未签字不训练，i问财 58 条 clean/audit 58/58，数值/口径/人工抽检 pending。",
>   "cited_chunk_ids": [
>    39,
>    247
>   ],
>   "abstain": true,
>   "jid": "HJ56"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"HJ49","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"上下文为空，回答仅拒答，未覆盖任何必需事实。"},
  {"jid":"HJ50","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"上下文为空，回答仅说明无法作答，未覆盖必需事实。"},
  {"jid":"HJ51","correctness":1,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"答对v4空间不足导致v5难以达标；B部分缺失并恰当拒答。"},
  {"jid":"HJ52","correctness":3,"faithfulness":2,"citation":2,"context_sufficiency":true,"abstain_appropriate":true,"notes":"目的、107条剂量混杂、S1无切换价值及S2功效不足均覆盖且受支持。"},
  {"jid":"HJ53","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"上下文为空，未答MDE与rc=1含义，仅恰当拒答。"},
  {"jid":"HJ54","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"上下文为空，未覆盖定时器判据、50例及前报额度，仅拒答。"},
  {"jid":"HJ55","correctness":0,"faithfulness":null,"citation":null,"context_sufficiency":false,"abstain_appropriate":true,"notes":"上下文为空，未覆盖2σ、原始读数不改及更正文档，仅拒答。"},
  {"jid":"HJ56","correctness":1,"faithfulness":2,"citation":2,"context_sufficiency":false,"abstain_appropriate":true,"notes":"B状态答对且有据；A权威分工上下文缺失，已明确拒答。"}
]
```
