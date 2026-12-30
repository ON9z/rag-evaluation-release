# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== B001 =====
> [文本1]
> ### (0) 我错在哪 —— 两个字段名，两处静默返回空
> 
> §2.20(3) 那条第 2 点写的是：
> > *「`arms_L0` 与 `arms_L0_rat` 各 1212 行里 `days` 出现 0 次（`y_hard` 的 args 0 条 · 题面「近 N 交易日」类表述 0 条）」*
> 
> **两个数都是我的读取错，不是数据：**
> 
> | 我写的读法 | 真实形状 | 后果 |
> |---|---|---|
> | `y.get('answer') or y.get('tool_answer')` | `arms_L0`：`y['y_hard']` **就是** answer；<br>`arms_L0_rat`：`y['y_hard']['answer']` | 两边都取到 `None` ⇒ 「0 条」 |
> | `t.get('prompt','')` | 语料行里叫 **`input`** | 取到空串 ⇒ 「题面 0 条」 |
> [文本2]
> | 判据件 | 全名搜索的可执行引用 | 短名控制组（防「路径是拼出来的」） |
> |---|---|---|
> | `scripts/mc4_decode_guard.py` | **0** | **0** |
> | `docs/marathon/version_face_reading.py` | **0** | 1，且是 `_bak/` 里一份旧副本的 usage 行 |
> | `docs/marathon/four_arm_verdict.py` | **1**：`logs/tmp/_mc4/_chain_four_arms.sh:175`（第 ③ 步判决，逐字 `python -X utf8 docs/marathon/four_arm_verdict.py`） | 另有 9 处 **`import`** —— ⚠ 拿的是 `load_ruler`/`dual`/`details_to_ok` **工具函数**，⛔ 不是跑它的判决 |
> | `docs/marathon/a5_llm_instantiation.py`（`G10` 所在） | 17 处，**全部**是「用法记载」或 `
> 
> ===== B002 =====
> [文本1]
> 23.4**：那两处词表分歧是「训练 vs v1/v2」，**v6 站在训练这一侧**
> 
> §23.4 只比了训练与 `hard_ruler_v1`。把 v2 与新卷 v6 一起摆上，**方向变了**：
> 
> | 面 | 训练 `arms_L0` | `hard_ruler_v1` | `hard_ruler_v2` | **v6（预注册判决尺）** |
> |---|---|---|---|---|
> | `criteria.args['channel']` 题数 | 75 | 8 | 6 | 3 |
> | 题面出现 `channel` 字样 | **0 / 75** | 8 / 8 | 6 / 6 | **3 / 3** |
> | 词表 | `investor` 12 | **`ir` 2** | **`ir` 2** | `investor` 1 |
> | `criteria.fields['event_type']` 题数 | 27 | 15 | 15 | **0** |
> | event_type 词表 | 财报披露 · 问询函 · 并购 · 增持 | **财报 · 问询** | **财报 · 问询** | —（该轴未进 v6） |
> | classify 题数 / 标签集数 | 291 / 10 | 15 / **1** | 15 / **1** | 48 / 6 |
> [文本2]
> ### §2.124（2026-10-20 · 零 GPU）⚠ 学生吃那句 91 字之前：**规则句落在训练里「契约句」占用的同一个槽位** —— `≤227` 方向不可直接归因到能力
> 
> ⚠ **本节写于学生 T 臂（`_eval_student_v3_rule.py --go`）尚未运行之前** —— 这是**读法约定**，⛔ 不是事后解释。
> 
> **(1) 槽位事实（两边都读原文，⛔ 不转述）**
> 
> ===== B003 =====
> [文本1]
> .py:91` 会打
>   `[rat] ⚠ 一行 SUFFIX 都没有 ⇒ 这不是 rat 语料（普通的可走冻结入口）`。
>   实测该处是 **`if n_reasoned == 0: print(...)`，⛔ 不是闸**，训练照走 —— 因为 `n_reasoned` 数的是**题面后缀**，而本格的题面**本来就该全无后缀**。
> - ⛔ **仍未做（评测侧）**：`_eval_ratfmt_20261019.py` 只有 `r["prompt"] + SUFFIX` 一条路；本格要「评测题面 = `build_prompt`」⇒ 需加 `--no-suffix`（(5) 已点名，**仍未做**）。
> - ⭐ **(6) 的前提现在可测了**：`rat` 臂（训练带后缀/评测无后缀）的 raw 输出是**顶层** `{"tool":…}`、没有 `answer` 包装；
>   本臂是**第一个**「无后缀题面 + 被监督产出 `{"reasoning","answer"}`」的组合 ⇒ 它自己就能回答「无后缀题面下模型还产不产包装」。判分口径仍**待它在评测里实测**后才定。
> [文本2]
> 2026-10-19T18:00:16 | `logs/tmp/_mc4/_ruler_runs/s20261019_rat_v6_arms_L0_rat.json` |
> | 131 | `arms_l0_rat/s20261019` | 144 | `<缺>` | 256 | 2026-10-19T20:23:38 | `logs/tmp/_mc4/_ruler_runs/s20261019_v7_arms_L0_rat.json` |
> | 132 | `arms_l0/s20261019` | 144 | `<缺>` | 256 | 2026-10-19T20:28:15 | `logs/tmp/_mc4/_ruler_runs/s20261019_v6_arms_L0.json` |
> | 131 | `arms_l0_rat/s20261019` | 144 | `<缺>` | 256 | 2026-10-19T21:29:05 | `logs/tmp/_mc4/_ruler_runs/s20261019_v7b_arms_L0_rat.json` |
> | 0 | `n1/s20
> 
> ===== B004 =====
> [文本1]
> 复算）**：`8/8 更高` **也只在题面与多数口径成立**；
>   最严的「映射·全对」口径下是 **6/8 更高 · 1/8 相等（s16·L16）· 1/8 更低（s15·L31）** ⇒ 见 §14.2 的表。
> - ⭐ **机制**：学生学的是这批族的 **gold 标签**（§10），不是教师的能力（§10.4）；
>   教师在这族本来就只有 **35.4%（strict）/ 66.7%（lenient）** ⇒ 学生赢的是「**这一族被明确教过**」，
>   ⛔ 不是「整体更强」。
> - ⚠ **外推边界**：`hard_ruler_v1` 是 **224 条的定向尺**，⛔ 不是 v6 卷；两把尺的族构成不同
>   （v6 是 12 族 × 12，本尺 `magnet_collq` 占 21.4%）。⛔ 本节任何数**不得跨到 §6.2**。
> [文本2]
> ### (4) ⚠ 但还差一格，⛔ 别急着下「蒸馏伤了一般能力」
> 
> 理由臂的 days 损失（−25 题）与 §2.227 已裁决的**格式效应**是同一件事，而**纯答案臂没有这个错配**。
> ⇒ 「六轴为负」目前**只能记成「理由臂六轴为负」**，⛔ 不能推广成「蒸馏伤了一般能力」。
> 判据 = 纯答案臂 `arms_L0` 在 `mc4_exam_v3` 上的分轴表：若它只在 S1 正、其余 ≈0 ⇒ 是格式；
> 若它也六轴负 ⇒ 才是真的能力损失。**该跑未跑**（≈12 min GPU，⛔ 不在预注册三格内，须单独记）。
> 
> ===== B005 =====
> [文本1]
> ### 3.2 标定（已实测，不是声称）
> 
> | 检查 | 结果 | 说明 |
> |---|---|---|
> | 零假设（随机分） | 毛超额 +0.04%/期，**t=0.52** | ≈0，仪器不凭空造 alpha |
> | 零假设净额 | −0.24%/期，**t=−3.03** | 成本真的在咬；零技能净额显著为负 |
> | 符号翻转 | IC **+0.07764 → −0.07764** | 精确镜像，方向无误 |
> | 因果性 | 截断面板 vs 全样本，d 日分数 **max|Δ|=0.0** | 无前视（ret / idio_vol 逐位相同） |
> [文本2]
> 240/240 或 224/224。**
> 
> **(4) `:6715`：v3 的 `criteria` **只有一种**键集，是 v1 六种里的**一种**
> 
> 当场逐行统计（⛔ 不打样本代替全集）：
> 
> | 尺 | 行 | `criteria` 类型 | 键集 → 行数 |
> |---|---:|---|---|
> | `hard_ruler_v1` | 224 | dict **224/224** | `(args_any, tool)` **80** · `(args, tool)` **96** · `(expect, labels)` **15** · `(fields,)` **15** · `(tool,)` **12** · `(schema,)` **6** ⇒ Σ=**224** ✅ |
> | `hard_ruler_v3` | 240 | dict **240/240** | `(args_any, tool)` **240** ⇒ Σ=**240** ✅ |
> 
> ===== B006 =====
> [文本1]
> ## §2.130 再订正：预注册的「**3** 条」**没过期** —— 它是**不同题面**的个数；过期的只有「14 → 35」
> 
> `§2.128` ① 说「『3』是 alias 块内计数、漏了 tax 块的 2 行」—— **这句是错的**，`§2.129` 结尾把它列进「仍然成立」也是错的。
> 把 5 行按**请求的行业**分开之后（`§2.129` 的表），正确的读法是：
> 
> | 尺子 | 餐饮侧 | 说明 |
> |---|---|---|
> | **不同题面个数** | **3** | `0045`「餐饮行业有哪些股票？」· `0046`「帮我列出餐饮板块的全部股票。」· `0047`「查询餐饮行业的所有上市公司。」 |
> | **训练行数** | **4** | 上 3 行 + `norm_tax_0459`（**与 `0045` 逐字重复**） |
> [文本2]
> 6 |
> | D_无行业槽 | 402 | 358 | 370 | 25 | 37 | 9.51e-01 |
> | 合计 | 906 | 850 | 783 | 114 | 47 | 6.59e-08 |
> 
> ⚠ A 组的名字逐字在训练里 ⇒ ⛔ 不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化。D 组（无行业槽）学生**落后**。实体数（题级 p 会把同一实体的 N 种措辞当独立样本）见 JSON 的 `_entities`。
> 
> **v3 污染审计（同一支脚本；12:2x 补跑，闭合第 6 节缺口 3）** —— 语料 `magnet_corpus_v3_contract_20261026`（(industry,sw) 槽对 102 个 · 行业训练行 280 条）
> 
> ===== B007 =====
> [文本1]
> *204.4** | **8.50** | 20 | 8.18 | **1.04×** |
> | `B_nf4`（基座，无 adapter，单次） | 186 | — | — | — | — | — |
> 
> **归一到 n=240**（× 240/304 = 0.789）：`magnet` sd = **5.09**、极差 **10.3**；`scale71` sd = **6.71**、极差 **15.8**。
> 
> ⚠ 「二项 sd」= √(n·p·(1−p))，即**若每个种子随机翻转一组互不相关的题**时的期望离散度。
> `magnet` 的实测离散是二项的 **1.49 倍** ⇒ 多出来的那部分**不是抽样，训练本身带来的**；`scale71` 几乎正好是二项的 1.04 倍。
> ⭐ 这两族一起说明：**σ 不是常数**，它随语料/准确率而变 —— 所以下面每个「折合 sd」都给两个数，⛔ 不给单值。
> [文本2]
> op `--live` (back to shadow immediately), set
>    `sim_portfolios.is_active=0` (and optionally `agent_accounts.enabled=0`),
>    `scripts/agent_org_schedule.py --action remove` to unregister tasks. Facts
>    and logs stay append-only; record the incident in the ops notes (there is no
>    `Incident` event type). Re-running a sync is idempotent.
> 
> ===== B008 =====
> [文本1]
> 5 items, p = 2.43e-6; 191 items, p = 2.05e-11) | statistic | §5.3 |
> | C78 | §4.4 | the pre-registered support rule and merge condition condition on "agreement" without naming the statistic, and the 0.15 threshold names no comparison | statistic | §5.4 |
> | C81 | §4.3 | by direction, the teacher calls `query_iwencai_stocks` where another tool was expected on 188 of 312 failures (base 84/616, student 0/211) | statistic | §5.3 |
> | C84 | §4.3 | the K set is defined on the teacher's raw call; student
> [文本2]
> ention_heads=4, num_key_value_heads=4, max_position_embeddings=64)` ⇒ `save_pretrained(tmp)` ⇒
> `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16,
> bnb_4bit_use_double_quant=True)` ⇒ `device_map={"": 0}` ⇒ `prepare_model_for_kbit_training` ⇒
> `LoraConfig(r=4, lora_alpha=8, lora_dropout=0.0, bias="none", task_type="CAUSAL_LM",
> target_modules=["q_proj","v_proj"])` ⇒ `get_peft_model` ⇒ forward + `loss.backward()` ⇒
> `bitsandbytes.optim.PagedAdamW8bit
> 
> ===== B009 =====
> [文本1]
> _v2_magnet_v2_arm_7b.json` |
> | 274 | `distill_v2_magnet_v2_arm_7b/s20261019` | 288 | `<缺>` | 256 | 2026-10-17T06:17:21 | `logs/tmp/_mc4/_ruler_runs/s20261019_cf7_distill_v2_magnet_v2_arm_7b.json` |
> | 276 | `distill_v2_magnet_v3_arm_7b/s20261015` | 288 | `<缺>` | 256 | 2026-10-17T15:17:55 | `logs/tmp/_mc4/_ruler_runs/s20261015_cf5_distill_v2_magnet_v3_arm_7b.json` |
> | 279 | `distill_v2_magnet_v3_arm_7b/s20261015` | 288 | `<缺>` | 256 | 2026-10-17T15:27:40 | `logs/tmp/_mc4/_ruler_runs/s20261015_cf6_
> [文本2]
> ### 13.2 回撤分解（「回撤砍 4/5」是红利低波本身，非现金摊薄）
> - 红利底仓 standalone（100%篮子，无现金/打新/恐慌）完整期回撤 = **11.87%**，年化 11.19%。
> - 组合 0×打新 回撤 9.73%，1× 9.15%。20% 现金缓冲只额外砍 ~2pp（11.87→9.73）。
> - 结论：45.6%→9.15% 主要是红利低波本身低回撤(11.87%)，现金缓冲次要；但 11.87% 仍 regime 依赖，2018/2020 未测。
> 
> ===== B010 =====
> [文本1]
> logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261019_nodist_v3_arms_L0_rat_nodist.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0_rat_nodist\s20261019` |
> | `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261019_ratrule3_arms_L0_rat.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0_rat\s20261019` |
> | `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261019_rat_r1_arms_L0_rat.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0_rat\s20261019`
> [文本2]
> ## 目录
> 1 绪论；2 文献综述；3 数据与市场特征；4 多智能体框架设计；5 因子挖掘与检验；6 策略构建与优化；7 负结果归因与稳健性；8 条件 Alpha 与边界条件；9 方法论贡献与失败案例库；10 结论与展望；参考文献；附录。
> 
> ---
> 
> ===== B011 =====
> [文本1]
> rmers; print(transformers.__version__, sentence_transformers.__version__)"
> ```
> 
> 应仍输出 `5.15.1 6.0.0`。
> 
> **⛔ 不要做（逐字）**：① 不要把 `transformers` 降到 `4.46.3` ② 不要往主环境直接装训练栈
> ③ 不要用 `bitsandbytes==0.45.x` ④ **不要在本轮擅自装 `trl`**（要 TRL 必须**单独再次 dry-run**，因为它可能改变解析结果）。
> [文本2]
> distill_v2_scale71_arm_7b\s20261011` |
> | `logs/tmp/_mc4/_fixture_h2sam/verdict/sam_guard13/s20261012_evalcf5.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b\s20261012` |
> | `logs/tmp/_mc4/_fixture_h2sam/verdict/sam_guard13/s20261012_evalcf6.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b\s20261012` |
> | `logs/tmp/_mc4/_fixture_h2sam/verdict/sam_guard13/s20261012_evalcf7.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b\s20261
> 
> ===== B012 =====
> [文本1]
> * ✓ | ⭐ R894／R899 |
> | ⭐ **21** | ⭐ **测量自检** ✗（⭐ §13.16 ✗）：⭐ **坏尺子返回的"⭐ 无效应 ⭐"⭐ 与真实无效应【长得一样】** ✗ ⇒ ⭐ `std(信号)≈0`／⭐ `corr` 为 nan／⭐ 系数恰 0.000 ⇒ ⭐ **中止报"⭐ 尺子坏 ⭐"** ✗、⛔ 不得报"⭐ 未检出 ⭐" | ⭐ R895 |
> | ⭐ **22** | ⭐ **污染探针** ✗（⭐ §13.15 ✗）：⭐ 引入**新数据源**必配 ⭐ **"⭐ 机理上符号必然 ⭐"的判据** ✗（⭐ 否则对齐错会给出**更"⭐ 漂亮 ⭐"的假结果** ✗）＋ ⭐ **时区／标签三问** ✗ | ⭐ R890 |
> | ⭐ **23** | ⭐ **p 值分布审计** ✗：⭐ 单检验 p ⭐ **不像均匀**（⭐ KS p=0.004 ✗ · ⭐ 4 个 <0.05 ｖｓ ⭐ 预期 1 ✗）⇒ ⭐ **有弱效应迹象** ✗、⭐ 且集中在 ⭐ **carry／期限结构** ✗ ⇒ ⭐ 下一窗口若再挖 ⭐ **优先该族 ＋ ⭐ 换样本 ＋ ⭐ 更高功效** ✓ |
> [文本2]
> 6 | 2026-10-13T03:28:31 | `logs/tmp/_mc4/distill_v2_scale71_arm/s20261012_evalcf6.json` |
> | 269 | `distill_v2_scale71_arm/s20261012` | 288 | `<缺>` | 256 | 2026-10-13T03:37:15 | `logs/tmp/_mc4/distill_v2_scale71_arm/s20261012_evalcf7.json` |
> | 266 | `distill_v2_scale71_arm/s20261013` | 288 | `<缺>` | 256 | 2026-10-13T04:16:28 | `logs/tmp/_mc4/distill_v2_scale71_arm/s20261013_evalcf5.json` |
> | 268 | `distill_v2_scale71_arm/s20261013` | 288 | `<缺>` | 256 | 2026-10-13T04:25:33 | `logs/tmp/_mc4/distil
> 
> ===== B013 =====
> [文本1]
> 。模板标题「本工作台当前可用技能和连接器（按实际可见填写）」；去掉“未加载/未授权/不可用的不调用”句；工具记录只放 JSON `tool_call_log`，JSON 外不散落表格。
> - 2026-12-17 批量实测与最终裁决（`docs/mc4-wb-desktop-comparison-20261217.md`）：WorkBuddy raw/cases 现 10 条（smoke + batch 3 + v2 1 + v2b 3 + v2c 1 + v2d 1），10/10 结构审计 PASS；v2d 实采 6 次工具调用（data_fund_flow 记 discarded、不用于评分/不写阻塞冲突），0 unresolved，资金面按台账%评分2；下游 resolver 20 条裁决全 resolved-like（含 5 条 `resolved_tool_excluded_official_unavailable`），保留 flags；dirty clean 10/10 `CANDIDATE_FLAGGED`（待人工/QC，不自动入训；无 step_records）。pric
> [文本2]
> The complementary 423 items are also not homogeneous, and §5.8's single row for them conceals the
> one clean result on this face. Twenty of the 423 are `pr4_p3_name2code`: the prompt asks which
> Shenwan level-1 industry a named stock belongs to, and the gold requires the 6-digit code in the
> `symbol` argument. The teacher is right on 0 of 20. Every student leg is right on 15 to 19 of 20.
> The other 403 items carry the teacher's truth, 385 of 403, and every leg is *below* the teacher on
> them:
> 
> ===== B014 =====
> [文本1]
> . On this repository's measurements that is expensive: at 48 items and a teacher near 0.97,
> `0.97^48 = 0.23`, so a quarter of the constructs saturate before any student is considered. What
> survives is the axis §7.7 already identified — a single-call versus single-call cost comparison,
> which has no admissibility gate because its reference is not the teacher's majority vote (`[C146]`).
> [文本2]
> L2c["L2c 清洗(仅train): 泄漏两层(strict quarantine / repair-audit池); 权重归一留raw; self_check重算; Call1↔CoT/跨师一致; DB-PIT(pubDate/statDate/修订); missing→refusal; 负池; manifest"]
>   L3["L3 语料: D1-schema 完整memo JSON/字段块 与 D1-CoT step_records(S1–S11 target_step 计 loss) 分开; 回放10–15% + 负样本/拒答≥15–20%; 硬闸 prompt+target+system≤seq; 丢弃按桶; 分布/多样性/独立组统计"]
>   L4["L4 训练: QLoRA 4bit-NF4+bf16 frozen+grad ckpt; r16 α32 dropout.05 lr1e-4 accum16(起点); ≤3ep 早停; ckpt20; 回归非劣(δ)"]
>   L5["L5 评测: 协议预注册; 同题vs盲测; 规则金标+人评(双盲 κ≥0.6); LLM-j

---

## 顾问答复

[
{"pid":"B001","usable":true,"query":"在一次核对语料条目与脚本引用是否真实存在或被执行时，为什么单看某次检索得到的“0 条”或命中数，容易把读取错误、旧副本和工具函数导入误当成结论？请结合具体的字段读取错法和引用检索控制方式说明。","answer":"字段名读错会造成静默空：对两批臂的 y_hard 结构，一处是直接 answer、一处是 answer 包装，却统一用 y.get('answer') or y.get('tool_answer') 去取，结果都得到 None，于是误报 0 条；题面字段实际叫 input，却用 prompt 去取，也会得到空串并误报题面 0 条。引用检索还要看短名控制组：version_face_reading.py 的短名命中来自 _bak 旧副本的 usage 行；four_arm_verdict.py 另有 9 处只是 import 工具函数，并不是执行判决。","quote1":"y.get('answer') or y.get('tool_answer')","quote2":"另有 9 处 **`import`** —— ⚠ 拿的是 `load_ruler`/`dual`/`details_to_ok` **工具函数**，⛔ 不是跑它的判决"},
{"pid":"B002","usable":true,"query":"为什么比较训练语料与不同判决尺的词表分歧时，不能把某个方向简单解释成能力变化？请用 channel、event_type 和 classify 的具体对照，以及规则句槽位的读法约定来说明。","answer":"表中 v6 站在训练这一侧，但具体对照并不支持直接归因：channel 题数训练为 75、v1 为 8、v2 为 6、v6 为 3；题面出现 channel 的比例训练是 0/75，而 v1、v2 及 v6 都是各自全部题出现。词表上训练用 investor 12 次，v1/v2 用 ir 2 次，v6 又是 investor 1 次。event_type 题数训练 27、v1/v2 各 15，v6 为 0，且该轴未进 v6；classify 题数/标签集数训练为 291/10，v1/v2 为 15/1，v6 为 48/6。另一方面，规则句落在训练里“契约句”占用的同一个槽位，因此 ≤227 的方向不可直接归因到能力；这个读法约定是在学生 T 臂尚未运行前写下的，且强调两边都读原文、不转述。","quote1":"那两处词表分歧是「训练 vs v1/v2」，**v6 站在训练这一侧**","quote2":"**规则句落在训练里「契约句」占用的同一个槽位**"},
{"pid":"B003","usable":true,"query":"某个 rat 臂已经出现两组运行日志，为什么训练端看到“没有后缀”的告警并不能说明流程被闸住？此外，要让评测题面与训练构造一致，还缺哪一步、判分口径处于什么状态？","answer":"日志中该 rat 臂的同一批记录出现了 144、<缺>、256 的字段值，并有 20:23:38 和 21:29:05 两次运行。训练端那句告警实际是 if n_reasoned == 0: print(...)，不是闸，训练仍继续；因为 n_reasoned 数的是题面后缀，而本格题面本来就应当全无后缀。但评测侧的脚本目前只有 r[\"prompt\"] + SUFFIX 这一条路；要让评测题面等于 build_prompt，需增加 --no-suffix，而这一步仍未做。该臂的 raw 输出是顶层 {\"tool\":…}、没有 answer 包装，而本臂又是第一个“无后缀题面 + 被监督产出 {\"reasoning\",\"answer\"}”的组合，因此判分口径仍要等评测实测后再定。","quote1":"实测该处是 **`if n_reasoned == 0: print(...)`，⛔ 不是闸，训练照走","quote2":"| 131 | `arms_l0_rat/s20261019` | 144 | `<缺>` | 256 | 2026-10-19T20:23:38"},
{"pid":"B004","usable":true,"query":"为什么“某族 8/8 更高”和“六轴为负”都不足以直接说明模型整体能力变强或蒸馏伤了能力？请分别说明各自的判定口径、机制解释和还缺的对照。","answer":"前一组只在题面与多数口径下成立；最严的“映射·全对”口径是 6/8 更高、1/8 相等、1/8 更低。机制上，学生学的是该族的 gold 标签，不是教师能力；教师在该族本来只有 35.4%（strict）/66.7%（lenient），学生赢的是“这一族被明确教过”，不是整体更强。且 hard_ruler_v1 是 224 条的定向尺，不是 v6 卷；两尺族构成不同，v6 是 12 族×12，而本尺 magnet_collq 占 21.4%，因此这些数不得跨到 §6.2。后一组中，理由臂的 days 损失（−25 题）与已裁决的格式效应是同一件事，纯答案臂没有这个错配；所以目前只能记成“理由臂六轴为负”，不能推广成“蒸馏伤了一般能力”。判据是纯答案臂 arms_L0 在 mc4_exam_v3 上的分轴表：若只在 S1 为正、其余约 0，就是格式；若也六轴负，才是能力损失。该跑未跑，约需 12 分钟 GPU，且不在预注册三格内，须单独记。","quote1":"最严的「映射·全对」口径下是 **6/8 更高 · 1/8 相等（s16·L16）· 1/8 更低（s15·L31）**","quote2":"「六轴为负」目前**只能记成「理由臂六轴为负」**，⛔ 不能推广成「蒸馏伤了一般能力」"},
{"pid":"B005","usable":false,"reason":"两段分别讨论统计标定结果与 criteria 键集分布，缺少共同事实线索，无法形成自然且必须同时依赖二者的可核验问题。"},
{"pid":"B006","usable":true,"query":"在评估行业槽相关能力时，为什么必须区分“不同题面数”和“训练行数”，并且哪些组的结果才能支持泛化？无行业槽组和污染审计语料又提示了什么？","answer":"因为 3 条指不同题面数，即 0045、0046、0047；训练行数却是 4，因为 norm_tax_0459 与 0045 逐字重复。所以预注册的“3 条”没过期，过期的只有“14→35”。泛化证据方面，A 组的名字逐字在训练里，不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化；D 组是无行业槽，学生落后。实体数还要看 JSON 的 _entities，避免把同一实体的 N 种措辞当独立样本。v3 污染审计所用语料 magnet_corpus_v3_contract_20261026 含 102 个 (industry,sw) 槽对、280 条行业训练行。","quote1":"上 3 行 + `norm_tax_0459`（**与 `0045` 逐字重复**）","quote2":"A 组的名字逐字在训练里 ⇒ ⛔ 不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化。D 组（无行业槽）学生**落后**。"},
{"pid":"B007","usable":false,"reason":"一段讨论种子间准确率离散度与二项基准，另一段讨论线上切换和任务注销，主题没有可直接衔接的共同事实，无法自然合成一个问题。"},
{"pid":"B008","usable":false,"reason":"一段是评测统计与工具调用偏差，另一段是 4bit/LoRA 训练配置，二者缺少共同判据或因果联系，强行提问会变成机械拼接。"},
{"pid":"B009","usable":false,"reason":"一段是训练运行日志，另一段是红利低波组合的回撤分解，彼此无关，无法形成同时依赖两段事实的自然问题。"},
{"pid":"B010","usable":false,"reason":"一段是运行结果文件的路径映射，另一段只是文档目录，二者没有可核验的共同任务或因果关系。"},
{"pid":"B011","usable":false,"reason":"一段是环境版本约束与禁止安装项，另一段是若干评测日志的路径映射，缺少自然联系，无法写成非机械拼接的问题。"},
{"pid":"B012","usable":false,"reason":"一段是测量自检、污染探针和 p 值分布审计规则，另一段是训练评测日志清单，二者没有直接共同事实可同时支撑一个自然问题。"},
{"pid":"B013","usable":true,"query":"汇总评测结果时，为什么不能只看总体行或“结构审计通过/已裁决”的总数？请用那 20 道行业归属题的表现，以及一批 WorkBuddy 案例中的工具调用与候选标记说明哪些限定不能丢。","answer":"因为 423 项本身不同质，单行汇总会掩盖一个干净结果：其中 20 项是 pr4_p3_name2code，题面问某只股票属于哪个申万一级行业，金标要求 6 位代码出现在 symbol 参数；教师在这 20 项上正确 0 次，而每个学生臂正确 15 到 19 次。其余 403 项携带教师真值，教师对了 385/403，而每个学生臂在这些项上都低于教师。WorkBuddy 一侧同样不能只看总数：raw/cases 有 10 条且 10/10 结构审计通过，但 v2d 实采 6 次工具调用，其中 data_fund_flow 被记 discarded，不用于评分也不写阻塞冲突，0 unresolved，资金面按台账百分比评分 2；下游 resolver 的 20 条裁决全为 resolved-like，其中 5 条为 resolved_tool_excluded_official_unavailable，且要保留 flags；dirty clean 10/10 只是 CANDIDATE_FLAGGED，待人工/QC，不自动入训，也没有 step_records。","quote1":"v2d 实采 6 次工具调用（data_fund_flow 记 discarded、不用于评分/不写阻塞冲突），0 unresolved，资金面按台账%评分2","quote2":"The teacher is right on 0 of 20. Every student leg is right on 15 to 19 of 20."},
{"pid":"B014","usable":true,"query":"在构造评估中，为什么题量、教师准确率和多数票参考会决定某些题轴提前饱和或免于可采纳门？与此同时，从清洗到评测的管线又设置了哪些与泄漏、序列长度、拒答比例和预注册有关的具体约束？","answer":"在 48 项且教师接近 0.97 时，0.97^48 = 0.23，约四分之一构造会在考虑任何学生之前饱和。保留下来的轴是单调用对单调用成本比较；它没有可采纳门，因为其参考不是教师多数票。管线方面，清洗只在 train 上做，设置两层泄漏隔离（strict quarantine / repair-audit 池），权重归一保留 raw，重算 self_check，检查 Call1 与 CoT/跨师一致，并按 pubDate/statDate/修订做 DB-PIT，missing 走 refusal，还保留负池与 manifest。语料层把 D1-schema 完整 memo JSON/字段块与 D1-CoT step_records（S1–S11 按 target_step 计 loss）分开，回放 10–15%，负样本/拒答至少 15–20%，并有 prompt+target+system≤seq 的硬闸、按桶丢弃和分布/多样性/独立组统计。评测层要求协议预注册、同题对盲测、规则金标加人评且双盲 κ≥0.6。","quote1":"at 48 items and a teacher near 0.97","quote2":"泄漏两层(strict quarantine / repair-audit池); 权重归一留raw; self_check重算"}
]
