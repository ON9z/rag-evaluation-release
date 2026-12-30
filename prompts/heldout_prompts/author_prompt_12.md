重要：本题只考文字出题。**不要创建文件、不要运行代码或工具、不要展示校验过程**，直接一次输出最终 JSON 代码块。

你是独立出题人 + RAG 评测审稿人。请为下面每对匿名源文本（每对 A/B 来自不同文档）各写 1 条**必须同时用 A 和 B 才能完整回答**的并列双问，并给出 A/B 各自逐字支撑 quote + 组合答案。

严格规则：
1) 只使用给定 A/B 文本，不用外部知识。
2) query 必须是自然、自包含的简体中文问题；**严禁出现 H01/Q01/A/B/第一段/第二段/材料/文本等指代标签**；读者不应知道存在两段材料。必须包含两个子问（依赖 A、B 各自具体事实）。
3) query 不要照抄 quote 或连续 ≥8 字符长片段；必要数字/实体可保留。
4) `quotes` 的 A 必须逐字连续复制自 A 段，B 必须逐字连续复制自 B 段，各 20–120 字符；不得省略号/改写/补标点。
5) 先输出 2–3 条风险审阅（≤150 字），然后**只输出一个 ```json 代码块**，包含本批对象：
{"pid":"H001","usable":true,"query":"...","answer":"...","quotes":{"A":"...","B":"..."},"query_type":"multi_evidence"}
若某对无法构成双源题，设 usable=false 并加 note。

下面是本批源文本：

===== H111 =====
--- H111_A ---
### 9.2 外部复核 (7) 点名的实务风险 —— 本轮**量化**了它

外部复核逐字：「公告前漂移在事前不可交易；若效应主要在公告前，扣费后 **+0.4571%** 的公告后
策略经济价值**可能接近零，甚至方向不对**。」（出处 `:125`）

⭐ 本轮的 §7.1 给了这条风险一个**独立的下界证据**：把基准换成**事件股自己所在市值十分位**之后，
`h20` 的公告后价差 **+1.0637% → +0.2804%**。⛔ 这两条（他的 0.4571% 与本轮 0.2804%）
**口径不同、⛔ 不可相减/不可互为验证**；但**方向一致**：公告后可拿的那一段**很薄**。
--- H111_B ---
风险规则层 1.000） | 成立（系统层） | 保留；指标只量风险句存在性 | `_eval_p2_f1_risk.log`：facts 4.94 / no_cert 0.935 / risk 1.0 |
| C19/C20（v8r hard150 1.000 / product40 1.000） | 成立（单次） | 保留；n=40 功效不足（D13） | `_v8r_hard150.log` / `_v8r_product40.log` |
| C21（base A 0.933 = F1 0.933 > v8r 0.633） | 成立 | 保留 | `_base_faceA.log` 与 `_base_multiface.log` 两次一致 |
| C22（base 地板） | 成立 | 保留；程序面合取 0.58 | `_prog_eval_base*.jsonl` |
| C23/C24（治理 model-only） | 成立 | 保留 | `_gov_modelonly_f1/v8r.jsonl` 同一 scorer |
| C25/C26（v9 四面复测合取 0.38；扩

===== H112 =====
--- H112_A ---
| # | 闸门 | 判据 | 防的「自欺」 |
|---|---|---|---|
| 1 | test 超额有统计意义 | test 超额 > 0 且 `|t| ≥ 2` | 只看正负不看显著 |
| 2 | **动态成本后净超额显著为正** | `excess_net > 0` 且 `net_t ≥ 2` | 「毛显著、净不显著」的因子 |
| 3 | train/test 同号 | 样本外不反转 | 只在训练段有、样本外翻脸 |
| 4 | 子区间符号一致 | `sign_consistent_frac ≥ 0.75` | 单段运气 |
| 5 | 置换检验 | `p < 0.05`（未达置换门槛 t<1.5 直接记 FAIL） | 横截面噪声 |
| 6 | （仅组合）增量 | vs 最强单分量 `increment > 0` | 组合只是单因子的马甲 |
| 7 | **DSR 去膨胀** | `DSR ≥ 0.95`（T = 累计搜索次数） | 多重检验 / 搜索自欺 |
| 8 | 覆盖率哨兵 | 覆盖 `≥ 20%` | 拿覆盖子集冒充全宇宙 alpha |
| 9
--- H112_B ---
把 rating 当收益预测；assessment 仅流程判断；映射表：买入/增持→证据支持继续研究；中性→证据不足需补证/继续研究；减持/卖出→证据矛盾/不符合规则（人工确认） |
| `cot` S1–S11 自由文本 | Call1 `computation_ledger` + Call2 `sections[S1..S11]` 严格 schema | 旧 `cot` 文本仅作 legacy；新 schema 才进 v3-CoT 训练 |

===== H113 =====
--- H113_A ---
### 5.2 结果（V2 掩码）

| h | A 主口径 | B 备选分子 | Δ |
|---|---|---|---|
| +1 | +0.8329% | **+0.7275%** | −0.1054 |
| +5 | +0.9166% | **+0.7839%** | −0.1327 |
| +20 | **+1.0571%** | **+0.8638%** | −0.1933 |
| +60 | +2.1188% | **+1.5195%** | −0.5993 |

V1 同向（+20：+1.1680% → **+0.8421%**）。
**placebo**：五档 A `[-2.2042, -1.4337, -0.5155, +0.7363, +1.9145]%` ⇒
B `[-1.6561, -1.4577, -0.8740, +0.8272, +1.6690]%`；
**Q5−Q1：A +4.1187% → B +3.3251%（Δ −0.7936 pp）**，⭐ **B 仍严格单调**。
--- H113_B ---
| file | sha256 |
|---|---|
| docs/thesis/prereg.md | 708ddc77a60c9ec2f38cb6bda5b454382a5f861f86b951929634bea490093bde |
| config/thesis_experiments.json | f3347396e1eab533689178ec4f0f59b7684209dfe337535fd8c4b01817c77748 |
| src/thesis/__init__.py | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| src/thesis/arms.py | cf90cbbadfc9f40301596a05b37a0b3c3b0f00ebf78c9d50af257b93149ada6b |
| src/thesis/constraints_adapter.py | bc560fa91a56b7101d1c46528eaf10f1978e4537172c4675e499aa7

===== H114 =====
--- H114_A ---
- A 的 12 条失败里 **11 条输出 `rv_ratio`**（复合算子名与 30 面 ratio/rel_change/diff 语义相邻）；
- D 的失败是 prem_peg 被 `pe_premium`/`peg` 抢（多任务稀释；单独训练 v7 时 25/25）。
- ⇒ v8 的 A/D 干扰是真实的（D 单独训练 v7 时 25/25 prem_peg；union 后 0.42）。
- **v8r（v8 底稿 + D×2.67 replay，LR 3e-5，2,005 条）04:08–07:16 训完，四面复评**：
  A **0.633**（v1 0.767，−13.4pp，FAIL）、B **1.000**、C **1.000**、**D 1.000（50/50，v7 46/50，+4 题）**。
- A 的 11 条失败：**9 条被 `prem_peg`/`rv_ratio` 抢**（复合算子名 vs 30 面 ratio/rel_change/diff 的语义相邻），
  2 条 `read:roe%` 单位后缀。
- **OOD-test 200（从
--- H114_B ---
## 六、⭐ 基础设施（⭐ 一条命令 ＋ ⭐ 收盘兜底 ✗）

```
⭐⭐ **一条命令真单** ✗：⭐ `_fcup_run_session.py` ✗ ⇒ ⭐ ① 起看门狗（⭐ 脱离进程 ✗）② 检查单 **GO** ③ 引擎 ④ 杀看门狗 ＋ ⭐ 两源确认 ✓
⭐⭐ **退出三层** ✗：⭐ 引擎（⭐ `--exit-by` ✗）⇒ ⭐ 看门狗（⭐ **同 deadline** ✗ · ⭐ 已验证转发 ✗）⇒ ⭐ **收盘兜底守卫** ✓
   ⭐ 守卫 ⭐ = ⭐ `_fcup_flatten.py --go` ⭐ 定时调用 ✗（⭐ 平地时**什么都不做** ⇒ ⭐ 天然兜底 ✗）✓
