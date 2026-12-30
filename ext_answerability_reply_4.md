# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份新领域 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"EA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "在严格主判口径下，学生与教师的分差集中在什么现象，双方口语名比例各是多少？工具失败或未授权时应输出什么，且禁止哪种检索方式？",
>   "gold_answer": "严格主判下学生为212/200/194、教师67，差异集中于口语名：教师60/240（25.0%），学生4/240（1.7%）；工具失败或无授权应写unknown，并禁止浏览器WorkBuddy/live无日期WebSearch。",
>   "contexts": [
>    {
>     "chunk_id": 76,
>     "text": "## 大数据纪律\n\n禁止把全市场、分页全集、多年或多标的原始结果输出到会话上下文。\n\n```bash\n<command> ... > /tmp/result.json"
>    },
>    {
>     "chunk_id": 236,
>     "text": "# 标的检索（跨市场消歧）\n\n[业务导航](README.md)\n\n> **info**\n> 工具名：`get_meta_tickers_search`\n>\n> 对应 REST 端点：[`GET /api/meta/tickers/search`](../../api/meta/tickers-search.md)"
>    },
>    {
>     "chunk_id": 126,
>     "text": "## 使用约束\n\n- 本项目不设置累计调用次数上限，但调用方应避免短时间集中请求或使用过高并发；触发动态限流后应降低频率和并发度，并在适当延迟后重试。\n- 全市场、分页全集、多标的或长时间窗口结果必须落盘，只在终端或对话中展示路径、行数、窗口和摘要。\n- 首次使用名称或不完整代码时，应先检索并确认唯一 `thscode`，不要猜测交易所或指数后缀。\n- 历史行情结果应注明时间窗口和复权口径；财务结果应注明报告期。\n- 离线文档、测试和帮助信息只能证明支持范围；线上可用性需要通过实际授权请求验证。\n- 真实数据不可用时应说明原因，不使用近似数据、静态示例或模拟数据替代。\n- 本项目提供金融数据访问和研究数据准备工具，不提供投资建议。"
>    },
>    {
>     "chunk_id": 1587,
>     "text": "Do not force a reserved holdout when the user's objective is to use the\n  latest five years to choose a submission. Offer a walk-forward or regime-matched historical check\n  as an optional B proxy; it is not the official post-effective B.\n- **Keep the failures.** They are the denominator of the correction.\n- **Prefer few uncorrelated axes.** Five factors at 0.9 mutual correlation is one factor with extra\n  steps."
>    },
>    {
>     "chunk_id": 1079,
>     "text": "## 失败处理\n\n失败时报告：失败阶段、脱敏后的原始错误摘要、重试情况及原因、唯一下一步动作、尚未完成的验证。\n\n| 情况 | 处理 |\n| --- | --- |\n| 认证缺失或无效 | 重查统一来源；缺失时引导配置，无效时更新同一来源，不按接入方式反复索取 |\n| 参数、标的或能力不支持 | 修正可确定的输入；多种有效语义才询问，不盲目重试 |\n| 动态限流或 `4001` | 降低频率和并发，有界退避，最多重试 3 次，不并发重放 |\n| 网络错误或 `5xxx` | 有界退避重试；仍失败时报告次数与最后错误 |\n| 空数据或 `3002` | 检查非交易日、today-only、报告期、数据状态或筛选条件，不直接认定服务故障，不补零 |\n| 本地数据或长任务异常 | 检查数据日期、退出状态与锁；CLI 的初始化等待和恢复规则见 CLI 入口 |"
>    },
>    {
>     "chunk_id": 1070,
>     "text": "## 任务路由\n\n1. **文档查询**：仅询问接口说明、参数、字段或示例时，直接读取下面对应的接入入口和业务文档，不进入凭据、连接、工具探测或更新流程。\n2. **执行任务**：接受名称、简称或代码等自然语言输入，明确资产类别、时间范围、新鲜度、口径和输出规模；只有缺失信息会显著改变结果时才做一次简短确认。\n3. **选择主路径**：尊重用户指定方式；否则结合已有连接和任务选择下表的一种方式。只探测该路径所需的工具、连接和凭据，不同时安装或探测全部工具。\n4. **逐层读取**：REST 按接入入口 → 业务域首页 → 目标单接口页或模块内接口小节读取，已知目标可直接读取详情；MCP 只读取目标业务域路由页，并以当前 `tools/list` 和 schema 为准。REST 实际请求前读取 API 入口的通用约定一次。\n5. **执行与交付**：按下文核心规则完成任务，报告数据来源、数据时间/报告期、查询窗口、复权口径和摘要；落盘结果同时给出行数与路径。明确本次实际完成的验证范围。"
>    },
>    {
>     "chunk_id": 107,
>     "text": "当前公开方式不提供分钟 K、tick、Level-2、港股或美股行情、宏观数据、新闻公告原文、研报原文、基金申赎交易和投资推荐。标记为“端内专用”的能力已内置于同花顺AI客户端，不通过公开 API、MCP、CLI 或 Python SDK 提供。数据权限及实际可访问能力以官网和账号授权为准；请求未支持的数据时，不使用模拟数据或静态示例冒充真实结果。"
>    },
>    {
>     "chunk_id": 1349,
>     "text": "-format json`。成功条件是进程退出码 0 且信封 `ok=true`；不要按上游 `code=0` 解析 CLI 输出。只有具体命令声明的 `--output` 才能落盘，它不是全局选项。\n\n`data validate` 的外层成功表示检查已执行，质量通过还要求 `data.ok=true`；样本和时间覆盖需独立核验。严格只读研究按配套 research Skill 的前置流程先确认文件存在和迁移计划为空，再执行质量检查。`data status` 可创建缺失数据库，`data validate` 和 `db describe` 会应用普通迁移。"
>    },
>    {
>     "chunk_id": 1409,
>     "text": "### 基金持有人结构（`get_fund_holders_detail`）\n\n**描述**\n\n查询基金持有人结构，支持合并份额、独立份额或全部披露口径，返回实际口径、报告日、机构占比、持有人户数、户均持有份额、个人投资者占比和管理人员工持有比例。暂无可用数据时返回 `code=3002`。\n\n**入参**\n\n| 参数 | 类型 | 必填 | 默认 | 说明 |\n|---|---|---|---|---|\n| `thscode` | string | 是 | — | 完整基金 thscode，必须保留市场后缀。 |\n| `merge_scope` | enum | 否 | `all` | `all` / `merged` / `separate`；`all` 分别返回合并与独立份额的最新记录。 |\n\n**响应**"
>    },
>    {
>     "chunk_id": 879,
>     "text": "## 边界声明\n\n- 只解决“标的是什么”。不要在本 skill 内回答价格、涨跌幅、财报或策略结论。\n- 名称搜索可能返回多个候选；用于后续精确查询前必须让用户意图或字段证据完成消歧。"
>    }
>   ],
>   "jid": "EA25"
>  },
>  {
>   "query": "采用可证等价的批处理方案时，行序、分组方式以及 loss 归一必须满足什么条件，且 k 应按什么顺序尝试；交易端等待成交和追价又受怎样的默认时长与次数限制？",
>   "gold_answer": "批处理方案要求行序与分组逐字不变，loss 按非 pad token 归一，从而与 batch=1 的 16 行均值数学等价；先试 k=2，只有 k=2 不 OOM 且显存有余时才考虑 k≥4。交易端默认等待 90 秒、最多重报价 1 次，即约 3 分钟。",
>   "contexts": [
>    {
>     "chunk_id": 1075,
>     "text": "验收。\n- 远端调用不设累计次数上限，但合理控制频率和并发。全市场、分页全集、长窗口或多标的结果必须落盘，只展示路径、行数、窗口和摘要；不得用全市场下载验证认证。\n- 真实数据不可用时报告原因，不用近似数据、静态示例或模拟数据冒充；分析结果注明数据源、时间与“非投资建议”。离线契约和帮助只能证明支持范围，线上可用性必须通过实际授权请求验证。\n- 安装、升级、卸载和数据清理按已获授权的范围执行。用户已选择 MCP 或 REST 时不安装 CLI；用户直接提出金融任务、未指定方式且 CLI 不存在时，简短告知将安装官方 CLI 并继续，平台需要授权时遵循授权机制。安装失败时回退到已有 MCP 或 REST。"
>    },
>    {
>     "chunk_id": 865,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 871,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 624,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 611,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 730,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 896,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 618,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 856,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    },
>    {
>     "chunk_id": 659,
>     "text": "## 批量操作说明\n\n- 批量或全量请求必须落盘，最终只报告路径、行数和窗口。\n- 如果需要多标的循环，逐批执行并记录每批参数；不要把完整结果塞进上下文。"
>    }
>   ],
>   "jid": "EA26"
>  },
>  {
>   "query": "在复核 `sam_guard13` 的 `s20261013_evalcf6.json` 应落到哪个 Windows 目录时，也不能把档 C 的“没数据”等同于“测过为零”：对 USDCNY 重新取数后返回什么形态、含哪项、覆盖到哪段日期？",
>   "gold_answer": "`s20261013_evalcf6.json` 对应的 Windows 目录是 `C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`。档 C 的“没数据”不等于“测过为零”，该轴必须复核取数；USDCNY 被记为档 C 是因取数失败，但复测通过 `ak.currency_boc_sina('美元', …)` 能取得 `(3,193, 6)`，含央行中间价，覆盖 2015-01-29 至 2026-10-16。",
>   "contexts": [
>    {
>     "chunk_id": 1369,
>     "text": "已受支持、目录缺失且用户保存策略允许同步时，执行：\n\n```bash\nhithink-finance skills sync --agent <当前 Agent> --format json\n```\n\n随后运行 `hithink-finance skills status --format json` 复查该目标，而不是把同步命令退出码当成客户端加载证明。`sync --agent <名称>` 是追加操作；用户后来安装另一个 Agent 时使用同一命令追加，例如 `sync --agent claude-code`。未知或用户占用的同名目录不会被覆盖；先检查 `status`。未知 Agent、目标目录冲突或会话不能刷新时，直接读取 `canonical` 中的 Skill 完成当前任务；用户已禁用同步时保留其选择，不重新启用。仅在该客户端不兼容目录链接且路径已确认时，使用 `sync --agent <名称> --directory <绝对路径> --copy` 保存复制模式。不要手工复制、改名或覆盖官方目录。"
>    },
>    {
>     "chunk_id": 193,
>     "text": "## 返回\n\n返回 `{ timestamp, item[] }`，`timestamp` 保留明确的上游数据时间；固定周期 `DAY_1` 不作为顶层字段返回，也不返回顶层 `thscode` 或 `interval`。字段见 [基金历史业绩指标](../../api/fund/fund-performance.md#performance-indicators-historical--基金历史业绩指标)。"
>    },
>    {
>     "chunk_id": 1636,
>     "text": "d` | 失败默认是终态，因为重试一次和第一次一样扣算力 |\n| `--hypotheses N` | 整个研究累计测过的候选数，用于多重检验阈值 |\n\n每次批次结束，在候选文件同一目录得到三类资产：\n\n- `candidates.results/<run_id>.json`：完整原始 `factor_run` 返回，供以后新增指标时本地复核；\n- `candidates.report.md`：按扣成本多头超额排序的研究报告；\n- `candidates.report.csv`：可筛选的表格，含 IC、方向端超额收益、换手、年化成本、净超额、方向端夏普、最大回撤和月度胜率。\n\n`--report-only` 只用已保存 state 重建 Markdown 和 CSV，不会调用 CLI 或花算力。报告里的夏普、回撤和月度胜率是**单因子方向端诊断**；它们不能替代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。"
>    },
>    {
>     "chunk_id": 1336,
>     "text": "### 响应示例\n\n```json\n{\n  \"code\": 0,\n  \"message\": \"success\",\n  \"request_id\": \"request-id\",\n  \"data\": {\n    \"timestamp\": 1789036800000,\n    \"thscode\": \"IO2601-C-4000.CFE\",\n    \"date\": \"2026-09-10\",\n    \"session\": \"intraday\",\n    \"item\": [\n      {\n        \"timestamp\": 1789036860000,\n        \"price\": 35.2,\n        \"volume\": 12,\n        \"turnover\": 42240\n      }\n    ]\n  }\n}\n```\n\n<a id=\"prices-intraday--返回字段\"></a>"
>    },
>    {
>     "chunk_id": 1160,
>     "text": "`，其余持仓返回 `null`。 |\n| `report_type` | string | 报告类型。 |\n| `end_date_ms` | long | 报告截止日期，毫秒 Unix 时间戳。 |\n\n<a id=\"portfolio-bond-history\"></a>\n\n<a id=\"portfolio-bond-history--基金历史债券持仓\"></a>"
>    },
>    {
>     "chunk_id": 1370,
>     "text": "不重新启用。仅在该客户端不兼容目录链接且路径已确认时，使用 `sync --agent <名称> --directory <绝对路径> --copy` 保存复制模式。不要手工复制、改名或覆盖官方目录。\n\n完整领域路由见 [内置 Skills 路由](builtin-skills.md)。\n\n`skills remove --agent <名称>` 只移除该目标的 CLI 托管内容，并阻止自动检测重新添加；无 `--agent` 的 `skills remove` 会禁用后续自动重装。用户明确要求移除时按指定范围执行。"
>    },
>    {
>     "chunk_id": 1602,
>     "text": "的字段与算子参考，并在任何一步不满足时打印出确切的下一条命令。\n这里的脚本在 Windows、macOS、Linux 上都能跑；Windows 上解释器是 `python`，不是 `python3`。\n\n本文里的所有路径都相对于**存放本文件的那个目录**——通常是\n`~/.claude/skills/pandaai-factor-online`、`~/.cursor/skills/...`，或者压缩包解压到的位置。\nAgent 很少正好从那里启动，所以请以该目录为基准解析这些路径，而不是当前工作目录。\n产出的文件则相反：`candidates.txt` 和它的断点文件要放在用户自己的工作目录里，\n不要放进技能目录，那里重装一次就被覆盖了。\n\n**2. 按它的提示解决问题，然后停下来等用户。**"
>    },
>    {
>     "chunk_id": 1061,
>     "text": "## query_sql\n\n```python\ndef query_sql(sql: str, params: list | None = None) -> pd.DataFrame\n```\n\n透传 SQL 逃生口。`get_daily` / `get_panel` 覆盖不到的查询形态（窗口函数、join `dim_symbol`、自定义聚合 …）走这里。\n\n```python\ndf = db.query_sql(\"\"\"\n    SELECT thscode,\n           AVG(turnover) FILTER (WHERE date >= ?) AS adv20,\n           MAX(close) FILTER (WHERE date >= ?) AS hi20\n    FROM v_daily_qfq\n    WHERE date >= ?\n    GROUP BY thscode\n    ORDER BY adv20 DESC\n    LIMIT 50\n\"\"\", [\"2026-05-12\", \"2026-05-12\", \"2026-05-12\"])\n```"
>    },
>    {
>     "chunk_id": 1362,
>     "text": "或双引号；不放在项目目录。Unix 权限设为 `0600`；Windows 仅允许当前用户访问。\n\n需要自行配置当前用户的持久环境变量时，按当前平台使用隐藏输入。Windows PowerShell：\n\n```powershell\n$secureKey = Read-Host 'API Key' -AsSecureString\n$key = [System.Net.NetworkCredential]::new('', $secureKey).Password\n[Environment]::SetEnvironmentVariable('HITHINK_FINANCE_API_KEY', $key, 'User')\n$env:HITHINK_FINANCE_API_KEY = $key\nRemove-Variable key, secureKey\n```\n\nmacOS 默认 zsh："
>    },
>    {
>     "chunk_id": 1349,
>     "text": "-format json`。成功条件是进程退出码 0 且信封 `ok=true`；不要按上游 `code=0` 解析 CLI 输出。只有具体命令声明的 `--output` 才能落盘，它不是全局选项。\n\n`data validate` 的外层成功表示检查已执行，质量通过还要求 `data.ok=true`；样本和时间覆盖需独立核验。严格只读研究按配套 research Skill 的前置流程先确认文件存在和迁移计划为空，再执行质量检查。`data status` 可创建缺失数据库，`data validate` 和 `db describe` 会应用普通迁移。"
>    }
>   ],
>   "jid": "EA27"
>  },
>  {
>   "query": "在构造评估中，为什么题量、教师准确率和多数票参考会决定某些题轴提前饱和或免于可采纳门？与此同时，从清洗到评测的管线又设置了哪些与泄漏、序列长度、拒答比例和预注册有关的具体约束？",
>   "gold_answer": "在 48 项且教师接近 0.97 时，0.97^48 = 0.23，约四分之一构造会在考虑任何学生之前饱和。保留下来的轴是单调用对单调用成本比较；它没有可采纳门，因为其参考不是教师多数票。管线方面，清洗只在 train 上做，设置两层泄漏隔离（strict quarantine / repair-audit 池），权重归一保留 raw，重算 self_check，检查 Call1 与 CoT/跨师一致，并按 pubDate/statDate/修订做 DB-PIT，missing 走 refusal，还保留负池与 manifest。语料层把 D1-schema 完整 memo JSON/字段块与 D1-CoT step_records（S1–S11 按 target_step 计 loss）分开，回放 10–15%，负样本/拒答至少 15–20%，并有 prompt+target+system≤seq 的硬闸、按桶丢弃和分布/多样性/独立组统计。评测层要求协议预注册、同题对盲测、规则金标加人评且双盲 κ≥0.6。",
>   "contexts": [
>    {
>     "chunk_id": 126,
>     "text": "## 使用约束\n\n- 本项目不设置累计调用次数上限，但调用方应避免短时间集中请求或使用过高并发；触发动态限流后应降低频率和并发度，并在适当延迟后重试。\n- 全市场、分页全集、多标的或长时间窗口结果必须落盘，只在终端或对话中展示路径、行数、窗口和摘要。\n- 首次使用名称或不完整代码时，应先检索并确认唯一 `thscode`，不要猜测交易所或指数后缀。\n- 历史行情结果应注明时间窗口和复权口径；财务结果应注明报告期。\n- 离线文档、测试和帮助信息只能证明支持范围；线上可用性需要通过实际授权请求验证。\n- 真实数据不可用时应说明原因，不使用近似数据、静态示例或模拟数据替代。\n- 本项目提供金融数据访问和研究数据准备工具，不提供投资建议。"
>    },
>    {
>     "chunk_id": 1624,
>     "text": "## 平台约束\n\n| 约束 | 取值 |\n|---|---|\n| 回测区间 | 使用前探测当前服务端上限；比赛 A-first 默认近 5 年，10 年按账号与服务端能力决定 |\n| 分组数 | CLI 支持 2–10 组；本技能报告与方向端解析推荐保持 10 组 |\n| 股票池 | CLI 0.1.6 固定为 `沪深全A`（比赛规则中的中证全指环境），不可由用户改写 |\n| 调仓周期 | 1–10 天，创建时设定 |\n| 算力规格 | 固定 cpu=4 / mem=8 / gpu=4 |\n\n如果比赛在提交后锁定调仓周期，那就在**开始挖掘之前**定好，并且所有候选都在这个周期下评估。\n1 日调仓下很漂亮的因子，5 日调仓下可能完全不能用。"
>    },
>    {
>     "chunk_id": 370,
>     "text": "### 数据任务\n\n1. 通过平台登录态获取全市场日 K 与复权事件 dump 的短时效下载链接，下载后按主键去重，并用复权事件构造一致的回测价格序列；沪深300基准通过指数历史 K 线端点获取。\n2. 构造前55日高点（排除当天）、20日退出低点、量比和MA60过滤。\n3. T日收盘产生信号，T+1开盘按用户给定的滑点和费用假设成交；日 K 只能近似涨跌停成交约束，不能声称掌握盘口成交。\n4. 输出净值、回撤、完整指标、逐笔交易、假突破、事件K线和参数敏感性。"
>    },
>    {
>     "chunk_id": 454,
>     "text": "### 数据任务\n\n1. 通过平台登录态获取全市场日 K 与复权事件 dump 的短时效下载链接，下载后按主键去重，并用复权事件构造一致的回测价格序列；沪深300基准通过指数历史 K 线端点获取。\n2. 构造前55日高点（排除当天）、20日退出低点、量比和MA60过滤。\n3. T日收盘产生信号，T+1开盘按用户给定的滑点和费用假设成交；日 K 只能近似涨跌停成交约束，不能声称掌握盘口成交。\n4. 输出净值、回撤、完整指标、逐笔交易、假突破、事件K线和参数敏感性。"
>    },
>    {
>     "chunk_id": 1556,
>     "text": "**Present two choices, not a promise.** `A-first` is the default: maximize the five-year A proxy\nwithout accepting a clearly negative, cost-adjusted long side. A user may explicitly choose\n`B-regime`: accept weaker A in exchange for factors that worked in a documented historical regime\nsimilar to today. Both are pre-submission research filters; they feed one formal pool, and only new\npost-effective observations become B."
>    },
>    {
>     "chunk_id": 1417,
>     "text": "## 在线回测\n\n先查询可用指标，再构造回测条件。"
>    },
>    {
>     "chunk_id": 1642,
>     "text": "## 统计纪律\n\n- **多重检验。** 在同一份数据上测 N 个因子，小 p 值必然出现。候选到 100 个左右时，\n  名义上的 p < 0.05 毫无意义；用 p < 0.05/N 做粗筛。`batch.py` 会打印这个阈值，但 N 默认只算当前文件——\n  研究跨了多个文件时，用 `--hypotheses` 传入累计数，否则阈值每批都重置一次。\n- **留出样本。** 受服务端实际上限限制，样本外意味着在挖掘前预留一段不重叠区间，把幸存者重建为新的因子对象，\n  确认符号和幅度都站得住。\n- **保留失败记录。** 它们是校正的分母。\n- **少数不相关的轴优先。** 相互相关 0.9 的五个因子，本质上是一个因子加了四道手续。"
>    },
>    {
>     "chunk_id": 1051,
>     "text": "## 构造\n\n```python"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1608,
>     "text": "能理解的说法汇报账号状态。** 用当前实测单次扣费把余额换算成实验次数；\n直接说还能跑多少次——并说明账号上已有多少个因子。\n\n**4. 写任何公式之前，先定死这三个参数。** 问用户，不要替他决定：\n\n- **调仓周期**（1–10 日）。如果比赛在提交时锁定，现在就必须定下来，之后所有候选都在这个周期下评估。\n- **回测区间**，比赛 A-first 默认使用提交日前近 5 年；每次 CLI 或服务端升级后都重新探测可用上限。10 年是否可用取决于\n  账号与服务端能力。不要强制用户预留样本外；B-regime/走步验证是可选研究路径。\n- **本次预算**，这一轮允许花多少次运行。\n\n**5. 提出一批 10–15 个候选的试探清单**，覆盖**不同**假设而不是同一想法的变体，\n先把清单给用户过目再创建。先在短区间跑，便宜地暴露公式错误。\n\n**6. 幸存者上全区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。"
>    }
>   ],
>   "jid": "EA28"
>  },
>  {
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "contexts": [
>    {
>     "chunk_id": 1653,
>     "text": "## B：样本外外推绩效（35%）\n\n~~~\nS_i^B = |RankIC_new| × |ICIR_new| × IC胜率_new\nrawB = sum(S_i^B) / M\nNB = min(max(rawB / 0.06, 0), 1)\n~~~\n\n- 只使用因子正式生效后新增的统一调仓周期记录。\n- 样本外 ICIR、RankIC 和胜率从正式生效后持续累计，不随自然月清零。\n- 公式或代码形成新版本时，原样本外序列、ICIR、胜率和 NB 重新累计；只改名称或描述不触发新版本。\n- 提交前没有官方 B；本地历史区间只能作为稳健性代理，不能冒充正式 B。"
>    },
>    {
>     "chunk_id": 1630,
>     "text": "egime`：承认可能牺牲 A，专门选择在与当前环境相似的历史阶段表现更好的因子，并记录\n环境定义、样本长度和失效条件。两条路径都是提交前的研究筛选；最终只进入同一个正式因子池，未来新增记录才是 B。\n\n**比赛口径提醒。** IC 是 Pearson，RankIC 是 Spearman；四项统计均按统一调仓周期生成，RankIC 对有效周期直接取均值，\nICIR 使用完整 IC 序列计算且不年化。A/B 的 IC 胜率不是 `IC>0`，而是按方向统计 `IC>0.02` 或 `IC<-0.02` 的周期占比。\nC 分别复合组合和基准日收益后按 `252/N` 年化，SR 使用扣成本后的组合日收益并乘 `sqrt(252)`；换手是当月各调仓日\n`sum(abs(w_new-w_old))/2` 之和，可超过 100%。每个自然月净值计算从 1 开始，但实际持仓跨月延续。\n因子池提交后，删改仅限每月 1--3 日并受每日 19:00 截止；新增因子下一个统一调仓日生效，再下一个统一调仓日产生首条 IC。\n公式/代码修改会清空样本外累计，单纯改名不会。0811 最新口径确认因子池总数不超过 50 只，Skill 和人工提交都适用；\n如平台另有每日新增限制，以后台提示为准。"
>    },
>    {
>     "chunk_id": 1618,
>     "text": "## 第 4 步：搞清楚有什么可用\n\n写任何公式之前先查下面两份，因为名字写错要花一次运行才能发现：\n\n- [references/fields.md](references/fields.md)：348 个公式模式基础字段，并索引到完整的回测因子目录——\n  十四张表共 949 条，覆盖财报三张表、估值与各类衍生指标、技术指标定义、Barra 风险因子，\n  以及日频与日内计算因子\n- [references/operators.md](references/operators.md)：官方算子手册全文，十一个类别，\n  每个函数含签名、说明、用法与示例\n\n公式模式下的可用性可能与数据接口不同，用到陌生字段时先在短区间验证一次。"
>    },
>    {
>     "chunk_id": 1628,
>     "text": "`references/competition_rules.md`](references/competition_rules.md) 和\n[`references/competition_proxy.md`](references/competition_proxy.md)。"
>    },
>    {
>     "chunk_id": 1798,
>     "text": "ow', 'close']`\n- `volume` and `amount` columns are optional and will be filled with zeros if missing\n\nThe `predict_batch` method leverages GPU parallelism for efficient processing and automatically handles normalization and denormalization for each series independently."
>    },
>    {
>     "chunk_id": 935,
>     "text": "## 决策树\n\n| 判断 | 选择 |\n| --- | --- |\n| 数据已在 `data/market.duckdb` 且新鲜度满足任务 | [`marketdb`](marketdb/README.md) |\n| 需要最新/当天数据、集合竞价、财报、估值、指数、基金、特色数据或标的目录 | [`fuyao`](fuyao/README.md) |\n| 不确定本地覆盖范围 | 先运行 `marketdb describe --db data/market.duckdb` |\n| 需要全市场、多年研究数据 | 先建库/同步，再用 marketdb；不要逐标的拉远端历史 |"
>    },
>    {
>     "chunk_id": 1138,
>     "text": "### 市盈率（PE）\n\n市盈率反映股票价格相对于公司盈利水平的倍数，可用于衡量投资者为公司每单位盈利支付的\n价格。本接口提供 `pe_ttm` 和 `pe_mrq` 两种口径。当公司净利润为负时，市盈率可能为\n负值或无有效结果，此时不宜直接按“市盈率越低，估值越低”判断。"
>    },
>    {
>     "chunk_id": 1639,
>     "text": "## 解读结果\n\n平台把多空年化放在最显眼处，而这假设了 A 股参与者建不起来的空头腿。除非用户另有明确目标，默认优先呈现可交易长端的结果；用户也可以自行指定排序指标、成本假设和风险约束。\n\n1. **多头分组的超额收益。** 平台按全市场因子值排序，前10%组成等权组合，并在创建时确定的调仓周期同步调仓。\n   分组按因子值升序排列，所以 `--factor-direction 1` 时多头侧是分组10，为 `0` 时是分组1。看错一端，全部结论都会反过来。\n2. **十组单调性**：只在极端组起作用的因子很脆弱。\n3. **IC_mean 的 t 统计量对应的 p 值**，即表里的 `IC_p` 列；Rank_IC 没有自己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```"
>    },
>    {
>     "chunk_id": 1486,
>     "text": "## 工作约定\n\n**动手之前先读 [SKILL.zh-CN.md](SKILL.zh-CN.md)**，里面有平台约束、会产出「能跑但跑错」结果的公式陷阱，\n以及研究流程。\n\n不可违反的几条：\n\n- 登录命令是 `pandaai-cli login --phone <手机号> --password <密码>`，两个参数都不给则改为交互式输入。\n  如果你的工具拒绝执行带密码的命令，把命令交给用户执行，不要绕过这个拒绝。\n  不要读取、打印或提交 `~/.pandaai/config.yaml`、token 和 uid。\n- 每次 `factor_run` 都扣算力。先查 `pandaai-cli --json balance`，先在短区间验证公式，其余用\n  `scripts/batch.py` 批量跑。\n- 汇报因子表现时用扣除换手成本后的多头组超额收益，不要单独引用平台头条的多空数字。\n- 保留测过的全部候选清单，包括失败的。那是多重检验校正的分母。"
>    },
>    {
>     "chunk_id": 1356,
>     "text": "## 1. 安装状态与运行要求\n\n先检查，不改变环境：\n\n```bash\nhithink-finance version --format json\nnode --version\nnpm --version\n```\n\n- 命令存在且能返回版本：继续检查版本、认证和 Skills。\n- 命令不存在：要求 Node.js `>=22.12.0` 与可用 npm。\n- 不要仅凭目录存在判断全局命令已安装；应以 PATH 中可执行命令为准。"
>    }
>   ],
>   "jid": "EA29"
>  },
>  {
>   "query": "这份汇总39轮工作、并声明旧文档冲突时以它为准的最终交付，若复现工具注册查询，为什么必须先说明Python解释器？哪个环境带有structlog，裸python会怎样，注册表中共有多少个工具？",
>   "gold_answer": "该交付被声明为唯一权威汇总，其他60多份文档只是过程留痕，冲突时以它为准。get_tool_registry需要structlog；只有指定虚拟环境中的Python 3.11.9具备，裸python 3.14.6会报ModuleNotFoundError，所以报告rc前必须先说明所用解释器。工具注册表共有13个工具。",
>   "contexts": [
>    {
>     "chunk_id": 967,
>     "text": "\"thscode\"], period=\"annual\", limit=4)\nvaluations = a_share_valuations_snapshot([hit[\"thscode\"]])\n```\n\n调用前从名称消歧为唯一 `thscode`，不要猜交易所后缀。Python 函数会处理其明确支持的输入校验、重试、分页或时间窗口辅助；不要从旧文档推断当前签名。"
>    },
>    {
>     "chunk_id": 558,
>     "text": "## 实施交付与验收\n\n实现顺序：统一目标策略与检测 → 共享内容和链接管理 → 安装/升级生命周期接入 → 旧副本迁移 → CLI 命令、schema、统一 Skill 和配套 Skill 文档同步。\n\n必须验证："
>    },
>    {
>     "chunk_id": 1602,
>     "text": "的字段与算子参考，并在任何一步不满足时打印出确切的下一条命令。\n这里的脚本在 Windows、macOS、Linux 上都能跑；Windows 上解释器是 `python`，不是 `python3`。\n\n本文里的所有路径都相对于**存放本文件的那个目录**——通常是\n`~/.claude/skills/pandaai-factor-online`、`~/.cursor/skills/...`，或者压缩包解压到的位置。\nAgent 很少正好从那里启动，所以请以该目录为基准解析这些路径，而不是当前工作目录。\n产出的文件则相反：`candidates.txt` 和它的断点文件要放在用户自己的工作目录里，\n不要放进技能目录，那里重装一次就被覆盖了。\n\n**2. 按它的提示解决问题，然后停下来等用户。**"
>    },
>    {
>     "chunk_id": 1637,
>     "text": "代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。\n\n默认先用公式：它便于审阅、字段与算子参考也更直接。用户明确需要路径依赖状态、复杂表格处理或其他公式难以清楚表达的逻辑时，Agent 应自动改走 Python 路径，并说明切换原因。Python 候选单独建立文件，避免和公式定义混淆：\n\n```text"
>    },
>    {
>     "chunk_id": 267,
>     "text": "## 安装与路径诊断\n\n```powershell\npython -m pip show marketdb\npython -c \"import marketdb; print(marketdb.__file__)\"\nGet-Command marketdb\n```\n\neditable 安装正确时，`marketdb.__file__` 应位于当前 checkout 的 `python/marketdb/` 下。如果仍指向其他 clone 或旧环境，请确认 `python` 与 `pip` 属于同一解释器，然后重新执行卸载和 `python -m pip install -e ./python`。"
>    },
>    {
>     "chunk_id": 1008,
>     "text": "# 会带入：duckdb, pandas, typer, rich, requests, python-dotenv\n```"
>    },
>    {
>     "chunk_id": 980,
>     "text": "## 准备工作（任何调用前都得先做）\n\n```bash\npython python/bootstrap.py             # 安装包 + 建库 + auto-sync 拉数据（API 优先，本地兜底）"
>    },
>    {
>     "chunk_id": 268,
>     "text": "## 升级后快速验证\n\n```powershell\npython python/bootstrap.py --help\npython python/toolkit/fuyao/scripts/fuyao.py --help\npython python/tools/inspirations/build_index.py --check\npython -m pytest python/tests/\n```\n\n三个 Python 示例依赖根级 `data/market.duckdb`；数据库不存在时会停止并提示新 bootstrap 路径，不会静默下载或创建模拟数据。"
>    },
>    {
>     "chunk_id": 137,
>     "text": "## 文档边界\n\n- `docs/api/` 按前端单接口页和多接口模块页组织 REST 契约；`docs/mcp/` 按业务域保留原子工具文档。业务域首页集中提供分组和选路条件，统一 Skill 镜像 REST 页面并按业务域合并 MCP 文档。\n- 文档全文聚合：<https://fuyao.aicubes.cn/llms-full.txt>。本地查询按业务域首页进入目标接口或工具页。\n- `hithink-finance-cli/` 只说明 CLI 的安装、命令和运行语义，不复制上游响应字段契约。\n- `python/` 只说明 Python toolkit、SDK、marketdb 和脚本运行方式，不复制上游响应字段契约。\n- MCP 的实时工具清单和参数 schema 以客户端当前 `tools/list` 为准；本仓库只维护接入方式和能力边界。"
>    },
>    {
>     "chunk_id": 805,
>     "text": "## 边界声明\n\n- 只做描述性、可复现、数据来源明确的研究辅助；不要生成买入/卖出/持有建议。\n- 必须保留查询 SQL、输入文件路径、输出路径、行数和时间窗口，便于复核。"
>    }
>   ],
>   "jid": "EA30"
>  },
>  {
>   "query": "若各条臂都靠全量重训、没有持续学习，为避免每次加数据踩掉别的能力，回归清单原拟按哪些分域汇报，后来为何改为哪五把语料无关尺；而把算子名消歧和 read 单位归一规则套到 v8r 已存输出后，四面与留出集各是什么结果？",
>   "gold_answer": "原拟同时报 A 轴、行业槽、exec_check 族、无槽题四个分域，任一分域退化超过噪声带则该臂不得宣布胜利；后因前三项分组依赖各自语料的槽位、不同版本成员不同，改为 type、id_family、pair、sub_axis、has_slot 五把语料无关尺。规则修复后离线套在 v8r 上为 A 30/30、B 40/40、C 200/200、D 50/50、OOD-test 200/200，A 修好 11 条且 0 条改坏。",
>   "contexts": [
>    {
>     "chunk_id": 879,
>     "text": "## 边界声明\n\n- 只解决“标的是什么”。不要在本 skill 内回答价格、涨跌幅、财报或策略结论。\n- 名称搜索可能返回多个候选；用于后续精确查询前必须让用户意图或字段证据完成消歧。"
>    },
>    {
>     "chunk_id": 4,
>     "text": "规则](references/global-rules.md)。\n- 凭据不进入命令参数、日志或共享文件；只读任务使用 db query/export，迁移、修复和删除按用户授权执行。命令页仅保留其特有前提。\n- 公开行情范围以当前能力清单为准：股票行情为 A 股，港股提供新股资料；确定的未来涨跌、交易操作不在本 Skill 能力内。只提供数据与中立分析。"
>    },
>    {
>     "chunk_id": 933,
>     "text": "## 自己改样例 / 加新样例\n\n照着 `01_quickstart.py` 改最容易：换 `THSCODE`、换 `WINDOW_DAYS`、换 `adjust`。\n\n加新样例时一并更新本 README 的\"样例清单\"表格。命名规则：`NN_<英文短名>.py`，编号按学习路径单调递增。\n\n需要更细的能力 / 参数 / 错误码？\n\n- 本地查询：[`../toolkit/marketdb/README.md`](../toolkit/marketdb/README.md)\n- 远端 API：[`../toolkit/fuyao/README.md`](../toolkit/fuyao/README.md)\n- 两个怎么配合：[`../toolkit/README.md`](../toolkit/README.md)"
>    },
>    {
>     "chunk_id": 1090,
>     "text": "查，不得补零或使用模拟数据 |\n| `3004` | 目标类型不支持该能力 | 选择适用于该资产类型的端点，不重试原请求 |\n| `4001` | 限流 | 指数退避，最多重试 3 次 |\n| `5001`/`5002`/`5003` | 服务端或上游异常 | 退避重试；持续失败时保留 `request_id` |"
>    },
>    {
>     "chunk_id": 76,
>     "text": "## 大数据纪律\n\n禁止把全市场、分页全集、多年或多标的原始结果输出到会话上下文。\n\n```bash\n<command> ... > /tmp/result.json"
>    },
>    {
>     "chunk_id": 1636,
>     "text": "d` | 失败默认是终态，因为重试一次和第一次一样扣算力 |\n| `--hypotheses N` | 整个研究累计测过的候选数，用于多重检验阈值 |\n\n每次批次结束，在候选文件同一目录得到三类资产：\n\n- `candidates.results/<run_id>.json`：完整原始 `factor_run` 返回，供以后新增指标时本地复核；\n- `candidates.report.md`：按扣成本多头超额排序的研究报告；\n- `candidates.report.csv`：可筛选的表格，含 IC、方向端超额收益、换手、年化成本、净超额、方向端夏普、最大回撤和月度胜率。\n\n`--report-only` 只用已保存 state 重建 Markdown 和 CSV，不会调用 CLI 或花算力。报告里的夏普、回撤和月度胜率是**单因子方向端诊断**；它们不能替代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。"
>    },
>    {
>     "chunk_id": 1544,
>     "text": "A completed run returns IC statistics (IC_mean, Rank_IC, IC_IR, t-statistic, p-value, monotonicity),\nper-decile annualized and excess returns with turnover and win rates, the current top-ranked names,\nand ten chart series. Full flag reference and known CLI bugs: [references/cli.md](references/cli.md)."
>    },
>    {
>     "chunk_id": 1551,
>     "text": "check; use 2–4 only when a coarse long/short split is the explicit objective. Never compare group-return\nlevels across different group counts as if they were the same portfolio, and keep the chosen value fixed\nacross probe, full-window, falsification, OOS, and the final dashboard workflow."
>    },
>    {
>     "chunk_id": 1550,
>     "text": "**Choose groups deliberately.** `group-number` changes quantile bucket width and therefore group\nreturns, monotonicity, turnover, and the concentration of the held extreme. It does **not** normally\nchange IC, which is computed from factor values and forward returns before grouping. Use 10 by default\nfor decile-comparable research and the competition-style report; use 5 as a robustness sensitivity\ncheck; use 2–4 only when a coarse long/short split is the explicit objective. Never compare group-re"
>    },
>    {
>     "chunk_id": 1616,
>     "text": "## 第 3 步：挖掘之前先看账号状态\n\n```bash\npandaai-cli --json balance                            # 算力余额\npandaai-cli --json factor_list --limit 1 --no-detail  # 返回体里的 total 就是因子数量\n```"
>    }
>   ],
>   "jid": "EA31"
>  },
>  {
>   "query": "提供 20+ API 端点的 Web 服务里列出了哪些端点；配套的每月组合规则中，多空仓位和权重怎样设置，月度成本、换月成本和杠杆上限各是多少？",
>   "gold_answer": "列出的端点包括 health、daemon、scheduler、trades、portfolio×2、briefing、dashboard、pipeline、search、memory_audit、miaoxiang 等。每月末按复合得分做多空各 20% 分位、等权、双向持仓；成本为 18bp/月，换月计 2bp 成本，杠杆上限 2.0，日频模拟时为 2.5。",
>   "contexts": [
>    {
>     "chunk_id": 1130,
>     "text": "token；该上限由服务端配置，调用方不能覆盖。\n- 接口固定返回市盈率 TTM/MRQ、市净率 MRQ、市销率 TTM 和市现率 TTM 五个估值指标，不提供历史估值、分页、指标选择或高低估结论。\n\n<a id=\"接口\"></a>\n\n**接口**\n\n| REST 端点 | 说明 |\n|---|---|\n| `GET /api/a-share/valuations/snapshot` | 批量查询 A 股最新估值快照 |\n\n<a id=\"a股估值快照\"></a>\n\n`GET /api/a-share/valuations/snapshot`"
>    },
>    {
>     "chunk_id": 1493,
>     "text": "期（先按服务端实际上限）\" },\n    { \"key\": \"cycle\", \"type\": \"number\", \"label\": \"调仓周期（1-10 个交易日）\" },\n    { \"key\": \"group_number\", \"type\": \"number\", \"label\": \"收益分组数（2-10，默认推荐 10）\" },\n    { \"key\": \"round_trip\", \"type\": \"number\", \"label\": \"单边交易成本（小数，如 0.003）\" }\n  ],\n  \"prompt_template\": \"任务：{{task}}\\n阶段：{{stage}}\\n回测区间：{{start_date}} 至 {{end_date}}（先按服务端实际上限）\\n调仓周期：{{cycle}} 日\\n分组数：{{group_number}}（默认推荐 10）\\n单边成本：{{round_trip}}\\n附件：{{#attachments}}\\n\\n先检查 CLI 版本，再用短区间探测服务端回测上限；按 SKILL.md 流程执行，并按用户选择的目标排序候选。\"\n}\n`"
>    },
>    {
>     "chunk_id": 282,
>     "text": "### 数据任务\n\n1. 按 Skill 的统一凭据规则安全读取 API Key，调用 `GET /api/meta/tickers/search` 将\"同花顺\"消歧为唯一 A 股 `thscode`；请求头使用 `X-api-key`，不得回显凭据。\n2. 分别调用利润表、资产负债表和现金流量表端点，读取最近 8 期 `quarterly` 数据；按 `period_end_ms` 对齐三表，并根据最新报告期调用财务指标端点。\n3. 围绕增长、盈利、现金流和杠杆做事实性归纳。`null` 保持缺失，不补零；不要混淆单季值、累计值或不同报告期，也不要编造估值、行业均值和评分。"
>    },
>    {
>     "chunk_id": 412,
>     "text": "### 数据任务\n\n1. 按 Skill 的统一凭据规则安全读取 API Key，调用 `GET /api/meta/tickers/search` 将“同花顺”消歧为唯一 A 股 `thscode`；请求头使用 `X-api-key`，不得回显凭据。\n2. 分别调用利润表、资产负债表和现金流量表端点，读取最近 8 期 `quarterly` 数据；按 `period_end_ms` 对齐三表，并根据最新报告期调用财务指标端点。\n3. 围绕增长、盈利、现金流和杠杆做事实性归纳。`null` 保持缺失，不补零；不要混淆单季值、累计值或不同报告期，也不要编造估值、行业均值和评分。"
>    },
>    {
>     "chunk_id": 253,
>     "text": "# 期权分时\n\n[业务导航](README.md)\n\n> **info**\n> 工具名：`get_options_prices_intraday`\n>\n> 对应 REST 端点：[`GET /api/options/prices/intraday`](../../api/options/options-prices.md#prices-intraday--prices-intraday)"
>    },
>    {
>     "chunk_id": 1639,
>     "text": "## 解读结果\n\n平台把多空年化放在最显眼处，而这假设了 A 股参与者建不起来的空头腿。除非用户另有明确目标，默认优先呈现可交易长端的结果；用户也可以自行指定排序指标、成本假设和风险约束。\n\n1. **多头分组的超额收益。** 平台按全市场因子值排序，前10%组成等权组合，并在创建时确定的调仓周期同步调仓。\n   分组按因子值升序排列，所以 `--factor-direction 1` 时多头侧是分组10，为 `0` 时是分组1。看错一端，全部结论都会反过来。\n2. **十组单调性**：只在极端组起作用的因子很脆弱。\n3. **IC_mean 的 t 统计量对应的 p 值**，即表里的 `IC_p` 列；Rank_IC 没有自己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```"
>    },
>    {
>     "chunk_id": 1380,
>     "text": "## 连接与认证\n\n六个端点共用在 <https://fuyao.aicubes.cn/admin/> 获取的 API Key，HTTP MCP 客户端通过 `X-api-key` 请求头传递。推荐从用户级 `HITHINK_FINANCE_API_KEY` 插值；客户端不继承环境变量时，从已配置的统一凭据来源写入客户端 Secret。\n\n业务成功需检查响应信封 `code=0`。认证失败时先检查客户端是否传入 Key，再检查已有凭据来源；更新后重连目标服务并做最小有界验证。静态路由不能证明会话已连接或账号具有权限。"
>    },
>    {
>     "chunk_id": 139,
>     "text": "# MCP 接入与 Agent 路由契约\n\n同花顺金融数据服务提供 6 个托管 MCP 端点，适合 Claude Desktop、Cursor、Windsurf 等支持 HTTP MCP 的 Chat/Agent 客户端。六个端点共用在 <https://fuyao.aicubes.cn/admin/> 获取的 API Key，无需在本地运行 MCP Server。\n\n按[业务域路由](mcp/README.md)读取目标工具的本地能力快照，再以当前连接的工具名和 schema 核对调用参数。"
>    },
>    {
>     "chunk_id": 1272,
>     "text": "## 端点概览（3 个）\n\n| 端点 | dump 类型 | 内容 | 规模 | 用途 |\n|------|-----------|------|------|------|\n| `GET /api/dump/market-dumps/daily-k/download-url` | `daily-k` | 全市场 10 年日K（未复权） | ~945 万行 | 首次全量 |\n| `GET /api/dump/market-dumps/daily-k-10d/download-url` | `daily-k-10d` | 全市场最近 10 交易日 | ~25 万行 | 日常增量 |\n| `GET /api/dump/market-dumps/adjustment-factors/download-url` | `adjustment-factors` | 全市场复权事件（分红/送股/配股） | ~5.2 万行 | 复权计算 |"
>    },
>    {
>     "chunk_id": 1085,
>     "text": "秒 Unix 时间戳；具体日期字符串格式以端点页为准 |\n| 时区 | 日期和交易日窗口按 `Asia/Shanghai` 解释 |\n| 空值 | `null` 表示未披露或上游无值，不得自动补零 |\n\n`data` 字段始终存在：成功时承载端点数据，业务错误时为 `null`。调用方不得以“字段缺失”判断旧版错误信封，也不得在错误时把 `null` 当作成功空结果。\n\n获取统一 API Key：<https://fuyao.aicubes.cn/admin/>。用户可以把 Key 提供给 Agent 上下文以便代配；Agent 不复述，并提示聊天平台可能保留消息记录。Key 不得写入代码、日志、公开配置或 Git 提交。\n\n最小请求：\n\n```bash\ncurl 'https://fuyao.aicubes.cn/api/meta/tickers/search?q=600519&limit=1' \\\n  -H 'X-api-key: <API_KEY>'\n```"
>    }
>   ],
>   "jid": "EA32"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "EA25",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文仅涉及金融数据工具约束与失败处理，无主判分数、口语名比例或禁用检索方式。"
  },
  {
    "jid": "EA26",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "仅有批量请求落盘等通用说明，无行序分组、loss归一、k尝试顺序及交易等待次数。"
  },
  {
    "jid": "EA27",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无s20261013路径、档C复核或USDCNY返回形态与日期覆盖的明确文本。"
  },
  {
    "jid": "EA28",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文为通用因子研究流程，未支持饱和计算、泄漏隔离、序列长度或预注册等约束。"
  },
  {
    "jid": "EA29",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无软判断分引用要求，也无MDE、107配对、135抽样或分层样本量内容。"
  },
  {
    "jid": "EA30",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "仅有一般Python安装诊断，无structlog、各解释器结果、13工具或权威汇总声明。"
  },
  {
    "jid": "EA31",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无回归分域、五把语料无关尺或v8r四面与留出集结果。"
  },
  {
    "jid": "EA32",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文仅列少量其他接口，无health等20+端点及每月多空、成本、换月与杠杆规则。"
  }
]
```
