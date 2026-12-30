你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。

规则：
1) 只依据给出的文本，不引入外部知识。
2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
{"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}


下面是本批源文本：

===== B099 =====
[文本1]
# §6 修订 1（2026-10-28 12:2x，⛔ 任何 A1 都还没跑）· §1 的 A1 **收益前提被实测否证**

⭐ 本节按「改干预 ≠ 改判据」处理：**E1–E5 与噪声带口径一个字没动**，改的只是「A1 到底做什么」。
触发它的是一次**当场做掉的证伪检验**（我 08:5x 亲口说「一小时内可见」的那条）。
[文本2]
## 4. 证据/产物（原始文件）
| 产物 | 关键读数（文件读出；E0/E1 见下） |
|---|---|
| `logs/tmp/_mc4/_v2_d1_manifest.json`（01:30） | `records_used` 15；`total_samples` 200（5 条 ds_v2_pro_json_* + 10 条 dsx_*）；`task_type_counts` schema_dim_block 185 / weights_pair 15；rule_version `d1_build_v2.2_20261216_v2split_maxdate_2024-06-30` |
| `logs/tmp/_mc4/v2_d1_raw/raw.jsonl` | 200 行（实测 `wc` 等价计数）——**与框架 v1.6 文中「当前 v2_d1_raw 70 样本=5 memo」不是同一快照/版本，需回查历史** |
| `logs/tmp/_mc4/_v3_d1_schema_manifest.json`（02:30） | `records_used` 25；`to

===== B100 =====
[文本1]
「A 轴 / 行业槽 / exec_check 族」**不是同一个东西**。⇒ 剩下的问题**不再是「它们合不合法」，而是「胜出阈值按几把算」**：脚本的判据是**绝对数 2**（`win_lenses >= 2`），分母随 `--tasks` 在 **3 / 5** 之间变 ⇒ **2/3 = 67% vs 2/5 = 40%**，同一份证据因少给一个参数而被判得更严。见台账 `A164`（⛔ 阈值取 2/3 还是 2/5 尚未裁，但「分母随参数漂」这一半已定为缺陷）。〕
[文本2]
## 三、「动态约束」设计提案（用户核心诉求，先设计不实现）

> 「因子要在动态约束下才能不断成长进化」——当前系统的约束（覆盖率/容量/成本/选股比例）全是静态常量，等价于「在固定环境里挑赢家」，而非「让因子在变化的环境里持续证明自己」。

三层动态约束（从易到难）：

===== B101 =====
[文本1]
## 6. 版本/重复关系（不删除，标关系）
- 框架：`mc4-distill-training-framework-20261215.md`（v1.0→v1.6 同一文件追加版本行）为主；`mc4-deepseek-cot-distill-v2-20261216.md` 是专项设计；`mc4-eval-preregistration-20261216.md` 是评测子规范；旧/新有重叠条款，需建唯一阈值表。
- 解剖台：11-26 36 格审计 → 11-30 70 格矩阵「覆盖清单，不替代 36 格判决」→ 12-11 判决 → 12-12 更正 → 12-12 R1–R4 剖析；**不是同一分母**（36 vs 70 vs 能力矩阵 12 行 vs 金融面）。
- 马拉松：10-28 方案 → 10-31 形式化 → 11-01 spec → 11-02 综合 → 11-03..05 多份；跨文件计数/分母不同（15/16/23 面），不能相加；10-31 明确「本文未重跑」多处。
- 新旧 schema：canonical `v2-13dim-1` 冻结保留；`audit_e
[文本2]
# 表数（⚠ 只读）
python -c "import sqlite3;c=sqlite3.connect('file:<EXCLUDED_DATA_ROOT>/database/market_data.db?mode=ro',uri=True);print('用户表',c.execute(\"select count(*) from sqlite_master where type='table' and name not like 'sqlite_%'\").fetchone()[0])"

===== B102 =====
[文本1]
on(盘中) / AgentOrchestrator(盘后)
研究层:     factor_library(25因子) + factor_backtester(10闸门) + factor_researcher(研究员化) — 唯一活 alpha 杠杆
模拟层:     PaperPortfolio + PaperBroker(T+1/涨跌停/印花税/滑点) + DualPortfolioManager(5铁律) + Backtester ‖ ExecutionLedger(执行轨 exec_*)
记忆层:     AgentMemory(SQLite向量嵌入) + ForgettingCurve + 复盘归因(attribution) + 学习官(learning_officer) + 记忆审计
```
[文本2]
erdict.py --sub-axis V11_scope` 存在但在这批产物上 `rc=1`，**那次动作没有落成命令**；且该轴**在天花板**（Wilson 上界 = 1.0）⇒ 即使补上账行也不承载信息 | census `rc=0`；`grep -c V11_scope CLAIMS-EVIDENCE.csv` = **0** |
| 13 | 服务化/观测 | §2.2 行13、§4.4 | **recomputed** | **有** | `evals/run_p3.py` 里的一个**计时器** | **没做**（缺的是计时器，⛔ 不是通路：HTTP 客户端在 `:491`） | census `rc=0` `NOENTRY 服务化/观测` |
| 14 | 版本管理 | §2.2 行14、§4.5 | **recomputed** ⬆ | 无 | — | 已写清（**今日由 reprinted 转正**；仪器 2026-10-20 就在盘上） | `version_face_reading.py` `rc=0`，逐字 `R_nf4 vs M_nf4 n=203 28

===== B103 =====
[文本1]
工具** | 36/36 | **12/12** | 24/24 | **72/72 = 1.000** |

**3 条失败 = 3 条我的题面缺陷，零条真错**（与 §9 的 10/11 同族）：

1. v1 的 2 条（`TSLA` / `0700.HK`）：工具 schema 只写「某只股票」，**prompt 里从没说过只覆盖 A 股**
   ⇒ 调 `query_market_data` 是**可由题面推出**的行为。修法：把覆盖范围写进全部 tool_call 题面
   （⛔ 只写进 no_tool 那 24 条 = 在 prompt 里标出「这题是不调用题」，准则 21）。
2. v2 的 1 条：模型答 `get_latest_policies(limit=10)`，而它的描述逐字是「获取最近政策事件」
   ⇒ **两个工具都成立**，原金标只认 `get_recent_news` = 我的题错。修法：`tools` 接受两者，只钉 `limit=10`。
[文本2]
## 5. 方法学更正（今天踩到的两个坑）

1. **空回复 ≠ 老师弱**：DeepSeek 选股首轮 22% 是 reasoning 吃光 300 token（content 为空）；修预算后 98%。
2. **评分器 bug**：妙想裸码 vs gold 带后缀 ⇒ 0 重叠；归一化后 31 ok/50。所有新评分器必须先做「已知坏样本」自证。

===== B104 =====
[文本1]
| # | 面名 | 原标签（A5「谁在判」格首标记，逐字） | 新标签（第三轴：在不在自动通路上） |
|---|---|---|---|
| 1 | 设计（元面） | `✅ G10（16/16 双向）` | **⚠ 手动路** —— `a5_llm_instantiation.py` 得人敲；⛔ 不在钩子/计划任务里 |
| 2 | 蒸馏 | `⛔ 无` | 不变 |
| 3 | 结构 | `⛔ 无` | 不变 |
| 4 | 部署 | `⛔ 无`（serving 面） | 不变 |
| 5 | 语料/数据构建 | `⛔ 无` | 不变 |
| 6 | 对齐/RLHF | `⛔ 无` | 不变 |
| 7 | 推理/解码 | `✅ 判据有`（`scripts/mc4_decode_guard.py`） | **⛔ 零调用者** —— 连手动入口都没有，全仓只有它自己的 usage 行 |
| 8 | 评测/课程 | `✅`（`four_arm_verdict.py`） | **⚠ 有路，路没人走** —— 唯一调用者是 `_chain_four_arms.sh:175`，而**那条
[文本2]
30/30、pe_premium 18/30 vs 30/30、peg 28/30 vs 30/30、dupont 5/30 vs 30/30。
  **b=0, c=47, Δ=−0.313, McNemar p≈0 ⇒ 闸门 FAIL**；vol 学生错 2/30（>1）。
- 失败逐条：dupont 25 条、pe 12 条、ret20 6 条集中在**选错行/选不全**（computed None 或配错行），
  不是算子算术错（同口径代码在 dev 上一族 8/8）。⇒ 当前 7B 的瓶颈是**指认实体/选行**，不是算。
- 诚实结论：**对强推理代理无超越**；本轮「计算面超越」只能作为**对 i问财 产品**的描述性结论。

===== B105 =====
[文本1]
| 模块 | 文件 | 职责 |
|---|---|---|
| 任务/数据视图 | `src/thesis/data_view.py` | PIT 按日切片、前一日池与 volume、当日 open |
| 约束适配 | `src/thesis/constraints_adapter.py`、`hard_gates.py` | T+1/整手/涨跌停/ST/时段/tick/停牌/参与率，按 gate_id 去重 |
| 四角色编排 | `src/thesis/orchestrator.py`、`feedback.py`、`fsm.py` | 生成—校验—反馈—修正；有界迭代；FSM 安全不变量 |
| 实验与复核 | `scripts/run_thesis_experiments.py`、`scripts/thesis/analyze.py` | 7 臂、指标、重算 summary、预注册/代码/config 哈希校验、跨臂 task_id 集一致性、结果 JSON/CSV |
| 公测展示 | `scripts/beta_gateway.py`、`src/research/ui_ki
[文本2]
## 2. 仪器

- **开卷面 30 题**（10 lookup / 10 multi-hop / 10 calc，A 股，2026-12-11）：金标全部 DB 复算；三臂
  闭卷 / 开卷（DB 行渲染）/ 错上下文（同形状换内容）；判分 0.5% 容差 + 按题面「保留N位」的 strict；
  memorized = 开卷对且错上下文也对。
- **开发电池 40 题**（5 族×8：ret20 / vol / 行业PE溢价 / PEG / 杜邦周转）：真实量、代码金标、口径钉死。
- **确认电池 150 题**（5 族×30，2026-12-10，与 dev/训练股票/日期全不重叠；预注册 `_battery_prereg_v1.json`，
  sha256 6b8c434e…）。
- 老师：i问财（产品，自带数据+工具；同证据=把 DB 行贴进题面）；DeepSeek 代理（temp 0，同证据，单次）。

===== B106 =====
[文本1]
## 本机验收状态（2026-12-08）

- 本机**未安装 Docker**，所以没有执行 `docker build`；Dockerfile 只做了
  静态检查（CMD JSON、端口、无 DB/secret）。
- 已用同一份 `dist/ms_docker/app` 在 loopback 以 `--from-env` 启动：
  - `FINAGENT_BETA_API_KEY` → `/api/v1/health` 200；
  - `FINAGENT_BETA_INVITE_CODE` → `/login` 302；
  - 页面/API 读取 bundle 内 `panel/*.json` 正常。
- ModelScope 平台构建、休眠、公网 URL 仍需账号/实名/secrets 后实测。
[文本2]
### 4.1 约束引擎

复用 `src/simulation/constraints.py` 的 `validate_order`、`check_t1_constraint`、`check_price_limit`、`check_st_stock`、`check_board_lot`、`check_sell_lot`；新增 `src/thesis/hard_gates.py` 的交易时段、集合竞价、tick size、停牌、参与率。`constraints_adapter.py` 组合 `constraints.validate_order` + hard gates，并按 `gate_id` 去重；费用只在纸面仿真 `paper_sim.py` 中计算，不参与校验（⛔ 不写不存在的 `pretrade.check` 路径）。

===== B107 =====
[文本1]
# ⭐⭐⭐⭐⭐ PandaAI 期货大赛 —— **最终交付**（2026-10-08 · 39 轮工作汇总）

> ⚠ **本文是【唯一权威汇总】** ⇒ 其它 60+ 份文档是过程留痕（⚠ 含多次自我纠正）
> ⚠ **凡本文与旧文档冲突，以本文为准** ✓
> ⛔ **本文不打印任何凭据值** ✓

---
[文本2]
> ⚠ 解释器：`get_tool_registry()` 需要 `structlog`，只有
> `/c/Users/<USER>/venvs/train-qlora/Scripts/python.exe`（3.11.9）有；
> 裸 `python`（3.14.6）报 `ModuleNotFoundError` ⇒ **报 rc 必须先说哪条 python**。

**13 个工具**：`query_market_data` · `query_index_data` · `get_portfolio_status` ·
`get_portfolio_history` · `search_news` · `get_recent_news` · `get_latest_policies` ·
`search_iwencai` · `query_iwencai_stocks` · `get_stock_industry` · `get_related_stocks` ·
`get_industry_stocks` · `get_industry_distribution`。

---

===== B108 =====
[文本1]
去膨胀** | `DSR ≥ 0.95`（T = 累计搜索次数） | 多重检验 / 搜索自欺 |
| 8 | 覆盖率哨兵 | 覆盖 `≥ 20%` | 拿覆盖子集冒充全宇宙 alpha |
| 9 | 缺失机制随机 | 覆盖子集无市值/行业/ST 系统偏倚 | 覆盖子集是个「别的因子」 |
| 10 | 数据契约 | 时点宇宙 / 价格健全 / 因子有限，任一违反 = 数据 bug | 脏数据当信号 |
[文本2]
T v2 设计；引框架 v1.5/v1.6、advisor notes、文献 |
| `docs/mc4-eval-preregistration-20261216.md` | v1.5，02:20 | `93244f00f59bd5bae7d6fec73326ab5e3d610e4aa72e3f8d9e1d6df68e14c8a9` | 评测预注册；含样本量/阈值/judge 条款（有候选不一致） |
| `docs/mc4-audit-schema-map.md` | v3，02:20 | `8c91895d93e60d7f5b0a4ea37c310b6e3165e915bbea715c6b62a7ae11312f8d` | canonical ↔ audit_extension ↔ PGRS 映射 |
| `docs/mc4-pit-calibre-map-20261216.md` | v1.5，00:50 | `905aea45e5e63985cb8ada1cf49f5f2fd0b44272a6d24dbfa0387e026b25e43a` | PIT/复权/PE-PB 口径；

===== B109 =====
[文本1]
## §7.1 发生了什么

§6 说「唯一真正的杠杆是让多行在同一个前向里并行」，并用 `每步 = Σ b·n^3`（p=3.0, b=3.44e-8）给出
k=2 ⇒ 1.9× / k=4 ⇒ 3.6× 的上界。**这台尺子本身被同一份训练日志否证了**（台账 §43）：

- 同一个块（行 token 和 8086）在**第 0 轮**（步 2，01:13）用 **72 s**，在**第 1 轮**（步 131，09:16）用 **520 s**。
- 短块（Σn≈2.6k）从 01 时到 11 时**一分钟都没慢**（30 s → 30 s）。

⇒ 步时**不是** token 数的函数。它是「token 数 **×** 一个随时间/显存状态漂移的费率」。
⇒ §6 那条 `Σ b·n^p` 是把**两个簇**（短块不触顶、长块触顶）拟合成一条幂律，⚠ 而幂律只是那条阶梯的外衣。
[文本2]
### 7.1 ⭐ 两次"对照"手法（⭐ 本页方法学价值最高 ✗）

| ⭐ 手法 | ⭐ 用在 | ⭐ 结果 |
|---|---|---|
| ⭐ **同期对照** ✗ | ⭐ E24 | ⭐ 同期 t **+19~+45**（⭐ 机械 ✗）ｖｓ ⭐ 真滞后 **≈0** ⇒ ⭐ **证明无 lead-lag** ✓ |
| ⭐ **双版本对照** ✗（⭐ 含 \|ret\| ｖｓ ⭐ 纯量 ✗）| ⭐ E34 | ⭐ A 4.13 ｖｓ ⭐ B 3.04 ⇒ ⭐ **陷阱存在但未触发** ✓ |

===== B110 =====
[文本1]
。
4. 设置上述 Secrets。
5. 点击发布/上线/深度重启；查看构建日志。
6. 打开 `https://modelscope.cn/studios/<user>/<studio>`，检查：

- `/healthz` 200；
   - `/` 需要邀请码登录；
   - `/api/v1/health` 使用 `X-FinAgent-Key: fak_...` 200；
     ⚠ 平台占用 `Authorization` 头，Docker 创空间不要用 Bearer；本机仍可用。
     ⚠ 平台会把自己的 Bearer 注入 studio 子请求；网关只把 `fak_` 开头的
     Bearer 当应用 key，其余 Bearer 一律忽略并回落到 cookie。
     否则站内对话/设置会 401 `unauthorized_malformed`。
   - 页面有 `as_of`、`paper_pending`、`live=0`、`WEAK_PASS`；
   - 无 8888/8899/8900 链接。
[文本2]
```
⛔ 用 LLM／Agent 直接做方向决策 ✗ ｜ ⛔ 日内高换手 ✗（⭐ Yang et al.：⭐ 扣费后不成立 ✗）
⛔ 组合权重优化 ✗（⭐ 没有可组合的有用成分 ✗）｜ ⛔ 波动率目标／regime 切换当收益来源 ✗（⭐ Cederburg et al. ✗）
⛔ 裸多空跨夜（⭐ 无预注册 ✗）✗ ｜ ⛔ 代理口径"过关" ✗（⭐ 只能排雷 ✗）
⛔ **按 1/σ̂ 缩放仓位** ✗（⭐ 回撤判据 0／7 ✗）｜ ⛔ 用**日线级**外盘数据交易夜盘 ✗
⛔ **拿「单样本尺子」的结果当结论** ✗ —— ⭐ 本窗口抓出 **5 次**"⭐ 好得离谱 ⭐"✗ ✓
⛔ **挑 p 值立项** ✗ —— ⭐ 多次拒绝 p≈0.0002~0.0015 但**方向与预注册相反**者 ✗
⛔ **因「反复出现」而下注** ✗ —— ⭐ carry 族弱正模式**不是边** ✗（⭐ 门槛 p<0.002 ✗）
⛔ **加仓／摊平／扛单** ✗ —— ⭐ 额度不设限**不改变**这一点 ✗
⛔ **换品种前不加时段表** ✗ —— ⭐ 否则时段闸会保守拦下（⭐ 安全但会 no-

===== B111 =====
[文本1]
### 1.2 不是什么

- ⛔ 不是问答对（问答分数 ≠ 决策后果）；
- ⛔ 不是「单列排序取前 10」（那是**仪器**，代码该做的事）；
- ⛔ 不是同文阅读复述（阅读 ≠ 事件影响）；
- ⛔ 不是末位算术（舍入不是能力）；
- ⛔ 不是「老师答错一题」的集合（那是题面构造，不是系统能力）。
[文本2]
# 验证标准：10 道闸门 + 防自欺机器

这是 FinAgent 用「最严标准」判一个因子生死的完整定义。核心思想：**任一闸门不过 = 整体 FAIL**，
避免「只盯单指标（如 test 超额）」的爬榜式自欺（AAR 几何平均计分的教训）。

---

===== B112 =====
[文本1]
**：`factor_backtester.py` / `factor_library.py` 抽取自私有项目 FinAgent，
  依赖 `pandas`/`numpy` + 一个本地 SQLite 市场数据库；**不能脱离 FinAgent 独立运行**，
  开源的是「标准」和「结论」，不是可一键跑通的独立回测器（数据不在仓库里）。
[文本2]
-3.11 -m scripts.beta_setup --list-api-keys
py -3.11 -m scripts.beta_setup --revoke-api-key <id>
```

只存 SHA256；key 只打印一次；`revoked=true` 或过期后立即 401；没有 `read`
scope 返回 403。