⭐⭐ **收尾自动化** ✗：⭐ 往返表 `--write`（⭐ **幂等** ✗ · ⭐ 防重复行 ✗）⇒ ⭐ 自动复盘（⭐ 事件时间线 ＋ ⭐ 三视图 ＋ ⭐ 费用 ＋ ⭐ 判据自检 ✗）✓
⭐ **回归** ✗：⭐ 引擎 17 ／ ⭐ 看门狗 11 ／ ⭐ FMEA 8 ／ ⭐ 闸双向 7 ／ ⭐ 定尺 2 ／ ⭐ L3 双向 7 ／ ⭐ 时段表 14 ／ ⭐ 幂等 4 ⇒ ⭐ **全绿** ✓
```

===== H115 =====
--- H115_A ---
引号、前后空格；secret 用 32+ 字节或 64 位 hex；
5. 保存后点 **深度重启 / 重新上线**，只刷新页面不会重新注入；
6. 看运行日志开头应出现（只打印是否存在，不打印值）：

```json
{"env_present":{"FINAGENT_BETA_SECRET":true,
 "FINAGENT_BETA_INVITE_CODE":true,
 "FINAGENT_BETA_API_KEY":true}}
```

若仍全是 `false`，是平台没有把变量传给容器；确认变量加在当前创空间、
当前副本，而不是另一个 Studio。若 secret 为 true 但仍报 too short，换 64 位 hex。
--- H115_B ---
| 净平 |
| C25 | v9 新四面复测：合取 0.38（ret20 20/20、dupont 0/20）< base 0.58 | D11 | E3 | **保留** | 旧管线学生低于 base |
| C26 | 扩种五关 173/180；A/B 语料 123 对；B 剂量 117/123 含代码 | — | E3 | **保留** | 清单 PASS；长度 362–899 |
| C27 | 程序 A/B：合取 A 21 vs B 26 p=0.511（四面 D 0.0）；根因 A 学生 get_value 忽略 date | — | E3 | **保留（未胜·线关闭）** | 不写证明失败 |
| C28 | 选股 50 题六臂全无 alpha（CI 含 0） | D13 | E3 | **保留（探索性）** | 降为外部效度 |

===== H116 =====
--- H116_A ---
代入（4 位小数） | **末位陷阱** | 老师 28.33% = 「公式对、末位打不准」⇒ ⛔ 不作超越 |
| 2.13 | 回测方法论 | 面有 | 规则检查 | **仪器** | 不作能力 |
| 2.14 | 合规/风控 | 面缺 | — | 面缺 | 建面时定判据 |
| 2.15 | 事件驱动 | 面有 | 次日超额方向 | **客观但噪声**（老师 13–21%，低于随机） | **弃面** |
| 2.16 | 财报分析 | 依赖 MX | 红旗识别 | **面未建**（表选代理无效） | 建红旗面：给定三表，列红旗；rubric 预注册 |
| 2.17 | 多轮/指代 | 面缺 | — | 面缺 | 建面；结果消费需显式 count |
| 2.18 | 研报写作 | 不可判分 | — | 无判据 | 仅 rubric，不建面 |
--- H116_B ---
io 撮合 → sim_trades/positions 落库
→ 盘后: 复盘归因(attribution) + 学习(learning_officer) → agent_memory.db
```

