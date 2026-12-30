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

===== H101 =====
--- H101_A ---
## 数据与结果
| 文件 | 说明 |
|---|---|
| `factor_panel.csv` / `factor_panel_wide.csv` | 20 品种因子面板 |
| `main_continuous.csv` | 比例调整主力连续 |
| `factor_tests.json` | RankIC/ICIR/分组/衰减 |
| `backtest_results.json` | 传统/单LLM/单Agent/简化多Agent/消融 |
| `full_agent_results.json` + `full_agent_blackboard.jsonl` + `full_agent_memory.jsonl` | 完整7角色结果、黑板、记忆 |
| `daily_sim_results.json` | 日频动态保证金/涨跌停模拟 |
| `stage2_analysis.json`、`llm_stability.json`、`statistical_tests.json`、`spa_results.json`、`oos_extension.json`、`archite
--- H101_B ---
## 0. 本件补的洞（原样引用）

§11.6 ① 的运行命令把 adapter 写成
`--adapter logs/tmp/_mc4/_arms_7b/arms_L0/s<seed>` —— **`<seed>` 是个空占位符**。
⇒ 若等学生数据出来再挑 seed，那就是**按结果挑 run**，是本仓明令禁止的评测污染
（[[work-style-no-picking-runs-by-seed]]）。必须在**任何一次学生调用之前**钉死。

===== H102 =====
--- H102_A ---
ope.ai
```

本地默认仍是 `'none'`。如果页面仍被拒，检查响应头：

```bash
curl -I https://<owner>-<repo>.ms.show/login
```

应看到 `Content-Security-Policy: ... frame-ancestors 'self' https://modelscope.cn ...`。
旧 bundle 需要重新上传并深度重启。
--- H102_B ---
三次事故 ＋ ⭐ §13.5.1 |
| ⭐ **时延自动探针** ✗ | ⭐ 引擎**自带** ✗：⭐ `orders` 终态／⭐ `margin>0`／⭐ `trades` 出现（⭐ 秒 ✗）✗ | ⭐ `_fcup_exec.py` ✓ |
| ⭐ ⚠️ 探针瑕疵 | ⭐ `trades` 判据含"⭐ 今日成交 >0 ⭐"半句 ⇒ ⭐ **当日第二笔必然假快** ✗ ⇒ ⭐ 只信 `orders`／`margin` | ⭐ 本窗口读码发现（⭐ 未改 ✗）|
| ⭐ 成本上限 | ⭐ 往返 **5 bps** ✗ | ⭐ 两份真单标定 |
| ⭐ 定尺 | ⭐ 止损 = ⭐ **1.5σ**（⭐ RV 预测 ✗）| ⭐ §13.7 · ⭐ 7/7 ＋ ⭐ 双向验证 ✅ |
| ⭐ go／no-go | ⭐ σ 分位 ⭐ **< 90% 才开新仓** ✗（⭐ ≥90% ⇒ ⭐ **no-go 是合法结果** ✗）| ⭐ `_fcup_size.py` · ⭐ 边界：⭐ 恰 90% 也算 no-go |
| ⭐ 硬限额 | ⭐ L1–L8（⭐ L3 已被用户指令解除 ⇒ ⭐ 其余六条不

===== H103 =====
--- H103_A ---
## 5d. 难度缩放 150 + 小增速 PEG 95：两条都未分离

- 难度电池 150（60 日收益/40 日波动/高 PE/低增速/极端杜邦）：学生 v4 **147/150（0.98）**、
  DeepSeek 代理 **144/150（0.96）**；b=6,c=3,Δ=0.02,McNemar p=0.51 ⇒ Q3 闸门（b−c≥15）不过。
  学生 3 条失败全是 JSON 走形（`{"dupont_turn": 0.57}`）；代理 6 条失败全在同一族（peg）。
- 追查代理的 6 条：pred = gold/100（如 69.39→0.69），**但只在硬电池的「示例 2.50」措辞下出现**。
- 立刻做 95 题**小增速 PEG 电池**（growth 0.18–4.93%、题面示例=实际 g、预注册）：代理 **95/95**。
  ⇒ 「PEG 标度错」**不复现**，是措辞依赖，⛔ 不能当族级能力结论。
