# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份新领域 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"EA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "实验与复核模块同时管7臂、哈希校验和跨臂任务集对齐时，开卷面30题实际采用哪三臂，判分容差与strict怎么定，什么情况下算memorized？",
>   "gold_answer": "实验与复核模块负责7臂、指标、重算summary、预注册及代码和config哈希校验、跨臂task_id集一致性以及JSON/CSV结果。开卷面30题的实际三臂是闭卷、开卷（DB行渲染）和错上下文（同形状换内容）；判分为0.5%容差并按题面“保留N位”要求strict；开卷答对且错上下文也答对时记为memorized。",
>   "contexts": [
>    {
>     "chunk_id": 542,
>     "text": "本和哈希一致；生命周期同步不额外下载 Skills。\n- npm 禁用生命周期脚本时，自动同步无法执行，使用 `skills sync` 补齐；客户端可能需要刷新或新建会话才能发现新增 Skills。\n\n新内容先在暂存位置完整校验，再发布到共享位置。发布与链接修复使用互斥控制，防止并发 sync；保留旧内容直到切换和验证完成，失败时恢复。不得将跨平台目录替换假定为无间隙原子操作，需验证更新期间的读访问及 Windows 文件占用场景。旧版本仅在迁移完成后清理，不长期累积多版本副本。"
>    },
>    {
>     "chunk_id": 805,
>     "text": "## 边界声明\n\n- 只做描述性、可复现、数据来源明确的研究辅助；不要生成买入/卖出/持有建议。\n- 必须保留查询 SQL、输入文件路径、输出路径、行数和时间窗口，便于复核。"
>    },
>    {
>     "chunk_id": 1003,
>     "text": "复权语义提醒：\n\n- `adjust=\"none\"` → 不复权原始 OHLCV（权威事实表，对账用）\n- `adjust=\"forward\"`（前复权）→ 分析默认值，最新价对齐，历史价回调\n- `adjust=\"backward\"`（后复权）→ 历史价对齐，最新价上调（少用）\n\n---"
>    },
>    {
>     "chunk_id": 1043,
>     "text": "## 7. 复权计算合不合（自检）\n\n```python\nevents  = db.get_adjustment_events(\"300033.SZ\")\nfactors = db.get_adjustment_factors(\"300033.SZ\")\nraw     = db.get_daily(\"300033.SZ\", start=\"2024-01-01\", adjust=\"none\")\nqfq     = db.get_daily(\"300033.SZ\", start=\"2024-01-01\", adjust=\"forward\")"
>    },
>    {
>     "chunk_id": 504,
>     "text": "err 动态刷新进度；stderr 被重定向时会输出开始、完成及节流后的进度日志（至少相隔 5 秒且新增 8 MiB）。无论何种模式，`--format json` 的结果信封都只写入 stdout。\n\n下载校验在流式写盘过程中增量计算 SHA-256，不会为了哈希再次把完整 dump 读入内存。DuckDB 默认最多使用 4 个线程，内存上限按系统内存的 50% 计算并限制在 256 MiB 至 4 GiB，以满足带主键索引的增量导入与事务提交；可用 `HITHINK_FINANCE_DUCKDB_THREADS` 和 `HITHINK_FINANCE_DUCKDB_MEMORY_LIMIT`（例如 `2GiB`）覆盖。只读查询会响应终止信号；数据导入提交后仍先完成复权、元数据和质量一致性收尾。\n\nstdin 输入受大小保护：API Key 最多 16 KiB，批量证券代码最多 1 MiB。超限返回 `CLI_STDIN_TOO_LARGE`，不会继续缓存输入。"
>    },
>    {
>     "chunk_id": 1080,
>     "text": "- 选定 CLI 后，PATH 中存在命令时运行 `hithink-finance version --format json`，再按 [CLI 入口](references/cli.md) 读取当前能力与官方内置 Skill。版本探测触发 CLI 自带的低频后台检查，不等待网络结果，不额外调用 `npm view`；只有 stderr 出现 `[update]` 时，才在任务完成后转达当前版本、最新版本和检查命令。升级全局 npm 安装需要用户明确授权。\n- 每个会话第一次执行取数或接入诊断时，默认静默尝试一次统一 Skill 更新。仅当当前 Skill 从公开仓库 `HiThink-Tech/Financial-API` 追踪安装在用户级目录、安装内容与 `npx skills` 追踪哈希一致，且未设置 `HITHINK_FINANCE_NO_SKILL_UPDATE=1` 时，执行 `npx --yes skills update hithink-finance --global --yes`。源码副本、手工复制、Skill Hub 安装、来源/哈希无法确认、用户已修改或缺少 n"
>    },
>    {
>     "chunk_id": 1626,
>     "text": "验证应从同一份定义分别创建\n两个日期不重叠、名称带区间的对象。最终出现在因子看板或准备提交的对象，必须使用准确的日期、调仓周期、分组数和方向；\n试探对象与样本外对象只是研究记录，不能混作最终看板结果。\n\n**分组数要单独做选择。** `group-number` 会改变分位数组的宽度，因此会改变分组收益、单调性、换手率和实际持有极端组的集中度；\n它通常**不会改变 IC**，因为 IC 是在分组之前用因子值与未来收益计算的。默认用 10 组，保持十分位结果可比；用 5 组做稳健性敏感性检查；\n只有明确要做粗粒度多空切分时才用 2–4 组。不同分组数得到的分组收益不能直接横向比较；从试探、全区间、证伪、样本外到最终看板，分组数必须保持一致并显式传给 CLI。"
>    },
>    {
>     "chunk_id": 1609,
>     "text": "区间**，然后做复盘——归因、证伪、成本校验、决策——**每一批**都做，不要留到最后。\n\n**7. 幸存者做样本外验证**，用第 4 步预留的更早区间，并对照本轮候选数量对应的多重检验阈值汇报结果。\n\n后面各节是每个阶段的展开。第 1、2 步属于上手流程，每台机器只需做一次。"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1636,
>     "text": "d` | 失败默认是终态，因为重试一次和第一次一样扣算力 |\n| `--hypotheses N` | 整个研究累计测过的候选数，用于多重检验阈值 |\n\n每次批次结束，在候选文件同一目录得到三类资产：\n\n- `candidates.results/<run_id>.json`：完整原始 `factor_run` 返回，供以后新增指标时本地复核；\n- `candidates.report.md`：按扣成本多头超额排序的研究报告；\n- `candidates.report.csv`：可筛选的表格，含 IC、方向端超额收益、换手、年化成本、净超额、方向端夏普、最大回撤和月度胜率。\n\n`--report-only` 只用已保存 state 重建 Markdown 和 CSV，不会调用 CLI 或花算力。报告里的夏普、回撤和月度胜率是**单因子方向端诊断**；它们不能替代比赛池标准化、等权合成后的官方 C。\n\n样本外验证正是「同一批候选换一个更早的区间」，所以当保存的结果与当前候选对不上时，批次会拒绝启动。\n请把候选复制到第二个文件里跑更早的区间，不要在原文件上改。"
>    }
>   ],
>   "jid": "EA41"
>  },
>  {
>   "query": "按记录规则，缺产物或需要重训的项应归入哪种状态、能否当作保留或撤回，没有 claim_id 的新结论与全局断言又如何处理；另外，tc32 从主判分子剔除后得到的 16/203，在前提被回滚、第六轮答复后是否仍然成立？",
>   "gold_answer": "缺产物或需重训只能算“未核”，既不得当保留也不得当撤回；无 claim_id 的新结论不入账，全局断言禁止。16/203 在前提被回滚后由第六轮裁决为仍然站住；目标集仍可为 17 并含 tc32，而主判分子剔除了 tc32。",
>   "contexts": [
>    {
>     "chunk_id": 1090,
>     "text": "查，不得补零或使用模拟数据 |\n| `3004` | 目标类型不支持该能力 | 选择适用于该资产类型的端点，不重试原请求 |\n| `4001` | 限流 | 指数退避，最多重试 3 次 |\n| `5001`/`5002`/`5003` | 服务端或上游异常 | 退避重试；持续失败时保留 `request_id` |"
>    },
>    {
>     "chunk_id": 3,
>     "text": "代码上限分批，保持分页、记录、空值、返回分组及请求覆盖。用户指定单条命令或需要其特有行为时使用对应单条部分。\n- 机器读取使用 `--format json`，成功同时检查退出码 0、ok=true 及业务覆盖；错误读取 error.code/hint。命令页示例展示 CLI data 内的业务数据，服务业务错误码如 1004 对应 CLI error.code=FUYAO_1004。真实数据不可用时报告原因，不用模拟数据替代。\n- 多标的、全市场、长区间和分页全集落盘；--output 只用于声明它的命令，一次请求不自动翻页。保留 SQL、库路径、窗口和文件摘要；全局 --db 指定实际数据库。\n- 结果代码为空仍保留记录；单位、时间、缺值和报告期按命令页的结果契约解释，不从参数 schema 猜返回字段。未声明的单位或统计边界保留不确定性，不自行换算或推定。复杂输出与错误细则见 [全局规则](references/global-rules.md)。\n- 凭据不进入命令参数、日志或共享文件；只读任务使用 db query/export，迁移、修复和删除按用户授权执行。命令页仅保留其特"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1077,
>     "text": "- 只报告来源和存在状态。不得强制用户在对话中提供 API Key；全部缺失、首次创建、需要 Agent 代办或需要用户逐步操作时，读取 [首次登录、创建与持久配置](references/api-key-onboarding.md)。用户可以为了便利直接把 Key 提供给 Agent 上下文；接收后不复述，并提示聊天平台可能保留消息记录。\n- Key 不进入命令参数、代码、日志、输出、项目文件、公开产物或 Git。Agent 根据当前工具选择上下文、stdin、进程环境、客户端 Secret、系统凭据库或受限用户凭据文件完成交接与配置。\n- 新配置必须写入用户级持久来源，使新会话和重启后的 Agent 仍可复用；只写当前进程环境不算完成。推荐同时配置用户级 `HITHINK_FINANCE_API_KEY` 与受限 `credentials.env`，但不限定实现脚本或操作工具；不得因系统凭据库不可用而中断当前任务或再次索取 Key。\n- 切换接入方式复用同一来源。MCP 使用 Secret 或环境变量插值；CLI 安装、统一凭据更新或认证恢复时通过 `auth login --ap"
>    },
>    {
>     "chunk_id": 1610,
>     "text": "## 产出约定 Output Contract\n\n产出下面这些，放在冷启动时定好的持久工作目录里，而不是临时路径：\n\n- `candidates.txt`：每行一个候选，`名称 ~ 定义 ~ 方向`；定义可以是公式或 Python 文件（按模式选择），**包括你预期会失败的那些**，\n  因为这个数量是多重检验的分母\n- `candidates.txt.state.json`：`batch.py` 写的断点文件，含每个候选的 factor id、run id 与指标，\n  中断后续跑不会重复花算力。每条记录都带一个指纹，绑定当时的模式、定义、方向、区间与调仓周期，\n  所以改过的候选会让批次停下来，而不是当作没变过继续复用\n- 一张排序表，每个候选给出：Rank_IC、p 值、单调性、多头组超额收益、换手率、折算出的年化成本，\n  以及作为排序依据的净值\n- 每个幸存候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值"
>    },
>    {
>     "chunk_id": 1353,
>     "text": "证、全局规则、Skills 与生命周期 | `hithink-finance-shared` | `auth/skills/doctor/update/uninstall` |"
>    },
>    {
>     "chunk_id": 4,
>     "text": "规则](references/global-rules.md)。\n- 凭据不进入命令参数、日志或共享文件；只读任务使用 db query/export，迁移、修复和删除按用户授权执行。命令页仅保留其特有前提。\n- 公开行情范围以当前能力清单为准：股票行情为 A 股，港股提供新股资料；确定的未来涨跌、交易操作不在本 Skill 能力内。只提供数据与中立分析。"
>    },
>    {
>     "chunk_id": 563,
>     "text": "路径；父级链接和移除所有权冲突会明确失败并保留用户内容。\n- 已完成隔离临时用户目录的文件级测试，包括空环境、历史目录误检、显式追加、共享链接、复制模式、链接修复和移除排除规则；CLI help、capabilities/schema、生成契约和文档同步由相应测试与构建验证。\n- 尚未完成真实 WorkBuddy/QClaw 客户端加载验证，以及 macOS/Linux 上的实际全局安装与升级验证；本记录不把文件级 `ready` 状态表述为客户端已加载。"
>    },
>    {
>     "chunk_id": 1349,
>     "text": "-format json`。成功条件是进程退出码 0 且信封 `ok=true`；不要按上游 `code=0` 解析 CLI 输出。只有具体命令声明的 `--output` 才能落盘，它不是全局选项。\n\n`data validate` 的外层成功表示检查已执行，质量通过还要求 `data.ok=true`；样本和时间覆盖需独立核验。严格只读研究按配套 research Skill 的前置流程先确认文件存在和迁移计划为空，再执行质量检查。`data status` 可创建缺失数据库，`data validate` 和 `db describe` 会应用普通迁移。"
>    },
>    {
>     "chunk_id": 366,
>     "text": "## 关键边界\n\n- 连板天梯每个板位只有有限覆盖，不等于全市场涨停总数。\n- 涨停池不含炸板记录和行业字段；页面只能展示涨停池、原因分布及天梯有限样本。\n- 未知格用缺失状态表达，不将缺失当作0。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    }
>   ],
>   "jid": "EA42"
>  },
>  {
>   "query": "当指标显示 203 个样本中某两版本为 28:11、p=0.009475 且标为 VERSION_ONE_SIDED，另又新增了 C115/C116 两条 measured 且 verified=true 并改了 C102 的 verified 状态时，这些变更是否动过 section_status 判据；在硬件/拓扑与部署两项里，哪些仍各有未完成部分或“做了没接”？",
>   "gold_answer": "没有改判据，section_status_20261031.py 一个字未动；新增 C115/C116 两行且 C102 从 inferred 改为 measured、verified 从 false 改为 true，claim_text 一字未动。硬件/拓扑的拓扑半没做，精度半有同运行读数；部署是“做了没接”，目前站在量化结果上，自 2026-11-01 起有判据件但不在自动通路上。",
>   "contexts": [
>    {
>     "chunk_id": 1355,
>     "text": "# CLI 安装、配置与生命周期\n\n本页只处理 CLI 是否可用、是否为合适版本、认证、内置 Skills、最小验证和卸载。安装完成后的金融功能必须转到 CLI 内置 Skills。"
>    },
>    {
>     "chunk_id": 472,
>     "text": "## 0.1.12 - 2026-09-14\n\n- 修正发布验证中的 CLI 版本断言。"
>    },
>    {
>     "chunk_id": 1091,
>     "text": "`1xxx` 和 `2xxx` 属于调用方可修复错误，不应无条件重试。网络错误、`4001` 和 `5xxx` 可在有界次数内退避重试。"
>    },
>    {
>     "chunk_id": 1344,
>     "text": "## 先判断处于哪种状态\n\n1. 检查 PATH 中是否存在 `hithink-finance`，存在时读取 `hithink-finance version --format json`。\n2. 未安装、版本异常、需要配置认证、检查内置 Skills、诊断、升级或卸载时，读取 [安装、配置与生命周期](cli/setup.md)。\n3. **已经安装且确定使用 CLI 完成金融任务时，不要把本入口当成功能契约。**先运行：\n\n```bash\n   hithink-finance skills status --format json\n   hithink-finance capabilities --format json\n   ```"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1722,
>     "text": "a plot comparing the ground truth data against the model's forecast, similar to the one shown below:\n\n<p align=\"center\">\n    <img src=\"https://github.com/shiyu-coder/Kronos/blob/master/figures/prediction_example.png?raw=true\" alt=\"Forecast Example\" align=\"center\" width=\"600px\" />\n</p>"
>    },
>    {
>     "chunk_id": 1756,
>     "text": "a plot comparing the ground truth data against the model's forecast, similar to the one shown below:\n\n<p align=\"center\">\n    <img src=\"https://github.com/shiyu-coder/Kronos/blob/master/figures/prediction_example.png?raw=true\" alt=\"Forecast Example\" align=\"center\" width=\"600px\" />\n</p>"
>    },
>    {
>     "chunk_id": 1014,
>     "text": "## status\n\n版本号 + 各核心表行数 + 最大日期。\n\n```bash\nmarketdb status --json --db data/market.duckdb\n```\n\n输出（JSON）：\n\n```json\n{\n  \"db_path\": \"data/market.duckdb\",\n  \"schema_version\": \"1.0.0\",\n  \"project_version\": \"0.1.0\",\n  \"raw_kline_daily.rows\": \"9445047\",\n  \"raw_kline_daily.max_date\": \"2026-06-11\",\n  \"raw_adjustment_events.rows\": \"52560\",\n  \"calc_adjust_factor_daily.rows\": \"9445047\",\n  \"dim_symbol.rows\": \"0\"\n}\n```\n\n> 注意：所有数值都按字符串输出（与 DuckDB CLI 对 bigint / date 的默认行为一致），消费方按需 cast。"
>    },
>    {
>     "chunk_id": 989,
>     "text": "# DB 状态 —— 版本、行数、最大日期\nmarketdb status --json --db data/market.duckdb"
>    },
>    {
>     "chunk_id": 473,
>     "text": "## 0.1.11 - 2026-09-14\n\n- 统一 CLI 更新语义：`update` 更新到 npm latest，`--target-version` 安装指定版本，`--repair` 仅重新安装当前版本，并补齐冲突参数校验、运行时提示和 Agent Skill 指引。"
>    }
>   ],
>   "jid": "EA43"
>  },
>  {
>   "query": "开源回测组件为什么不能脱离FinAgent一键运行，真正公开的是什么？同时beta API key怎样列出或吊销，服务端保存什么，key可见次数以及失效、缺少read权限时返回什么状态码？",
>   "gold_answer": "factor_backtester和factor_library依赖pandas、numpy及本地SQLite市场数据库，不能脱离FinAgent独立运行，数据也不在仓库里，所以公开的是标准和结论，而非可一键跑通的独立回测器。API key可用py -3.11 -m scripts.beta_setup --list-api-keys列出，用--revoke-api-key <id>吊销；服务端只存SHA256，key只打印一次；revoked为真或过期后立即401，没有read scope返回403。",
>   "contexts": [
>    {
>     "chunk_id": 1077,
>     "text": "- 只报告来源和存在状态。不得强制用户在对话中提供 API Key；全部缺失、首次创建、需要 Agent 代办或需要用户逐步操作时，读取 [首次登录、创建与持久配置](references/api-key-onboarding.md)。用户可以为了便利直接把 Key 提供给 Agent 上下文；接收后不复述，并提示聊天平台可能保留消息记录。\n- Key 不进入命令参数、代码、日志、输出、项目文件、公开产物或 Git。Agent 根据当前工具选择上下文、stdin、进程环境、客户端 Secret、系统凭据库或受限用户凭据文件完成交接与配置。\n- 新配置必须写入用户级持久来源，使新会话和重启后的 Agent 仍可复用；只写当前进程环境不算完成。推荐同时配置用户级 `HITHINK_FINANCE_API_KEY` 与受限 `credentials.env`，但不限定实现脚本或操作工具；不得因系统凭据库不可用而中断当前任务或再次索取 Key。\n- 切换接入方式复用同一来源。MCP 使用 Secret 或环境变量插值；CLI 安装、统一凭据更新或认证恢复时通过 `auth login --ap"
>    },
>    {
>     "chunk_id": 945,
>     "text": "## API Key 与配置\n\n| 路径 | 凭证 |\n| --- | --- |\n| `toolkit/fuyao` | `HITHINK_FINANCE_API_KEY` 或用户级 `credentials.env`；旧变量仅兼容 |\n| `marketdb` 纯本地查询 | 不需要 |\n| `marketdb auto-sync` / `update-daily` / `sync-symbols` | 需要统一 API Key |\n\n用户可以把 Key 提供给 Agent 上下文完成代配；Agent 不复述，并提示聊天平台可能保留消息记录。不要把 Key 写入代码、日志、输出文件或提交。"
>    },
>    {
>     "chunk_id": 1494,
>     "text": "{{round_trip}}\\n附件：{{#attachments}}\\n\\n先检查 CLI 版本，再用短区间探测服务端回测上限；按 SKILL.md 流程执行，并按用户选择的目标排序候选。\"\n}\n```"
>    },
>    {
>     "chunk_id": 151,
>     "text": "## 认证与恢复\n\n- 所有服务使用请求头 `X-api-key`。\n- 业务成功条件是响应信封 `code=0`，不能只看 HTTP 200。\n- `code=2003`、`Invalid or revoked API key`、401 或 403 通常表示 Key 缺失、无效、已撤销或客户端没有正确传递请求头。\n- 认证失败时，先重新检查 `HITHINK_FINANCE_API_KEY` 和 Skill 的用户级凭据文件。仍未配置时，引导用户前往 <https://fuyao.aicubes.cn/admin/> 创建 Key，并说明既可以按平台命令配置，也可以交给 Agent 代为安全配置；不得强制用户在对话中粘贴，也不得复述收到的 Key。\n- 更新配置后通常需要重启或重连 MCP 客户端，再对目标服务执行一次最小验证。"
>    },
>    {
>     "chunk_id": 920,
>     "text": "## 安全\n\n- API Key 可以由用户提供给 Agent 上下文代配，也可通过环境变量、Secret 或隐藏输入传入；Agent 不复述，并提示聊天平台可能保留消息记录。Key 不写入代码、日志或 Git。\n- 本地 DuckDB 不存储 API Key。\n- 数据分析应标注来源、时间、复权口径和“非投资建议”。"
>    },
>    {
>     "chunk_id": 829,
>     "text": "## 参数选择策略\n\n- 交互式终端可用 `auth login` 隐藏输入。\n- 如果 `auth login` 提示已登录，需要切换 API Key 时运行 `auth login --replace`；Agent/CI 使用 `auth login --api-key-stdin --replace`，无需先删除旧凭据。\n- Agent/CI 优先用 `--api-key-stdin` 或 `HITHINK_FINANCE_API_KEY`。\n- `--api-key <value>` 仅为旧脚本兼容保留，已从帮助中隐藏且会输出弃用警告；不要在新调用中使用。\n- `auth status` 的 `configured` 仅表示系统凭据库中是否存有 Key；false 不能否定环境变量或 stdin，true 也不是服务验权结果。\n- 多套持久化凭据使用全局 `--profile <name>`；进程环境变量优先于 profile 的系统凭据。全部来源缺失时才引导登录。\n- `config show` 只显示非敏感项；不要期待它返回 API Key。"
>    },
>    {
>     "chunk_id": 455,
>     "text": "### 页面产物\n\n- 生成可离线打开的单文件 HTML，所有 CSS、图表、示例数据和 JavaScript 内联。\n- 页面必须显著标注数据时间、模拟/真实模式、来源 endpoint、计算口径和\"非投资建议\"。\n- 不得把 API Key 写入浏览器；真实取数由本地服务读取环境变量中的 API Key。\n- 参数修改需显示未应用状态；运行后输出收益、风险、风险调整、稳定性、交易成本和策略专属诊断。</code></pre></details></td></tr></table>"
>    },
>    {
>     "chunk_id": 463,
>     "text": "### 页面产物\n\n- 生成可离线打开的单文件 HTML，所有 CSS、图表、示例数据和 JavaScript 内联。\n- 页面必须显著标注数据时间、模拟/真实模式、来源 endpoint、计算口径和\"非投资建议\"。\n- 不得把 API Key 写入浏览器；真实取数由本地服务读取环境变量中的 API Key。\n- 参数修改需显示未应用状态；运行后输出收益、风险、风险调整、稳定性、交易成本和策略专属诊断。</code></pre></details></td></tr></table>"
>    },
>    {
>     "chunk_id": 459,
>     "text": "### 页面产物\n\n- 生成可离线打开的单文件 HTML，所有 CSS、图表、示例数据和 JavaScript 内联。\n- 页面必须显著标注数据时间、模拟/真实模式、来源 endpoint、计算口径和\"非投资建议\"。\n- 不得把 API Key 写入浏览器；真实取数由本地服务读取环境变量中的 API Key。\n- 参数修改需显示未应用状态；运行后输出收益、风险、风险调整、稳定性、交易成本和策略专属诊断。</code></pre></details></td></tr></table>"
>    },
>    {
>     "chunk_id": 1002,
>     "text": "` | `.env` 没配 | 在 `.env` 设 `API_KEY` + `BASE_URL` |\n| `validate` 退出码 1 | 至少一项 error 级别校验失败 | `marketdb validate --json` 看 `issues[].detail` |\n| `get_daily` 返回 0 行 | thscode 后缀不对（`SH` / `SZ`）或日期范围没数据 | 用 `db.get_symbols()` 或 `marketdb describe` 查 |\n| `python/bootstrap.py` 检测到本地 Parquet | `refer-to/data/` 下有可用快照 | 使用 `--prefer-local`，需强制覆盖时加 `--force` |"
>    }
>   ],
>   "jid": "EA44"
>  },
>  {
>   "query": "一项评估既想避免把回测幻觉当成系统有效性，又要守住训练题复用闸门：策略层指标在什么前提下才能作辅助？如果闸门漏掉实际用于训练学生的语料目录，修补后分母与题量会怎样变化，复核结果又如何？",
>   "gold_answer": "收益、Sharpe、回撤等策略指标只能辅助，且必须先通过 PIT、交易摩擦与 DSR/PBO 门槛。补齐漏扫目录后，分母由 14 个增至 18 个、题干由 5424 条增至 10272 条，并新增 arms_L0、L16、L31、L48；复核得到 id_overlap=0、input_overlap=0、复用旧题=0、最大覆盖率 0.130。",
>   "contexts": [
>    {
>     "chunk_id": 805,
>     "text": "## 边界声明\n\n- 只做描述性、可复现、数据来源明确的研究辅助；不要生成买入/卖出/持有建议。\n- 必须保留查询 SQL、输入文件路径、输出路径、行数和时间窗口，便于复核。"
>    },
>    {
>     "chunk_id": 1417,
>     "text": "## 在线回测\n\n先查询可用指标，再构造回测条件。"
>    },
>    {
>     "chunk_id": 1494,
>     "text": "{{round_trip}}\\n附件：{{#attachments}}\\n\\n先检查 CLI 版本，再用短区间探测服务端回测上限；按 SKILL.md 流程执行，并按用户选择的目标排序候选。\"\n}\n```"
>    },
>    {
>     "chunk_id": 183,
>     "text": "## 在线回测\n\n先查询可用指标，再构造回测条件。\n\n| 需求 / 文档 | 接口或工具 | 使用范围 |\n| --- | --- | --- |\n| [基金回测指标](get_fund_backtest_indicators.md) | `get_fund_backtest_indicators` | 公开 |\n| [基金在线回测](get_fund_backtest_result.md) | `get_fund_backtest_result` | 公开 |"
>    },
>    {
>     "chunk_id": 85,
>     "text": "## 2026-09-09 — 基金功能接口同步\n\n- 新增基金在线回测、回测指标目录、画线/表格指标与 QDII 额度 6 项能力。\n- REST、MCP、CLI、Python toolkit 和统一 Agent Skill 同步支持相同参数、字段与空值语义；CLI 版本更新为 `0.1.9`。"
>    },
>    {
>     "chunk_id": 1418,
>     "text": "### 基金回测指标（`get_fund_backtest_indicators`）\n\n**描述**\n\n返回上游定义的回测指标目录。\n\n**入参**\n\n| 参数 | 类型 | 必填 | 默认 | 说明 |\n|---|---|---|---|---|\n\n**响应**\n\n返回指标编码、名称、操作符和状态规则；详见[基金回测可用指标](../api/fund/fund-backtest.md#backtest-indicators--基金回测可用指标)。"
>    },
>    {
>     "chunk_id": 475,
>     "text": "## 0.1.9 - 2026-09-09\n\n- 新增基金在线回测、回测指标目录、画线/表格指标与 QDII 额度 6 项远端能力。\n- 复杂 JSON 参数在发起 HTTP 请求前校验，结果保留动态字段、数值字符串和局部空值。"
>    },
>    {
>     "chunk_id": 1859,
>     "text": "## 4. 训练结果\n\n训练过程生成以下输出："
>    },
>    {
>     "chunk_id": 1136,
>     "text": "> **note 数据语义**\n> - 每个返回项固定包含 5 个指标字段；上游空值返回 `null`，不会补零。\n> - 负值和高精度十进制值原样返回，服务端不做估值计算、聚合、取绝对值或四舍五入。\n> - 上游未返回的股票不会生成占位项；无匹配记录时返回 `code=0`、`total=0`、`item=[]`。"
>    },
>    {
>     "chunk_id": 367,
>     "text": "# 价格成交量突破回测台\n\n> 解释突破如何形成、如何成交、为何退出，并完整评估表现。"
>    }
>   ],
>   "jid": "EA45"
>  },
>  {
>   "query": "记录一次未通过的预注册检验时，实际观察到的方向与事先预测哪里相反、D3 与 D1 各有多少条记录表现为谓词给 `na` 而标注者看到了结构；生命周期表里哪些面算“实测”，两列为何不能相减，逐面日志在哪里？",
>   "gold_answer": "事先预计的是谓词与标注在 D1 上系统性单向分歧、且为谓词假阳；实际方向相反，是谓词返回 `na` 而标注者看到了结构，D3 有 32/41、D1 有 24/41。三个“实测”面是 `量化/压缩`、`评测/课程`、`持续学习`，另计 `设计` 的部分准入；两列不许相减，也不能把准入列件数填进第三列，因为第三列是 A5 的读数。逐面日志是 `logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`，整表日志是 `logs/tmp/_mc4/lifecycle_faces_20261030.log`。",
>   "contexts": [
>    {
>     "chunk_id": 304,
>     "text": "## 定位\n\n快速查看自选股中哪些标的出现当日异动，以及接口返回的事实性原因。默认观察同花顺、贵州茅台和平安银行。"
>    },
>    {
>     "chunk_id": 31,
>     "text": "|\n| `item`      | array        | 快照记录列表，单条记录也以数组返回。                                          |\n\n`item[]` 为 `PriceSnapshotItem`："
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1410,
>     "text": "| `merge_scope` | enum | 否 | `all` | `all` / `merged` / `separate`；`all` 分别返回合并与独立份额的最新记录。 |\n\n**响应**\n\n返回 `{ timestamp, item: [FundHoldersItem, ...] }`。`all` 时 `item` 最多包含 `merged` 和 `separate` 两条最新记录；单一口径最多一条。字段含义见 [基金持有人结构](../api/fund/fund-holders.md#holders-detail--返回字段)。"
>    },
>    {
>     "chunk_id": 1629,
>     "text": "**给用户的两条选择建议。** 默认走 `A-first`：把近 5 年 A 代理尽量做高，同时不接受扣成本后明显为负的多头端。\n用户也可以明确选择 `B-regime`：承认可能牺牲 A，专门选择在与当前环境相似的历史阶段表现更好的因子，并记录\n环境定义、样本长度和失效条件。两条路径都是提交前的研究筛选；最终只进入同一个正式因子池，未来新增记录才是 B。"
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
>     "chunk_id": 1494,
>     "text": "{{round_trip}}\\n附件：{{#attachments}}\\n\\n先检查 CLI 版本，再用短区间探测服务端回测上限；按 SKILL.md 流程执行，并按用户选择的目标排序候选。\"\n}\n```"
>    },
>    {
>     "chunk_id": 390,
>     "text": "## 关键边界\n\n- 反转因子与未来收益的Rank IC预期为负。\n- 若样本长期呈正IC，必须标记“样本更偏动量，反转证据不足”。\n- 两个 dump 下载端点使用平台登录态返回短时效预签名链接，并受 capability 权限控制；必须应用复权事件后才能计算横截面收益。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 1640,
>     "text": "己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```\n\n`turnoverRate` 是分析工具返回的方向端单次/周期换手观察值；比赛 C 使用当月各调仓日单边换手率之和，不能直接把单次值\n代入官方 C。`batch.py` 默认按单边 0.3%、买卖两边合计 0.6% 折算用于历史筛选；用户可以按资金规模、标的和执行条件修改\n成本假设。普通因子挖掘不受 A/B/C 硬目标约束，比赛模式才按比赛口径筛选。\n\n**公开名称与研究说明分开。** 当前 CLI 可靠暴露的是 `--name`，没有稳定可用的描述字段。提交或看板使用不暴露思路的名称，\n例如 `F-A17`；在候选状态文件旁维护本地登记表，记录因子 ID、公式或 Python 文件哈希、方向、调仓周期、分组数、日期、经济机制和验证状态。\n名称里不要放字段名、算子、窗口或权重。登记表才是 AI 的解释材料和审计记录，看板名称只是标识符。"
>    }
>   ],
>   "jid": "EA46"
>  },
>  {
>   "query": "在文档清单中，哪份条目记载了 R1–R4 的模型剖析和 10 题、30 条 trace 的旧模型实验，哪份 36 格详细审计因体积大而需按节读且未列入本轮哈希表；另外，训练里能够使用 logits_to_keep 的唯一结构性依据是什么？",
>   "gold_answer": "前者是 docs/mc4-anatomy-r-20261212.md；后者是 docs/research/anatomy-thoroughness-audit-20261126.md。唯一结构性依据是 encode() 把监督段放在末尾连续区间，因此切最后 R 个位置恰好覆盖监督标签。",
>   "contexts": [
>    {
>     "chunk_id": 1861,
>     "text": "### 训练日志\n- **控制台输出**: 实时训练进度和指标\n- **日志文件**: 详细日志保存到 `{base_save_path}/logs/`\n- **验证跟踪**: 基于验证损失保存最佳模型"
>    },
>    {
>     "chunk_id": 1841,
>     "text": "### Training Logs\n- **Console output**: Real-time training progress and metrics\n- **Log files**: Detailed logs saved to `{base_save_path}/logs/`\n- **Validation tracking**: Best models are saved based on validation loss"
>    },
>    {
>     "chunk_id": 1860,
>     "text": "### 模型检查点\n- **Tokenizer**: 保存到 `{base_save_path}/{exp_name}/tokenizer/best_model/`\n- **Predictor**: 保存到 `{base_save_path}/{exp_name}/basemodel/best_model/`"
>    },
>    {
>     "chunk_id": 1611,
>     "text": "候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值\n\n不要只用多空数字汇报因子，也不要在没说明是否做过样本外验证的情况下把样本内赢家端出来。"
>    },
>    {
>     "chunk_id": 1847,
>     "text": "## 2. 准备config文件\n\ndata_path及预训练模型路径需要修改，训练参数可以自己调节\n\n```yaml"
>    },
>    {
>     "chunk_id": 1640,
>     "text": "己的 p 值。\n   注意下面的多重检验问题。\n4. **换手率**，要折算成成本，而不是当成一个比率引用：\n\n```\n年化成本 ≈ 换手率 × 单边成本 × 2 × (252 / 调仓天数)\n```\n\n`turnoverRate` 是分析工具返回的方向端单次/周期换手观察值；比赛 C 使用当月各调仓日单边换手率之和，不能直接把单次值\n代入官方 C。`batch.py` 默认按单边 0.3%、买卖两边合计 0.6% 折算用于历史筛选；用户可以按资金规模、标的和执行条件修改\n成本假设。普通因子挖掘不受 A/B/C 硬目标约束，比赛模式才按比赛口径筛选。\n\n**公开名称与研究说明分开。** 当前 CLI 可靠暴露的是 `--name`，没有稳定可用的描述字段。提交或看板使用不暴露思路的名称，\n例如 `F-A17`；在候选状态文件旁维护本地登记表，记录因子 ID、公式或 Python 文件哈希、方向、调仓周期、分组数、日期、经济机制和验证状态。\n名称里不要放字段名、算子、窗口或权重。登记表才是 AI 的解释材料和审计记录，看板名称只是标识符。"
>    },
>    {
>     "chunk_id": 1005,
>     "text": "rd_factor`） |\n| view | `v_symbol` | 干净的标的列表 |\n| meta | `_meta`, `_import_batches` | schema 版本、批次记录 |\n\n要程序化拿 schema（含类型、行数、最大日期）：`marketdb describe`。源 SQL：`marketdb/sql/views.sql`。详细文档：[`docs/schema.md`](docs/schema.md)。\n\n---"
>    },
>    {
>     "chunk_id": 133,
>     "text": "# 文档中心\n\n这里集中维护“同花顺金融数据服务”的公开文档。根 [`README.md`](../README.md) 负责项目总览和最短上手路径；本目录负责跨接入模式的公共说明与上游契约。Python、CLI 和示例的详细运行方式分别留在对应子项目 README 中。"
>    },
>    {
>     "chunk_id": 1610,
>     "text": "## 产出约定 Output Contract\n\n产出下面这些，放在冷启动时定好的持久工作目录里，而不是临时路径：\n\n- `candidates.txt`：每行一个候选，`名称 ~ 定义 ~ 方向`；定义可以是公式或 Python 文件（按模式选择），**包括你预期会失败的那些**，\n  因为这个数量是多重检验的分母\n- `candidates.txt.state.json`：`batch.py` 写的断点文件，含每个候选的 factor id、run id 与指标，\n  中断后续跑不会重复花算力。每条记录都带一个指纹，绑定当时的模式、定义、方向、区间与调仓周期，\n  所以改过的候选会让批次停下来，而不是当作没变过继续复用\n- 一张排序表，每个候选给出：Rank_IC、p 值、单调性、多头组超额收益、换手率、折算出的年化成本，\n  以及作为排序依据的净值\n- 每个幸存候选一条复盘记录：一句话机制、与已有因子集的最高相关性、做了哪项证伪测试及其结果、\n  以及「加码 / 正交化 / 放弃」的决策\n- 一段简短汇报，说明本轮总共测了多少个候选，以及由此得到的 p 阈值"
>    },
>    {
>     "chunk_id": 1618,
>     "text": "## 第 4 步：搞清楚有什么可用\n\n写任何公式之前先查下面两份，因为名字写错要花一次运行才能发现：\n\n- [references/fields.md](references/fields.md)：348 个公式模式基础字段，并索引到完整的回测因子目录——\n  十四张表共 949 条，覆盖财报三张表、估值与各类衍生指标、技术指标定义、Barra 风险因子，\n  以及日频与日内计算因子\n- [references/operators.md](references/operators.md)：官方算子手册全文，十一个类别，\n  每个函数含签名、说明、用法与示例\n\n公式模式下的可用性可能与数据接口不同，用到陌生字段时先在短区间验证一次。"
>    }
>   ],
>   "jid": "EA47"
>  },
>  {
>   "query": "回测执行中，t+1开盘买入遇涨停或停牌最多顺延几个交易日？每日巡检里allocator的no_eligible算合法还是异常，risk_gate默认会阻断吗？",
>   "gold_answer": "t+1开盘买入若遇涨停或停牌最多顺延3个交易日；每日巡检中allocator的no_eligible是合法状态，只有快照≥20且显式opt-in才可能分配；risk_gate默认处于shadow，只记录不阻断。",
>   "contexts": [
>    {
>     "chunk_id": 370,
>     "text": "### 数据任务\n\n1. 通过平台登录态获取全市场日 K 与复权事件 dump 的短时效下载链接，下载后按主键去重，并用复权事件构造一致的回测价格序列；沪深300基准通过指数历史 K 线端点获取。\n2. 构造前55日高点（排除当天）、20日退出低点、量比和MA60过滤。\n3. T日收盘产生信号，T+1开盘按用户给定的滑点和费用假设成交；日 K 只能近似涨跌停成交约束，不能声称掌握盘口成交。\n4. 输出净值、回撤、完整指标、逐笔交易、假突破、事件K线和参数敏感性。"
>    },
>    {
>     "chunk_id": 454,
>     "text": "### 数据任务\n\n1. 通过平台登录态获取全市场日 K 与复权事件 dump 的短时效下载链接，下载后按主键去重，并用复权事件构造一致的回测价格序列；沪深300基准通过指数历史 K 线端点获取。\n2. 构造前55日高点（排除当天）、20日退出低点、量比和MA60过滤。\n3. T日收盘产生信号，T+1开盘按用户给定的滑点和费用假设成交；日 K 只能近似涨跌停成交约束，不能声称掌握盘口成交。\n4. 输出净值、回撤、完整指标、逐笔交易、假突破、事件K线和参数敏感性。"
>    },
>    {
>     "chunk_id": 302,
>     "text": "## 关键边界\n\n- 推荐路径：CLI。\n- 数据范围：指定或最新可用交易日涨停池；接口固定的近 30 个交易日连板矩阵。\n- 前置条件：仅需安装 Skill；统一凭据由 Skill 复用，CLI 缺失时按 Skill 指引安装。\n- 涨停池与天梯的时间范围不同，非交易日空集属于正常结果。\n\n> 示例页面使用模拟数据展示布局与交互，不代表真实最新结果，也不构成投资建议。"
>    },
>    {
>     "chunk_id": 462,
>     "text": "### 数据任务\n\n1. 通过平台登录态获取全市场日 K 与复权事件 dump 的短时效下载链接，构造复权后的全市场面板；通过指数历史 K 线端点获取沪深300基准，并按交易日内连接。\n2. 计算过去5日相对基准收益，过滤流动性、MA120与异常单日跌幅，选择底部10%。\n3. T日收盘选股，T+1开盘买入，固定持有5日并执行5日冷却；费用和滑点为用户给定假设。\n4. 输出净值回撤、完整绩效、十分组、Rank IC、市场状态与形成期×持有期敏感性。"
>    },
>    {
>     "chunk_id": 386,
>     "text": "### 数据任务\n\n1. 通过平台登录态获取全市场日 K 与复权事件 dump 的短时效下载链接，构造复权后的全市场面板；通过指数历史 K 线端点获取沪深300基准，并按交易日内连接。\n2. 计算过去5日相对基准收益，过滤流动性、MA120与异常单日跌幅，选择底部10%。\n3. T日收盘选股，T+1开盘买入，固定持有5日并执行5日冷却；费用和滑点为用户给定假设。\n4. 输出净值回撤、完整绩效、十分组、Rank IC、市场状态与形成期×持有期敏感性。"
>    },
>    {
>     "chunk_id": 378,
>     "text": "### 数据任务\n\n1. 通过同花顺指数目录或指数代码表确定一个明确资产池；逐个调用指数历史 K 线端点，使用相同交易日区间和 `interval=1d` 对齐 OHLC 数据。\n2. 计算120日自身动量、MA120状态和60日波动率；周频/月频信号由日 K 在本地重采样，支持等权/逆波动率。\n3. T日收盘计算状态，T+1开盘执行；无Active资产时现金比例为100%。\n4. 输出净值回撤、完整绩效、状态泳道、风险贡献和窗口敏感性。"
>    },
>    {
>     "chunk_id": 458,
>     "text": "### 数据任务\n\n1. 通过同花顺指数目录或指数代码表确定一个明确资产池；逐个调用指数历史 K 线端点，使用相同交易日区间和 `interval=1d` 对齐 OHLC 数据。\n2. 计算120日自身动量、MA120状态和60日波动率；周频/月频信号由日 K 在本地重采样，支持等权/逆波动率。\n3. T日收盘计算状态，T+1开盘执行；无Active资产时现金比例为100%。\n4. 输出净值回撤、完整绩效、状态泳道、风险贡献和窗口敏感性。"
>    },
>    {
>     "chunk_id": 1286,
>     "text": "### 避错要点\n\n- 为保留 3 个交易日的重叠窗口，本地数据落后 >7 个交易日时，推荐改用 `daily-k`（全量）刷新。\n- 增量 Parquet 内的日期可能与本地数据重叠，建议入库时按 `(thscode, date_ms)` 去重或 UPSERT。\n\n---"
>    },
>    {
>     "chunk_id": 1492,
>     "text": "{ \"value\": \"full\", \"label\": \"全区间：只跑幸存者\" },\n        { \"value\": \"falsify\", \"label\": \"证伪：变体与分年拆解\" },\n        { \"value\": \"oos\", \"label\": \"样本外：预留区间重建\" },\n        { \"value\": \"review\", \"label\": \"复盘：相关性与换手成本\" },\n        { \"value\": \"competition\", \"label\": \"进阶：比赛规则代理评估\" }\n      ]\n    },\n    { \"key\": \"start_date\", \"type\": \"date\", \"label\": \"回测开始日期\" },\n    { \"key\": \"end_date\", \"type\": \"date\", \"label\": \"回测结束日期（先按服务端实际上限）\" },\n    { \"key\": \"cycle\", \"type\": \"number\", \"label\": \"调仓周期（1-10 个交易日）\" },\n    { \"key\":"
>    },
>    {
>     "chunk_id": 299,
>     "text": "### 页面产物\n\n- 直接生成当前目录下的 `limit-up-market.html` 并打开预览。\n- 必须是无外部依赖的单文件 HTML，内联 CSS、图表、数据和 JavaScript。页面应具备现代金融数据产品的专业感和清晰信息层级，具体布局、配色和视觉风格自由发挥。\n- 支持\"今日涨停池/30 日天梯\"切换与连板层级筛选；天梯或矩阵可悬停查看交易日和梯队详情，列表可快速浏览涨停原因，并适配窄屏和键盘操作。\n- 明确涨停池与天梯的时间范围不同，非交易日空集属于正常结果。\n- 标明最新可用交易日、数据源和\"非投资建议\"；不得使用模拟数据、交易指令或泄露凭据。\n```"
>    }
>   ],
>   "jid": "EA48"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"EA41","verdict":"not","cited_chunk_ids":[],"reason":"上下文仅涉哈希或因子回测，无7臂、开卷三臂、0.5%容差或memorized。"},
  {"jid":"EA42","verdict":"not","cited_chunk_ids":[],"reason":"上下文均涉CLI/API/因子流程，未提未核状态、claim_id、tc32及16/203裁决。"},
  {"jid":"EA43","verdict":"not","cited_chunk_ids":[],"reason":"仅提CLI/DB状态和因子流程，未涉section_status、C115/C116/C102或部署拓扑。"},
  {"jid":"EA44","verdict":"not","cited_chunk_ids":[],"reason":"仅泛谈Key与401/403，无beta_setup、SHA256单次显示、精确权限码或回测组件。"},
  {"jid":"EA45","verdict":"not","cited_chunk_ids":[],"reason":"上下文仅泛涉回测、复核或训练标题，无PIT/DSR/PBO门槛、目录计数或覆盖率数值。"},
  {"jid":"EA46","verdict":"not","cited_chunk_ids":[],"reason":"仅见实测等泛词及因子纪律，无预注册方向反转、D3/D1计数、生命周期面或日志路径。"},
  {"jid":"EA47","verdict":"not","cited_chunk_ids":[],"reason":"上下文为通用训练日志与文档字段，未提两份指定文档、哈希表或logits_to_keep依据。"},
  {"jid":"EA48","verdict":"not","cited_chunk_ids":[],"reason":"仅泛述T+1开盘和涨停池，未提顺延3日、allocator no_eligible或risk_gate默认shadow。"}
]
```
