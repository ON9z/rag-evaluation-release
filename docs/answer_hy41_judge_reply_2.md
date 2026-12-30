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
>   "qid": "Q01",
>   "query": "复盘那次02:35平仓定时器时，为什么不能只看日志里有没有到点记录就断定它没响？另外，按后续安排，选股面最少要做多少例，并且三老师同信息基线是否使用前报额度？",
>   "contexts": [
>    {
>     "chunk_id": 5448,
>     "text": "40 | ('**「日志没写」⛔ 与「任务没响」无关 —— 同一夜两种姿势的定时器，一个跑成了却在日志里【一行都没有】，另一个死了也不写；⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：`_fcup_w2dx_timer.py` 挂的 02:35 flatten（PID 11124 父 / 552 子，挂载于 10-15 00:10:29）**确实到点执行**（02:35:51 与 02:50:00 两次独立采样：两个 PID 均已消失；账户保证金 0.00、L1–L6+L8 全过），但 ⛔ **`_fcup_w2dx_timer.log` 里【没有】它的「到点」行**（该日志里 4 条「到点」全是 01:41 我自己测试留下的）、也**没有** `_fcup_w2dx_1016_0235*.out.log`；同时 `_fcup_trade_journal.jsonl` **Δ0 字节**（空仓 flatten 是 no-op ⇒ 无条目是**正确行为**）。⇒ 若拿「日志只有挂载」当证据，这一夜会被判成「兜底没响」——**而它响了**。"
>    },
>    {
>     "chunk_id": 346,
>     "text": "## 5. 在途与下一步\n- **B0（自动）**：chain40 走完 → `_ab_analyze.log` 四面 + 合取 McNemar → 台账 C27；A 胜 ⇒ 立刻跑全仪器回归矩阵（§B2）。\n- **W1 Day 2**：A1 的 CL C01–C13 逐条复算 + A2 460 条按核心关键词审（先审撤回/不成立/超越/饱和/安全/合规/选股/红旗/泄漏/污染）；FC 42 行补产物或降级；FR status 归一化。\n- **W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>    }
>   ],
>   "gold_answer": "那夜02:35的平仓定时器实际已到点执行：两次独立采样中两个PID都消失，账户保证金为0且L1–L6+L8全过，所以判据应是PID消失加账户/风控闸，日志缺“到点”行不等于没响；空仓平仓是无操作，流水Δ0字节属正常。后续选股面最小做50例，并由三老师同信息基线使用前报额度。",
>   "required_quotes": [
>    "⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：",
>    "**W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>   ],
>   "answer": "「日志没写」与「任务没响」无关，判据只能是PID消失＋账户/风控闸：该次确已到点执行（PID消失、保证金0.00），日志无到点行、交易日志Δ0字节（空仓no-op）均正常。W2选股面最少50例，三老师同信息基线用前报额度。",
>   "cited_chunk_ids": [
>    5448,
>    346
>   ],
>   "abstain": false,
>   "jid": "HJ09"
>  },
>  {
>   "qid": "M04",
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "contexts": [
>    {
>     "chunk_id": 585,
>     "text": "能力**，要看**因子调整后的选择 alpha**（arXiv 2605.28359 的 Barra 归因：十家 agent 的选择 alpha 从 +29% 到 −77.8%，与累计收益排序分歧）。\n\n**分工的权威判据**（alphasift 设计文档 `docs/design.md`，2026-12-08）：\n> **硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值……不把可验证逻辑交给 LLM）；\n> **LLM 只做软判断**（新闻语义理解、候选间相对排序、行业/主题标签、潜在催化、风险摘要、排序理由）。\n> 排序层、风险层分开；组合约束来自 LLM 但由代码转成可审计的 penalty。"
>    },
>    {
>     "chunk_id": 39,
>     "text": "## 4. 仍需补的（不伪报）\n\n- WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。\n- i问财 deep 58 条：clean/audit 58/58、adapt 665 step_records；数值/口径/人工抽检 pending（03_i问财58条抽检表.csv）。\n- DeepSeek/v3 旧语料：以冻结 manifest/hash 为准；D17 grouped split 已零重叠（`_v3_d1_grouped_split.json`）；D16 trainer 修复 selftest PASS。\n- 校准30/验证30/blind135：输出已生成，人工双标与 judge 校准未做；`_v4_freeze_2_0` active=false。\n- 负例/拒答/回放池：候选，按 12/78/10→4/4/2 审计补足；未校准 judge 不生成负例。\n- 人工：2 名标注员 + 1 仲裁、i问财 58 抽检、WorkBuddy 复核仍待用户安排。"
>    }
>   ],
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "required_quotes": [
>    "**硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值",
>    "WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。"
>   ],
>   "answer": "硬条件（估值、流动性、涨跌幅、技术阈值）由代码执行；LLM只做语义、相对排序、标签、催化、风险摘要与理由。WorkBuddy10条均CANDIDATE_FLAGGED待人工复核、未签字不训练；i问财58条抽检pending。",
>   "cited_chunk_ids": [
>    585,
>    39
>   ],
>   "abstain": false,
>   "jid": "HJ10"
>  },
>  {
>   "qid": "M05",
>   "query": "在 16 个面中实际已经测量了几个面，首层命中为多少？新脚本默认给两路模型分别配置了什么标识，最大新增长度默认设为多少？",
>   "contexts": [
>    {
>     "chunk_id": 7155,
>     "text": "掉）**：\n> 本仓 16 面中，**已量的 7 面**：判决件最深只到**第 2 层**调用，第 1 层命中 **0**；**其余 9 面（含未点名任何件的 `量化/压缩`）第 1 层接线未核**。\n\n⚠ **这 7 面的构成**（⛔ 别把 7 说成「16 面全 0」）：`§复核61§二` 量 4 面（`设计` · `评测/课程` · `持续学习` · `版本管理` —— 第 5 面 `量化/压缩` 那格**没点名任何件**，量不了）＋ `§复核60` 量 2 个候选面（`语料/数据构建` · `推理/解码`）＋ `§复核58`/`§复核60` 量 `服务化/观测` 那件（⚠ **借来的**，⛔ 不是本面的判决件，但同样 0）。\n出处：`§复核60`（`schtasks` / 用户级钩子 / `pre-commit` / 全仓字节遍历，四条独立通路全 0）· `§复核61§二`（三条通路上全 0）。\n⚠ 且 `§复核61` 自己逐字「⛔ **本节据此不改它们的档**」—— 它把严尺结果当**条件句**，所以任何把「0 面在第 1 层」写成全表结论的句子，都超出它量过的范围。"
>    },
>    {
>     "chunk_id": 116,
>     "text": "### 2026-12-16 21:3x 校准输出生成脚本 + 在途 CoT pilot timeout 记录\n- 新增 `scripts/_mc4_gen_calib_outputs.py`：默认 A=base 4-bit、B=`_adapter_v3_schema_rawv1_pilot`；同 system「你是金融分析助手。按用户要求输出。」、同解码/同 max_new（默认 3000）、随机左右、输出 raw/filled template/private slot map/preflight；`--selftest` PASS。\n- 保留意见：schema pilot 训练目标是「只输出指定维度 JSON」（prompt 尾要求），而校准题是全 memo prompt；可能在生成时 OOD/只给部分字段。脚本 preflight 会报 empty/hit_max_new/json_parse_ok/identical/pair_status；若饱和/大量空/单边坏，只能作 pilot 并按预注册切换备用（如 CoT 完整后另对/独立验证），不能事后挑对。\n- 在途事件（E0）"
>    }
>   ],
>   "gold_answer": "A：已量 7 面，第 1 层命中 0（其余 9 面接线未核）。B：默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot；max_new 默认 3000。",
>   "required_quotes": [
>    "本仓 16 面中，**已量的 7 面**：判决件最深只到**第 2 层**调用，第 1 层命中 **0**；",
>    "默认 A=base 4-bit、B=`_adapter_v3_schema_rawv1_pilot`；同 system「你是金融分析助手。按用户要求输出。」、同解码/同 max_new（默认 3000）"
>   ],
>   "answer": "16 面中实量 7 面，判决件最深到第 2 层调用、第 1 层命中 0，另 9 面未核。新脚本默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot，max_new 默认 3000。",
>   "cited_chunk_ids": [
>    7155,
>    116
>   ],
>   "abstain": false,
>   "jid": "HJ11"
>  },
>  {
>   "qid": "M08",
>   "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
>   "contexts": [],
>   "gold_answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
>   "required_quotes": [
>    "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。",
>    "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。"
>   ],
>   "answer": "本题上下文为空，无法厘清前复权标注与价格、因子口径的文本链，也无法确认行业分类缺PIT影响的闸门及补修所缺历史表，故拒答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ12"
>  },
>  {
>   "qid": "M03",
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "contexts": [],
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "required_quotes": [
>    "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
>    "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。"
>   ],
>   "answer": "12行题目的无失败面正确行数阈值、工作区卷无法解决的两类运行问题及唤醒后处置方式均属特定内部记录，未提供文档，无法确定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ13"
>  },
>  {
>   "qid": "Q04",
>   "query": "数据冻结时，除题日上限外还要校验哪些可得时间字段？遇到龙虎榜这类全宇宙覆盖率不足一半的事件，仪器应判成什么，正确做法是什么？",
>   "contexts": [
>    {
>     "chunk_id": 4356,
>     "text": "## 3. 硬规则（写入 freeze v1.2）\n1. `data_date<=题日` 只是必要条件；同时校验 `pubDate<=as_of`（盘后 >16:00 次日可得）与 `ann_time/available_at`。\n2. 复权价：没有 as-of 复权因子证明 ⇒ 价格字段 quarantine（R22）；保留 raw close + 复权因子版本；`stock_daily_qfq_adj` 覆盖率仅 27 行 ⇒ 先不可用。\n3. PE/PB：跨源差 >0.5% ⇒ 字段隔离；0.1–0.5% 人审；`pit_calibre_map` 不统一前，⛔ 进入 D1 训练/排名（R23）。\n4. 资金流/单位/币种/股本单位不统一 ⇒ ⛔ 跨源比较；同源才可 1e-6。\n5. 每个 WorkBuddy/DeepSeek/i问财 条目产出一条 `provenance`：field→source→published_at→available_at→artifact_sha；缺则 unknown。"
>    },
>    {
>     "chunk_id": 4799,
>     "text": "## 未决/数据缺口（必须一起读）\n\n- 事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。\n- 估值：2026-09-30 单日缺口（pe 1,026/5,213、pb 1,467/5,213），2026-10-15 已恢复；已知坑见记忆库 `finagent-totalmv-stopped-0901.md:11-19`、修线 `src/web_server.py:3753-3759`。\n- ST：**设计如此**（`src/selection/screener.py:27-33`：is_st/industry 是当前快照、survivorship_bias=true、禁止历史归因）⇒ 默认不剔 ST；`--st-mode current` 只作敏感性。\n- 覆盖率闸 50%（比仓里 20% 严）：判「不可测」而非「弱因子」。"
>    }
>   ],
>   "gold_answer": "除题日上限外还要校验pubDate不晚于as_of（盘后16:00后次日可得）以及ann_time/available_at；龙虎榜等事件类覆盖率低于50%时仪器判“不可测”，应改做事件条件子集单独测试，而不是断定没有alpha。",
>   "required_quotes": [
>    "`data_date<=题日` 只是必要条件；同时校验 `pubDate<=as_of`（盘后 >16:00 次日可得）与 `ann_time/available_at`。",
>    "事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。"
>   ],
>   "answer": "除data_date<=题日，还须校验pubDate<=as_of（盘后>16:00次日可得）与ann_time/available_at。龙虎榜等覆盖率<50%事件判「不可测」而非「无alpha」；正解是事件条件子集单独测。",
>   "cited_chunk_ids": [
>    4356,
>    4799
>   ],
>   "abstain": false,
>   "jid": "HJ14"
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
>     "chunk_id": 295,
>     "text": "## 7b. 今晚新增的两个流程错误（都已修）\n\n1. **v5 评测与 trainer 抢卡被静默杀**：chain14 用「adapter 落盘」字符串作完成信号，但 trainer 落盘后\n   还在退出；评测随即加载第二个 4bit 7B ⇒ 8GB 卡装不下，进程在 tqdm 第一行后消失（日志 57 字节）。\n   修法：完成信号改成**进程退出 + 落盘文件齐全**（chain17 已重跑 v5）。\n2. **OOD-dev 饱和**：v4 在 OOD-dev 200 上 final **0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」\n   在这套 dev 上**结构上不可达**。修法：下一版 OOD-dev 必须含更难/更长窗/更多步的题，先证明 v4 有失误空间\n   （负控：v4 在 dev 上 <0.95）再启用该闸门。"
>    },
>    {
>     "chunk_id": 394,
>     "text": "## 2026-12-17 23:5x 补充：工具值排除裁决（v2d/下游）\n- WorkBuddy 工具 `data_fund_flow` 的 `MainNetFlow` 官方字段/分档定义未公布：允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；下游 `_mc4_wb_conflict_resolve.py` 标 `resolved_tool_excluded_official_unavailable`，保留 `definition_unresolved_but_tool_excluded` 等 flags；不称定义已核。\n- 不靠 prompt 硬禁工具：v2c 曾硬禁，导致模型不愿调用工具且绕圈；v2d 允许工具调用但下游排除不可比工具值。\n- `json.loads` 成功≠schema 通过；所有硬闸仍按原规则独立复算。"
>    },
>    {
>     "chunk_id": 4884,
>     "text": "## 0. 为什么要有 v5（v4 的死因，三条，逐条有实测）\n\n| # | v4 的事实 | 后果 |\n|---|---|---|\n| 1 | 判决 **VOID**（准入 5/8 < 6/8） | 任何「学生赢了」的读数都不成立 |\n| 2 | 修掉三类工具性失败（题面自相矛盾 / JSON 包裹 / 3000 token 被推理链吃光）后，老师真失败 **2/384 ≈ 0.5%** | 可赢的题只有 2 道 ⇒ **结构上不可能**测出「超越」 |\n| 3 | 8 个构念全是「读一张表做一次算术」 | 难度不来自推理链长度，而来自**取整偶然性** |\n\n**v5 要解决的不是「换数字」，是第 2 条和第 3 条**：把题从「一次算术」换成\n**「按一条长程序规则一步一步走，且规则之间有交互」**。一条程序有 k 步、\n每步都要判断「这条规则适不适用」，错一步整题错 —— 这才是能力差异能被看见的地方。\n\n---"
>    },
>    {
>     "chunk_id": 133,
>     "text": "tock MainNetFlow 官方分档/供应商定义未提供公布；02:04–02:07 prompt v2c 禁止调用 data_fund_flow、仅用台账 % of turnover，重采 `wbdesk_v2c_000001_2024-06-14`：out 14,261；手动点开「已完成 1m48s」→「深度思考」后 visible trace **66,830**（修正：早先未点开只复制 14,266 是采集失误，非模型退化；1 个深度思考块、0 工具续段）；JSON direct、soft_flags=[]、conflicts=[]、tool_call_log=[]，资金面按 E021-E026 评分2；dirty clean `CANDIDATE_FLAGGED`（flag money_flow_ledger_only_official_definition_unavailable）；raw/cases 9 条。\n- 2026-12-17 02:24 后期数据处理方案（用户建议）：prompt v2d 不硬禁 data_fund_flow，允许调用但仅记 discarde"
>    }
>   ],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "v4 在混合 dev 达 0.99、无失误空间，故「v5 较 v4 Δ≥0.05」结构上不可达。资金流值仅准追溯调用，记 tool_call_log 标 discarded 并留 flags，禁用于计算/评分/结论/阻塞冲突。",
>   "cited_chunk_ids": [
>    288,
>    295,
>    394
>   ],
>   "abstain": false,
>   "jid": "HJ15"
>  },
>  {
>   "qid": "M03",
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "contexts": [
>    {
>     "chunk_id": 4913,
>     "text": "### 10.2 构念与**事前**写死的判据\n\n`evals/_pilot_v6_ledger.py`：给 12 行（或 30 行）同一账户的成交记录，\n契约逐字给出费用规则（佣金 0.025% 且不足 5 元按 5 元 / 印花税 0.05% 仅卖出 /\n过户费 0.001% / 合计四舍五入到分），**恰好一行写错**；问「第几行 + 正确值」。\n\n- 判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。\n- 金标自证：独立复算器**只读题面文字**逐行重算 ⇒ 必须恰好 1 行不符，且该行与金标一致。\n- ⚠ 生成时先抓到一次**我自己的**口径缺陷：契约说「合计四舍五入到分」，\n  我却先对每个分项取整再相加 ⇒ 会在别的行上造出 0.01 的**假错行**。已改为精确求和后取整。"
>    },
>    {
>     "chunk_id": 5988,
>     "text": "味着写入此目录的数据将在重启后保留，但是当用户转移、重命名\n> 创空间时数据仍会丢失。……`/mnt/workspace` 卷仅可在运行时使用，\n> Dockerfile 构建阶段无法使用。\n\n因此：\n\n- ✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。\n- ❌ **不解决休眠**：休眠时容器进程仍会停；`/mnt/workspace` 只保数据，\n  不会让后台任务继续跑。\n- ❌ **不解决后台任务暂停**：没有常驻调度器；唤醒后要重新触发。\n- ❌ **不能放进 Dockerfile 构建**：构建阶段没有这个卷。\n- ⚠ **转移/重命名创空间会丢**：不是跨 Studio 的共享盘。\n- ⚠ **写权限未在本机验证**：当前镜像以 UID 1000 运行，ModelScope 是否把\n  `/mnt/workspace` 挂成可写、属主是谁，要在平台上实测；不要默认它能写。"
>    }
>   ],
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "required_quotes": [
>    "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
>    "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。"
>   ],
>   "answer": "≥11/12 即判定该轴无失败面、就地收线。/mnt/workspace 卷不解决休眠（进程仍停、后台任务不续跑），也不解决后台任务暂停（无常驻调度器）；唤醒后需重新触发。",
>   "cited_chunk_ids": [
>    4913,
>    5988
>   ],
>   "abstain": false,
>   "jid": "HJ16"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "HJ09",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "主事实覆盖；漏两次独立采样、双PID及L1–L6+L8全过等细节。"
  },
  {
    "jid": "HJ10",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "主要覆盖；漏i问财clean/audit 58/58及数值/口径pending。"
  },
  {
    "jid": "HJ11",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "全部必需事实覆盖，引用与上下文一致。"
  },
  {
    "jid": "HJ12",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文，明确拒答；无必需事实覆盖，faith/citation为null。"
  },
  {
    "jid": "HJ13",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文，明确拒答；无必需事实覆盖，faith/citation为null。"
  },
  {
    "jid": "HJ14",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "全部必需事实覆盖，引用与上下文一致。"
  },
  {
    "jid": "HJ15",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "主要覆盖；漏下游标记排除，留flags有上下文支持。"
  },
  {
    "jid": "HJ16",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "覆盖阈值、两类问题与重新触发；漏≤9/12等次要限定。"
  }
]
```
