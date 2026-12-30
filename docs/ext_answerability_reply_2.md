# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份新领域 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"EA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "当新旧两期覆盖矩阵不能直接相减、其差异只代表测量仪器变化时，如果 14 个构念中有 8 个的教师单票期望已经恰好等于 1，为什么整把尺的胜出上限只有约 0.43，而且学生接近满分时最可能打平？",
>   "gold_answer": "两期矩阵之差是仪器差而非系统差，不能当成系统进步。那 8 个构念上学生最好也只能达到 1.0，因此 Δ′≤0 恒成立；整把尺的正向只能来自剩余 6 个，并被 8 个零值稀释，所以理论上界为 6/14≈0.43，学生接近满分时最可能得到平局。",
>   "contexts": [
>    {
>     "chunk_id": 1130,
>     "text": "token；该上限由服务端配置，调用方不能覆盖。\n- 接口固定返回市盈率 TTM/MRQ、市净率 MRQ、市销率 TTM 和市现率 TTM 五个估值指标，不提供历史估值、分页、指标选择或高低估结论。\n\n<a id=\"接口\"></a>\n\n**接口**\n\n| REST 端点 | 说明 |\n|---|---|\n| `GET /api/a-share/valuations/snapshot` | 批量查询 A 股最新估值快照 |\n\n<a id=\"a股估值快照\"></a>\n\n`GET /api/a-share/valuations/snapshot`"
>    },
>    {
>     "chunk_id": 1109,
>     "text": "，正数表示上升，负数表示下降；上游缺失时为 `null`。 |\n| `rank_trend` | string | 排名趋势：`up` / `down` / `flat` / `unknown`。 |\n\n<a id=\"special-data-skyrocket-list--约束与错误\"></a>"
>    },
>    {
>     "chunk_id": 1580,
>     "text": "t (`scripts/analyze.py corr`). A \"new\" factor correlating 0.85\nwith one you already hold is not new.\n\n**Falsify.** State what would disprove the finding, then test that: exclude the smallest 20% by\nmarket cap, split by calendar year, vary the lookback by ±50%, change the rebalance cycle. Record\nfalsified ideas so they stop coming back."
>    },
>    {
>     "chunk_id": 366,
>     "text": "## 关键边界\n\n- 连板天梯每个板位只有有限覆盖，不等于全市场涨停总数。\n- 涨停池不含炸板记录和行业字段；页面只能展示涨停池、原因分布及天梯有限样本。\n- 未知格用缺失状态表达，不将缺失当作0。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 741,
>     "text": "| 用户意图                                   | 首选命令 / 路由                                        |\n| ------------------------------------------ | ------------------------------------------------------ |\n| 单票历史日线/K 线                          | `market history`；`--source auto` 会在本地覆盖时走本地 |\n| 实时或分页行情快照                         | `market snapshot`                                      |\n| 集合竞价实时/终态快照                      | `market auction-snapshot`                              |\n| 集合竞价短期基准"
>    },
>    {
>     "chunk_id": 1599,
>     "text": "## 核心流程 Core Workflow\n\n用户在一次会话里第一次调用本技能时，先按下面的顺序走完再开始挖掘。不要跳过去写公式，\n第 3 步之前不要花任何算力。\n\n**0. 先检查 CLI 新鲜度。** 在体检和任何账号操作前，读取本机 `pandaai-cli` 版本，并与用户提供的 CLI 文档、\n官方发布信息或当前可安装版本比较。发现新版本时先报告版本差异和潜在的参数、返回结构或计费变化，征得用户同意后再升级；\n升级后重新跑体检和离线自检，不要在未确认兼容性时用新旧 CLI 混跑。通过 `uv` 安装时用\n`uv tool upgrade pandaai-cli`，通过 `pipx` 安装时用 `pipx upgrade pandaai-cli`；都不能静默执行，\n要汇报结果并确认 `balance` 仍然成功。"
>    },
>    {
>     "chunk_id": 1058,
>     "text": "# 宽表（每列一只票）\nclose_wide = panel.pivot(index=\"date\", columns=\"thscode\", values=\"close\")\nvol_wide   = panel.pivot(index=\"date\", columns=\"thscode\", values=\"volume\")\n```\n\n经验规则：N（标的数）> ~200 或要\"全市场\" → 用 `get_panel`，比拼很长的 `IN (...)` 更快也更省。N < 100 用 `get_daily(list, ...)` 就够。"
>    },
>    {
>     "chunk_id": 1655,
>     "text": "x(Turnover_month, 0.3)\n       × SR_ann × (1 - 1.2 × MaxDD_month)\nNC = min(max(rawC / 0.6, 0), 1)\n~~~\n\n- N 是当月组合与基准均有效的交易日数；组合和基准分别复合、分别年化，最后相减。\n- Return_daily 是扣除交易成本后的组合日收益，不是每日超额收益；无风险收益按 0。\n- 样本少于 2 个或样本标准差为 0 时，SR_ann = 0。\n- Turnover_k = sum(abs(w_new - w_old)) / 2；Turnover_month 是当月所有统一调仓日 Turnover_k 的总和，可超过 100%。\n- 非统一调仓日换手为 0；首建仓、最终清仓和现金变化按实际买卖金额计成本，不能机械乘 2。\n- MaxDD_month 使用当月日频组合净值曲线；每个自然月组合和基准净值从 1 重新计算，但真实持仓跨月延续，不虚拟清仓或重复扣成本。\n- 当 1 - 1.2 × MaxDD_month 小于 0 时，最终边界以平台后台实现为准；本地代理应显式标记该不确定性。\n- 月末数据完整后才正式结算；缺少必要日账本的月份不入账。"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1629,
>     "text": "**给用户的两条选择建议。** 默认走 `A-first`：把近 5 年 A 代理尽量做高，同时不接受扣成本后明显为负的多头端。\n用户也可以明确选择 `B-regime`：承认可能牺牲 A，专门选择在与当前环境相似的历史阶段表现更好的因子，并记录\n环境定义、样本长度和失效条件。两条路径都是提交前的研究筛选；最终只进入同一个正式因子池，未来新增记录才是 B。"
>    }
>   ],
>   "jid": "EA09"
>  },
>  {
>   "query": "在逐层logit lens诊断中，判断答案位于中层的阈值是什么？用manifest校验现有schema pilot时，为何出现系统提示不一致的报错，元数据写成了哪套旧提示？",
>   "gold_answer": "答案在L<20时若比随机token高≥0.5 nat，则判为中层计算；报manifest_system_mismatch是因manifest的system_prompt仍写RAW_SYSTEM旧代码提示，与raw语料里的系统提示不一致。",
>   "contexts": [
>    {
>     "chunk_id": 1109,
>     "text": "，正数表示上升，负数表示下降；上游缺失时为 `null`。 |\n| `rank_trend` | string | 排名趋势：`up` / `down` / `flat` / `unknown`。 |\n\n<a id=\"special-data-skyrocket-list--约束与错误\"></a>"
>    },
>    {
>     "chunk_id": 150,
>     "text": "Skill 中的能力快照用于意图识别、工具选择和参数避错；当前连接的 `tools/list` 只用于确认工具是否实际存在，以及调用时的参数名、类型、必填项和枚举是否发生变化。不要在每次请求前重复读取所有 schema。"
>    },
>    {
>     "chunk_id": 1642,
>     "text": "## 统计纪律\n\n- **多重检验。** 在同一份数据上测 N 个因子，小 p 值必然出现。候选到 100 个左右时，\n  名义上的 p < 0.05 毫无意义；用 p < 0.05/N 做粗筛。`batch.py` 会打印这个阈值，但 N 默认只算当前文件——\n  研究跨了多个文件时，用 `--hypotheses` 传入累计数，否则阈值每批都重置一次。\n- **留出样本。** 受服务端实际上限限制，样本外意味着在挖掘前预留一段不重叠区间，把幸存者重建为新的因子对象，\n  确认符号和幅度都站得住。\n- **保留失败记录。** 它们是校正的分母。\n- **少数不相关的轴优先。** 相互相关 0.9 的五个因子，本质上是一个因子加了四道手续。"
>    },
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 1066,
>     "text": "## 错误模型\n\n| 异常 | 原因 |\n| --- | --- |\n| `ValueError(\"adjust must be ...\")` | `adjust` 不是 `none` / `forward` / `backward` |\n| `RuntimeError(\"schema version mismatch ...\")` | DB 是其他版本的包建的；用 `python python/bootstrap.py` 重建 |\n| `duckdb.IOException` | DB 文件不存在 / 被锁；检查 `data/market.duckdb` 是否存在、是否被别的进程占着 |\n| `duckdb.CatalogException` | 视图 / 表缺失；跑 `marketdb init` 或 `rebuild-views` |\n| `duckdb.BinderException` | 列名不存在；跑 `marketdb describe` 确认 schema |"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 832,
>     "text": "## 输出契约\n\n- 命令执行成功以进程退出码 0 和 `ok: true` 为准；业务验收还应检查命令结果，例如质量检查的 `data.ok`、目标窗口、样本和行数。\n- 错误以非 0 退出码和 `ok: false` 为准；读取 `error.code`、`error.category`、`error.hint`。\n- 需要诊断时使用 `--debug`；已脱敏的 request ID 与堆栈位于 `meta.diagnostics`，非预期内部错误的预填问题链接位于 `error.report_url`。\n- HTTP 429/502/503/504 优先于响应体中的业务错误信封进行有界重试；耗尽后返回 `UPSTREAM_HTTP_<status>`。\n- 不要按上游旧格式 `code == 0` 判断成功。"
>    },
>    {
>     "chunk_id": 1001,
>     "text": "| 现象 | 原因 | 处理 |\n| --- | --- | --- |\n| `marketdb: command not found` | 包没装 | `pip install -e ./python` 或 `python python/bootstrap.py` |\n| `data/market.duckdb` 不存在 | DB 没建过 | `python python/bootstrap.py` |\n| `update-daily` 报\"落后超过阈值\" | 本地 DB 落后 > 7 个交易日 | 下新 parquet → `python python/bootstrap.py --prefer-local`，**或**把 `.env` 里的 `MARKETDB_MAX_LAG_TRADING_DAYS` 调大 |\n| `update-daily` 报 `missing API_KEY` | `.env` 没配 | 在 `.env` 设 `API_KEY` + `BASE_URL` |\n| `validate` 退出码 1 | 至少一项 error 级别校验失败 | `market"
>    },
>    {
>     "chunk_id": 1002,
>     "text": "` | `.env` 没配 | 在 `.env` 设 `API_KEY` + `BASE_URL` |\n| `validate` 退出码 1 | 至少一项 error 级别校验失败 | `marketdb validate --json` 看 `issues[].detail` |\n| `get_daily` 返回 0 行 | thscode 后缀不对（`SH` / `SZ`）或日期范围没数据 | 用 `db.get_symbols()` 或 `marketdb describe` 查 |\n| `python/bootstrap.py` 检测到本地 Parquet | `refer-to/data/` 下有可用快照 | 使用 `--prefer-local`，需强制覆盖时加 `--force` |"
>    },
>    {
>     "chunk_id": 810,
>     "text": "## 常见错误\n\n- 不要把相关性、排序或榜单解释成买卖建议。\n- 不要在研究 skill 中临时取实时榜单；切到对应业务 skill 后再把结果作为证据。\n- 研究 SQL 必须只读；需要表结构时通过 db query 查询 information_schema，db describe 会应用普通迁移。"
>    }
>   ],
>   "jid": "EA10"
>  },
>  {
>   "query": "部署推理时，工具调用结果必须显式带上什么信息，才能避免模型面对长列表时数不清；语义映射实验要判定超越，内部 held-out 与外部 v4 各需达到什么 strict 门槛，外部还要满足哪项统计条件？",
>   "gold_answer": "工具调用结果必须带显式 count/value；内部 held-out 的 strict 须≥70%，外部 v4 须≥114/240（超过老师 47.5%）且 McNemar 净翻正≥2σ。",
>   "contexts": [
>    {
>     "chunk_id": 224,
>     "text": "## 工具描述\n\n> 按 `thscodes` 批量获取指数最新行情，覆盖上证交易所指数、深证交易所指数、同花顺板块与同花顺行业指数。\n> 本工具必须显式传入 `thscodes`，不支持空参数枚举全指数。返回最新价、涨跌额、涨跌幅、开盘 / 最高 / 最低 / 前收价、成交量、成交额。"
>    },
>    {
>     "chunk_id": 150,
>     "text": "Skill 中的能力快照用于意图识别、工具选择和参数避错；当前连接的 `tools/list` 只用于确认工具是否实际存在，以及调用时的参数名、类型、必填项和枚举是否发生变化。不要在每次请求前重复读取所有 schema。"
>    },
>    {
>     "chunk_id": 577,
>     "text": "## 边界声明\n\n- SQL 必须只读；写入、DDL、删除或外部副作用不属于 `db query`。\n- 删除数据库或清除数据前先用 plan/状态输出让用户确认，真正删除需要显式 `--yes`。\n- `data init` / `data sync` 下载阶段可立即取消；数据库导入提交后会先完成复权、元数据和质量一致性收尾，再报告取消。\n- 需要限制本地资源时使用 `HITHINK_FINANCE_DUCKDB_THREADS` / `HITHINK_FINANCE_DUCKDB_MEMORY_LIMIT`；`DATA_LOCK_OPEN_FAILED` 应检查状态目录权限和存储。\n- 查询结果很多时用 `db export --output <file>`，不要回显全表。"
>    },
>    {
>     "chunk_id": 1713,
>     "text": "# Initialize the predictor\npredictor = KronosPredictor(model, tokenizer, device=\"cuda:0\", max_context=512)\n```"
>    },
>    {
>     "chunk_id": 1538,
>     "text": "Availability in formula mode can differ from the data API, so validate an unfamiliar field on a\nshort window first."
>    },
>    {
>     "chunk_id": 149,
>     "text": "E.md)\n4. **按需检查连接**：只有准备使用某个服务，或用户明确要求诊断连接时，才检查该服务是否连接并读取当前 `tools/list`。\n5. **执行最小调用**：认证检查也使用目标任务所需的最小有界请求，禁止用省略标的的全市场快照做探针。\n6. **控制结果规模**：分页全集、全市场、长时间序列或大量成分股必须落盘，只返回路径、行数和必要摘要。"
>    },
>    {
>     "chunk_id": 1785,
>     "text": "# Initialize the predictor\npredictor = KronosPredictor(model, tokenizer, max_context=512)\n```"
>    },
>    {
>     "chunk_id": 152,
>     "text": "## 能力边界\n\n- 工具清单按[业务域](mcp/README.md)维护，待上线工具单独标记，当前不可调用。\n- MCP 适合 Chat 场景和自然语言调用；终端自动化、本地 DuckDB 与大结果工作流优先考虑 `hithink-finance` CLI。\n- 当前快照不覆盖分钟 K、tick、Level-2、港股、美股、基金申赎交易、研报或自建回测引擎；基金资讯仅提供已公开文章的元数据列表。\n- 文档或静态快照不能证明当前会话已经连接，也不能证明账号具有相应权限；只有实际授权请求才能完成线上验证。\n- 未支持能力必须明确说明，不得用近似数据、静态示例或模拟数据冒充。"
>    },
>    {
>     "chunk_id": 126,
>     "text": "## 使用约束\n\n- 本项目不设置累计调用次数上限，但调用方应避免短时间集中请求或使用过高并发；触发动态限流后应降低频率和并发度，并在适当延迟后重试。\n- 全市场、分页全集、多标的或长时间窗口结果必须落盘，只在终端或对话中展示路径、行数、窗口和摘要。\n- 首次使用名称或不完整代码时，应先检索并确认唯一 `thscode`，不要猜测交易所或指数后缀。\n- 历史行情结果应注明时间窗口和复权口径；财务结果应注明报告期。\n- 离线文档、测试和帮助信息只能证明支持范围；线上可用性需要通过实际授权请求验证。\n- 真实数据不可用时应说明原因，不使用近似数据、静态示例或模拟数据替代。\n- 本项目提供金融数据访问和研究数据准备工具，不提供投资建议。"
>    },
>    {
>     "chunk_id": 750,
>     "text": "## 边界声明\n\n- 不提供投资建议、买卖判断或收益承诺；只返回数据或中立统计。\n- 全市场、长区间、多标的结果必须落盘，只汇报路径、行数和关键元信息。"
>    }
>   ],
>   "jid": "EA11"
>  },
>  {
>   "query": "策略扫描中选股比例被固定成多少，只测过哪两端而还有哪些分位或权重方案没扫；数据审核里老师批量照抄哪两个自报字段、出现多少条自报不实，使 i问财 fast 不能用作哪类训练数据？",
>   "gold_answer": "选股比例固定为 0.10，只测过 top/bottom 10%，遗漏了 top 5%、top 20%、市值权和逆波动率权。老师仍照抄 weights_sum:100、dates_after_cutoff:0，共出现 10 条 self_report_false；严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。",
>   "contexts": [
>    {
>     "chunk_id": 1130,
>     "text": "token；该上限由服务端配置，调用方不能覆盖。\n- 接口固定返回市盈率 TTM/MRQ、市净率 MRQ、市销率 TTM 和市现率 TTM 五个估值指标，不提供历史估值、分页、指标选择或高低估结论。\n\n<a id=\"接口\"></a>\n\n**接口**\n\n| REST 端点 | 说明 |\n|---|---|\n| `GET /api/a-share/valuations/snapshot` | 批量查询 A 股最新估值快照 |\n\n<a id=\"a股估值快照\"></a>\n\n`GET /api/a-share/valuations/snapshot`"
>    },
>    {
>     "chunk_id": 1289,
>     "text": "### Parquet Schema（复权因子）\n\n| 列名 | 类型 | 说明 |\n|------|------|------|\n| `thscode` | string | 带交易所后缀的完整代码 |\n| `ticker` | string | 展示用代码 |\n| `ex_date_ms` | long | 除权除息日（毫秒，Asia/Shanghai 零点） |\n| `dividend_per_share` | number | 每股现金分红（税前） |\n| `per_share_bonus` | number | 每股送股比例 |\n| `allotment_ratio` | number | 配股比例 |\n| `allotment_price` | number | 配股价格（原始货币） |\n| `currency` | string | 币种代码，A 股固定为 `CNY` |\n\n---"
>    },
>    {
>     "chunk_id": 304,
>     "text": "## 定位\n\n快速查看自选股中哪些标的出现当日异动，以及接口返回的事实性原因。默认观察同花顺、贵州茅台和平安银行。"
>    },
>    {
>     "chunk_id": 802,
>     "text": "`data sync` 或 `data repair`                   |\n| 用户要实时快照或最新榜单  | 切到对应业务 skill，不在 research 中直接取数                              |\n| 用户要投资建议/策略推荐   | 拒绝给出建议，可提供中立数据分析边界                                      |"
>    },
>    {
>     "chunk_id": 904,
>     "text": "## 边界声明\n\n- `--thscodes` 最多接受 100 个原始逗号分隔 token；空 token 或非 A 股代码会被拒绝。\n- 代码会转为大写并按首次出现顺序去重；估值字段允许为空或为负数，不要擅自过滤。\n- 估值数据不是投资建议，不要据此扩写买卖、目标价或收益承诺。"
>    },
>    {
>     "chunk_id": 1551,
>     "text": "check; use 2–4 only when a coarse long/short split is the explicit objective. Never compare group-return\nlevels across different group counts as if they were the same portfolio, and keep the chosen value fixed\nacross probe, full-window, falsification, OOS, and the final dashboard workflow."
>    },
>    {
>     "chunk_id": 901,
>     "text": "## 快速决策\n\n| 用户意图                       | 首选命令 / 路由                            |\n| ------------------------------ | ------------------------------------------ |\n| 查询一只或多只 A 股当前估值    | `valuation snapshot --thscodes <codes>`    |\n| 用户给出名称或简称而非 thscode | 先切到 `hithink-finance-symbol` 完成消歧   |\n| 用户要价格、涨跌或 K 线        | 切到 `hithink-finance-market`              |\n| 用户要历史估值或 ROE           | 说明当前能力不支持，不得用其他字段臆算替代 |"
>    },
>    {
>     "chunk_id": 303,
>     "text": "# 自选股当日异动监控\n\n> 把自选股快照与今日异动原因组合成可排序、可筛选的轻量监控页。"
>    },
>    {
>     "chunk_id": 1618,
>     "text": "## 第 4 步：搞清楚有什么可用\n\n写任何公式之前先查下面两份，因为名字写错要花一次运行才能发现：\n\n- [references/fields.md](references/fields.md)：348 个公式模式基础字段，并索引到完整的回测因子目录——\n  十四张表共 949 条，覆盖财报三张表、估值与各类衍生指标、技术指标定义、Barra 风险因子，\n  以及日频与日内计算因子\n- [references/operators.md](references/operators.md)：官方算子手册全文，十一个类别，\n  每个函数含签名、说明、用法与示例\n\n公式模式下的可用性可能与数据接口不同，用到陌生字段时先在短区间验证一次。"
>    },
>    {
>     "chunk_id": 308,
>     "text": "## 效果预览\n\n[![自选股当日异动监控](preview.jpg)](example.html)\n\n- [打开单文件 HTML](example.html)\n- [返回灵感目录](../README.md)"
>    }
>   ],
>   "jid": "EA12"
>  },
>  {
>   "query": "关于构念准入与师生比预算，哪些规则保持不变，双方必须满足哪些同预算条件？部署面改为复合面记账后，下一轮应以多少面作分母，旧的五数快照如何处理？",
>   "gold_answer": "准入规则 c ≥ 3 与判分口径保持不变，已落盘读数不需重打分；面级须达到 ≥6/8 构念准入才算一把尺，T1/T2 不计入分子。老师和学生必须同预算，包括 max_tokens、max_turns、temperature=0、同工具集，且老师的 n_required 与学生同式。部署面改为复合面后，下一轮以 T15=15 面为分母，2026-11-01 读数缺口为 10，并单列部署面；旧数字 12·3·0·10·11 原样保留为 2026-11-01 快照，不删不重算。",
>   "contexts": [
>    {
>     "chunk_id": 1658,
>     "text": "A_m + 0.35 × NB_m + 0.45 × NC_m\nmonthly_points_m = min(Comb_m × 40000 × newcomer_bonus_m, 40000)\n~~~\n\n- 月度使用月末正式结算快照；新人加成按平台条件执行，单月封顶 40000。\n- official、revised、preview 同月只保留一份：revised 替换 official；preview 只用于实时预估，不进入正式季度或年度统计。\n- 缺月不补 0，只用实际存在的有效月份作为分母。\n- 季度质量榜：季度内有效月末 Na 和 Nb 分别取算术平均后相加，缺月不补。\n- 季度超额收益榜：每月单独计算 AnnualRex_m，再对有效月份做算术平均；不合并季度日频收益后重新年化。\n- 季度稳健榜：取季度内最大月回撤所在月份 m*，RobustScore = 季度平均 SR_ann - 2 × MaxDD_month,m*。\n- 年度主榜：全年各月最终积分直接相加，不把全年日数据重新合并计算一次 A/B/C。\n- 页面四舍五入只影响展示，排序和积分使用后台原始精度。"
>    },
>    {
>     "chunk_id": 1645,
>     "text": "lls.md) | 会产出「能跑但跑错」因子的陷阱 |\n| [references/playbook.md](references/playbook.md) | 算力预算、复盘表、证伪菜单 |\n| [references/competition_rules.md](references/competition_rules.md) | 第四届比赛收益率、IC 与积分评分口径 |\n| [references/competition_proxy.md](references/competition_proxy.md) | 比赛规则代理的快照格式与离线用法 |\n| [references/source_boundary.md](references/source_boundary.md) | 数据、凭据与研究边界 |"
>    },
>    {
>     "chunk_id": 266,
>     "text": "## Agent 兼容步骤\n\n旧版 Prompt 或项目规则若引用根级 `toolkit/`，需要改为 `python/toolkit/`。Agent 进入仓库后按以下顺序读取：\n\n1. 根 `AGENTS.md`；\n2. `skills/hithink-finance/SKILL.md`；\n3. `python/toolkit/README.md`；\n4. 具体任务对应的 `python/toolkit/marketdb/README.md` 或 `python/toolkit/fuyao/README.md`。\n\n不要让 Agent 猜测旧路径，也不要在旧位置创建兼容副本。大结果落盘、API Key 保密和本地/远端数据路由规则保持不变。"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1642,
>     "text": "## 统计纪律\n\n- **多重检验。** 在同一份数据上测 N 个因子，小 p 值必然出现。候选到 100 个左右时，\n  名义上的 p < 0.05 毫无意义；用 p < 0.05/N 做粗筛。`batch.py` 会打印这个阈值，但 N 默认只算当前文件——\n  研究跨了多个文件时，用 `--hypotheses` 传入累计数，否则阈值每批都重置一次。\n- **留出样本。** 受服务端实际上限限制，样本外意味着在挖掘前预留一段不重叠区间，把幸存者重建为新的因子对象，\n  确认符号和幅度都站得住。\n- **保留失败记录。** 它们是校正的分母。\n- **少数不相关的轴优先。** 相互相关 0.9 的五个因子，本质上是一个因子加了四道手续。"
>    },
>    {
>     "chunk_id": 1631,
>     "text": "一个统一调仓日产生首条 IC。\n公式/代码修改会清空样本外累计，单纯改名不会。0811 最新口径确认因子池总数不超过 50 只，Skill 和人工提交都适用；\n如平台另有每日新增限制，以后台提示为准。\n\n**快照与榜单提醒。** 因子版本不变时，入池时确定的五年 A 历史窗口不按月滚动。月末正式结算使用 official 快照；\n同月 revised 替换 official，preview 只用于展示，同一个月不能重复计入。缺月不补 0。季度质量榜对有效月末 Na、Nb\n分别取算术平均；季度超额榜先逐月按有效交易日计算 AnnualRex，再对有效月份取算术平均；季度稳健榜使用季度平均\nSR 减去最大月回撤的两倍。年度榜直接累加各月最终积分，不把全年原始日账本重新计算一遍 A/B/C。"
>    },
>    {
>     "chunk_id": 1608,
>     "text": "能理解的说法汇报账号状态。** 用当前实测单次扣费把余额换算成实验次数；\n直接说还能跑多少次——并说明账号上已有多少个因子。\n\n**4. 写任何公式之前，先定死这三个参数。** 问用户，不要替他决定：\n\n- **调仓周期**（1–10 日）。如果比赛在提交时锁定，现在就必须定下来，之后所有候选都在这个周期下评估。\n- **回测区间**，比赛 A-first 默认使用提交日前近 5 年；每次 CLI 或服务端升级后都重新探测可用上限。10 年是否可用取决于\n  账号与服务端能力。不要强制用户预留样本外；B-regime/走步验证是可选研究路径。\n- **本次预算**，这一轮允许花多少次运行。\n\n**5. 提出一批 10–15 个候选的试探清单**，覆盖**不同**假设而不是同一想法的变体，\n先把清单给用户过目再创建。先在短区间跑，便宜地暴露公式错误。\n\n**6. 幸存者上全区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。"
>    },
>    {
>     "chunk_id": 263,
>     "text": "安装后的命令名保持不变，例如：\n\n```powershell\nmarketdb status --db ./data/market.duckdb\nmarketdb validate --db ./data/market.duckdb\n```"
>    },
>    {
>     "chunk_id": 1610,
>     "text": "## 产出约定 Output Contract\n\n产出下面这些，放在冷启动时定好的持久工作目录里，而不是临时路径：\n\n- `candidates.txt`：每行一个候选，`名称 ~ 定义 ~ 方向`；定义可以是公式或 Python 文件（按模式选择），**包括你预期会失败的那些**，\n  因为这个数量是多重检验的分母\n- `candidates.txt.state.json`：`batch.py` 写的断点文件，含每个候选的 factor id、run id 与指标，\n  中断后续跑不会重复花算力。每条记录都带一个指纹，绑定当时的模式、定义、方向、区间与调仓周期，\n  所以改过的候选会让批次停下来，而不是当作没变过继续复用\n- 一张排序表，每个候选给出：Rank_IC、p 值、单调性、多头组超额收益、换手率、折算出的年化成本，\n  以及作为排序依据的净值\n- 每个幸存候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值"
>    },
>    {
>     "chunk_id": 566,
>     "text": "| 条件                         | 操作                                                                                                |\n| ---------------------------- | --------------------------------------------------------------------------------------------------- |\n| 首次使用本域                 | 读取 [共享规则](../hithink-finance-shared/SKILL.md)，同会话已加载内容可复用                         |\n| 首次执行或版本变化           | 查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令"
>    }
>   ],
>   "jid": "EA13"
>  },
>  {
>   "query": "工具调用题出现3条失败、DeepSeek选股首轮只有22%命中、评分器又出现0重叠时，怎样区分题面或金标错误、推理预算耗尽和格式归一化问题，各自怎么处理？",
>   "gold_answer": "3条失败全是题面缺陷、零真错：v1的TSLA和0700.HK只写“某只股票”且题面未限定A股，调用query_market_data可由题面推出，修法是在全部tool_call题面写覆盖范围，不能只写进不调用的题面；v2中get_latest_policies(limit=10)与工具描述一致，两个工具都成立，应让tools接受两者并只钉limit=10。DeepSeek首轮22%不是老师弱，而是reasoning吃光300 token导致content为空，修预算后98%。评分器0重叠来自裸码与带后缀金标不匹配，归一化后31/50；新评分器须先用已知坏样本自证。",
>   "contexts": [
>    {
>     "chunk_id": 162,
>     "text": "## 工具描述\n\n> 按同花顺代码批量查询当日个股异动原因，按请求代码首次出现顺序返回匹配记录；\n> 格式合法但当日无异动的代码会被忽略。"
>    },
>    {
>     "chunk_id": 242,
>     "text": "## 为什么是前置工具\n\nLLM 调任何数据工具都需要传 `thscode`，其自身知识对 A 股 6 位代码、交易所后缀、\n新上市 / 改名标的容易出错。优先调用本工具消歧，再调下游数据工具。"
>    },
>    {
>     "chunk_id": 1635,
>     "text": "dates.txt --start 20230101 --end 20251231 --cycle 5 --prefix \"probe-\"\n```\n\n输入文件每行格式为 `名称 ~ 公式 ~ 方向`：\n\n```\n20日乖离 ~ BIAS(CLOSE,20) ~ 0\n距60日高点 ~ CLOSE/TS_MAX(HIGH,60) ~ 0\n```\n\n重名候选、未来函数和 `MEAN(X, N)` 在解析阶段就会被拒绝，不会送到平台上去花算力。另有三个参数看住预算：\n\n| 参数 | 作用 |\n|---|---|\n| `--max-runs N` | 跑满 N 次就停，文件里剩下的留到下次；再执行一遍从断点继续 |\n| `--retry-failed` | 失败默认是终态，因为重试一次和第一次一样扣算力 |\n| `--hypotheses N` | 整个研究累计测过的候选数，用于多重检验阈值 |\n\n每次批次结束，在候选文件同一目录得到三类资产："
>    },
>    {
>     "chunk_id": 1091,
>     "text": "`1xxx` 和 `2xxx` 属于调用方可修复错误，不应无条件重试。网络错误、`4001` 和 `5xxx` 可在有界次数内退避重试。"
>    },
>    {
>     "chunk_id": 230,
>     "text": "## 工具描述\n\n> 批量获取代码表，支持按资产类别过滤。采用简单 offset/limit 分页，\n> 调用方循环递增 `offset` 直到 `item.length < limit` 即可取尽。"
>    },
>    {
>     "chunk_id": 1642,
>     "text": "## 统计纪律\n\n- **多重检验。** 在同一份数据上测 N 个因子，小 p 值必然出现。候选到 100 个左右时，\n  名义上的 p < 0.05 毫无意义；用 p < 0.05/N 做粗筛。`batch.py` 会打印这个阈值，但 N 默认只算当前文件——\n  研究跨了多个文件时，用 `--hypotheses` 传入累计数，否则阈值每批都重置一次。\n- **留出样本。** 受服务端实际上限限制，样本外意味着在挖掘前预留一段不重叠区间，把幸存者重建为新的因子对象，\n  确认符号和幅度都站得住。\n- **保留失败记录。** 它们是校正的分母。\n- **少数不相关的轴优先。** 相互相关 0.9 的五个因子，本质上是一个因子加了四道手续。"
>    },
>    {
>     "chunk_id": 658,
>     "text": "## 常见错误\n\n- 参数校验失败时按 `error.hint` 修正，不要猜字段名。\n- 认证失败时不要重试刷屏；先处理 API Key。"
>    },
>    {
>     "chunk_id": 672,
>     "text": "## 常见错误\n\n- 参数校验失败时按 `error.hint` 修正，不要猜字段名。\n- 认证失败时不要重试刷屏；先处理 API Key。"
>    },
>    {
>     "chunk_id": 707,
>     "text": "## 常见错误\n\n- 参数校验失败时按 `error.hint` 修正，不要猜字段名。\n- 认证失败时不要重试刷屏；先处理 API Key。"
>    },
>    {
>     "chunk_id": 722,
>     "text": "## 常见错误\n\n- 参数校验失败时按 `error.hint` 修正，不要猜字段名。\n- 认证失败时不要重试刷屏；先处理 API Key。"
>    }
>   ],
>   "jid": "EA14"
>  },
>  {
>   "query": "一个候选因子要满足“可归因”，需要满足什么增量与中性化后的条件？配套的功效/样本量脚本在本轮自测通过后，MDE 为 0.15 与 0.10 的评估对分别是多少，其中 0.15 含 20% 余量时又是多少？",
>   "gold_answer": "可归因要求它不能是别的因子的马甲，即组合增量要大于 0，且中性化后仍存活。功效/样本量脚本自测给出 MDE 0.15 时评估对为 84.8，含 20% 余量为 107；MDE 0.10 时为 193.8。",
>   "contexts": [
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1621,
>     "text": "= IF(STDDEV(close / DELAY(close, 1) - 1, 20) > 0.02, 1, -1)\n        return momentum * vol_signal\n```\n\n公式方式迭代更快，多数候选够用；因子需要好几步中间计算时，Python 方式更好维护。Python 的返回契约、官方示例和 CLI 文件模式见 [references/python_factors.md](references/python_factors.md)。\n\nCLI 实际能做的事："
>    },
>    {
>     "chunk_id": 1608,
>     "text": "能理解的说法汇报账号状态。** 用当前实测单次扣费把余额换算成实验次数；\n直接说还能跑多少次——并说明账号上已有多少个因子。\n\n**4. 写任何公式之前，先定死这三个参数。** 问用户，不要替他决定：\n\n- **调仓周期**（1–10 日）。如果比赛在提交时锁定，现在就必须定下来，之后所有候选都在这个周期下评估。\n- **回测区间**，比赛 A-first 默认使用提交日前近 5 年；每次 CLI 或服务端升级后都重新探测可用上限。10 年是否可用取决于\n  账号与服务端能力。不要强制用户预留样本外；B-regime/走步验证是可选研究路径。\n- **本次预算**，这一轮允许花多少次运行。\n\n**5. 提出一批 10–15 个候选的试探清单**，覆盖**不同**假设而不是同一想法的变体，\n先把清单给用户过目再创建。先在短区间跑，便宜地暴露公式错误。\n\n**6. 幸存者上全区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。"
>    },
>    {
>     "chunk_id": 1642,
>     "text": "## 统计纪律\n\n- **多重检验。** 在同一份数据上测 N 个因子，小 p 值必然出现。候选到 100 个左右时，\n  名义上的 p < 0.05 毫无意义；用 p < 0.05/N 做粗筛。`batch.py` 会打印这个阈值，但 N 默认只算当前文件——\n  研究跨了多个文件时，用 `--hypotheses` 传入累计数，否则阈值每批都重置一次。\n- **留出样本。** 受服务端实际上限限制，样本外意味着在挖掘前预留一段不重叠区间，把幸存者重建为新的因子对象，\n  确认符号和幅度都站得住。\n- **保留失败记录。** 它们是校正的分母。\n- **少数不相关的轴优先。** 相互相关 0.9 的五个因子，本质上是一个因子加了四道手续。"
>    },
>    {
>     "chunk_id": 1610,
>     "text": "## 产出约定 Output Contract\n\n产出下面这些，放在冷启动时定好的持久工作目录里，而不是临时路径：\n\n- `candidates.txt`：每行一个候选，`名称 ~ 定义 ~ 方向`；定义可以是公式或 Python 文件（按模式选择），**包括你预期会失败的那些**，\n  因为这个数量是多重检验的分母\n- `candidates.txt.state.json`：`batch.py` 写的断点文件，含每个候选的 factor id、run id 与指标，\n  中断后续跑不会重复花算力。每条记录都带一个指纹，绑定当时的模式、定义、方向、区间与调仓周期，\n  所以改过的候选会让批次停下来，而不是当作没变过继续复用\n- 一张排序表，每个候选给出：Rank_IC、p 值、单调性、多头组超额收益、换手率、折算出的年化成本，\n  以及作为排序依据的净值\n- 每个幸存候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值"
>    },
>    {
>     "chunk_id": 1629,
>     "text": "**给用户的两条选择建议。** 默认走 `A-first`：把近 5 年 A 代理尽量做高，同时不接受扣成本后明显为负的多头端。\n用户也可以明确选择 `B-regime`：承认可能牺牲 A，专门选择在与当前环境相似的历史阶段表现更好的因子，并记录\n环境定义、样本长度和失效条件。两条路径都是提交前的研究筛选；最终只进入同一个正式因子池，未来新增记录才是 B。"
>    },
>    {
>     "chunk_id": 1625,
>     "text": "cpu=4 / mem=8 / gpu=4 |\n\n如果比赛在提交后锁定调仓周期，那就在**开始挖掘之前**定好，并且所有候选都在这个周期下评估。\n1 日调仓下很漂亮的因子，5 日调仓下可能完全不能用。\n\n**分清工作流身份。** `factor_create` 创建一个因子/工作流对象并返回 `factor_id`；`factor_run` 只为该对象创建运行记录，\n重复运行不会产生第二个因子；`factor_update` 改日期则会改掉该对象的工作流定义。样本内和样本外验证应从同一份定义分别创建\n两个日期不重叠、名称带区间的对象。最终出现在因子看板或准备提交的对象，必须使用准确的日期、调仓周期、分组数和方向；\n试探对象与样本外对象只是研究记录，不能混作最终看板结果。"
>    },
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 1641,
>     "text": "## 研究复盘流程\n\n**每一批**跑完都做一遍，不要留到最后。\n\n**归因。** 用一句话说清每个赢家的经济机制；说不清就当噪声。然后查它重复了什么——下载因子值，\n与已有因子集做截面 Spearman 相关（`scripts/analyze.py corr`）。与已持有因子相关 0.85 的「新」因子不是新的。\n\n**证伪。** 先说清什么能推翻这个结论，然后就去测：剔除市值最小的 20%、按自然年拆开、\n回看窗口变动 ±50%、换调仓周期。被证伪的想法记下来，别让它们再回来。\n\n**成本校验。** 套用换手率折算后重新排序。有些榜首撑不过这一步。本地算换手也要带上方向：\n`scripts/analyze.py turnover --direction 0` 量的是最低分位，那才是方向为 0 的因子真正持有的一端。\n\n**决策。** 加码、正交化、放弃，三选一，并且写下来。没有显式的「放弃」动作，\n死掉的方向一周后会被重新探索一遍。\n\n复盘表与证伪菜单见 [references/playbook.md](references/playbook.md)。"
>    },
>    {
>     "chunk_id": 1624,
>     "text": "## 平台约束\n\n| 约束 | 取值 |\n|---|---|\n| 回测区间 | 使用前探测当前服务端上限；比赛 A-first 默认近 5 年，10 年按账号与服务端能力决定 |\n| 分组数 | CLI 支持 2–10 组；本技能报告与方向端解析推荐保持 10 组 |\n| 股票池 | CLI 0.1.6 固定为 `沪深全A`（比赛规则中的中证全指环境），不可由用户改写 |\n| 调仓周期 | 1–10 天，创建时设定 |\n| 算力规格 | 固定 cpu=4 / mem=8 / gpu=4 |\n\n如果比赛在提交后锁定调仓周期，那就在**开始挖掘之前**定好，并且所有候选都在这个周期下评估。\n1 日调仓下很漂亮的因子，5 日调仓下可能完全不能用。"
>    }
>   ],
>   "jid": "EA15"
>  },
>  {
>   "query": "在一个同时涉及模型接入和训练数据冻结的上线检查里，删掉模型 key 对应变量并重启后，接口与手动草稿工坊各是什么状态？另外 Freeze v1.3 应由哪个文件取代 v1.2，并包含哪些记录项？",
>   "gold_answer": "删除该变量并重启后，接口返回 503，手动草稿工坊不受影响。Freeze v1.3 由 `_v2_freeze_1_3.json` 取代 v1.2，包含 split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination，以及 compliance hashes 和 stats snapshot。",
>   "contexts": [
>    {
>     "chunk_id": 1847,
>     "text": "## 2. 准备config文件\n\ndata_path及预训练模型路径需要修改，训练参数可以自己调节\n\n```yaml"
>    },
>    {
>     "chunk_id": 1860,
>     "text": "### 模型检查点\n- **Tokenizer**: 保存到 `{base_save_path}/{exp_name}/tokenizer/best_model/`\n- **Predictor**: 保存到 `{base_save_path}/{exp_name}/basemodel/best_model/`"
>    },
>    {
>     "chunk_id": 1861,
>     "text": "### 训练日志\n- **控制台输出**: 实时训练进度和指标\n- **日志文件**: 详细日志保存到 `{base_save_path}/logs/`\n- **验证跟踪**: 基于验证损失保存最佳模型"
>    },
>    {
>     "chunk_id": 129,
>     "text": "文档均按单接口页和多接口模块页组织，接口可通过独立锚点定位；`references/mcp/` 按业务域生成。`references/mcp.md` 维护接入与业务域入口。契约更新后从仓库根目录运行：\n\n```bash\npython scripts/sync_skill_contracts.py\npython scripts/sync_skill_contracts.py --check\npython -m pytest python/tests/\n\ncd hithink-finance-cli\nnpm run verify\n```\n\n`internal/` 和 `sdd-docs/` 属于内部治理与开发记录，不是公开使用入口。"
>    },
>    {
>     "chunk_id": 1840,
>     "text": "### Model Checkpoints\n- **Tokenizer**: Saved to `{base_save_path}/{exp_name}/tokenizer/best_model/`\n- **Predictor**: Saved to `{base_save_path}/{exp_name}/basemodel/best_model/`"
>    },
>    {
>     "chunk_id": 563,
>     "text": "路径；父级链接和移除所有权冲突会明确失败并保留用户内容。\n- 已完成隔离临时用户目录的文件级测试，包括空环境、历史目录误检、显式追加、共享链接、复制模式、链接修复和移除排除规则；CLI help、capabilities/schema、生成契约和文档同步由相应测试与构建验证。\n- 尚未完成真实 WorkBuddy/QClaw 客户端加载验证，以及 macOS/Linux 上的实际全局安装与升级验证；本记录不把文件级 `ready` 状态表述为客户端已加载。"
>    },
>    {
>     "chunk_id": 1851,
>     "text": "# 跳过已存在的模型\npython train_sequential.py --config configs/config_ali09988_candle-5min.yaml --skip-existing"
>    },
>    {
>     "chunk_id": 1077,
>     "text": "- 只报告来源和存在状态。不得强制用户在对话中提供 API Key；全部缺失、首次创建、需要 Agent 代办或需要用户逐步操作时，读取 [首次登录、创建与持久配置](references/api-key-onboarding.md)。用户可以为了便利直接把 Key 提供给 Agent 上下文；接收后不复述，并提示聊天平台可能保留消息记录。\n- Key 不进入命令参数、代码、日志、输出、项目文件、公开产物或 Git。Agent 根据当前工具选择上下文、stdin、进程环境、客户端 Secret、系统凭据库或受限用户凭据文件完成交接与配置。\n- 新配置必须写入用户级持久来源，使新会话和重启后的 Agent 仍可复用；只写当前进程环境不算完成。推荐同时配置用户级 `HITHINK_FINANCE_API_KEY` 与受限 `credentials.env`，但不限定实现脚本或操作工具；不得因系统凭据库不可用而中断当前任务或再次索取 Key。\n- 切换接入方式复用同一来源。MCP 使用 Secret 或环境变量插值；CLI 安装、统一凭据更新或认证恢复时通过 `auth login --ap"
>    },
>    {
>     "chunk_id": 1093,
>     "text": "## 维护规则\n\n接口正文随源文档同步更新，业务索引负责选路，各接入方式按需链接接口页。Market Dumps 的 API Key 下载契约由本项目维护。"
>    },
>    {
>     "chunk_id": 1087,
>     "text": "## 端内能力说明\n\n标记为“端内专用”的数据能力已内置于同花顺AI客户端，可在客户端中免配置使用；这些接口不作为公开 REST API、MCP、CLI 或 Python SDK 的接入入口。\n\n- 接口文档可用于理解参数与字段；API Key 不赋予端内专用能力的调用权限。\n- 用户需要端内数据时，说明公开接入边界，并提供[同花顺AI客户端入口](https://lumi.10jqka.com.cn/?channel=Hithink-API)。\n- 选择公开替代接口时，先确认其数据范围、频率与时间覆盖满足需求。"
>    }
>   ],
>   "jid": "EA16"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "EA09",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文均为金融接口与因子研究，无覆盖矩阵或6/14上界。"
  },
  {
    "jid": "EA10",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "未出现逐层logit lens、0.5 nat阈值或manifest系统提示。"
  },
  {
    "jid": "EA11",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "未提及count/value或held-out、外部v4与McNemar门槛。"
  },
  {
    "jid": "EA12",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无选股比例0.10、遗漏分位及10条自报不实等内容。"
  },
  {
    "jid": "EA13",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无构念准入、同预算条件、T15或旧快照保留规则。"
  },
  {
    "jid": "EA14",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无3条失败、22%/98%、0重叠归一化等诊断。"
  },
  {
    "jid": "EA15",
    "verdict": "partial",
    "cited_chunk_ids": [1641],
    "reason": "仅支持归因需查重复、0.85相关非新因子；缺增量/中性化与MDE数值。"
  },
  {
    "jid": "EA16",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无删key后503、草稿工坊或Freeze v1.3记录项。"
  }
]
```
