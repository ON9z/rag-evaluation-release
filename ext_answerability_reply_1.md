# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份新领域 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"EA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "一次面数复核把对旧版的改动定成几处而不是两处；按既有预注册标准，high 层还需满足哪些检查、经济下限冻结为多少并登记到哪里，而一份仍是裸 markdown 的冻结条款为何没有强制力？",
>   "gold_answer": "对旧版是 6 处订正，不是 2 处。既有预注册标准要求 tier，high 层还需 construct_data_check、oos_lock 和 power，经济下限冻结为 0.6%/年，并登记到 docs/v3-preregistry.jsonl 哈希链登记簿。当前文档仍是裸 markdown、无哈希、无 tier，所以该冻结条款不在自动通路上，没有任何东西强制它。",
>   "contexts": [
>    {
>     "chunk_id": 805,
>     "text": "## 边界声明\n\n- 只做描述性、可复现、数据来源明确的研究辅助；不要生成买入/卖出/持有建议。\n- 必须保留查询 SQL、输入文件路径、输出路径、行数和时间窗口，便于复核。"
>    },
>    {
>     "chunk_id": 1636,
>     "text": "d` | 失败默认是终态，因为重试一次和第一次一样扣算力 |\n| `--hypotheses N` | 整个研究累计测过的候选数，用于多重检验阈值 |\n\n每次批次结束，在候选文件同一目录得到三类资产：\n\n- `candidates.results/<run_id>.json`：完整原始 `factor_run` 返回，供以后新增指标时本地复核；\n- `candidates.report.md`：按扣成本多头超额排序的研究报告；\n- `candidates.report.csv`：可筛选的表格，含 IC、方向端超额收益、换手、年化成本、净超额、方向端夏普、最大回撤和月度胜率。\n\n`--report-only` 只用已保存 state 重建 Markdown 和 CSV，不会调用 CLI 或花算力。报告里的夏普、回撤和月度胜率是**单因子方向端诊断**；它们不能替代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。"
>    },
>    {
>     "chunk_id": 1651,
>     "text": "## 固定口径\n\n- 股票池为沪深全 A / 中证全指，剔除 ST、当日停牌和当日一字板。\n- 每个截面因子先做 1%--99% Winsorize，再做 Z-score；池内有效因子等权合成。\n- 有效因子少于 5 个时，当月积分冻结，历史累计积分保留。\n- 池统一配置 1--10 个交易日调仓周期，提交后不能修改；所有因子和组合按同一周期采样。\n- 合成组合按综合因子排序持有前 10%；反向因子持有低值端。\n- 单边交易成本为 0.3%；基准为中证全指。\n- 每个统一调仓日生成一条 IC、RankIC、ICIR 和 IC 胜率记录；非调仓日沿用信号，不产生新的调仓统计。\n- IC 使用 Pearson 相关；RankIC 使用 Spearman 相关。"
>    },
>    {
>     "chunk_id": 1551,
>     "text": "check; use 2–4 only when a coarse long/short split is the explicit objective. Never compare group-return\nlevels across different group counts as if they were the same portfolio, and keep the chosen value fixed\nacross probe, full-window, falsification, OOS, and the final dashboard workflow."
>    },
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 1000,
>     "text": "→ 直接打印没问题\n- N 只 × 1 年，N ≤ 20 → `head()` 看看 OK\n- 全市场或 N ≥ 100 → 落盘，回报 shape\n- SQL 聚合后行数 < 1000 → 直接打印\n\n`N > 200` 时优先用 `db.get_panel(...)` 而不是巨长的 `IN (...)` 列表 —— 更快，也避免 SQL 字符串爆炸。\n\n---"
>    },
>    {
>     "chunk_id": 126,
>     "text": "## 使用约束\n\n- 本项目不设置累计调用次数上限，但调用方应避免短时间集中请求或使用过高并发；触发动态限流后应降低频率和并发度，并在适当延迟后重试。\n- 全市场、分页全集、多标的或长时间窗口结果必须落盘，只在终端或对话中展示路径、行数、窗口和摘要。\n- 首次使用名称或不完整代码时，应先检索并确认唯一 `thscode`，不要猜测交易所或指数后缀。\n- 历史行情结果应注明时间窗口和复权口径；财务结果应注明报告期。\n- 离线文档、测试和帮助信息只能证明支持范围；线上可用性需要通过实际授权请求验证。\n- 真实数据不可用时应说明原因，不使用近似数据、静态示例或模拟数据替代。\n- 本项目提供金融数据访问和研究数据准备工具，不提供投资建议。"
>    },
>    {
>     "chunk_id": 1643,
>     "text": "## 脚本\n\n这些是拿来执行的，不是拿来读的。只依赖标准库。\n\n| 脚本 | 用途 |\n|---|---|\n| `scripts/bootstrap.py` | 体检：Skill 新鲜度、环境、配置、登录状态、算力、因子数量 |\n| `scripts/batch.py` | 批量创建 / 运行 / 汇总，可续跑，按扣除成本后的净值排序 |\n| `scripts/analyze.py` | 用下载的 CSV 本地算 Spearman 相关与换手率 |\n| `scripts/competition_proxy.py` | 从保存的结果快照离线计算 A/B/C 比赛规则代理；绝不调用 CLI |\n| `scripts/selftest.py` | 脚本离线自检，改动任一脚本之后跑一遍 |"
>    },
>    {
>     "chunk_id": 1640,
>     "text": "己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```\n\n`turnoverRate` 是分析工具返回的方向端单次/周期换手观察值；比赛 C 使用当月各调仓日单边换手率之和，不能直接把单次值\n代入官方 C。`batch.py` 默认按单边 0.3%、买卖两边合计 0.6% 折算用于历史筛选；用户可以按资金规模、标的和执行条件修改\n成本假设。普通因子挖掘不受 A/B/C 硬目标约束，比赛模式才按比赛口径筛选。\n\n**公开名称与研究说明分开。** 当前 CLI 可靠暴露的是 `--name`，没有稳定可用的描述字段。提交或看板使用不暴露思路的名称，\n例如 `F-A17`；在候选状态文件旁维护本地登记表，记录因子 ID、公式或 Python 文件哈希、方向、调仓周期、分组数、日期、经济机制和验证状态。\n名称里不要放字段名、算子、窗口或权重。登记表才是 AI 的解释材料和审计记录，看板名称只是标识符。"
>    },
>    {
>     "chunk_id": 1845,
>     "text": "### 数据格式\n\nCSV文件必须包含以下列：\n- `timestamps`: 每个数据点的时间戳\n- `open`: 开盘价\n- `high`: 最高价\n- `low`: 最低价  \n- `close`: 收盘价\n- `volume`: 交易量\n- `amount`: 交易金额\n\n(volume和amount可以全0如果没有这部分的数据)"
>    }
>   ],
>   "jid": "EA01"
>  },
>  {
>   "query": "在ModelScope上线检查中，页面状态和健康端点该看到什么，平台占用Authorization及注入Bearer时网关要怎样避免站内请求401？研究上又为什么禁止把单样本尺子的离谱结果当结论、以及挑选方向与预注册相反的p值立项？",
>   "gold_answer": "上线检查要求/healthz为200、根路径需邀请码登录、/api/v1/health带X-FinAgent-Key返回200；页面应出现as_of、paper_pending、live=0、WEAK_PASS，且无8888/8899/8900链接。平台占用Authorization，Docker创空间不要用Bearer；平台还会注入自己的Bearer，网关只把fak_开头的Bearer当应用key，其余忽略并回落cookie，否则站内对话或设置会401 unauthorized_malformed。研究上，单样本尺子的“好得离谱”结果本窗口已抓出5次，不能当结论；方向与预注册相反者即使p≈0.0002~0.0015也被多次拒绝，不得拿来挑p值立项。",
>   "contexts": [
>    {
>     "chunk_id": 1090,
>     "text": "查，不得补零或使用模拟数据 |\n| `3004` | 目标类型不支持该能力 | 选择适用于该资产类型的端点，不重试原请求 |\n| `4001` | 限流 | 指数退避，最多重试 3 次 |\n| `5001`/`5002`/`5003` | 服务端或上游异常 | 退避重试；持续失败时保留 `request_id` |"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 390,
>     "text": "## 关键边界\n\n- 反转因子与未来收益的Rank IC预期为负。\n- 若样本长期呈正IC，必须标记“样本更偏动量，反转证据不足”。\n- 两个 dump 下载端点使用平台登录态返回短时效预签名链接，并受 capability 权限控制；必须应用复权事件后才能计算横截面收益。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 76,
>     "text": "## 大数据纪律\n\n禁止把全市场、分页全集、多年或多标的原始结果输出到会话上下文。\n\n```bash\n<command> ... > /tmp/result.json"
>    },
>    {
>     "chunk_id": 747,
>     "text": "te-actions](references/market-corporate-actions.md)   | Query adjustment events                                                                                                       |\n| [market history](references/market-history.md)                       | Query daily A-share history                                                                                                   |\n| [market panel](references/market-panel.md)                           | 需要本地库覆盖请求窗口；适合作为研究样本输入。"
>    },
>    {
>     "chunk_id": 1639,
>     "text": "## 解读结果\n\n平台把多空年化放在最显眼处，而这假设了 A 股参与者建不起来的空头腿。除非用户另有明确目标，默认优先呈现可交易长端的结果；用户也可以自行指定排序指标、成本假设和风险约束。\n\n1. **多头分组的超额收益。** 平台按全市场因子值排序，前10%组成等权组合，并在创建时确定的调仓周期同步调仓。\n   分组按因子值升序排列，所以 `--factor-direction 1` 时多头侧是分组10，为 `0` 时是分组1。看错一端，全部结论都会反过来。\n2. **十组单调性**：只在极端组起作用的因子很脆弱。\n3. **IC_mean 的 t 统计量对应的 p 值**，即表里的 `IC_p` 列；Rank_IC 没有自己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```"
>    },
>    {
>     "chunk_id": 801,
>     "text": "| 用户意图                  | 首选命令 / 路由                                                           |\n| ------------------------- | ------------------------------------------------------------------------- |\n| 用户要构造研究样本/面板   | 先按 research-workflow 确认库文件与迁移计划，再校验质量、窗口和样本后导出 |\n| 用户要 SQL 统计或因子分布 | 用 `db query` 小结果或 `db export` 大结果                                 |\n| 用户要解释数据缺口        | 先 `data validate`，必要时 `data sync` 或 `data repair`                   |\n| 用户要实时快照或最新榜单  | 切到对应业务 skill，不在 research 中直接取数"
>    },
>    {
>     "chunk_id": 748,
>     "text": "](references/market-panel.md)                           | 需要本地库覆盖请求窗口；适合作为研究样本输入。                                                                                |\n| [market snapshot](references/market-snapshot.md)                     | Query A-share price snapshots                                                                                                 |"
>    },
>    {
>     "chunk_id": 151,
>     "text": "## 认证与恢复\n\n- 所有服务使用请求头 `X-api-key`。\n- 业务成功条件是响应信封 `code=0`，不能只看 HTTP 200。\n- `code=2003`、`Invalid or revoked API key`、401 或 403 通常表示 Key 缺失、无效、已撤销或客户端没有正确传递请求头。\n- 认证失败时，先重新检查 `HITHINK_FINANCE_API_KEY` 和 Skill 的用户级凭据文件。仍未配置时，引导用户前往 <https://fuyao.aicubes.cn/admin/> 创建 Key，并说明既可以按平台命令配置，也可以交给 Agent 代为安全配置；不得强制用户在对话中粘贴，也不得复述收到的 Key。\n- 更新配置后通常需要重启或重连 MCP 客户端，再对目标服务执行一次最小验证。"
>    },
>    {
>     "chunk_id": 387,
>     "text": "### 页面产物\n\n- 生成可离线打开的单文件 HTML，所有 CSS、图表、示例数据和 JavaScript 内联。\n- 页面必须显著标注数据时间、模拟/真实模式、来源 endpoint、计算口径和“非投资建议”。\n- 不得把 API Key 写入浏览器；真实取数由本地服务读取环境变量中的 API Key。\n- 参数修改需显示未应用状态；运行后输出收益、风险、风险调整、稳定性、交易成本和策略专属诊断。\n```"
>    }
>   ],
>   "jid": "EA02"
>  },
>  {
>   "query": "记录 analyst_upside 的 buggy/fixed 及按年拆分的文件是哪一个？在约束随 regime 动态的方案里，哪些选择、阈值和分面要接入市场状态日表的宽度维度，因子要在什么条件下才算 PASS？",
>   "gold_answer": "记录该内容的是 data/combined_rerun_20260904.json。动态方案要把 selection、COVERAGE_MIN 和 regime 分面接入 market_state_daily 的宽度维度，并在指数失真时降权；因子必须在每个 regime 桶里都净正才 PASS，否则降级为只在特定 regime 部署的条件因子。",
>   "contexts": [
>    {
>     "chunk_id": 1629,
>     "text": "**给用户的两条选择建议。** 默认走 `A-first`：把近 5 年 A 代理尽量做高，同时不接受扣成本后明显为负的多头端。\n用户也可以明确选择 `B-regime`：承认可能牺牲 A，专门选择在与当前环境相似的历史阶段表现更好的因子，并记录\n环境定义、样本长度和失效条件。两条路径都是提交前的研究筛选；最终只进入同一个正式因子池，未来新增记录才是 B。"
>    },
>    {
>     "chunk_id": 1122,
>     "text": "### 约束与错误\n\n- `date` 必须为 `yyyy-MM-dd`，否则返回 `code=1002`。\n- `date` 不在一年内时返回 `code=1003`。\n\n<a id=\"special-data-hot-stock-rank-trend\"></a>\n<a id=\"special-data-hot-stock-rank-trend--接口列表\"></a>\n<a id=\"special-data-hot-stock-rank-trend--个股排名走势\"></a>"
>    },
>    {
>     "chunk_id": 1640,
>     "text": "己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```\n\n`turnoverRate` 是分析工具返回的方向端单次/周期换手观察值；比赛 C 使用当月各调仓日单边换手率之和，不能直接把单次值\n代入官方 C。`batch.py` 默认按单边 0.3%、买卖两边合计 0.6% 折算用于历史筛选；用户可以按资金规模、标的和执行条件修改\n成本假设。普通因子挖掘不受 A/B/C 硬目标约束，比赛模式才按比赛口径筛选。\n\n**公开名称与研究说明分开。** 当前 CLI 可靠暴露的是 `--name`，没有稳定可用的描述字段。提交或看板使用不暴露思路的名称，\n例如 `F-A17`；在候选状态文件旁维护本地登记表，记录因子 ID、公式或 Python 文件哈希、方向、调仓周期、分组数、日期、经济机制和验证状态。\n名称里不要放字段名、算子、窗口或权重。登记表才是 AI 的解释材料和审计记录，看板名称只是标识符。"
>    },
>    {
>     "chunk_id": 900,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 567,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 800,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 599,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 772,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 875,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 628,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    }
>   ],
>   "jid": "EA03"
>  },
>  {
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "contexts": [
>    {
>     "chunk_id": 563,
>     "text": "路径；父级链接和移除所有权冲突会明确失败并保留用户内容。\n- 已完成隔离临时用户目录的文件级测试，包括空环境、历史目录误检、显式追加、共享链接、复制模式、链接修复和移除排除规则；CLI help、capabilities/schema、生成契约和文档同步由相应测试与构建验证。\n- 尚未完成真实 WorkBuddy/QClaw 客户端加载验证，以及 macOS/Linux 上的实际全局安装与升级验证；本记录不把文件级 `ready` 状态表述为客户端已加载。"
>    },
>    {
>     "chunk_id": 801,
>     "text": "| 用户意图                  | 首选命令 / 路由                                                           |\n| ------------------------- | ------------------------------------------------------------------------- |\n| 用户要构造研究样本/面板   | 先按 research-workflow 确认库文件与迁移计划，再校验质量、窗口和样本后导出 |\n| 用户要 SQL 统计或因子分布 | 用 `db query` 小结果或 `db export` 大结果                                 |\n| 用户要解释数据缺口        | 先 `data validate`，必要时 `data sync` 或 `data repair`                   |\n| 用户要实时快照或最新榜单  | 切到对应业务 skill，不在 research 中直接取数"
>    },
>    {
>     "chunk_id": 1344,
>     "text": "## 先判断处于哪种状态\n\n1. 检查 PATH 中是否存在 `hithink-finance`，存在时读取 `hithink-finance version --format json`。\n2. 未安装、版本异常、需要配置认证、检查内置 Skills、诊断、升级或卸载时，读取 [安装、配置与生命周期](cli/setup.md)。\n3. **已经安装且确定使用 CLI 完成金融任务时，不要把本入口当成功能契约。**先运行：\n\n```bash\n   hithink-finance skills status --format json\n   hithink-finance capabilities --format json\n   ```"
>    },
>    {
>     "chunk_id": 805,
>     "text": "## 边界声明\n\n- 只做描述性、可复现、数据来源明确的研究辅助；不要生成买入/卖出/持有建议。\n- 必须保留查询 SQL、输入文件路径、输出路径、行数和时间窗口，便于复核。"
>    },
>    {
>     "chunk_id": 546,
>     "text": "### A. 普通用户已安装 Codex、WorkBuddy、QClaw\n\n用户只运行 `npm install -g hithink-finance`。安装器自动为这三个 Agent 建立链接，其他 Agent 目录不会创建。成功路径不增加问答或冗长输出。\n\n随后运行 `hithink-finance skills status`，可看到：\n\n```text\n策略：自动检测\nSkills：与当前 CLI 一致\nCodex       就绪  链接\nWorkBuddy   就绪  链接\nQClaw       就绪  链接\n```\n\n状态中的“就绪”指文件与链接验证通过，不声称客户端已经加载。必要时新建 Agent 会话即可发现 Skills。"
>    },
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 1637,
>     "text": "代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。\n\n默认先用公式：它便于审阅、字段与算子参考也更直接。用户明确需要路径依赖状态、复杂表格处理或其他公式难以清楚表达的逻辑时，Agent 应自动改走 Python 路径，并说明切换原因。Python 候选单独建立文件，避免和公式定义混淆：\n\n```text"
>    },
>    {
>     "chunk_id": 1003,
>     "text": "复权语义提醒：\n\n- `adjust=\"none\"` → 不复权原始 OHLCV（权威事实表，对账用）\n- `adjust=\"forward\"`（前复权）→ 分析默认值，最新价对齐，历史价回调\n- `adjust=\"backward\"`（后复权）→ 历史价对齐，最新价上调（少用）\n\n---"
>    },
>    {
>     "chunk_id": 540,
>     "text": "## 生命周期与共享链接\n\n安装、升级和手动 sync 复用同一个同步流程：读取包内 manifest → 解析策略 → 检测与解析目标 → 准备共享内容 → 建立或修复链接 → 验证并记录结果。\n\n共享内容存放在 CLI 用户级数据目录下的 `skills` 区域；Agent 目录内逐个 Skill 建立链接，不替换整个 `skills` 根目录。\n\n```text\nCLI 用户级数据目录 / skills / 当前内容\n  ├─ hithink-finance-shared\n  └─ hithink-finance-market\n             ↑              ↑\nCodex / skills / 同名链接   WorkBuddy / skills / 同名链接\n```"
>    },
>    {
>     "chunk_id": 1004,
>     "text": "## Schema 速查\n\n| 层 | 对象 | 说明 |\n| --- | --- | --- |\n| raw | `raw_kline_daily` | 不复权日 K 权威事实表 |\n| raw | `raw_adjustment_events` | 复权事件（除权除息）权威事实表 |\n| calc | `calc_adjust_factor_daily` | 日频前 / 后复权因子，`rebuild-factors` 可重算 |\n| dim | `dim_symbol` | 标的目录（`sync-symbols` 来填） |\n| view | `v_daily` | 不复权 + 干净列 |\n| view | `v_daily_qfq` | 前复权 OHLC（含 `forward_factor`） |\n| view | `v_daily_hfq` | 后复权 OHLC（含 `backward_factor`） |\n| view | `v_symbol` | 干净的标的列表 |\n| meta | `_meta`, `_import_batches` | schema 版本、批次记录 |"
>    }
>   ],
>   "jid": "EA04"
>  },
>  {
>   "query": "按既定方式运行 Qwen2.5-7B 学生评测时，臂与基座能否在开跑后更换，主要评测入口和输出文件是什么？若研究用到公告和指数数据，公告从何时开始有覆盖、此前状态如何，能否用记忆补，指数接口又覆盖哪些字段和标的？",
>   "gold_answer": "学生侧的臂与基座在开跑前写死，跑完不许更换；入口为 `exam_v4_student_eval.py`，使用 R_nf4 臂、指定 L0 的 adapter 和 Qwen2.5-7B-Instruct 快照，最大新生成 8192，输出到 `logs/tmp/_mc4/exam_v5_student_L0_s<seed>.json`。公告表 apocdata_announcements 只覆盖 2026-05-18 起，此前为 unknown，且不能用记忆补公告；指数接口覆盖 close、change_pct、pe、pb 且按 as_of，标的包括上证 000001 和创业板 399006。",
>   "contexts": [
>    {
>     "chunk_id": 951,
>     "text": "## 什么时候使用\n\n- 最新或当天 A 股行情\n- 历史 K 线按标的补缺\n- 公司行动、财务报表、财务指标和交易日历\n- A 股当前估值快照\n- A 股集合竞价快照与短期基准\n- 股票/指数名称、ticker、`thscode` 检索与消歧\n- 指数/板块目录、成分股和行情\n- 基金档案、公司、经理、持仓、财务、净值、收益、公开资讯和场内基金行情\n- 公开期货期权品种、合约、持仓、仓单、基差、日程和行情\n- 涨停、跌停、炸板、连板、当日异动、热榜和龙虎榜\n- 全市场 Market Dumps 的远端签出流程\n\n分钟 K、tick、海外行情、宏观数据、新闻公告原文和研报不在当前公开能力内。"
>    },
>    {
>     "chunk_id": 1618,
>     "text": "## 第 4 步：搞清楚有什么可用\n\n写任何公式之前先查下面两份，因为名字写错要花一次运行才能发现：\n\n- [references/fields.md](references/fields.md)：348 个公式模式基础字段，并索引到完整的回测因子目录——\n  十四张表共 949 条，覆盖财报三张表、估值与各类衍生指标、技术指标定义、Barra 风险因子，\n  以及日频与日内计算因子\n- [references/operators.md](references/operators.md)：官方算子手册全文，十一个类别，\n  每个函数含签名、说明、用法与示例\n\n公式模式下的可用性可能与数据接口不同，用到陌生字段时先在短区间验证一次。"
>    },
>    {
>     "chunk_id": 975,
>     "text": "## 什么时候用\n\nAI agent 读到本文件后，匹配以下关键词时应该触发：\n\n- 本地 A 股行情 / 历史 K 线 / 日线 / OHLCV\n- 复权 / 前复权 / 后复权 / qfq / hfq / 复权因子\n- 增量更新 / update-daily / 补当天数据\n- 全市场截面 / panel / 因子研究 / 选股回测\n- thscode 形态的代码：`600519.SH`、`300033.SZ`、`000001.SZ` …\n- 直接 SQL 查 DuckDB / `data/market.duckdb`\n\n**不要**触发：实时盘口、tick 级数据、海外行情、宏观指标、基本面财报（财报走 [`python/toolkit/fuyao/`](../fuyao/README.md)）。"
>    },
>    {
>     "chunk_id": 809,
>     "text": "## 参数选择策略\n\n- 小样本探索用 `db query`，并在 SQL 中显式 `LIMIT`。\n- 下游分析、全市场、长区间、多因子结果用 `db export` 或 `market panel`。\n- 研究报告必须记录 SQL、时间窗口、库路径或输出文件路径、行数。\n- 按用户要求筛选并检查每个目标标的的日期覆盖与样本数；全库 min/max 仅是初步概览。空库也可能质量通过，不能代替样本验收。"
>    },
>    {
>     "chunk_id": 935,
>     "text": "## 决策树\n\n| 判断 | 选择 |\n| --- | --- |\n| 数据已在 `data/market.duckdb` 且新鲜度满足任务 | [`marketdb`](marketdb/README.md) |\n| 需要最新/当天数据、集合竞价、财报、估值、指数、基金、特色数据或标的目录 | [`fuyao`](fuyao/README.md) |\n| 不确定本地覆盖范围 | 先运行 `marketdb describe --db data/market.duckdb` |\n| 需要全市场、多年研究数据 | 先建库/同步，再用 marketdb；不要逐标的拉远端历史 |"
>    },
>    {
>     "chunk_id": 936,
>     "text": "### 按数据类型\n\n| 数据 | 本地 marketdb | 远端 toolkit |\n| --- | --- | --- |\n| 历史日 K、复权视图、面板、SQL | 主路径 | 仅补缺或按标的取数 |\n| 最新行情快照 | 不适用 | 主路径 |\n| 公司行动 | 本地事件与日级复权因子 | 最新事件流 |\n| 财务报表与财务指标 | 不适用 | 主路径 |\n| A 股当前估值快照 | 不适用 | 主路径 |\n| A 股集合竞价 | 不适用 | 快照与短期基准 |\n| 标的目录 | `dim_symbol` / `v_symbol` | 检索、分页与刷新 |\n| 交易日历 | 可从本地交易日推导 | 官方窗口 |\n| 指数/板块 | 不适用 | 目录、成分和行情 |\n| 涨停、跌停、炸板、连板、异动、热榜、龙虎榜 | 不适用 | 主路径 |\n| 全市场 Parquet | 本地导入和管理 | 远端 Market Dumps 签出 |\n\n分钟 K、tick、海外行情、宏观数据、新闻公告原文和研报不在当前公开能力范围内。"
>    },
>    {
>     "chunk_id": 1136,
>     "text": "> **note 数据语义**\n> - 每个返回项固定包含 5 个指标字段；上游空值返回 `null`，不会补零。\n> - 负值和高精度十进制值原样返回，服务端不做估值计算、聚合、取绝对值或四舍五入。\n> - 上游未返回的股票不会生成占位项；无匹配记录时返回 `code=0`、`total=0`、`item=[]`。"
>    },
>    {
>     "chunk_id": 1349,
>     "text": "-format json`。成功条件是进程退出码 0 且信封 `ok=true`；不要按上游 `code=0` 解析 CLI 输出。只有具体命令声明的 `--output` 才能落盘，它不是全局选项。\n\n`data validate` 的外层成功表示检查已执行，质量通过还要求 `data.ok=true`；样本和时间覆盖需独立核验。严格只读研究按配套 research Skill 的前置流程先确认文件存在和迁移计划为空，再执行质量检查。`data status` 可创建缺失数据库，`data validate` 和 `db describe` 会应用普通迁移。"
>    },
>    {
>     "chunk_id": 1847,
>     "text": "## 2. 准备config文件\n\ndata_path及预训练模型路径需要修改，训练参数可以自己调节\n\n```yaml"
>    },
>    {
>     "chunk_id": 1417,
>     "text": "## 在线回测\n\n先查询可用指标，再构造回测条件。"
>    }
>   ],
>   "jid": "EA05"
>  },
>  {
>   "query": "当前引用面级合计应指向哪份复核位置？真正写龙虎榜的代码文件和另一个端点分别是什么？",
>   "gold_answer": "当前面级合计应引§复核58（docs/lifecycle-face-census-20261018.md:4848）；真正的龙虎榜写者是src/data/market/dragon_tiger.py，使用另一个端点RPT_DAILYBILLBOARD_DETAILSNEW。",
>   "contexts": [
>    {
>     "chunk_id": 394,
>     "text": "### 数据任务\n\n1. 先调用 `GET /api/a-share/calendar/trading-days` 取得近一年交易日，再逐日调用龙虎榜端点读取全部榜、机构榜或游资榜；默认只纳入 `range_days=1`，避免1日榜与3日榜重复。\n2. 一只股票有多个概念时按概念数等分净额，保证概念聚合总额守恒。\n3. 生成概念累计净额轨迹、端点防碰撞标签、资金路径和股票正负贡献联动。"
>    },
>    {
>     "chunk_id": 466,
>     "text": "### 数据任务\n\n1. 先调用 `GET /api/a-share/calendar/trading-days` 取得近一年交易日，再逐日调用龙虎榜端点读取全部榜、机构榜或游资榜；默认只纳入 `range_days=1`，避免1日榜与3日榜重复。\n2. 一只股票有多个概念时按概念数等分净额，保证概念聚合总额守恒。\n3. 生成概念累计净额轨迹、端点防碰撞标签、资金路径和股票正负贡献联动。"
>    },
>    {
>     "chunk_id": 433,
>     "text": "复制完整 Prompt</strong></summary>\n<pre><code>请使用已安装的 `hithink-finance` Skill，通过 REST API 生成一张“龙虎榜机构与游资观察”看板；不假设本地存在项目仓库。"
>    },
>    {
>     "chunk_id": 465,
>     "text": "a></p><details><summary><strong>复制完整 Prompt</strong></summary><pre><code>请使用已安装的 `hithink-finance` Skill，生成一张\"龙虎榜资金流向拓扑台\"数据观测看板。所有真实金融数据只能来自同花顺金融数据 API"
>    },
>    {
>     "chunk_id": 1043,
>     "text": "## 7. 复权计算合不合（自检）\n\n```python\nevents  = db.get_adjustment_events(\"300033.SZ\")\nfactors = db.get_adjustment_factors(\"300033.SZ\")\nraw     = db.get_daily(\"300033.SZ\", start=\"2024-01-01\", adjust=\"none\")\nqfq     = db.get_daily(\"300033.SZ\", start=\"2024-01-01\", adjust=\"forward\")"
>    },
>    {
>     "chunk_id": 243,
>     "text": "# 期权合约详情\n\n[业务导航](README.md)\n\n> **info**\n> 工具名：`get_options_contracts_detail`\n>\n> 对应 REST 端点：[`GET /api/options/contracts/detail`](../../api/options/options-reference.md#contracts-detail--contracts-detail)"
>    },
>    {
>     "chunk_id": 229,
>     "text": "# 标的目录（代码表浏览）\n\n[业务导航](README.md)\n\n> **info**\n> 工具名：`get_meta_tickers_list`\n>\n> 对应 REST 端点：[`GET /api/meta/tickers/list`](../../api/meta/tickers-list.md)"
>    },
>    {
>     "chunk_id": 464,
>     "text": "<table><tr><td width=\"440\" valign=\"top\"><a href=\"16-dragon-tiger-capital-flow/example.html\"><img src=\"16-dragon-tiger-capital-flow/preview.jpg\" alt=\"龙虎榜资金流向拓扑台\" width=\"420\"></a></td><td valign=\"top\"><p>把跨交易日龙虎榜净额聚合为概念轨迹，并穿透到机构、游资和股票。</p><p><strong>REST API · 龙虎榜</strong> · <a href=\"16-dragon-tiger-capital-flow/README.md\">查看完整说明</a> · <a href=\"16-dragon-tiger-capital-flow/example.html\">打开单文件 HTML</a></p><details><summary><strong>复制完整 Prompt</strong></summary><pre><code>请使用已安装的 `hithink-finance` S"
>    },
>    {
>     "chunk_id": 432,
>     "text": "<table>\n<tr>\n<td width=\"440\" valign=\"top\">\n<a href=\"08-dragon-tiger-watch/example.html\"><img src=\"08-dragon-tiger-watch/preview.jpg\" alt=\"龙虎榜机构与游资观察\" width=\"420\"></a>\n</td>\n<td valign=\"top\">\n<p>用全部榜、机构榜与游资榜观察净额结构和活跃席位。</p>\n<p><strong>REST API</strong> · <a href=\"08-dragon-tiger-watch/README.md\">查看完整说明</a> · <a href=\"08-dragon-tiger-watch/example.html\">打开单文件 HTML</a></p>\n<details>\n<summary><strong>复制完整 Prompt</strong></summary>\n<pre><code>请使用已安装的 `hithink-finance` Skill，通过 REST API 生成一张“龙虎榜机构与游资观"
>    },
>    {
>     "chunk_id": 396,
>     "text": "## 效果预览\n\n[![龙虎榜资金流向拓扑台](preview.jpg)](example.html)\n\n- [打开单文件 HTML](example.html)\n- [返回灵感目录](../README.md)"
>    }
>   ],
>   "jid": "EA06"
>  },
>  {
>   "query": "当交易所涨跌停价字段为空时，校验边界如何按参考价计算、容差多少？语料版本到训练步数的换算为何只能算“有生产者无消费者”？",
>   "gold_answer": "字段为空时按round(ref×(1±幅度),2)现算边界，比较容差1e-6；预检闸对该符号0命中，现状是有生产者无消费者，并非已接入。",
>   "contexts": [
>    {
>     "chunk_id": 362,
>     "text": "### 数据任务\n\n1. 从涨停池的 `pagination.total`、`continue_day_cnt`、`limit_up_time`、`seal_money` 和 `max_seal_money` 计算涨停数、连板数、最高板、早封率和封单留存；接口不提供炸板池，不得生成炸板数量。\n2. 使用近30日连板天梯绘制板位×日期矩阵；晋级率只能在天梯返回的有限样本内按股票代码匹配估算，并标明不是全市场晋级率。\n3. 联动连板层级变化、封单结构和 `limit_up_reason` 原因分布；接口不提供行业字段，不得把涨停原因改写成行业分布。"
>    },
>    {
>     "chunk_id": 450,
>     "text": "### 数据任务\n\n1. 从涨停池的 `pagination.total`、`continue_day_cnt`、`limit_up_time`、`seal_money` 和 `max_seal_money` 计算涨停数、连板数、最高板、早封率和封单留存；接口不提供炸板池，不得生成炸板数量。\n2. 使用近30日连板天梯绘制板位×日期矩阵；晋级率只能在天梯返回的有限样本内按股票代码匹配估算，并标明不是全市场晋级率。\n3. 联动连板层级变化、封单结构和 `limit_up_reason` 原因分布；接口不提供行业字段，不得把涨停原因改写成行业分布。"
>    },
>    {
>     "chunk_id": 32,
>     "text": "| 字段                     | 类型   | 说明                                                |\n| ------------------------ | ------ | --------------------------------------------------- |\n| `thscode`                | string | 带交易所后缀的完整 thscode，如 `600519.SH`。        |\n| `ticker`                 | string | 纯代码（无交易所后缀），如 `600519`。               |\n| `last_price`             | number | 最新成交价（原始货币）。                            |\n| `price_change`           | number | 相对前收盘价的涨跌额（原始货币）。                  |\n| `price_"
>    },
>    {
>     "chunk_id": 366,
>     "text": "## 关键边界\n\n- 连板天梯每个板位只有有限覆盖，不等于全市场涨停总数。\n- 涨停池不含炸板记录和行业字段；页面只能展示涨停池、原因分布及天梯有限样本。\n- 未知格用缺失状态表达，不将缺失当作0。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 302,
>     "text": "## 关键边界\n\n- 推荐路径：CLI。\n- 数据范围：指定或最新可用交易日涨停池；接口固定的近 30 个交易日连板矩阵。\n- 前置条件：仅需安装 Skill；统一凭据由 Skill 复用，CLI 缺失时按 Skill 指引安装。\n- 涨停池与天梯的时间范围不同，非交易日空集属于正常结果。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 904,
>     "text": "## 边界声明\n\n- `--thscodes` 最多接受 100 个原始逗号分隔 token；空 token 或非 A 股代码会被拒绝。\n- 代码会转为大写并按首次出现顺序去重；估值字段允许为空或为负数，不要擅自过滤。\n- 估值数据不是投资建议，不要据此扩写买卖、目标价或收益承诺。"
>    },
>    {
>     "chunk_id": 350,
>     "text": "## 关键边界\n\n- 财务点时以披露日为准，不使用未来披露的数据。\n- 财务报表与财务指标均为单只股票接口；观察池扩大时必须控制并发、缓存结果并遵守权限与限流。\n- 金融行业报表结构特殊，需要单独审阅；分母为0或无限值时指标留空。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 19,
>     "text": "## 结果与字段语义\n\n期货交易时间轴提供合约最近交易日的交易阶段、交易所阶段与跨日时间范围。\n\n- 期货合约使用完整 `thscode`；金融数值与日期可为 `null`，合法无数据返回空数组。"
>    },
>    {
>     "chunk_id": 338,
>     "text": "### 数据任务\n\n1. 读取同花顺行业指数目录和历史日 K，计算 5/20/60 日相对强度、成交额脉冲、排名变化与市场宽度。\n2. 用户选择行业时，再读取该行业当前成分和股票快照，计算上涨/下跌家数、等权涨跌代理与成交额活跃度。\n3. 生成行业强度气泡、近20日热力带和行业—个股联动证据；不得把当前成分的等权涨跌代理称为指数贡献。"
>    },
>    {
>     "chunk_id": 438,
>     "text": "### 数据任务\n\n1. 读取同花顺行业指数目录和历史日 K，计算 5/20/60 日相对强度、成交额脉冲、排名变化与市场宽度。\n2. 用户选择行业时，再读取该行业当前成分和股票快照，计算上涨/下跌家数、等权涨跌代理与成交额活跃度。\n3. 生成行业强度气泡、近20日热力带和行业—个股联动证据；不得把当前成分的等权涨跌代理称为指数贡献。"
>    }
>   ],
>   "jid": "EA07"
>  },
>  {
>   "query": "制定可落成判据的测试件时，流程里引用了哪些模型或统计方法（包含 t 阈值和交叉验证方式）？当前组合层依据什么阈值判定不得部署方向性仓位，并把没有边归结为哪三件事？",
>   "gold_answer": "流程引用了 Bailey/López de Prado 的 DSR/PBO/MinBTL、Harvey/Liu/Zhu 的 t≥3，以及 purged/embargo CV。当前组合层没有任何口径达到 |t| ≥ 3.2，因此不得部署任何方向性仓位；没有边不是没有信号，而是摩擦吃光、层与层互相抵消、近段环境在变。",
>   "contexts": [
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 1608,
>     "text": "能理解的说法汇报账号状态。** 用当前实测单次扣费把余额换算成实验次数；\n直接说还能跑多少次——并说明账号上已有多少个因子。\n\n**4. 写任何公式之前，先定死这三个参数。** 问用户，不要替他决定：\n\n- **调仓周期**（1–10 日）。如果比赛在提交时锁定，现在就必须定下来，之后所有候选都在这个周期下评估。\n- **回测区间**，比赛 A-first 默认使用提交日前近 5 年；每次 CLI 或服务端升级后都重新探测可用上限。10 年是否可用取决于\n  账号与服务端能力。不要强制用户预留样本外；B-regime/走步验证是可选研究路径。\n- **本次预算**，这一轮允许花多少次运行。\n\n**5. 提出一批 10–15 个候选的试探清单**，覆盖**不同**假设而不是同一想法的变体，\n先把清单给用户过目再创建。先在短区间跑，便宜地暴露公式错误。\n\n**6. 幸存者上全区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。"
>    },
>    {
>     "chunk_id": 1632,
>     "text": "度超额榜先逐月按有效交易日计算 AnnualRex，再对有效月份取算术平均；季度稳健榜使用季度平均\nSR 减去最大月回撤的两倍。年度榜直接累加各月最终积分，不把全年原始日账本重新计算一遍 A/B/C。\n\n**五因子组合是下一层，而不是单因子 C 相加。** 当用户有 6 个以上候选时，先统一跑 5 年 A、成本筛选并检查\n因子相关性，再枚举所有 5 因子组合形成待验证组合。当前 CLI 没有池级组合回测或日频账本，不能在本地诚实地选出\n“官方 C 最高”的组合；必须拿到平台池级账本后才能按 C 排序。详细边界见\n[`references/competition_rules.md`](references/competition_rules.md)。"
>    },
>    {
>     "chunk_id": 875,
>     "text": "查看 `capabilities --format json` 与目标 `schema <id> --format json`；组合规则不明确时查看 `--help` |\n| 需要执行下表某个命令         | 先读取对应 reference 文件，不要只凭命令名猜参数                                                     |\n| 全市场、分页、多标的或长区间 | 使用命令声明的 `--output <path>` 落盘，只报告摘要                                                   |"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1626,
>     "text": "验证应从同一份定义分别创建\n两个日期不重叠、名称带区间的对象。最终出现在因子看板或准备提交的对象，必须使用准确的日期、调仓周期、分组数和方向；\n试探对象与样本外对象只是研究记录，不能混作最终看板结果。\n\n**分组数要单独做选择。** `group-number` 会改变分位数组的宽度，因此会改变分组收益、单调性、换手率和实际持有极端组的集中度；\n它通常**不会改变 IC**，因为 IC 是在分组之前用因子值与未来收益计算的。默认用 10 组，保持十分位结果可比；用 5 组做稳健性敏感性检查；\n只有明确要做粗粒度多空切分时才用 2–4 组。不同分组数得到的分组收益不能直接横向比较；从试探、全区间、证伪、样本外到最终看板，分组数必须保持一致并显式传给 CLI。"
>    },
>    {
>     "chunk_id": 932,
>     "text": "## 通用约定（这些样例都遵守）\n\n- **路径**：所有相对路径都假设 cwd = 仓库根。\n- **落盘目录**：大结果统一进 `out/`（已被 `.gitignore` 忽略）。\n- **stdout 内容**：只打\"汇总数字 + 文件路径\"，不打全量行（避免 AI agent 用同样脚本时把上下文撑爆）。\n- **错误**：DB 不存在 / token 缺失等\"环境问题\"在脚本开头明确报错，不静默继续。\n\n---"
>    },
>    {
>     "chunk_id": 1639,
>     "text": "## 解读结果\n\n平台把多空年化放在最显眼处，而这假设了 A 股参与者建不起来的空头腿。除非用户另有明确目标，默认优先呈现可交易长端的结果；用户也可以自行指定排序指标、成本假设和风险约束。\n\n1. **多头分组的超额收益。** 平台按全市场因子值排序，前10%组成等权组合，并在创建时确定的调仓周期同步调仓。\n   分组按因子值升序排列，所以 `--factor-direction 1` 时多头侧是分组10，为 `0` 时是分组1。看错一端，全部结论都会反过来。\n2. **十组单调性**：只在极端组起作用的因子很脆弱。\n3. **IC_mean 的 t 统计量对应的 p 值**，即表里的 `IC_p` 列；Rank_IC 没有自己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```"
>    },
>    {
>     "chunk_id": 1610,
>     "text": "## 产出约定 Output Contract\n\n产出下面这些，放在冷启动时定好的持久工作目录里，而不是临时路径：\n\n- `candidates.txt`：每行一个候选，`名称 ~ 定义 ~ 方向`；定义可以是公式或 Python 文件（按模式选择），**包括你预期会失败的那些**，\n  因为这个数量是多重检验的分母\n- `candidates.txt.state.json`：`batch.py` 写的断点文件，含每个候选的 factor id、run id 与指标，\n  中断后续跑不会重复花算力。每条记录都带一个指纹，绑定当时的模式、定义、方向、区间与调仓周期，\n  所以改过的候选会让批次停下来，而不是当作没变过继续复用\n- 一张排序表，每个候选给出：Rank_IC、p 值、单调性、多头组超额收益、换手率、折算出的年化成本，\n  以及作为排序依据的净值\n- 每个幸存候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值"
>    },
>    {
>     "chunk_id": 1625,
>     "text": "cpu=4 / mem=8 / gpu=4 |\n\n如果比赛在提交后锁定调仓周期，那就在**开始挖掘之前**定好，并且所有候选都在这个周期下评估。\n1 日调仓下很漂亮的因子，5 日调仓下可能完全不能用。\n\n**分清工作流身份。** `factor_create` 创建一个因子/工作流对象并返回 `factor_id`；`factor_run` 只为该对象创建运行记录，\n重复运行不会产生第二个因子；`factor_update` 改日期则会改掉该对象的工作流定义。样本内和样本外验证应从同一份定义分别创建\n两个日期不重叠、名称带区间的对象。最终出现在因子看板或准备提交的对象，必须使用准确的日期、调仓周期、分组数和方向；\n试探对象与样本外对象只是研究记录，不能混作最终看板结果。"
>    }
>   ],
>   "jid": "EA08"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"EA01","verdict":"not","cited_chunk_ids":[],"reason":"未涉及6处订正、预注册tier/检查项、登记簿及冻结条款强制力。"},
  {"jid":"EA02","verdict":"not","cited_chunk_ids":[],"reason":"无上线健康检查、Bearer网关处理及单样本/反向p值立项内容。"},
  {"jid":"EA03","verdict":"not","cited_chunk_ids":[],"reason":"仅泛提B-regime，未给目标文件、门槛、宽度维度及PASS条件。"},
  {"jid":"EA04","verdict":"not","cited_chunk_ids":[],"reason":"未说明程序/模型分工，也无WorkBuddy 10条及i问财58条复核状态。"},
  {"jid":"EA05","verdict":"not","cited_chunk_ids":[],"reason":"未涉及Qwen学生评测入口/输出，也无公告覆盖与指数字段标的细节。"},
  {"jid":"EA06","verdict":"not","cited_chunk_ids":[],"reason":"仅见龙虎榜主题，无复核位置、写者文件及指定端点名。"},
  {"jid":"EA07","verdict":"not","cited_chunk_ids":[],"reason":"未涉及涨跌停边界计算/容差，也无语料版本换算的生产者消费者说明。"},
  {"jid":"EA08","verdict":"not","cited_chunk_ids":[],"reason":"无DSR/PBO/MinBTL、t≥3或purged CV，也无|t|≥3.2及三类无边际原因。"}
]
```
