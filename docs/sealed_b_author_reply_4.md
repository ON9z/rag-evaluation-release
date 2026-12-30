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
> ===== B043 =====
> [文本1]
> | 通路 | 结果（2026-10-08 11:5x–12:0x 一手） |
> |---|---|
> | wigolo `search`（默认 core） | ⚠ **池塌**：`engine_pool.healthy = 1/5` · `pool_collapsed` · `degraded_recovery`；结果全是「蒸馏」的**词典释义**（噪声，⛔ 不能用） |
> | wigolo `search`（`include_domains` + `category=papers`） | ⛔ `engines_used: []` · 「all engines failed or no results」· 池仍 1/5 |
> | wigolo `fetch`（huggingface.co） | ⛔ `fetch_failed / ETIMEDOUT` |
> | `curl`（huggingface.co） | ⛔ `http=000`，连 443 超时 21.3s ⇒ **HF 在本机被墙** |
> | `curl`（arxiv.org/abs/2404.01549） | ✅ `http=200`
> [文本2]
> ### 2026-12-16 14:0x 待裁决项三轮裁决（D01–D06）
> - 新增 `docs/mc4-advisor-question-decisions-20261216.md` / `docs/mc4-advisor-round3-decisions-20261216.md`、`scripts/_mc4_exact_power.py`（selftest PASS）、`docs/mc4-decision-record-20261216.md`。
> - 裁决：固定135 ITT主分析；双可评≥107/135、非平局≥90；精确符号检验（n=90 power .812，107 .847，108 .874，135 .931；n=27 MDE.15 power .218）；旧≤15%废弃；不扩样。
> - judge：人工 Krippendorff α≥0.70（≥30题，每层≥6）；LLM judge 对仲裁 κ≥0.60+macro-F1≥0.70+acc≥0.75；删除κ/α比值。
> - schema：数据准入≥99%、学生终评≥98%、训练验证<95%停训/回滚；旧格式错误>1%改训练
> 
> ===== B044 =====
> [文本1]
> ```
> python -X utf8 docs/llm-lifecycle-paper-20261029/run_lifecycle_faces.py          # rc=0  16 面；artifact runs 5 | OK 2 | RED 1 | UNDECIDABLE 2 | key-miss 0
> python -X utf8 docs/llm-lifecycle-paper-20261029/check_distill_mechanism_20261031.py            # rc=0 VERDICT: GREEN
> python -X utf8 docs/llm-lifecycle-paper-20261029/check_distill_mechanism_20261031.py --selftest # rc=0 SELFTEST: PASS（喂损坏训练器 ⇒ 必须 RED，实测 RED）
> python -X utf8 docs/llm-lifecycle-paper-20261029/check_matrix_tally_20261030.py  #
> [文本2]
> ⚠ **Appendix B 的 27 / 32 不一致已修**（2026-10-31 07:37）：正文原写「the other 27 are listed here」，
>    而表有 **32** 行；多的 5 行 `C54 C68 C69 C107 C108` 已在正文拿到标签。
>    已加注说明 32 = 27 未引用 + 5 后来已引用，⛔ 未删任何行。
>    ⭐ 量具读数**未变**（`45/1/6/0` · 未被引用 **27**）⇒ 这是改论文，⛔ 不是改表。
> 3. ⛔ **不要给 Appendix B 加 `[Cnn]` 标签**：该节自己逐字禁止
>    （`PAPER-DRAFT.md:2445` 的 `[GAP]`（2026-11-01 订正：旧写的 `:1567`/`:1622` 两处都不含 `[GAP]`）），且 `section_status_20261031.py:220`
>    的计数是**按整篇**的（`TAG.findall(text)`，`text` = 全文）⇒ 在附录加一个标签会把**全篇**
>    的「未被引用」27 打到 0，而正文**一个
> 
> ===== B045 =====
> [文本1]
> **天启至数 ApocData** `/announcements`（本仓公告表的真上游） | `publish_time` | 3,109 | **仅日** | 库内 3,109/3,109 长度 = 10 且与 `ann_date` 逐行相同；⚠ 该字段由 `announcements_apocdata.py:291` **原样入库（未归一）** ⇒ 是**上游本来的形态** |
> | 5 | 上交所 `queryCompanyBulletinNew.do` | — | 0 | — | **未核**（见 15.8） |
> | 6 | 本地库名字枚举普查 | — | — | 仅日 | 先枚举全库表×列名再筛：唯一带公告语义时间列的是 `apocdata_announcements.publish_time` |
> [文本2]
> ### ③ 题面口径含糊（v4c，4 条）
> - 「并表贡献 5.00% 的增长」：中文财报里既可读作「在基数上乘 1.05」也可读作「贡献 +5 个百分点」。
>   我按乘法判，模型按加法算 ⇒ **两种读法都成立**，判据把一种读法定为唯一正确。
> - 「加权平均股本」没写增发股份**计入几个月**（6 个月 or 7 个月），模型按 7 个月算。
> - 「应收账款周转天数」只给了期末余额，却要求算**平均**应收账款。
> ⇒ 修复：每题把**运算顺序、基数、月份折算**写进题面；`v4d` 里写明「每一步以上一步为基数」后，
>   同一族题的准确率从 0.84 升到 **1.00**（k=2→8 全绿）。
> 
> ===== B046 =====
> [文本1]
> ## The five sync commands
> 
> Each sync is resumable: re-running the same `(date, sync)` reuses stable message
> ids, decision id and PIT snapshot id, and dispatches no completed step twice.
> 
> ```bash
> [文本2]
> ⭐ 关键区别：前几轮的 cninfo 探针把 `announcementTime` **转成 `%Y-%m-%d` 就丢掉了时分**
> （`logs/tmp/_r141_cninfo2.py` 的 `d(ms)`）⇒ **「上游带不带时分」在本轮之前从未被测过**。
> 
> ===== B047 =====
> [文本1]
> ⭐ 我**极可能**当成"⭐ 慢频／逐月有戏 ⭐"✗、⭐ 甚至去动策略 ✗✗
>    ⇒ ⭐ 而它实际是 ⭐ **换了样本的错结果** ✗（⭐ 且 0.0060 本就 > ⭐ 门槛 0.002 ✗）✓
> ⭐⭐ **根因（⭐ 当场找到 ✗）** ✗：⭐ 面板里 ⭐ `panel[i]` 的 `ys` **已经就是"⭐ 第 i+1 个月 ⭐"的收益** ✗
>    ⭐ 我写成 ⭐ `panel[i+k], k=1..h` ✗ ⇒⭐⭐ ⭐ **时间轴整体右移一个月** ✗
>    ⇒ ⭐ 正解 ✗：⭐ 取 ⭐ **`panel[i+k], k=0..h-1`** ✗ 各自**自己的** `ys` ✗ ⇒ ⭐ 复利 ✓
> ⭐⭐ **规矩（⭐ 新砖 ✗）** ✗：⭐ **凡"⭐ 重采样／换频率／换窗口 ⭐"的分析 ✗
>    ⇒⭐⭐ ⭐ 必须内建"⭐ 退化到原口径应复现原数 ⭐"的自证** ✗、⭐ 并**事前写死容忍** ✗
>    ⇒ ⭐ 否则 ⭐ **错的构造会给出"⭐ 更好看 ⭐"的数** ✗ ⇒ ⭐ 而人**天然倾向相信好看的那个** ✗
> ```
> [文本2]
> ### ⑥ 四闸（改完当场跑，全部 rc=0）
> 
> ```
> check_citations_20261030.py   NOWHERE: （空）· dangling=0 · uncited=0
> check_claim_ids.py            RESULT: PASS
> section_status_20261031.py    CSV 行=160 · 未被引用=0
> _pointer_resync.py --check    21 指针 · 全部锚文本全文唯一
> ```
> 
> ===== B048 =====
> [文本1]
> 、`expect_n` = **1095**（**≥2 件**才判定，少于两件判不了「两侧都没到顶」）。
> 已挂进 `C144` 的 `source_file:line` 与 `source_cmd`。
> 
> **③ 剩下的 10 条 SKIPPED（⛔ 判不了 ≠ 通过）**
> - **无仓内 `.py`**：`C59` `C75` `C114` `C147` `C149`
> - **被硬守卫拒**：`C131`（写 `tasks.jsonl`，落点不在 `logs/`）· `C132`（`subprocess`）· `C146`（写 `args.out`）
> - **脚本非零退出 = 没跑**：`C152` `C153`（`evals/run.py` 缺参数 rc=2）⇒ 要真核必须**带参数跑一次评测**，本轮不做
> [文本2]
> 7 天**（⭐ 含 vol／oi ✗）✓
> ⭐ 缓存 ✗：⭐ `_fcup_rv_night_cache.json` ／ `_fcup_estfomc_cache.json` ／ `_fcup_rv_oos_cache.json` ／ `_fcup_spread_samples.jsonl` ✓
> ⭐ ⚠️ ⭐ **拿不到历史的** ✗：⭐ COMEX **分钟级**（⭐ 只有日线 ✗）⇒ ⭐ 故"⭐ 夜盘内漂移 ⭐"⛔ 测不了 ✓
> ```
> 
> ===== B049 =====
> [文本1]
> ## 规则
> - 保留：≥E3 且缺陷不命中/已校正；必须带范围限定。
> - 仪器混淆：命中缺陷且不可分离。
> - 撤回：硬错误/直接反证。
> - 未核：缺产物/需重训；不得当保留也不得当撤回。
> - 无 claim_id 的新结论不入账；全局断言禁止。
> [文本2]
> 复」是**训练目标集**，而「`net=17/203`」是**绿线主判**。
> 第四轮把这两者**拆开**了：目标集仍可 17（含 `tc32`），但**主判分子剔 `tc32` ⇒ 16/203**。
> 
> **⚠ 一条**未决**（⛔ 我判不了，须顾问裁）**：第四轮的 16/203 是**在「先做甲出 v2」这个前提下面**写的
> （同轮逐字：「先修 `tools_hint()` 出 v2 … 那时的绿线改为按 v2 基线重算」）。
> 而第五轮把甲**回滚**了 ⇒ **那个前提死了**。⇒「前提死掉之后，第四轮那条 16/203 还站不站」
> **没有明文**：它的**理由**（F3 = 本地与云端同因同向错的只有 `tc32`，按 F2 打折）**与甲无关**
> ⇒ 读法上应**存活**；但**该由顾问拍板，⛔ 不由我自理**（准则：判「不需要问」也要写明理由 —— 这里判不了）。
> ⇒ **已发第六轮**（`scripts/_ask_deepseek_mc4_round6_20261008.py`）⇒ **已答（Q1=(a) 站住），见 §5.13**。
> 
> ---
> 
> ===== B050 =====
> [文本1]
> dpoint.py` 改为按 `st_h20` 分类计数
>   （标签与谓词由**同一个变量**生成），并重跑刷新 `check_car_endpoint.json`。
>   ⭐ **实测 CSV 的 sha256 前后全等**（`8696f35e…`）⇒ **数据面零变化**，`git` 亦报该 CSV 未修改。
> [文本2]
> 上界只有 17 ⇒ 任何语义退化直接吃 `net`） |
> | Q3 | `stop_when` = 墙钟 **≤4h** ∪ 磁盘 **≤30GB** ∪ 训练样本 **≤1200** ∪ `epoch ≥ 2` ⇒ 达任一即停，**禁 `done_when`** |
> | Q4 | 合法源 = **生产 `tool_registry` 的公开 JSON Schema**；产出者 = 脚本（⛔ 不人工写"像 eval 的题"）；正例 + **单点破坏的修复对**（缺 required / 类型错 / enum 越界 / 多余键 / JSON 围栏 / 包裹错 / 层级错）；canonical hash（NFKC+lower+占位符化+键排序）与冻结 203 · 原 32 · 隐藏集**求交，命中即弃**；再 MinHash/Jaccard>0.9 弃；**⛔ target 不许读冻结集答键**；每条过 schema validator；17 标签分层 × 每标签 40–80，总数 ≤1200 |
> | Q5 | **(b) 允许一次预注册的配方修正后重跑**。「允许动」= LoRA 超参
> 
> ===== B051 =====
> [文本1]
> p_pipeline`(jieba) `sentiment`(规则) `policy_extractor`
> - **storage/**：`database`(engine) `models`(28 ORM) `repositories`(13 repos)
> - 顶层 fetcher：`money_flow`(东财主力) `margin_fetcher`(融券) `northbound_fetcher`/`northbound_deal`(北向, 24/8停披露) `fundamentals` `control` `futures`(基差) `macro` `overnight`(隔夜外盘) `shareholder`(质押) `unlock_fetcher`(解禁) `reduction_fetcher`(减持公告) `universe`(宇宙同步) `pipeline`(编排)
> [文本2]
> #### S1. 入场可买性用「全日 change_pct」判涨停，是未来函数
> - **位置**：`factor_backtester.py:862-863`（`_backtest_series` 入场 buyable）
> - **现象**：`entry_lag=1`（所有因子的默认路径）用 `entry_chg`（= 入场日 t+1 的**全日**涨跌幅，收盘才知）判「涨停买不进」。但模块在 `:447` 注释 + `:471` 已经算好了**开盘即知**的 `entry_gap = open/pre_close − 1`，却只在 `entry_lag=0` 分支用。注释自己写着「供入场侧可买性判断（避开全日 change_pct 未来函数）」，默认路径却没用它。
> - **双方向偏误**：
>   - (a) 乐观：开盘一字涨停、盘中开板、收盘非涨停 → `entry_chg < lim` 判「可买」，但开盘根本买不进。
>   - (b) 保守：开盘非涨停、盘中封板、收盘涨停 → 判「不可买」，实际开盘能买。
> - **修复**：`entry_lag=1` 分支改为 `buyable = en
> 
> ===== B052 =====
> [文本1]
> ⇒ 减掉重复）。
> 本表现在只把该面放进**半实测**一格，`服务装置半 = 收线` 降为**格内注**（见下「另有一个「半」不占面」），
> ⇒ 同一面只数一次 ⇒ **减号自然消失**，不是新少了一项。
> 
> ⚠ **这一行对旧版是 6 处订正，⛔ 不是 2 处**（2026-10-30）：`§复核㊶` 的标题自己写的是「**4 行改判半实测**」
> （结构 · 部署 · 语料构建 · 上下文/记忆），另 `推理/解码` 由 `㊵§二` 降档、㊶ 行 5 只是**计数**；
> 第 6 处 = `服务化/观测` 的观测半（依据见行 14：㊷ 的 `[COV] rc=3` 那件既**不在自动通路**、判的又是**别的面**）。
> **旧版 11 面的算式（11+1+1+2+1）因此整体作废**。
> ⚠ census 自己的同口径算式是 `㊶§五`「6 + 6 + 3 + 1 + 1 − 1 = 16」（把 `服务装置半` 单列为一条收线再减重复计数），
> 与上式的差别**只在分母怎么摆**，⛔ 不是两个不同的判决。
> [文本2]
> ## 14 分层 / 检验力 / 经济下限 / 前视披露（⚠ **写在看到任何结果之前**，2026-10-02）
> 
> ⚠ 起因 = **先查记忆库**（本仓准则）。记忆 `finagent-preregistry-layered-validation.md` 揭示本仓
> **自己已有一套预注册标准（V4.1）**：`tier` 必填、`high` 层需 `construct_data_check` + `oos_lock`
> + `power`、`economic_significance_floor` 冻结 **0.6%/年**，且登记进**哈希链登记簿**
> `docs/v3-preregistry.jsonl`（链头 `docs/v3-preregistry.chainhash`）。
> ⚠ 而本文档**至今是裸 markdown、无哈希、无 tier** ⇒ ⭐ **§13.4 那条「冻结」没有任何东西在强制它**
> （= [[work-style-requirement-in-doc-is-not-implemented]]：不在自动通路上的要求 = 不存在）。
> 
> ===== B053 =====
> [文本1]
> ### 14.8 ⚠ 我自己的两处错（都是当场量出来的，不是猜的）
> 
> 1. **`cell.get((yy,qq))` 漏了 `code`**：4 点查找表键是 `(code,yr,q)` 三元组，我在本脚本里写成
>    两元组 ⇒ **恒 None** ⇒ 显式实现恒 False（差 170,389 行 = 80%）。
>    ⚠ 这个实现我在 probe2 里**写对过**（`d.get((code,y,qq))`），抄进正式脚本时掉了参数。
>    ⇒ 判据：**同一个「独立实现」写两次，第二次必须与第一次逐字对拍**（本次正是靠 166,007 vs
>    166,008 这 **1 行**的差暴露出来的 —— 若两版都错到底，差会是 0 而非 1）。
> 2. **两半跨实现混比**：第一版 C 节把「显式实现的 `eps` 数（162,918）」减「脚本 D 列的 or carrier
>    （166,007）」⇒ 列口径差报成 **3,089**（真值 3,090）。修法 = 分解的**每一半都在同一实现内算**，
>    并加断言「两套实现算出的列口径差必须相同」。
> [文本2]
> ### 9. 量化 / 压缩
> - **现状**：训练用 nf4；**推理侧也是 nf4**（同一份 adapter 挂 4-bit 基座）。
> - **缺口**：**没有做过「量化损失」的独立测量** —— 我们的读数里模型精度与量化误差是混在一起的。
>   ⚠ **2026-10-29 订正（台账 §87.1）**：**这句不成立** —— A5「量化/压缩」行记着**已有读数**：
>   `probe_eval.json` N=32（bf16 28 vs nf4 25）· `full_eval_*` N=203（156 vs 149）·
>   单件 `full_eval_rest_20261009.json` 内 **`M_bf16` 167 vs `M_nf4` 145（同 corpus / 同 adapter / greedy / N=203）**。
>   真缺口是 A5 原文那句：**单 seed · 单量级 · 是否泛化未核**。
> - **下一步**：⛔ **不要重跑「96 题 bf16 vs nf4」** —— 那个对照在 N=203 上**已经做过**（见上），重跑 = 重造已有
> 
> ===== B054 =====
> [文本1]
> #### M2. 选股比例 `selection=0.10` 固定
> - **位置**：`factor_backtester.py:829` 参数；`factor_researcher.py:104` `_SEL_MAP`
> - **现象**：只测过 top/bottom 10%。遗漏清单项：top 5% / top 20% / 市值权 / 逆波动率权 未扫。
> - **影响**：单边负向过滤器（如 sector_rel_ret 做多胜者 −1.5%）的「排除宽度」取决于 selection，10% 之外的分位可能更干净。
> - **修复**：= #198 扫。
> [文本2]
> ompt 加入强制自检+self_check 字段，老师仍照抄 `weights_sum:100, dates_after_cutoff:0`（10 条 self_report_false）。⇒ 严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。
> - 负样本池：`_v2_teacher_negative.jsonl`（23 negative + 1 refusal + 3 cot_analysis）；版本化 `_v2_dataset_manifest.json`（rule_version clean_v2_20261215 + hash）。
> 
> ===== B055 =====
> [文本1]
> 前先量，⛔ 不猜** —— 把五个样本**喂给那道闸自己的检测函数**
> （复现：`python -X utf8 scripts/_probe_import_time_db_guard_fp.py`）：
> 
> | 喂进去的样本 | 判红 | 命中的写法 |
> |---|---|---|
> | 模块级 `c.execute("DELETE FROM t")`（**已知坏**，对照） | **是** | `DELETE` |
> | 只读连接 + `read_sql_query` | **否** | — |
> | pandas `df.rename(columns=...)` | **是** | `rename` |
> | pandas `df.drop(columns=...)` | **是** | `drop` |
> | pandas `df.drop_duplicates(...)`（对照） | 否 | —（属性名要**逐字相等**才命中） |
> [文本2]
> ：块状塌缩、超长全丢、答案-only 弱 |
> | B4 | 污染审计 | 训练 vs 冻结 | 13-gram/实体/时间 | 已有三查 |
> | B5 | 知识注入 | 插件/表/检索 | 确定性、可更新、带 source/date | 概念插件 152→168（一手） |
> | C1 | 底模/分词/架构 | 选型/分词/上下文 | 固定；不混测 | 已定（Qwen2.5-7B） |
> | C2 | 知识表示 | 表/图/文本 | 与金标一致 | 部分 |
> | D1 | 目标/损失 | CE/轨迹/过程 | 与评测构念一致 | 答案-only 47/300 vs 轨迹 201/300（一手） |
> | D2 | 优化器/调度/种子 | 超参/manifest | 可复现 | 已有 |
> | D3 | 配比/课程 | 数据配比/顺序 | 先量块状 | 未做（◐） |
> | D4 | 稳定性/显存 | OOM/波动 | 分块 CE；WDDM 实测 | 已有 |
> | D5 | 断点/复现 | ckpt/resume | sha 对得上才续 | 12-12 实测 195/675 续上（一手） |
> |
> 
> ===== B056 =====
> [文本1]
> ## 4. 引用优先（quote）+ 代码算子：calc 补齐
> 
> quote SFT（240 例×2 epoch，适配器 `_adapter_quote_v1`；只选 span + 选算子，⛔ 不让模型算）：
> 
> | 指标 | base | adapter v1 |
> |---|---|---|
> | span 精确 | 46.7% | **86.7%**（召回/精确 93.3%） |
> | op 正确 | 53.3% | 76.7% |
> | **final（代码算子）** | **33.3%** | **76.7%** |
> | calc final | 20% | **100%** |
> | 错上下文弃答 | 0% | **93.3%** |
> 
> 失败逐条归因：2 条 lookup = ROE 题把日频日期写进题面、证据期间是报告期（适配器**正确地**弃答；v2 已改「最新一期」）；
> 5 条 multi-hop = PB/PE 比值族没进 v1 训练（v2 已补）。
> [文本2]
> ⇒ 抗遗忘闸的判据改用下方已裁的**五把语料无关尺**：`type` / `id_family` / `pair` / `sub_axis` / `has_slot`
>   （「无槽题」= `has_slot=false`，**仍在这五把里**）。⛔ 照本行原文执行 = 用一个两臂成员不同的分组判退化。
>   ⚠ 前提未核：`pair` / `sub_axis` 是否真的语料无关（§86.3 末行）—— 核完才把这两把计入胜出阈值。 〔✅ **2026-10-29 21:22 已核（台账 §87.6）**：这两把**是**题自身的字段 —— `logs/holdout/tc1095_run_20261026/tasks.jsonl` **1095 行**，`pair` / `sub_axis` 各 **18 桶**（146 题为 `None`），⛔ 不是语料分组 ⇒ 与台账 `:606` 禁的「A 轴 / 行业槽 / exec_check 族」**不是同一个东西**。⇒ 剩下的问题**不再是「它们合不合法」，而是「胜出阈值按几把算」**：脚本的判据是**绝对数 2**（`win_lense

---

## 顾问答复

[
  {
    "pid": "B043",
    "usable": true,
    "query": "一次检索排障同时留下两类事实：本机用 curl 连 huggingface.co 时发生了什么，访问 arxiv.org 又得到什么响应；在另一份三轮裁决记录里，主分析样本量、双可评和非平局的低限被怎样确定，是否还要扩样？",
    "answer": "curl 访问 huggingface.co 返回 http=000，连接 443 端口超时 21.3 秒，据此判断 HF 在本机被墙；同一批对 arxiv.org 的请求返回 http=200。三轮裁决把主分析固定为 135 例 ITT，要求双可评至少 107/135、非平局至少 90，旧的≤15%口径被废弃且不再扩样。",
    "quote1": "`curl`（huggingface.co） | ⛔ `http=000`，连 443 超时 21.3s ⇒ **HF 在本机被墙** |\n| `curl`（arxiv.org/abs/2404.01549） | ✅ `http=200`",
    "quote2": "裁决：固定135 ITT主分析；双可评≥107/135、非平局≥90；精确符号检验（n=90 power .812，107 .847，108 .874，135 .931；n=27 MDE.15 power .218）；旧≤15%废弃；不扩样。"
  },
  {
    "pid": "B044",
    "usable": true,
    "query": "一次自动核验中，给损坏训练器做的自检应当出现哪种结果、实际又是什么结果；论文附录的行数订正里，32 与 27 多出的五条分别是什么、有没有因此删表行，整篇未被引用的读数变了吗？",
    "answer": "自检要求必须 RED，实际也为 RED，同时退出码为 0、自测 PASS。多出的五条是 C54、C68、C69、C107、C108，均已在正文拿到标签；没有删除任何表行。量具读数未变，仍为 45/1/6/0，未被引用仍为 27，属于改论文而非改表。",
    "quote1": "--selftest # rc=0 SELFTEST: PASS（喂损坏训练器 ⇒ 必须 RED，实测 RED）",
    "quote2": "多的 5 行 `C54 C68 C69 C107 C108` 已在正文拿到标签。\n   已加注说明 32 = 27 未引用 + 5 后来已引用，⛔ 未删任何行。\n   ⭐ 量具读数**未变**（`45/1/6/0` · 未被引用 **27**）⇒ 这是改论文，⛔ 不是改表。"
  },
  {
    "pid": "B045",
    "usable": true,
    "query": "公告数据里带公告语义的时间字段在库中长度是多少、是否逐行与公告日期一致，所谓原样入库说明它以上游什么形态出现；题面口径修订又要求补写哪三类信息，且哪句写进后让同族题准确率从 0.84 升到 1.00？",
    "answer": "该字段是 publish_time，库内 3,109/3,109 条长度均为 10，并与 ann_date 逐行相同；它以未归一形态入库，说明这就是上游本来的形态。修订要求把运算顺序、基数和月份折算写进题面；写明“每一步以上一步为基数”后，同族题准确率从 0.84 升到 1.00，k=2 到 8 全绿。",
    "quote1": "库内 3,109/3,109 长度 = 10 且与 `ann_date` 逐行相同；⚠ 该字段由 `announcements_apocdata.py:291` **原样入库（未归一）** ⇒ 是**上游本来的形态**",
    "quote2": "⇒ 修复：每题把**运算顺序、基数、月份折算**写进题面；`v4d` 里写明「每一步以上一步为基数」后，\n  同一族题的准确率从 0.84 升到 **1.00**（k=2→8 全绿）。"
  },
  {
    "pid": "B046",
    "usable": true,
    "query": "重复跑同一个日期与同步名时，会复用哪些标识、对已经完成的步骤还会不会再次派发；早先的 cninfo 探测为何仍无法判断上游公告时间究竟带不带时分？",
    "answer": "重新运行同一个 (date, sync) 会复用稳定的 message ids、decision id 和 PIT snapshot id，并且不会把已完成步骤再派发一次。早先的 cninfo 探针把 announcementTime 转成 %Y-%m-%d 时丢掉了时分，因此在本轮之前从未真正测出上游是否带时分。",
    "quote1": "re-running the same `(date, sync)` reuses stable message\nids, decision id and PIT snapshot id, and dispatches no completed step twice.",
    "quote2": "前几轮的 cninfo 探针把 `announcementTime` **转成 `%Y-%m-%d` 就丢掉了时分**（`logs/tmp/_r141_cninfo2.py` 的 `d(ms)`）⇒ **「上游带不带时分」在本轮之前从未被测过**。"
  },
  {
    "pid": "B047",
    "usable": true,
    "query": "一次窗口重采样若把 panel 下标写成 k=1 到 h，会把时间轴怎样移，正确应取哪个下标范围；改完后状态统计报出的 CSV 行数和未被引用数是多少，指针重同步的结果又如何？",
    "answer": "写成 panel[i+k]、k=1..h 会使时间轴整体右移一个月，因为 panel[i] 的 ys 已经是第 i+1 个月的收益；正确应取 k=0..h-1，各自使用自己的 ys 做复利。状态统计报出 CSV 行数 160、未被引用 0；指针重同步覆盖 21 个指针，全部锚文本在全文唯一。",
    "quote1": "我写成 ⭐ `panel[i+k], k=1..h` ✗ ⇒⭐⭐ ⭐ **时间轴整体右移一个月** ✗\n   ⇒ ⭐ 正解 ✗：⭐ 取 ⭐ **`panel[i+k], k=0..h-1`** ✗ 各自**自己的** `ys` ✗ ⇒ ⭐ 复利 ✓",
    "quote2": "section_status_20261031.py    CSV 行=160 · 未被引用=0\n_pointer_resync.py --check    21 指针 · 全部锚文本全文唯一"
  },
  {
    "pid": "B048",
    "usable": true,
    "query": "核验清单里哪两条脚本因评测入口缺少参数而未真正运行、退出码是多少，要真正核实需补做什么；另外，COMEX 的哪一级历史数据拿不到，因而使哪项现象无法检验？",
    "answer": "C152 和 C153 未真正运行，原因是 evals/run.py 缺参数、退出码为 2；要真核必须带参数跑一次评测，但本轮不做。COMEX 拿不到分钟级历史，只有日线，因此“夜盘内漂移”测不了。",
    "quote1": "**脚本非零退出 = 没跑**：`C152` `C153`（`evals/run.py` 缺参数 rc=2）⇒ 要真核必须**带参数跑一次评测**，本轮不做",
    "quote2": "⚠️ ⭐ **拿不到历史的** ✗：⭐ COMEX **分钟级**（⭐ 只有日线 ✗）⇒ ⭐ 故\"⭐ 夜盘内漂移 ⭐\"⛔ 测不了 ✓"
  },
  {
    "pid": "B049",
    "usable": true,
    "query": "按记录规则，缺产物或需要重训的项应归入哪种状态、能否当作保留或撤回，没有 claim_id 的新结论与全局断言又如何处理；另外，tc32 从主判分子剔除后得到的 16/203，在前提被回滚、第六轮答复后是否仍然成立？",
    "answer": "缺产物或需重训只能算“未核”，既不得当保留也不得当撤回；无 claim_id 的新结论不入账，全局断言禁止。16/203 在前提被回滚后由第六轮裁决为仍然站住；目标集仍可为 17 并含 tc32，而主判分子剔除了 tc32。",
    "quote1": "未核：缺产物/需重训；不得当保留也不得当撤回。\n- 无 claim_id 的新结论不入账；全局断言禁止。",
    "quote2": "⇒ **已发第六轮**（`scripts/_ask_deepseek_mc4_round6_20261008.py`）⇒ **已答（Q1=(a) 站住），见 §5.13**。"
  },
  {
    "pid": "B050",
    "usable": true,
    "query": "一次端点分类改造后，同一 CSV 的哈希与仓库状态说明了什么数据变化；训练停止规则又规定哪四类阈值任一触发就停，并禁止改用哪项条件？",
    "answer": "该 CSV 的 sha256 前后完全相同（8696f35e…），git 也报告它未修改，因此数据面零变化。训练在墙钟≤4h、磁盘≤30GB、训练样本≤1200 或 epoch≥2 任一满足时即停，并禁止使用 done_when。",
    "quote1": "⭐ **实测 CSV 的 sha256 前后全等**（`8696f35e…`）⇒ **数据面零变化**，`git` 亦报该 CSV 未修改。",
    "quote2": "`stop_when` = 墙钟 **≤4h** ∪ 磁盘 **≤30GB** ∪ 训练样本 **≤1200** ∪ `epoch ≥ 2` ⇒ 达任一即停，**禁 `done_when`**"
  },
  {
    "pid": "B051",
    "usable": true,
    "query": "这个量化系统顶层由哪些 fetcher 分别负责融券、北向和期货基差；其因子回测默认入场路径又用收盘才知的哪项全日涨跌来判断涨停买不进，本应改用哪项开盘即知指标？",
    "answer": "融券由 margin_fetcher 负责，北向由 northbound_fetcher/northbound_deal 负责（24/8 停披露），期货基差由 futures 负责。默认的 entry_lag=1 路径用 entry_chg——入场日 t+1 的全日涨跌幅、收盘才知——判断涨停买不进；本应改用已经算好的开盘即知指标 entry_gap = open/pre_close − 1，而它此前只在 entry_lag=0 分支使用。",
    "quote1": "`margin_fetcher`(融券) `northbound_fetcher`/`northbound_deal`(北向, 24/8停披露) `fundamentals` `control` `futures`(基差)",
    "quote2": "已经算好了**开盘即知**的 `entry_gap = open/pre_close − 1`，却只在 `entry_lag=0` 分支用。"
  },
  {
    "pid": "B052",
    "usable": true,
    "query": "一次面数复核把对旧版的改动定成几处而不是两处；按既有预注册标准，high 层还需满足哪些检查、经济下限冻结为多少并登记到哪里，而一份仍是裸 markdown 的冻结条款为何没有强制力？",
    "answer": "对旧版是 6 处订正，不是 2 处。既有预注册标准要求 tier，high 层还需 construct_data_check、oos_lock 和 power，经济下限冻结为 0.6%/年，并登记到 docs/v3-preregistry.jsonl 哈希链登记簿。当前文档仍是裸 markdown、无哈希、无 tier，所以该冻结条款不在自动通路上，没有任何东西强制它。",
    "quote1": "**这一行对旧版是 6 处订正，⛔ 不是 2 处**（2026-10-30）",
    "quote2": "⚠ 而本文档**至今是裸 markdown、无哈希、无 tier** ⇒ ⭐ **§13.4 那条「冻结」没有任何东西在强制它**"
  },
  {
    "pid": "B053",
    "usable": true,
    "query": "一次跨实现相减把列口径差报成多少、真值是多少，修复时怎样保证分解的两半可比；在已经有同语料、同适配器、贪心解码且样本数为 203 的量化对照后，真正尚未核清的是哪些方面，为什么不应重跑 96 题对照？",
    "answer": "跨实现混比把列口径差报成 3,089，真值是 3,090；修复要求分解的每一半都在同一实现内计算，并断言两套实现算出的列口径差必须相同。量化方面真正未核的是单 seed、单量级以及是否泛化；96 题对照不应重跑，因为 bf16 对 nf4 的对照已经在 N=203 上做过。",
    "quote1": "⇒ 列口径差报成 **3,089**（真值 3,090）。修法 = 分解的**每一半都在同一实现内算**",
    "quote2": "真缺口是 A5 原文那句：**单 seed · 单量级 · 是否泛化未核**。"
  },
  {
    "pid": "B054",
    "usable": true,
    "query": "策略扫描中选股比例被固定成多少，只测过哪两端而还有哪些分位或权重方案没扫；数据审核里老师批量照抄哪两个自报字段、出现多少条自报不实，使 i问财 fast 不能用作哪类训练数据？",
    "answer": "选股比例固定为 0.10，只测过 top/bottom 10%，遗漏了 top 5%、top 20%、市值权和逆波动率权。老师仍照抄 weights_sum:100、dates_after_cutoff:0，共出现 10 条 self_report_false；严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。",
    "quote1": "只测过 top/bottom 10%。遗漏清单项：top 5% / top 20% / 市值权 / 逆波动率权 未扫。",
    "quote2": "老师仍照抄 `weights_sum:100, dates_after_cutoff:0`（10 条 self_report_false）。⇒ 严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。"
  },
  {
    "pid": "B055",
    "usable": true,
    "query": "一次误报探测把 pandas 的改列名、删列和去重分别判红吗，命中为何要求属性名逐字一致；训练目标与损失这一检查中，答案-only 和轨迹方案在 300 题上各得到多少？",
    "answer": "df.rename(columns=...) 判红并命中 rename；df.drop(columns=...) 判红并命中 drop；df.drop_duplicates(...) 不判红，因为必须属性名逐字相等才命中。训练目标与损失检查中，答案-only 为 47/300，轨迹方案为 201/300。",
    "quote1": "| pandas `df.rename(columns=...)` | **是** | `rename` |\n| pandas `df.drop(columns=...)` | **是** | `drop` |\n| pandas `df.drop_duplicates(...)`（对照） | 否 | —（属性名要**逐字相等**才命中） |",
    "quote2": "| D1 | 目标/损失 | CE/轨迹/过程 | 与评测构念一致 | 答案-only 47/300 vs 轨迹 201/300（一手） |"
  },
  {
    "pid": "B056",
    "usable": true,
    "query": "引用式微调后，代码算子的 calc final 与错上下文弃答分别从多少提升到多少；抗遗忘判定改用哪五项题自身字段，并已核出 1095 题中 pair 和 sub_axis 各有多少桶、多少题为空？",
    "answer": "calc final 从 20% 升到 100%，错上下文弃答从 0% 升到 93.3%。抗遗忘判定改用 type、id_family、pair、sub_axis、has_slot 五项题自身字段（无槽题 has_slot=false 也在其中）；在 1095 行中，pair 和 sub_axis 各有 18 桶，146 题为 None。",
    "quote1": "| calc final | 20% | **100%** |\n| 错上下文弃答 | 0% | **93.3%** |",
    "quote2": "`logs/holdout/tc1095_run_20261026/tasks.jsonl` **1095 行**，`pair` / `sub_axis` 各 **18 桶**（146 题为 `None`），⛔ 不是语料分组"
  }
]