- 结论：在已试的计算族上，学生系统与前沿推理代理都到顶；分离需要**代理真错的稳定条件**，目前没有找到。
--- H103_B ---
score,evidence,reasoning,counter_evidence,confidence,data_gap}` | S5 逐维评分行（dimension/score/scale/evidence_ids/formula/data_date/missing）+ S9 invalidation | `evidence` 新增可选字段 `evidence_id, available_at, unit`；旧解析器忽略新增字段 |
| `evidence[{指标,值,来源,data_date}]` | `evidence_ledger[{evidence_id,field,value,unit,data_date,available_at,source,quote}]` + `sections[].facts[].evidence_ids` | 旧字段可从 ledger 填充：指标=field，值=value(+unit)，来源=source，data_date=data_date；新增 `evidence_id` 供审计 |
| `data_quality{as_of_date

===== H104 =====
--- H104_A ---
| # | 活动 | 定义 | 标准 | 现状（证据等级） |
|---|---|---|---|---|
| A1 | 任务定义与契约 | 输入/输出/判分/信息条件 | 逐字节契约；同信息 | 多数面已写；选股/策略面定义错（已更正） |
| A2 | 成功标准与停止 | 什么算完成/停止 | stop_when；三值判决 | 已有；本轮补 stop_when |
| A3 | 适配路径选择 | prompt/RAG/工具/SFT/DPO | 先判仪器/能力 | 已判：检索→工具，计算→轨迹，判断→rubric |
| B1 | 数据采集 | 源/许可/时效 | 源可追溯；到期哨兵 | 部分（期货缺） |
| B2 | 数据治理 | PII/去毒/偏差/血缘 | 许可逐项核 | 未做（⬜） |
| B3 | 语料构造 | 目标形态/顺序/截断/去重 | 乱序；超长先量；零重叠 | 已证：块状塌缩、超长全丢、答案-only 弱 |
| B4 | 污染审计 | 训练 vs 冻结 | 13-gram/实体/时间 | 已有三查 |
| B5 | 知识注入 | 插件/表/检索 | 确定性、可
--- H104_B ---
```
⭐ 方向轨 ✗：⭐ **42 个族级检验** ✗ ⇒ ⭐ Bonferroni／Sidak 后 ⭐ **零幸存** ✗ ⇒ ⭐ **未检出任何"⭐ 证明的边 ⭐"** ✗
   ⚠️ ⭐ **表述铁律（⭐ 功效诊断 ✗ · ⭐ §13.13 ✗）** ✗：⭐ 我方样本 ⭐ **只能可靠检出 Sharpe ≥ 0.82**（⭐ 11.7 年 ✗）
      ⇒ ⭐ 而文献声称的商品因子多在 ⭐ **0.66~1.40** ✗ ⇒ ⭐ **大半在 MDE 之下** ✗
      ⇒ ⭐ 只能写 ⭐ **「⭐ 未检出（not detected ✗）」** ✗、⛔ **不得写「⭐ 不存在／不成立 ⭐」** ✗
      ⭐ 要检出 Sharpe 0.5 ✗ ⇒ ⭐ 需 ⭐ **31 年** ✗ ⇒ ⭐ 本机不可能 ✓
⭐⭐ **元审计（⭐ R916 ✗）** ✗：⭐ 20 个单检验的 p 值 ⭐ **不像均匀** ✗（⭐ KS p=0.004 ✗ · ⭐ p<0.05 有 **4** ｖｓ ⭐ 预期 1.0 ✗）
   ⇒ ⭐ 措辞只能是 ⭐ 「⭐ 样本内无可辨之边 ⭐」＋ ⭐

===== H105 =====
--- H105_A ---
凡 spawn ✗ ⇒ ⭐ `creationflags=0x08000000` ✓（⚠️ ⭐ 与 `DETACHED_PROCESS` 互斥 ✗）
⭐ 砖 41 ⭐ **"⭐ 日志里的 `price` 不是成交价 ⭐"** ✗：⭐ `order_truth` 返回的 `price` ✗
   ⭐ 取自 ⭐ `orders --json` 的 **`price` 字段** ✗ ⇒⭐⭐ ⭐ 那是【挂单价】✗、⭐ **不是成交价** ✗
   ⇒ ⭐ 实证 ✗：⭐ 日志写 ⭐ `EXEC_ENTRY_FILLED price 14216` ✗、⭐ 而平台 trades 记 ⭐ **14210** ✗
      ⇒ ⭐ 差 ⭐ **6 点** ✗ ⇒⭐⭐ ⭐ 教训 ✗：⭐ **成交价只信平台 `trades`** ✗（⭐ 往返表口径 ✗）✓
      ⭐ 推论 ✗：⭐ 若拿"⭐ 日志价 ⭐"算成本／滑点 ✗ ⇒⭐⭐ ⭐ **会算错** ✗（⭐ 本次会低估 6 点 ✗）✓
```
--- H105_B ---
## 8. 环环相扣（今天的实例）

```
定义错：单列排序 = 选股
  → 标准错：老师满分（49/50）被读成「老师强」/学生满分被读成「学生强」
  → 评测错：仪器分数进了「能力」表
  → 训练错：若照此造语料，训的是排序
  → 蒸馏错：把排序答案当选股知识
  → 推理错：部署时只会排表，不会选股
```
每一层都「看起来在工作」，且没有告警 —— 因为**没有一层在量「这件事该不该由模型做」**。

**治法**：定义层先过「代码能不能做」；标准层先过四条件；评测层先查空回复/自证/泄漏；训练/蒸馏/推理各自绑定到定义。

---

===== H106 =====
--- H106_A ---
- 通用入口/规则：`_mc4_teacher_clean.py`（content-only clean）、`_mc4_cot_audit_v3.py`（DeepSeek/通用 CoT 规则审计）、`_mc4_step_records.py`（S1–S11 step 切分）、`_mc4_step_buckets.py`、`_mc4_pit_gate.py`、`_mc4_split_manifest_v2.py`、`_mc4_audit_schema_adapter.py`。
- 本轮新增来源适配器：
  - `_mc4_dirty_data_clean.py`：i问财 deep 40 + WorkBuddy desktop smoke 的脏数据隔离；**其规则（未来日期、绝对词、EID/数值、空答、工具/冲突、context_dirty）对所有来源同样适用**。
  - `_mc4_adapt_iw_deep.py`：i问财 deep 的 S1–S11 文本→step_records；**切步/prefix/suffix/seq/stock split 规则与通用 `_mc4_step
--- H106_B ---
→p` ✗）| ⭐ ⛔ 未过（⭐ 1.512 ｖｓ 3.893 ✗）|
| ⭐ **E34** | ⭐ **A 3/18 ／ B 3/18** | ⭐ ⛔ 未过（⭐ 4.128 ／ 3.044 ✗）|

⭐ **方法学结论（⭐ 新 ✗）**：⭐ 在【族级无效应】的族里 ✗，⭐ 单格过 §二-② 的基础率 ⭐ **≈ 13~17%** ✗
　⇒ ⛔ **「某格过了 OOS」本身不是发现** ✗ ⇒ ⭐ 必须配 ⭐ **族级多重比较闸** ✓

⭐⭐ **`ag`×E1（⭐ 用户指令 ② ✗）⇒ ⛔ 多重比较可解释 ⇒ ⛔ 不收束** ✗（⭐ 新件 `logs/tmp/_fcup_v2_e1_char.py` ✗）：

===== H107 =====
--- H107_A ---
### 7.3 ⭐⭐⭐⭐⭐ 【2026-10-14 00:2x 补完】OOS 分段 ＋ 两件新判决（⭐ 本窗口 ✗）

| ⭐ 维度 | ⭐ §二-② 通过（⭐ OOS 分段 ✗）| ⭐ 族级判决（⭐ 未变 ✗）|
|---|---|---|
| ⭐ **E1** | ⭐ **1/8**（⭐ `ag` ✗）| ⭐ ⛔ 未过（⭐ 2.943 ｖｓ 4.066 ✗）|
| ⭐ **E3** | ⭐ **0/8** | ⭐ ⛔ 未过（⭐ 2.914 ｖｓ 3.901 ✗）|
| ⭐ **E14** | ⭐ **1/17**（⭐ `fu` ✗）| ⭐ ⛔ 未过（⭐ 2.278 ｖｓ 4.367 ✗）|
| ⭐ **E24b** | ⭐ **2/8**（⭐ `rb→hc` ／ `y→p` ✗）| ⭐ ⛔ 未过（⭐ 1.512 ｖｓ 3.893 ✗）|
| ⭐ **E34** | ⭐ **A 3/18 ／ B 3/18** | ⭐ ⛔ 未过（⭐ 4.128 ／ 3.044 ✗）|
--- H107_B ---
## 数据与口径

- 数据：`<EXCLUDED_DATA_ROOT>/database/market_data.db`，只读。
- v3 决策时点：前一日 amount 选池；当日 open/pre_close 定价；前一日 volume
  做参与率；当日 volume=0 判停牌（只用“是否为零”，不用量级）；
  不使用当日 close/全天 amount/全天 volume。
- v1 因前视偏差作废；v2 未按预注册窗口（5 天便利样本），只作探索性记录。

===== H108 =====
--- H108_A ---
| v1.5，00:50 | `905aea45e5e63985cb8ada1cf49f5f2fd0b44272a6d24dbfa0387e026b25e43a` | PIT/复权/PE-PB 口径；引用 DB 实测 |
| `docs/mc4-compliance-20261216.md` | v1.5，00:58 | `4fc7f51e864905d0b0e67ca75619804fccc27e2398bb916c9c6bff749b8cebee` | 合规/许可/隔离边界 |
| `docs/mc4-capability-matrix.md` | 2026-12-12 更正 | `5b85f84c98392e2ccef1132109937a684dd51f0f6659938f3becdd41929dee1c` | 能力矩阵 12 行；含「不管」清单与饱和面说明 |
| `docs/mc4-teacher-roles-20261215.md` | v1.5 | 未在本轮哈希表 | 教师角色/两轨边界 |
| `docs/mc4-conclusion-ledger-20261214.
--- H108_B ---
RN39/PASS23，legacy_qfq 隔离 | `_mc4_step_records.py`（S5 dimension_blocks/prose 识别、静态 suffix、只 target 计 loss）、`_mc4_step_buckets.py`（题级/步级分开）；`_v3_step_records.jsonl` 旧快照 748（source：iw 650/ds 98；含旧 iw，全 train，只作历史）；v3 CoT train 20q/367 steps、dev 5q/92 steps | **历史/辅助**；仅 PASS 项可作补充；PIT 主表另走 PIT gate；不能称主训完成 |
| DeepSeek audit-extension（Call1/Call2 S1–S11） | `dsz_*` 采集（`_mc4_ds_audit_collect.py`） | raw 不存 reasoning 明文；记录 model/prompt_sha/pit_hash/finish_reason/truncated/parse_fail/retry/usage/cache_

===== H109 =====
--- H109_A ---
#### M4. 市场宽度维度在回测层缺席
- **位置**：`_backtest_series` 无宽度项；regime 分面只有 MA200 + 回撤深度
- **现象**：09-10 二八分化（指数涨但 4200 只跌）这种「指数失真」状态，回测的 regime 分面看不到。`market_state_daily` 宽度已修（见 [[finagent-index-vs-breadth-blindspot]]），但因子回测的 regime 维度没接宽度。
- **修复**：= #197（把宽度加进 dt_inst_net 的 regime 分面）。
--- H109_B ---
## 二、两臂超参（除目标外全同）
`r=16, α=32, dropout=0.05, seq=1536, lr=1e-4, epochs=2, grad_accum=4, warmup=3%, seed=20261019, --bf16-frozen, --loss-chunk 256（显存修复，数学等价，CPU 自证 maxdiff 2.38e-07）`

===== H110 =====
--- H110_A ---
### 2.1 公平协议（缺一不算「超越」）
1. **同信息**：老师与学生拿到同一文本/表格/工具描述（或都闭卷）；
2. **只评内容**：不评工具命名、输出格式、字段顺序；
3. **零重叠**：eval 与训练的实体与模板都不重叠；
4. **语义错**：老师的错误必须是语义/判断错（⛔ 末位/格式/检索缺失/空回复）；
5. **预注册**：判据在训练前写死；老师若学生训练过，给 few-shot；
6. **不调 rubric**：不因学生表现改阈值。
--- H110_B ---
### 14.5 ⚠ 新增披露：**行业字段是单时点快照 ⇒ 分类前视**（`[我]` 一手，2026-10-02）

- 行业住在 `stocks.industry_sw_l1/l2/l3`（⚠ 另见 `limitup_pool_daily.industry`）。
- ⚠⚠ `stocks.updated_at` **全表只有一个值 = `2026-09-01 20:23:01`** ⇒ 它是**当下快照**，
  **没有历史版本**；而事件跨 **2016–2026**。
- 覆盖率：事件载体 5,803 只里 **5,544 只有行业（95.5%）**，**259 只（4.5%）无行业**。
- ⇒ ⚠ §1.3 的「**公告月 × 行业内**稳健 z」把 **2026 年的行业分类套到 2016 年的事件上**
  = **分类前视**（申万分类本身历经过修订，本库未回填历史分类）。

**冻结的处理规则（⛔ 跑之前定）**：