分钟线：`minute_collector.py` 每 5 分钟后台线程采全宇宙（~6847 只）→ `minute_bars.db`（⛔永不删除 = ML 训练数据）。

执行轨（平行，绕开信号层）：scheduler 事件 → `execution_pipeline`(打新/逆回购/红利/恐慌/中签卖) → `ExecutionLedger`(exec_* 表) → 真金指令日报。

---

===== H117 =====
--- H117_A ---
p(columns=...)` | **是** | `drop` |
| pandas `df.drop_duplicates(...)`（对照） | 否 | —（属性名要**逐字相等**才命中） |

⇒ ⭐ **结论两半**：① 那次红**不是**「漏放真写」，是**假红**；② 判据看的是**方法名的字面**
（`WRITE_METHODS` 含 `rename`/`drop`；第三支 `name in ("commit","vacuum","drop","rename")` 直接命中）
⇒ ⛔ **任何**模块级 `df.rename(` / `df.drop(` 都会红，与 DB 无关。

⚠ **未改那道闸**（改检测器语义属机制变更 · 🧊 MECH_FROZEN）；处置 = 走仓内**自己**的工具
`scripts/_apply_main_guards.py`（自带 AST 等价证明）加上 `__main__` 守卫 —— ⛔ **代价只是一个无害的守卫**，
⭐ 这正是「**误拦有痛感 / 漏放无痛感** ⇒ 闸会系统性只治误拦」的又一个实例。
--- H117_B ---
## 1. 审计总体（`docs/mc4-audit-universe-20261214.jsonl`，脚本 `scripts/_mc4_audit_universe.py`）

从全历史原始产物机械抽取：`docs/mc4-*.md`（100 份）+ 台账 jsonl + 复测登记册 + 44 面登记册 + 面更正表 + 方法登记 45 域 + memory（1278 份 description）。

===== H118 =====
--- H118_A ---
## 1. 版本矩阵字段（任何输出/manifest 必带）
`prompt_version`（v2-13dim-legacy / v3-audit-prompt）/ `schema_version`（v2-13dim-1 / v3-13dim-audit-1）/ `eval_suite_id`（v2_blind_ob / blind_ob_v2_135）/ `scorer_version`（PGRS-v1-frozen）/ `model_id`（base/v9/pilot/v3 等）/ `decoding_hash`（do_sample/temp/max_new/seed）/ `split` / `pit_version`（legacy_qfq / raw_v1）。
--- H118_B ---
1. multi-hop 证据只写字段不写值 ⇒ 开卷必假阴性（已修）。
2. calc 解析取第一个数字 ⇒ 复述算式时把操作数当答案（改为按「保留N位」精确比对）。
3. 错上下文跨类取样 ⇒ 不满足「同形状换内容」（改为同类取样）。
4. 「两者之差」未写死符号 ⇒ 老师/学生各 2 条被误判（v2 题面写死 ROE−净利率）。
5. ROE 查询题用日频日期 vs 报告期证据 ⇒ 适配器正确弃答被误判（v2 改「最新一期」）。
6. quote 训练 calc 子族轮换 `i%3` 恒为 2 ⇒ rel_change/ratio 从未进训练（改 `(i//3)%3`）。
7. multi-hop 训练只有 compare、无 ratio ⇒ 评测比值族 OOD（已补）。
8. vol 20 行 × 1024 序列触发 8GB 卡换页（4–6× 慢）⇒ 算子改「模型选一行、代码取全窗」，训练样本缩短。
9. DeepSeek 代理空 content：vol 单题推理 ~23.5k tokens，max_tokens 8192/16000 被推理吃满 ⇒ 32000 后一次通过且答

===== H119 =====
--- H119_A ---
工具 schema 失败：No module named 'structlog'）」 |
| 训练 venv / Python311 | **1047–1173 字符** | ✅ 13 个工具齐全 |

⇒ ⭐ **一个 tool_call 评测的有效性，取决于一个它自己没记录的事实**：教师件 `meta` 只有
`dir/model/repeat/max_tokens/n/secs/workers`，**没有解释器字段**。
⇒ 本试点**强制**用带 `structlog` 的解释器跑，并在生成器里断言工具表出现在 prompt 里。
⚠ **v4 的 48/48（教师）是否在「有工具表」的环境下跑出来的 —— 【未核】**：
    从「48 条全部答对工具名与参数名」**推断**应当是有的（否则参数名只能靠猜），
    但工件里没有可核字段 ⇒ 按准则 08 **标未核**，⛔ 不写成结论。
--- H119_B ---
## blind135_schema (_v3_blind135_pit_outputs_schema_raw.jsonl)
- **adapter_b**: n=135, empty=0, hit_max_new=28, json_ok_after_fence_or_balanced=74, strict_json_ok=72, has_13_dims=17, weights/prior_sum100=0, has_S1_S11=6, parse={'parse_fail': 61, 'ok': 72, 'balanced_obj_ok': 2}
- **base**: n=135, empty=0, hit_max_new=5, json_ok_after_fence_or_balanced=130, strict_json_ok=57, has_13_dims=49, weights/prior_sum100=17, has_S1_S11=7, parse={'parse_fail': 5, 'fence_stripped_ok': 65, 'ok': 57, 'balanced

===== H120 =====
--- H120_A ---
真实往返记录（⭐ 成交价／滑点／保证金／手续费／结算 ✗）

> ⭐ 由 ⭐ `logs/tmp/_fcup_roundtrip_log.py` ⭐ 从**平台权威源**汇总 ✗、⭐ ⛔ 非新尺子 ✓

| ⭐ 日期 | ⭐ 配对 | ⭐ 开仓价 | ⭐ 平仓价 | ⭐ 净(bps) | ⭐ 费(¥) | ⭐ 净额(¥) | ⭐ 权益 | ⭐ 保证金 |
|---|---|---|---|---|---|---|---|---|
| ⭐ 2026-10-14 | ⭐ 00:49:05⇒00:49:41 | ⭐ 14455 | ⭐ 14453 | ⭐ -1.38 | ⭐ 22.11 | ⭐ -52.11 | ⭐ 5000746.27 | ⭐ 0 |
| ⭐ 2026-10-14 | ⭐ 01:55:34⇒01:55:49 | ⭐ 14369 | ⭐ 14369 | ⭐ +0.00 | ⭐ 21.98 | ⭐ -21.98 | ⭐ 5000746.27 | ⭐ 0 |
| ⭐ 2026-10-14 | ⭐ 02:00:01⇒02:00:54 | ⭐ 14376 | ⭐ 14381 | ⭐ +3.48 | ⭐ 33.00 | ⭐ ⚠️ 手数不匹配 | ⭐ 5000746.27 | ⭐ 0 |
--- H120_B ---
## 认证

两种方式，互不替代：

- 浏览器页面：邀请码登录后拿 `finagent_beta` cookie（HttpOnly / SameSite=Lax）。
- 本机程序化：`Authorization: Bearer fak_...`。
- ModelScope Docker 创空间：**不要用 `Authorization`**（平台占用该头），改用：

```http
X-FinAgent-Key: fak_...
```

网关同时接受这两种头；平台环境下优先用 `X-FinAgent-Key`。

生成 / 查看 / 吊销：

```bash
py -3.11 -m scripts.beta_setup --api-key-label reader --api-key-expires 2027-01-08
py -3.11 -m scripts.beta_setup --list-api-keys
py -3.11 -m scripts.beta_setup --revoke-api-key <id>
```
