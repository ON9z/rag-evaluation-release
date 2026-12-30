# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份新领域 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"EA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "准备以 seed 20261019、arm 为 `arms_L0_rat`、tag 为 `rat_r1` 运行之前，应预期原始明细落到哪里、相关目录是否已存在或会被静默跳过；同时读取上一交易日数据时，窗口覆盖或未覆盖该日对已武装状态和成交洁净判断分别怎样处理？",
>   "gold_answer": "应预期明细落到 `logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`；`rat_r1` 与 `rat_v6` 目录尚未落盘，且 `_ruler_runs/*rat*` 和 `_raw/*rat*` 都不存在，所以不会被 `:94` 静默跳过，但尚未实跑，跑后以实际落盘为准。上一交易日由注入日历用 `is_trading_day` 回退求得，并读 `days[0][\"clean\"]`；窗口覆盖该日则按该日已武装处理成交，使用 `allow_live_fills`，与 21:10 gate 一致；窗口未覆盖，例如今天才武装，则该日成交仍算 unclean。",
>   "contexts": [
>    {
>     "chunk_id": 1286,
>     "text": "### 避错要点\n\n- 为保留 3 个交易日的重叠窗口，本地数据落后 >7 个交易日时，推荐改用 `daily-k`（全量）刷新。\n- 增量 Parquet 内的日期可能与本地数据重叠，建议入库时按 `(thscode, date_ms)` 去重或 UPSERT。\n\n---"
>    },
>    {
>     "chunk_id": 1356,
>     "text": "## 1. 安装状态与运行要求\n\n先检查，不改变环境：\n\n```bash\nhithink-finance version --format json\nnode --version\nnpm --version\n```\n\n- 命令存在且能返回版本：继续检查版本、认证和 Skills。\n- 命令不存在：要求 Node.js `>=22.12.0` 与可用 npm。\n- 不要仅凭目录存在判断全局命令已安装；应以 PATH 中可执行命令为准。"
>    },
>    {
>     "chunk_id": 330,
>     "text": "### 数据任务\n\n1. 按 Skill 的统一凭据规则安全读取 API Key，调用 `GET /api/a-share/special-data/dragon-tiger-list`，分别获取 `board_type=all`、`org` 和 `hot_money` 的最新可用交易日数据；不得假设省略日期就一定是今天。\n2. 检查 HTTP 状态与业务信封 `code=0`。按 `trade_date` 对齐三类结果，完整响应只写入临时文件。\n3. 汇总股票数量、买卖总额、净额、机构净额、游资净额和活跃游资席位；保留正负号与原始口径，不把上榜或净买入扩写成推荐。"
>    },
>    {
>     "chunk_id": 434,
>     "text": "### 数据任务\n\n1. 按 Skill 的统一凭据规则安全读取 API Key，调用 `GET /api/a-share/special-data/dragon-tiger-list`，分别获取 `board_type=all`、`org` 和 `hot_money` 的最新可用交易日数据；不得假设省略日期就一定是今天。\n2. 检查 HTTP 状态与业务信封 `code=0`。按 `trade_date` 对齐三类结果，完整响应只写入临时文件。\n3. 汇总股票数量、买卖总额、净额、机构净额、游资净额和活跃游资席位；保留正负号与原始口径，不把上榜或净买入扩写成推荐。"
>    },
>    {
>     "chunk_id": 314,
>     "text": "### 数据任务\n\n1. 优先使用 `hithink-finance` CLI，先运行 `data status` 与 `db describe`，确认本地 DuckDB 路径、schema 和最新交易日。若数据库不存在，不要静默发起全市场远端逐股请求；说明 `data init` 是长任务并在获得确认后再初始化。\n2. 数据库可用时，用 `market panel --output` 将最近约 80 个交易日的前复权全市场面板导出到临时 Parquet；或用只读 SQL/`db export` 直接生成每只股票的 20 日涨跌幅、MA20/MA60、20 日平均成交额等横截面指标。\n3. 汇总市场上涨占比、强趋势数量、流动性分层和代表股票。全市场明细只落盘，不能写入对话；筛选结果不得表述为推荐。"
>    },
>    {
>     "chunk_id": 427,
>     "text": "### 数据任务\n\n1. 优先使用 `hithink-finance` CLI，先运行 `data status` 与 `db describe`，确认本地 DuckDB 路径、schema 和最新交易日。若数据库不存在，不要静默发起全市场远端逐股请求；说明 `data init` 是长任务并在获得确认后再初始化。\n2. 数据库可用时，用 `market panel --output` 将最近约 80 个交易日的前复权全市场面板导出到临时 Parquet；或用只读 SQL/`db export` 直接生成每只股票的 20 日涨跌幅、MA20/MA60、20 日平均成交额等横截面指标。\n3. 汇总市场上涨占比、强趋势数量、流动性分层和代表股票。全市场明细只落盘，不能写入对话；筛选结果不得表述为推荐。"
>    },
>    {
>     "chunk_id": 932,
>     "text": "## 通用约定（这些样例都遵守）\n\n- **路径**：所有相对路径都假设 cwd = 仓库根。\n- **落盘目录**：大结果统一进 `out/`（已被 `.gitignore` 忽略）。\n- **stdout 内容**：只打\"汇总数字 + 文件路径\"，不打全量行（避免 AI agent 用同样脚本时把上下文撑爆）。\n- **错误**：DB 不存在 / token 缺失等\"环境问题\"在脚本开头明确报错，不静默继续。\n\n---"
>    },
>    {
>     "chunk_id": 318,
>     "text": "## 关键边界\n\n- 推荐路径：CLI · 本地 DuckDB。\n- 数据范围：本地 A 股前复权日线；示例窗口约 80 个交易日；全市场明细必须落盘。\n- 前置条件：进阶：仅需 Skill 与 CLI，但必须已完成本地数据库初始化；首次初始化是长任务。\n- 产物约束：单文件 HTML，所有样式、图表、数据和交互内联，无外部依赖、无运行时取数。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 1084,
>     "text": "## 通用约定\n\n以下约定适用于本目录接口；具体参数、字段单位和业务限制以接口页为准。实际请求前读取本节一次。\n\n| 项目 | 契约 |\n| --- | --- |\n| Base URL | `https://fuyao.aicubes.cn` |\n| 方法 | 当前公开数据端点均为 `GET` |\n| 认证 | HTTP Header `X-api-key: <API_KEY>` |\n| 成功判断 | HTTP 200 且响应 `code == 0` |\n| 响应信封 | `{code, message, request_id, data}` |\n| 标的代码 | 完整 `thscode`，例如 `600519.SH`；不要猜交易所后缀 |\n| 时间戳 | 毫秒 Unix 时间戳；具体日期字符串格式以端点页为准 |\n| 时区 | 日期和交易日窗口按 `Asia/Shanghai` 解释 |\n| 空值 | `null` 表示未披露或上游无值，不得自动补零 |"
>    },
>    {
>     "chunk_id": 302,
>     "text": "## 关键边界\n\n- 推荐路径：CLI。\n- 数据范围：指定或最新可用交易日涨停池；接口固定的近 30 个交易日连板矩阵。\n- 前置条件：仅需安装 Skill；统一凭据由 Skill 复用，CLI 缺失时按 Skill 指引安装。\n- 涨停池与天梯的时间范围不同，非交易日空集属于正常结果。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    }
>   ],
>   "jid": "EA17"
>  },
>  {
>   "query": "在评估行业槽相关能力时，为什么必须区分“不同题面数”和“训练行数”，并且哪些组的结果才能支持泛化？无行业槽组和污染审计语料又提示了什么？",
>   "gold_answer": "因为 3 条指不同题面数，即 0045、0046、0047；训练行数却是 4，因为 norm_tax_0459 与 0045 逐字重复。所以预注册的“3 条”没过期，过期的只有“14→35”。泛化证据方面，A 组的名字逐字在训练里，不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化；D 组是无行业槽，学生落后。实体数还要看 JSON 的 _entities，避免把同一实体的 N 种措辞当独立样本。v3 污染审计所用语料 magnet_corpus_v3_contract_20261026 含 102 个 (industry,sw) 槽对、280 条行业训练行。",
>   "contexts": [
>    {
>     "chunk_id": 14,
>     "text": "能帮用户完成哪一步。\n\n1. 用户主动询问客户端、免配置用法或更多相关能力。\n2. 用户所需的下一步经目标接口契约确认仅在端内可用。\n3. 已核实端内有直接服务于当前需求的补充功能，能够说明具体用途。\n\n按[客户端能力路由](references/client-only-capabilities.md)核对具体范围。入口文案随场景写，例如「想看看这波上涨有没有主力净流入，可以下载[同花顺 AI 客户端](https://lumi.10jqka.com.cn/?channel=Hithink-API)，在里面继续查这只股票的资金流向。」仅当资金流向确实有助于用户当前的判断时才用这个示例。用户泛问还有什么能力时，举出一两项与其任务相关的已核实能力，再给下载入口。每个会话主动给一次即可，用户明确索要时直接提供。"
>    },
>    {
>     "chunk_id": 152,
>     "text": "## 能力边界\n\n- 工具清单按[业务域](mcp/README.md)维护，待上线工具单独标记，当前不可调用。\n- MCP 适合 Chat 场景和自然语言调用；终端自动化、本地 DuckDB 与大结果工作流优先考虑 `hithink-finance` CLI。\n- 当前快照不覆盖分钟 K、tick、Level-2、港股、美股、基金申赎交易、研报或自建回测引擎；基金资讯仅提供已公开文章的元数据列表。\n- 文档或静态快照不能证明当前会话已经连接，也不能证明账号具有相应权限；只有实际授权请求才能完成线上验证。\n- 未支持能力必须明确说明，不得用近似数据、静态示例或模拟数据冒充。"
>    },
>    {
>     "chunk_id": 1626,
>     "text": "验证应从同一份定义分别创建\n两个日期不重叠、名称带区间的对象。最终出现在因子看板或准备提交的对象，必须使用准确的日期、调仓周期、分组数和方向；\n试探对象与样本外对象只是研究记录，不能混作最终看板结果。\n\n**分组数要单独做选择。** `group-number` 会改变分位数组的宽度，因此会改变分组收益、单调性、换手率和实际持有极端组的集中度；\n它通常**不会改变 IC**，因为 IC 是在分组之前用因子值与未来收益计算的。默认用 10 组，保持十分位结果可比；用 5 组做稳健性敏感性检查；\n只有明确要做粗粒度多空切分时才用 2–4 组。不同分组数得到的分组收益不能直接横向比较；从试探、全区间、证伪、样本外到最终看板，分组数必须保持一致并显式传给 CLI。"
>    },
>    {
>     "chunk_id": 1624,
>     "text": "## 平台约束\n\n| 约束 | 取值 |\n|---|---|\n| 回测区间 | 使用前探测当前服务端上限；比赛 A-first 默认近 5 年，10 年按账号与服务端能力决定 |\n| 分组数 | CLI 支持 2–10 组；本技能报告与方向端解析推荐保持 10 组 |\n| 股票池 | CLI 0.1.6 固定为 `沪深全A`（比赛规则中的中证全指环境），不可由用户改写 |\n| 调仓周期 | 1–10 天，创建时设定 |\n| 算力规格 | 固定 cpu=4 / mem=8 / gpu=4 |\n\n如果比赛在提交后锁定调仓周期，那就在**开始挖掘之前**定好，并且所有候选都在这个周期下评估。\n1 日调仓下很漂亮的因子，5 日调仓下可能完全不能用。"
>    },
>    {
>     "chunk_id": 1072,
>     "text": "| 用户意图 | 选路重点 |\n| --- | --- |\n| 股票、指数或基金名称与代码 | 先搜索并消歧为唯一 `thscode` |\n| 最新价格、历史行情、公司行动、复权 | 区分最新快照与历史序列，确认时间窗口 |\n| 利润表、资产负债表、现金流、财务指标 | 确认报告期和频率 |\n| 市盈率、市净率、市销率、市现率 | A 股最新估值快照，保留 null 与负数 |\n| 指数、概念/行业板块、成分股 | 区分股票、标准指数和 `.TI` 板块 |\n| 集合竞价快照、竞价短期基准 | 明确实时/终态阶段或查询日期 |\n| 基金资料、基金公司、基金经理、净值、持仓、持有人、基金资讯、基金回测、基金指标、QDII 额度 | 区分净值与成交行情；快照支持 ETF/LOF，历史日线仅支持 ETF |\n| 期货、期权品种与合约、持仓、仓单、基差、日程、行情 | 先确定品种或合约，并检查公开/端内范围 |\n| 涨停、跌停、炸板、连板、异动、热榜、龙虎榜 | 检查是否为 today-only 能力 |\n| 全市场、本地库、SQL、同步与导出 | 优先批量能力或本地库，检查数据新鲜度并落盘"
>    },
>    {
>     "chunk_id": 1625,
>     "text": "cpu=4 / mem=8 / gpu=4 |\n\n如果比赛在提交后锁定调仓周期，那就在**开始挖掘之前**定好，并且所有候选都在这个周期下评估。\n1 日调仓下很漂亮的因子，5 日调仓下可能完全不能用。\n\n**分清工作流身份。** `factor_create` 创建一个因子/工作流对象并返回 `factor_id`；`factor_run` 只为该对象创建运行记录，\n重复运行不会产生第二个因子；`factor_update` 改日期则会改掉该对象的工作流定义。样本内和样本外验证应从同一份定义分别创建\n两个日期不重叠、名称带区间的对象。最终出现在因子看板或准备提交的对象，必须使用准确的日期、调仓周期、分组数和方向；\n试探对象与样本外对象只是研究记录，不能混作最终看板结果。"
>    },
>    {
>     "chunk_id": 150,
>     "text": "Skill 中的能力快照用于意图识别、工具选择和参数避错；当前连接的 `tools/list` 只用于确认工具是否实际存在，以及调用时的参数名、类型、必填项和枚举是否发生变化。不要在每次请求前重复读取所有 schema。"
>    },
>    {
>     "chunk_id": 282,
>     "text": "### 数据任务\n\n1. 按 Skill 的统一凭据规则安全读取 API Key，调用 `GET /api/meta/tickers/search` 将\"同花顺\"消歧为唯一 A 股 `thscode`；请求头使用 `X-api-key`，不得回显凭据。\n2. 分别调用利润表、资产负债表和现金流量表端点，读取最近 8 期 `quarterly` 数据；按 `period_end_ms` 对齐三表，并根据最新报告期调用财务指标端点。\n3. 围绕增长、盈利、现金流和杠杆做事实性归纳。`null` 保持缺失，不补零；不要混淆单季值、累计值或不同报告期，也不要编造估值、行业均值和评分。"
>    },
>    {
>     "chunk_id": 15,
>     "text": "续查这只股票的资金流向。」仅当资金流向确实有助于用户当前的判断时才用这个示例。用户泛问还有什么能力时，举出一两项与其任务相关的已核实能力，再给下载入口。每个会话主动给一次即可，用户明确索要时直接提供。\n\n**尊重当前任务和用户选择。** 只讲接口、参数、字段、示例或排查网络、鉴权、参数错误时，默认只给解答。首次接入使用授权页，客户端产品下载是独立入口。用户已安装时可按需说明端内用法，已拒绝推荐时只保留数据署名。独立研究报告可以在末尾附一处与报告主题相关的端内用途和入口，按相同推荐条件执行，交付消息省略入口。"
>    },
>    {
>     "chunk_id": 335,
>     "text": "# 行业强度作战矩阵\n\n> 行业横截面强度、加速度与当前成分涨跌分布联动观察。"
>    }
>   ],
>   "jid": "EA18"
>  },
>  {
>   "query": "构造需真实执行、不能手写中间参数的金标工具链时，若工具返回空结果，这类题如何处理；另外系统列出的学习器具体有哪五个？",
>   "gold_answer": "空返回的题必须当场丢弃并计数，不能留在分母里。列出的五个学习器是 trade_learner、sina_learner、web_learner、ant_learner 和 bilibili_learner。",
>   "contexts": [
>    {
>     "chunk_id": 224,
>     "text": "## 工具描述\n\n> 按 `thscodes` 批量获取指数最新行情，覆盖上证交易所指数、深证交易所指数、同花顺板块与同花顺行业指数。\n> 本工具必须显式传入 `thscodes`，不支持空参数枚举全指数。返回最新价、涨跌额、涨跌幅、开盘 / 最高 / 最低 / 前收价、成交量、成交额。"
>    },
>    {
>     "chunk_id": 1606,
>     "text": "参数写法是 `--phone 13800138000 --password 你的密码`（号码是示例，替换成用户自己的）。\n   给具体示例，不要写 `<手机号>` 这种尖括号占位符，\n   会有人连尖括号一起敲进去。请用户自己在终端里运行。绝不编造或猜测手机号和密码。\n   如果用户主动把凭据交给你、并且你的工具允许，可以替他执行；如果你的工具拒绝执行带密码的命令，\n   直截了当说明，把命令交给用户，不要绕过这个拒绝。"
>    },
>    {
>     "chunk_id": 1622,
>     "text": "hon 的返回契约、官方示例和 CLI 文件模式见 [references/python_factors.md](references/python_factors.md)。\n\nCLI 实际能做的事：\n\n| 能力 | 命令 |\n|---|---|\n| 用公式或 Python 代码定义因子 | `factor_create` |\n| 查看或修改定义 | `factor_info`、`factor_update` |\n| 运行分析并取回结果 | `factor_run` |\n| 重新查询已完成的运行 | `factor_result` |\n| 下载每只股票的原始因子值 CSV | `factor_result <run_id> --download PATH` |\n| 列出因子并附一行绩效摘要 | `factor_list` |\n| 查算力 | `balance` |\n| 按 id 或名称前缀清理 | `factor_delete` |"
>    },
>    {
>     "chunk_id": 225,
>     "text": "## 参数\n\n| 参数 | 类型 | 必填 | 默认 | 说明 |\n|---|---|---|---|---|\n| `thscodes` | string | 是 | — | 逗号分隔的指数 thscode 列表，如 `000001.SH,399001.SZ,886042.TI,881101.TI`。 |\n| `limit` | integer | 否 | — | 与 A 股行情快照签名对齐，对本工具无效。 |\n| `offset` | integer | 否 | — | 与 A 股行情快照签名对齐，对本工具无效。 |"
>    },
>    {
>     "chunk_id": 1620,
>     "text": "`Factor` 并实现 `calculate(self, factors)`，\n返回值是列名为 `value`、以 `[symbol, date]` 为多级索引的 Series，同一套算子照样可用：\n\n```python\nclass ComplexFactor(Factor):\n    def calculate(self, factors):\n        close, volume = factors['close'], factors['volume']\n        momentum = RANK((close / DELAY(close, 20)) - 1)\n        vol_signal = IF(STDDEV(close / DELAY(close, 1) - 1, 20) > 0.02, 1, -1)\n        return momentum * vol_signal\n```"
>    },
>    {
>     "chunk_id": 1051,
>     "text": "## 构造\n\n```python"
>    },
>    {
>     "chunk_id": 150,
>     "text": "Skill 中的能力快照用于意图识别、工具选择和参数避错；当前连接的 `tools/list` 只用于确认工具是否实际存在，以及调用时的参数名、类型、必填项和枚举是否发生变化。不要在每次请求前重复读取所有 schema。"
>    },
>    {
>     "chunk_id": 1376,
>     "text": "# MCP 接入与工具路由\n\n已连接 MCP 的 Agent 先按用户意图选择业务域，再读取对应文档。业务域文档按工具保留名称、描述、入参和响应摘要；当前连接的 `tools/list` 和工具 schema 优先于静态文档，决定工具是否可用及其实际契约。若工具不在当前列表中，不按静态文档构造调用。"
>    },
>    {
>     "chunk_id": 1379,
>     "text": "用户只给名称、简称或不完整代码时，先在基础数据域消歧为唯一 `thscode`。只检查本次需要的服务和工具；调用前读取目标工具的实时 schema，不重复加载全部工具定义。分页全集、全市场或长序列结果应落盘，只向会话返回摘要。"
>    },
>    {
>     "chunk_id": 1646,
>     "text": "## 安全边界\n\n- 实盘取数前先读 [references/source_boundary.md](references/source_boundary.md)。\n- 优先用交互式输入而不是 `--password`；工具拒绝处理时，把命令交给用户执行，不要绕过这个拒绝。\n  不要提交或打印配置文件、token、uid。\n- 每次运行都扣算力：先查 `balance`，先用短区间试探，其余批量跑。\n- 社区维护，与 PandaAI 官方无关。`pandaai-cli` 是第三方包且行为会变，请自行在平台上核对。\n  本文不构成投资建议。"
>    }
>   ],
>   "jid": "EA19"
>  },
>  {
>   "query": "这套编排器中的约束校验与反馈调度属于什么模块，模块名是什么？外部检索池复测出现了什么故障，并被升级为什么性质的问题？",
>   "gold_answer": "约束校验与反馈调度是确定性模块，对应constraints_adapter.py和feedback.py，并非额外LLM agent；检索池复测仍healthy=1/5且pool_collapsed，连Bing调用也dedup_kept为0，同一现象在两个时点重现，性质从一次性升为复发性。",
>   "contexts": [
>    {
>     "chunk_id": 1494,
>     "text": "{{round_trip}}\\n附件：{{#attachments}}\\n\\n先检查 CLI 版本，再用短区间探测服务端回测上限；按 SKILL.md 流程执行，并按用户选择的目标排序候选。\"\n}\n```"
>    },
>    {
>     "chunk_id": 126,
>     "text": "## 使用约束\n\n- 本项目不设置累计调用次数上限，但调用方应避免短时间集中请求或使用过高并发；触发动态限流后应降低频率和并发度，并在适当延迟后重试。\n- 全市场、分页全集、多标的或长时间窗口结果必须落盘，只在终端或对话中展示路径、行数、窗口和摘要。\n- 首次使用名称或不完整代码时，应先检索并确认唯一 `thscode`，不要猜测交易所或指数后缀。\n- 历史行情结果应注明时间窗口和复权口径；财务结果应注明报告期。\n- 离线文档、测试和帮助信息只能证明支持范围；线上可用性需要通过实际授权请求验证。\n- 真实数据不可用时应说明原因，不使用近似数据、静态示例或模拟数据替代。\n- 本项目提供金融数据访问和研究数据准备工具，不提供投资建议。"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 129,
>     "text": "文档均按单接口页和多接口模块页组织，接口可通过独立锚点定位；`references/mcp/` 按业务域生成。`references/mcp.md` 维护接入与业务域入口。契约更新后从仓库根目录运行：\n\n```bash\npython scripts/sync_skill_contracts.py\npython scripts/sync_skill_contracts.py --check\npython -m pytest python/tests/\n\ncd hithink-finance-cli\nnpm run verify\n```\n\n`internal/` 和 `sdd-docs/` 属于内部治理与开发记录，不是公开使用入口。"
>    },
>    {
>     "chunk_id": 1091,
>     "text": "`1xxx` 和 `2xxx` 属于调用方可修复错误，不应无条件重试。网络错误、`4001` 和 `5xxx` 可在有界次数内退避重试。"
>    },
>    {
>     "chunk_id": 14,
>     "text": "能帮用户完成哪一步。\n\n1. 用户主动询问客户端、免配置用法或更多相关能力。\n2. 用户所需的下一步经目标接口契约确认仅在端内可用。\n3. 已核实端内有直接服务于当前需求的补充功能，能够说明具体用途。\n\n按[客户端能力路由](references/client-only-capabilities.md)核对具体范围。入口文案随场景写，例如「想看看这波上涨有没有主力净流入，可以下载[同花顺 AI 客户端](https://lumi.10jqka.com.cn/?channel=Hithink-API)，在里面继续查这只股票的资金流向。」仅当资金流向确实有助于用户当前的判断时才用这个示例。用户泛问还有什么能力时，举出一两项与其任务相关的已核实能力，再给下载入口。每个会话主动给一次即可，用户明确索要时直接提供。"
>    },
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 27,
>     "text": "## 结果与字段语义\n\n价格数据模块，提供 A 股行情快照与历史 K 线序列。\n\n- 价格类字段为原始货币计价，A 股恒为 `CNY`。\n\n获取 A 股行情快照。`thscodes` 显式传入（逗号分隔）时按入参顺序批量取数、不分页；\n省略时遍历完整 A 股代码表（按 thscode 升序），并按 `limit` / `offset` 分页。"
>    },
>    {
>     "chunk_id": 1627,
>     "text": "**比赛目标时从基础挖掘就进入 A 优先模式。** 用户明确要按比赛规则准备因子池时，在创建第一个正式候选前就先\n确定池的调仓周期、股票池和 10 组报告口径；候选的正式筛选窗口固定为提交日前近 5 年。短窗口只用于检查语法和\n字段，不能拿来排序或替代 A。每个 5 年运行通过 `scripts/collect_results.py --cycle <池调仓日>` 从 CLI 的\nIC 和 RankIC 图表抽取统一调仓日；RankIC 对有效调仓周期直接取均值，ICIR 和方向性胜率使用匹配的 Pearson IC 序列，\n不以月度 RankIC 替代。候选与失败都保留在研究登记表。随后用实际多头端的收益、\n换手成本和风险做 C 的历史代理。B 只在正式生效后才有真实记录，提交前必须明确标记为不可得。所有本地结果都标为\n“代理”，不要自动提交因子池或宣称得到官方积分。规则与输入边界见\n[`references/competition_rules.md`](references/competition_rules.md) 和\n[`references/competition_proxy"
>    },
>    {
>     "chunk_id": 672,
>     "text": "## 常见错误\n\n- 参数校验失败时按 `error.hint` 修正，不要猜字段名。\n- 认证失败时不要重试刷屏；先处理 API Key。"
>    }
>   ],
>   "jid": "EA20"
>  },
>  {
>   "query": "计算中证1000成分市值分位时为何缺少可用成分表，数据库里只有哪类概念表？mom120与慢复合分的正交性用什么指标衡量，相关值多少？",
>   "gold_answer": "market_data.db全库没有指数成分股表，只有概念成分快照concept_member_snapshot，index_daily也无成分名单；mom120与slow用逐日rank相关衡量，值仅+0.0073，近乎正交。",
>   "contexts": [
>    {
>     "chunk_id": 1469,
>     "text": "teger | 否 | `1000` | 单页条数，最大 `10000`。 |\n| `offset` | integer | 否 | `0` | 分页偏移。 |\n\n`asset_type` 枚举含义：\n\n| 值 | 含义 |\n|---|---|\n| `a-share` | A 股股票 |\n| `a-share-index` | A 股指数、同花顺指数或板块 |\n| `fund-otc` | 场外公募基金 |\n| `fund-etf` | ETF 基金 |\n| `fund-lof` | LOF 基金 |\n| `fund-reits` | 公募 REITs |\n| `forex` | 外汇 |\n| `futures` | 期货 |\n| `futures-commodity-index` | 期货商品指数合约 |\n| `options` | 期权 |\n\n**响应**"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 235,
>     "text": "## 分页取尽\n\n```text\noffset = 0\nloop:\n  resp = get_meta_tickers_list(offset=offset, limit=1000)\n  consume(resp.item)\n  if len(resp.item) < 1000: break\n  offset += 1000\n```"
>    },
>    {
>     "chunk_id": 338,
>     "text": "### 数据任务\n\n1. 读取同花顺行业指数目录和历史日 K，计算 5/20/60 日相对强度、成交额脉冲、排名变化与市场宽度。\n2. 用户选择行业时，再读取该行业当前成分和股票快照，计算上涨/下跌家数、等权涨跌代理与成交额活跃度。\n3. 生成行业强度气泡、近20日热力带和行业—个股联动证据；不得把当前成分的等权涨跌代理称为指数贡献。"
>    },
>    {
>     "chunk_id": 438,
>     "text": "### 数据任务\n\n1. 读取同花顺行业指数目录和历史日 K，计算 5/20/60 日相对强度、成交额脉冲、排名变化与市场宽度。\n2. 用户选择行业时，再读取该行业当前成分和股票快照，计算上涨/下跌家数、等权涨跌代理与成交额活跃度。\n3. 生成行业强度气泡、近20日热力带和行业—个股联动证据；不得把当前成分的等权涨跌代理称为指数贡献。"
>    },
>    {
>     "chunk_id": 1618,
>     "text": "## 第 4 步：搞清楚有什么可用\n\n写任何公式之前先查下面两份，因为名字写错要花一次运行才能发现：\n\n- [references/fields.md](references/fields.md)：348 个公式模式基础字段，并索引到完整的回测因子目录——\n  十四张表共 949 条，覆盖财报三张表、估值与各类衍生指标、技术指标定义、Barra 风险因子，\n  以及日频与日内计算因子\n- [references/operators.md](references/operators.md)：官方算子手册全文，十一个类别，\n  每个函数含签名、说明、用法与示例\n\n公式模式下的可用性可能与数据接口不同，用到陌生字段时先在短区间验证一次。"
>    },
>    {
>     "chunk_id": 493,
>     "text": "|\n| `symbol`                        | 标的检索与代码表                                                        |\n| `market`                        | 个股行情、集合竞价、交易日历、本地面板和复权因子                        |\n| `financials`                    | 财务报表与财务指标                                                      |\n| `index`                         | 指数/板块目录、成分和行情                                               |\n| `fund`                          | 基金档案、公司、经理、持仓、财务、资讯、回测、指标、QDII 额度和场内行情 |\n| `futures`"
>    },
>    {
>     "chunk_id": 294,
>     "text": "## 关键边界\n\n- 推荐路径：MCP（CLI/API 可回退）。\n- 数据范围：单一同花顺概念；当前成分；最近约 120 个自然日的指数日线。\n- 前置条件：仅需安装 Skill；已连接 MCP 时优先使用目标服务，未连接时按 Skill 回退到 CLI 或 REST。\n- 指数走势与成分关系分开展示，明确\"当前成分不代表历史成分，指数涨跌也不证明单只股票的概念相关度\"。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 1137,
>     "text": "## 指标说明\n\n| 指标分类 | 数据项 | 字段名 |\n|---|---|---|\n| 市盈率（PE） | 市盈率（TTM） | `pe_ttm` |\n| 市盈率（PE） | 市盈率（MRQ） | `pe_mrq` |\n| 市净率（PB） | 市净率（MRQ） | `pb_mrq` |\n| 市销率（PS） | 市销率（TTM） | `ps_ttm` |\n| 市现率（PCF） | 市现率（TTM） | `pcf_ttm` |"
>    },
>    {
>     "chunk_id": 1651,
>     "text": "## 固定口径\n\n- 股票池为沪深全 A / 中证全指，剔除 ST、当日停牌和当日一字板。\n- 每个截面因子先做 1%--99% Winsorize，再做 Z-score；池内有效因子等权合成。\n- 有效因子少于 5 个时，当月积分冻结，历史累计积分保留。\n- 池统一配置 1--10 个交易日调仓周期，提交后不能修改；所有因子和组合按同一周期采样。\n- 合成组合按综合因子排序持有前 10%；反向因子持有低值端。\n- 单边交易成本为 0.3%；基准为中证全指。\n- 每个统一调仓日生成一条 IC、RankIC、ICIR 和 IC 胜率记录；非调仓日沿用信号，不产生新的调仓统计。\n- IC 使用 Pearson 相关；RankIC 使用 Spearman 相关。"
>    }
>   ],
>   "jid": "EA21"
>  },
>  {
>   "query": "一套交易研究流程既要核对执行侧剧本，也要决定研究信号能否并列。剧本里的日志文件名能否凭记忆写，实测真名与剧本路径差在哪里？两个 SUE 口径在原始分子和标准化后的秩相关分别是多少，按给定阈值能否并列？",
>   "gold_answer": "写进剧本的路径、命令和参数必须当场核一手：剧本所写 `_fcup_journal*.jsonl` 实际不存在，真名是 `_fcup_trade_journal.jsonl`。原始分子与标准化后的 Spearman 相关分别为 0.7493 和 0.7423；二者都未超过 0.9，也未低于 0.7，题干所述规则没有给出中间区间的直接处置，不能据“低于 0.7”判为可并列。",
>   "contexts": [
>    {
>     "chunk_id": 805,
>     "text": "## 边界声明\n\n- 只做描述性、可复现、数据来源明确的研究辅助；不要生成买入/卖出/持有建议。\n- 必须保留查询 SQL、输入文件路径、输出路径、行数和时间窗口，便于复核。"
>    },
>    {
>     "chunk_id": 320,
>     "text": "## 定位\n\n快速比较 24 小时榜与小时榜，识别热度高位、排名跃升和短期关注变化；不把热度当成交易信号。"
>    },
>    {
>     "chunk_id": 7,
>     "text": "ot.md)；[special anomaly-stock](references/special-anomaly-stock.md)；[news stock-timeline-list](references/news-stock-timeline-list.md)\n- **铜等商品现货参考价走势：核对同一指标和日期，区分企业实际采购价**：[futures basis-history](references/futures-basis-history.md)\n- **本地 SQL 只读查询与大结果导出**：[db query](references/db-query.md)；[db export](references/db-export.md)\n- **历史交易日涨停池**：[special limit-up-pool](references/special-limit-up-pool.md)"
>    },
>    {
>     "chunk_id": 1074,
>     "text": "- 不要求用户先提供完整 `thscode`。名称或代码不唯一时先搜索消歧，不猜交易所后缀或指数类型；首次展示时简要说明它是带市场后缀的唯一证券代码。\n- 最新快照、财报、估值和指数任务不追问复权。A 股历史行情未指定口径时显式使用 `forward`（前复权），要求原始价格时使用 `none`，并在结果中说明实际口径；其他资产按自身契约处理。\n- 最新行情、财报、估值、指数和特色数据走远端；本地已有且足够新的历史 OHLCV、复权、面板和 SQL 优先走本地数据库。数据缺失或过旧时报告路径与最新日期，不静默改成全市场逐股远端请求。\n- REST/MCP 检查业务信封 `code=0`；CLI 检查退出码 0 且 JSON 信封 `ok=true`。CLI 本地质量检查还需 `data.ok=true`，研究任务另核对请求窗口、样本和行数。HTTP 200、进程启动或文件出现均不能代替成功验收。\n- 远端调用不设累计次数上限，但合理控制频率和并发。全市场、分页全集、长窗口或多标的结果必须落盘，只展示路径、行数、窗口和摘要；不得用全市场下载验证认证。\n- 真实数据不可用时报告原因，不用近"
>    },
>    {
>     "chunk_id": 1651,
>     "text": "## 固定口径\n\n- 股票池为沪深全 A / 中证全指，剔除 ST、当日停牌和当日一字板。\n- 每个截面因子先做 1%--99% Winsorize，再做 Z-score；池内有效因子等权合成。\n- 有效因子少于 5 个时，当月积分冻结，历史累计积分保留。\n- 池统一配置 1--10 个交易日调仓周期，提交后不能修改；所有因子和组合按同一周期采样。\n- 合成组合按综合因子排序持有前 10%；反向因子持有低值端。\n- 单边交易成本为 0.3%；基准为中证全指。\n- 每个统一调仓日生成一条 IC、RankIC、ICIR 和 IC 胜率记录；非调仓日沿用信号，不产生新的调仓统计。\n- IC 使用 Pearson 相关；RankIC 使用 Spearman 相关。"
>    },
>    {
>     "chunk_id": 1642,
>     "text": "## 统计纪律\n\n- **多重检验。** 在同一份数据上测 N 个因子，小 p 值必然出现。候选到 100 个左右时，\n  名义上的 p < 0.05 毫无意义；用 p < 0.05/N 做粗筛。`batch.py` 会打印这个阈值，但 N 默认只算当前文件——\n  研究跨了多个文件时，用 `--hypotheses` 传入累计数，否则阈值每批都重置一次。\n- **留出样本。** 受服务端实际上限限制，样本外意味着在挖掘前预留一段不重叠区间，把幸存者重建为新的因子对象，\n  确认符号和幅度都站得住。\n- **保留失败记录。** 它们是校正的分母。\n- **少数不相关的轴优先。** 相互相关 0.9 的五个因子，本质上是一个因子加了四道手续。"
>    },
>    {
>     "chunk_id": 102,
>     "text": "合自定义集成 |\n| 在 Python、Notebook 或研究流程中使用 | [Python SDK](python/README.md) | 适合数据处理、自定义分页和研究脚本 |\n| 长期维护历史行情并使用 SQL 研究 | [marketdb](python/toolkit/marketdb/README.md) | 本地构建和增量维护 DuckDB 数据库 |\n| 获取全市场或长时间范围数据 | [CLI](hithink-finance-cli/README.md) / [Market Dumps](docs/api/market-dumps.md) | 使用批量能力并让大结果直接落盘 |\n| 免配置使用金融数据或端内专用能力 | [同花顺AI客户端](https://lumi.10jqka.com.cn/?channel=Hithink-API) | 数据源已经接入，打开客户端即可使用 |"
>    },
>    {
>     "chunk_id": 1608,
>     "text": "能理解的说法汇报账号状态。** 用当前实测单次扣费把余额换算成实验次数；\n直接说还能跑多少次——并说明账号上已有多少个因子。\n\n**4. 写任何公式之前，先定死这三个参数。** 问用户，不要替他决定：\n\n- **调仓周期**（1–10 日）。如果比赛在提交时锁定，现在就必须定下来，之后所有候选都在这个周期下评估。\n- **回测区间**，比赛 A-first 默认使用提交日前近 5 年；每次 CLI 或服务端升级后都重新探测可用上限。10 年是否可用取决于\n  账号与服务端能力。不要强制用户预留样本外；B-regime/走步验证是可选研究路径。\n- **本次预算**，这一轮允许花多少次运行。\n\n**5. 提出一批 10–15 个候选的试探清单**，覆盖**不同**假设而不是同一想法的变体，\n先把清单给用户过目再创建。先在短区间跑，便宜地暴露公式错误。\n\n**6. 幸存者上全区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。"
>    },
>    {
>     "chunk_id": 302,
>     "text": "## 关键边界\n\n- 推荐路径：CLI。\n- 数据范围：指定或最新可用交易日涨停池；接口固定的近 30 个交易日连板矩阵。\n- 前置条件：仅需安装 Skill；统一凭据由 Skill 复用，CLI 缺失时按 Skill 指引安装。\n- 涨停池与天梯的时间范围不同，非交易日空集属于正常结果。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 1650,
>     "text": "# 第四届因子大赛评分规则（0811 口径）\n\n来源：用户提供的《因子大赛规则口径-0811.pdf》，确认日期 2026-08-11。\n本文件只作研究参考；平台后台正式结算、原始精度和最新接口行为优先。"
>    }
>   ],
>   "jid": "EA22"
>  },
>  {
>   "query": "用 `--date` 重放改动前已部分跑过的历史日期时，步骤编号应如何查才不会错位，`preopen` 与 `decision` 的步数各变成多少；另外判断 WindowsApps 下的 `python.exe` 是否可用时，它的真身和版本是什么、该环境为何不是缺解释器而是缺什么库，Python311 环境里的 numpy 与 pandas 版本又是什么？",
>   "gold_answer": "重放改动前已部分跑过的历史日期，编号会像既往 append-only 历史日期一样错位，因此应按 agent 名查状态，不能写死 `step_no`；此次 `preopen` 由 8 步变 9 步，`decision` 由 5 步变 6 步。WindowsApps 下的 `python.exe` 实际指向 Python 3.14.6，不是桩解释器；该环境有 numpy 2.5.0 但没有 pandas，所以先前称它为桩不准确。Python311 环境则是 numpy 2.4.6、pandas 3.0.5。",
>   "contexts": [
>    {
>     "chunk_id": 1602,
>     "text": "的字段与算子参考，并在任何一步不满足时打印出确切的下一条命令。\n这里的脚本在 Windows、macOS、Linux 上都能跑；Windows 上解释器是 `python`，不是 `python3`。\n\n本文里的所有路径都相对于**存放本文件的那个目录**——通常是\n`~/.claude/skills/pandaai-factor-online`、`~/.cursor/skills/...`，或者压缩包解压到的位置。\nAgent 很少正好从那里启动，所以请以该目录为基准解析这些路径，而不是当前工作目录。\n产出的文件则相反：`candidates.txt` 和它的断点文件要放在用户自己的工作目录里，\n不要放进技能目录，那里重装一次就被覆盖了。\n\n**2. 按它的提示解决问题，然后停下来等用户。**"
>    },
>    {
>     "chunk_id": 127,
>     "text": "## 最新变化\n\n项目对外可见的重要变化按时间倒序记录在 [`CHANGELOG.md`](CHANGELOG.md)，避免在多个入口重复维护易过期的版本摘要。\n\n旧版根级 Python 用户、脚本和 Agent Prompt 请先阅读 [Monorepo 版本升级指南](docs/monorepo-migration.md)；本地数据库和数据文件不需要随代码目录迁移。"
>    },
>    {
>     "chunk_id": 1009,
>     "text": "## 维护\n\n- Schema 改动 → 把 `marketdb/_version.py` 里的 `SCHEMA_VERSION` 升版，重跑 `init`（或 `python python/bootstrap.py`）。\n- 新 parquet 快照 → 丢进 `refer-to/data/`，重跑 `python python/bootstrap.py --prefer-local`。\n- 本地 DB 坏了 → 先备份数据库，再按恢复流程重建；不要把删除数据库作为常规修复步骤。"
>    },
>    {
>     "chunk_id": 269,
>     "text": "## 回退\n\n需要回退时只回退代码并重新安装对应版本：\n\n1. 保留 `data/market.duckdb`、`refer-to/data/`、`.env` 和 `out/` 不动；\n2. 按团队 Git 流程切回旧代码版本；\n3. 使用同一解释器从旧项目根重新执行 `python -m pip install -e .`；\n4. 用显式 `--db ./data/market.duckdb` 重新执行 `status` 和 `validate`。\n\n代码回退不要求回退或删除本地数据，因为本次 monorepo 迁移没有修改数据库 schema。"
>    },
>    {
>     "chunk_id": 1356,
>     "text": "## 1. 安装状态与运行要求\n\n先检查，不改变环境：\n\n```bash\nhithink-finance version --format json\nnode --version\nnpm --version\n```\n\n- 命令存在且能返回版本：继续检查版本、认证和 Skills。\n- 命令不存在：要求 Node.js `>=22.12.0` 与可用 npm。\n- 不要仅凭目录存在判断全局命令已安装；应以 PATH 中可执行命令为准。"
>    },
>    {
>     "chunk_id": 1601,
>     "text": "on3 scripts/selftest.py`。不要在正在运行或可续跑的批次中途更新。\n如果 Skill 不是 Git 仓库，或 GitHub 暂时无法访问，报告“无法确认版本”并继续使用本地版本。\n\n**1. 体检。** 它不花算力——只调用 `balance` 和 `factor_list`；唯一会写的东西是 `~/.pandaai/config.yaml`，\n且仅在该文件缺失时创建，因为 CLI 自己创建不了它。直接运行，不要用自己的话复述它的功能：\n\n```bash\npython3 scripts/bootstrap.py\n```\n\n它会依次检查 Skill 是否落后、Python 环境、CLI 安装、配置文件、登录状态、算力余额、账号已有的因子数量，\n以及随技能附带的字段与算子参考，并在任何一步不满足时打印出确切的下一条命令。\n这里的脚本在 Windows、macOS、Linux 上都能跑；Windows 上解释器是 `python`，不是 `python3`。"
>    },
>    {
>     "chunk_id": 989,
>     "text": "# DB 状态 —— 版本、行数、最大日期\nmarketdb status --json --db data/market.duckdb"
>    },
>    {
>     "chunk_id": 1122,
>     "text": "### 约束与错误\n\n- `date` 必须为 `yyyy-MM-dd`，否则返回 `code=1002`。\n- `date` 不在一年内时返回 `code=1003`。\n\n<a id=\"special-data-hot-stock-rank-trend\"></a>\n<a id=\"special-data-hot-stock-rank-trend--接口列表\"></a>\n<a id=\"special-data-hot-stock-rank-trend--个股排名走势\"></a>"
>    },
>    {
>     "chunk_id": 1879,
>     "text": "## 🛠️ Technical Architecture\n\n- **Backend**: Flask + Python\n- **Frontend**: HTML + CSS + JavaScript\n- **Charts**: Plotly.js\n- **Data processing**: Pandas + NumPy\n- **Model**: Hugging Face Transformers"
>    },
>    {
>     "chunk_id": 933,
>     "text": "## 自己改样例 / 加新样例\n\n照着 `01_quickstart.py` 改最容易：换 `THSCODE`、换 `WINDOW_DAYS`、换 `adjust`。\n\n加新样例时一并更新本 README 的\"样例清单\"表格。命名规则：`NN_<英文短名>.py`，编号按学习路径单调递增。\n\n需要更细的能力 / 参数 / 错误码？\n\n- 本地查询：[`../toolkit/marketdb/README.md`](../toolkit/marketdb/README.md)\n- 远端 API：[`../toolkit/fuyao/README.md`](../toolkit/fuyao/README.md)\n- 两个怎么配合：[`../toolkit/README.md`](../toolkit/README.md)"
>    }
>   ],
>   "jid": "EA23"
>  },
>  {
>   "query": "在首次跑完老师四臂当天做判定时，若单跳对照未达到 0.95 且理由里出现“没执行”类问题，应先把原因归为什么并采取什么动作？同一轮若要排查创空间页 iframe 被拒，网关默认的嵌入限制是什么，Docker bundle 又放宽允许哪些域名来源？",
>   "gold_answer": "单跳不成立意味着装置或量具出了问题，应先停止判老师，修复执行与回喂；本轮全部读动作作废。iframe 被拒是网关默认 CSP 的 `frame-ancestors 'none'` 禁止嵌入；Docker bundle 放宽为允许 self、modelscope.cn 及其子域、modelscope.ai 及其子域。",
>   "contexts": [
>    {
>     "chunk_id": 1871,
>     "text": "### Nucleus Sampling (top_p)\n- **Range**: 0.1 - 1.0\n- **Effect**: Controls prediction diversity\n- **Recommendation**: 0.95-1.0 to consider more possibilities"
>    },
>    {
>     "chunk_id": 304,
>     "text": "## 定位\n\n快速查看自选股中哪些标的出现当日异动，以及接口返回的事实性原因。默认观察同花顺、贵州茅台和平安银行。"
>    },
>    {
>     "chunk_id": 162,
>     "text": "## 工具描述\n\n> 按同花顺代码批量查询当日个股异动原因，按请求代码首次出现顺序返回匹配记录；\n> 格式合法但当日无异动的代码会被忽略。"
>    },
>    {
>     "chunk_id": 1851,
>     "text": "# 跳过已存在的模型\npython train_sequential.py --config configs/config_ali09988_candle-5min.yaml --skip-existing"
>    },
>    {
>     "chunk_id": 1641,
>     "text": "## 研究复盘流程\n\n**每一批**跑完都做一遍，不要留到最后。\n\n**归因。** 用一句话说清每个赢家的经济机制；说不清就当噪声。然后查它重复了什么——下载因子值，\n与已有因子集做截面 Spearman 相关（`scripts/analyze.py corr`）。与已持有因子相关 0.85 的「新」因子不是新的。\n\n**证伪。** 先说清什么能推翻这个结论，然后就去测：剔除市值最小的 20%、按自然年拆开、\n回看窗口变动 ±50%、换调仓周期。被证伪的想法记下来，别让它们再回来。\n\n**成本校验。** 套用换手率折算后重新排序。有些榜首撑不过这一步。本地算换手也要带上方向：\n`scripts/analyze.py turnover --direction 0` 量的是最低分位，那才是方向为 0 的因子真正持有的一端。\n\n**决策。** 加码、正交化、放弃，三选一，并且写下来。没有显式的「放弃」动作，\n死掉的方向一周后会被重新探索一遍。\n\n复盘表与证伪菜单见 [references/playbook.md](references/playbook.md)。"
>    },
>    {
>     "chunk_id": 1636,
>     "text": "d` | 失败默认是终态，因为重试一次和第一次一样扣算力 |\n| `--hypotheses N` | 整个研究累计测过的候选数，用于多重检验阈值 |\n\n每次批次结束，在候选文件同一目录得到三类资产：\n\n- `candidates.results/<run_id>.json`：完整原始 `factor_run` 返回，供以后新增指标时本地复核；\n- `candidates.report.md`：按扣成本多头超额排序的研究报告；\n- `candidates.report.csv`：可筛选的表格，含 IC、方向端超额收益、换手、年化成本、净超额、方向端夏普、最大回撤和月度胜率。\n\n`--report-only` 只用已保存 state 重建 Markdown 和 CSV，不会调用 CLI 或花算力。报告里的夏普、回撤和月度胜率是**单因子方向端诊断**；它们不能替代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。"
>    },
>    {
>     "chunk_id": 1494,
>     "text": "{{round_trip}}\\n附件：{{#attachments}}\\n\\n先检查 CLI 版本，再用短区间探测服务端回测上限；按 SKILL.md 流程执行，并按用户选择的目标排序候选。\"\n}\n```"
>    },
>    {
>     "chunk_id": 766,
>     "text": "## 窗口与分页\n\n- 无额外时间窗口限制，仍按命令参数和上游返回为准。\n- 使用 `--limit` + `--offset` 翻页；全量抓取时循环到返回条数小于 limit。"
>    },
>    {
>     "chunk_id": 886,
>     "text": "## 窗口与分页\n\n- 无额外时间窗口限制，仍按命令参数和上游返回为准。\n- 使用 `--limit` + `--offset` 翻页；全量抓取时循环到返回条数小于 limit。"
>    },
>    {
>     "chunk_id": 782,
>     "text": "## 窗口与分页\n\n- 无额外时间窗口限制，仍按命令参数和上游返回为准。\n- 使用 `--limit` + `--offset` 翻页；全量抓取时循环到返回条数小于 limit。"
>    }
>   ],
>   "jid": "EA24"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"EA17","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及seed路径、目录落盘、交易日窗口或成交洁净判断。"},
  {"jid":"EA18","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及行业槽、题面数与训练行数、泛化分组或污染审计语料。"},
  {"jid":"EA19","verdict":"not","cited_chunk_ids":[],"reason":"上下文未提及空结果丢弃计数，也未列出五个学习器。"},
  {"jid":"EA20","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及约束校验与反馈调度模块，也未提及检索池复测故障。"},
  {"jid":"EA21","verdict":"not","cited_chunk_ids":[],"reason":"上下文未说明成分表缺失、概念表类型或mom120与慢复合分的相关性。"},
  {"jid":"EA22","verdict":"not","cited_chunk_ids":[],"reason":"上下文未提及剧本日志真名，也无两个SUE口径的具体秩相关数值。"},
  {"jid":"EA23","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及重放步骤编号、WindowsApps解释器或具体numpy/pandas版本。"},
  {"jid":"EA24","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及单跳对照处置、读取作废或iframe嵌入与Docker域名限制。"}
]
```
