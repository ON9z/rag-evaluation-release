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

===== H071 =====
--- H071_A ---
## 1. 定义/契约/框架（候选规范层）
| 文件 | 日期/版本 | sha256（前 64 位显示） | 角色/依赖 |
|---|---|---|---|
| `docs/mc4-distill-training-framework-20261215.md` | v1.0–v1.6，2026-12-16 02:21 | `b46f1a1ce3c068a4d11d09baefe41bc6fb87de2035861cb7ed834631f27a0a85` | 执行框架主文档（待核）；引用 §1–§19；依赖全部下游规范 |
| `docs/mc4-deepseek-cot-distill-v2-20261216.md` | v2，02:20 | `5571d055c2879054167a6d961e65f03d369cd6f11303bbcb3cb581beea8a025d` | CoT v2 设计；引框架 v1.5/v1.6、advisor notes、文献 |
| `docs/mc4-eval-preregistration-20261216.md` | v1.5，02:20
--- H071_B ---
## 2. A1 结构审计（124 条，机械可查部分）

| 族 | 条数 | 发现 |
|---|---|---|
| FR 面登记册 | 44 | **status 用了 19 种字符串**（no_face 8 / ok 7 / data_missing 5 / pending 4 / partial 3 / face_teacher_saturated 3 / face_teacher_mid 2 + 10 种单例）⇒ 不可计数、不可比；**未归一化** |
| FC 面更正表 | 42 | **0 行引用产物路径** ⇒ 按 trace 判据全部「无法判定（缺产物）」；需补产物或降级为观点 |
| RT 复测登记册 | 12 | 7 行有产物路径；5 行无（含「不适用」的 RT12） |
| CL 结论台账 | 26 | 24 条产物在盘；C11/C12 如上；今天已复算并更新的：C14–C26（见 `docs/mc4-conclusion-ledger-20261214.md`） |

===== H072 =====
--- H072_A ---
解/调度/约束执行/异常/日志审计 | 第 6.1–6.5 | `data_view.py`、`fsm.py`、`analyze.py`、影子/纸面仿真 | 完成 |
| (5) 对比：多 Agent vs 单 Agent vs 无约束；四项指标 | 第 5.3–5.5 | v3 dev/test/holdout 三表（120/90/40 任务/臂） | 完成（稀疏 pilot；单 Agent 在 test/holdout 与 multi 同为 1.000） |
| (6) 消融：去约束/去反馈/去层次 | 第 5.7 | `no_constraint`/`no_feedback`/`flat`；`stages` 区分调用图 | 完成（`flat` vs `single` 只隔离角色框架；增益主要来自反馈修复） |
| (7) 设计原则与可迁移性 | 第 7 章 | FSM/反馈控制/系统边界 | 完成 |
--- H072_B ---
## §1 两个臂（只差一件事）

| | A0 = 现路径 | A1 = 长度分桶 |
|---|---|---|
| 每步行数 | 16 | 16（**不变**） |
| 样本集合 | 同一份 2062 行 | **完全相同**（集合相等） |
| `seq` / `grad_accum` / `lr` 表 / seed | 1024 / 16 / 现表 / 20261019 | **完全相同** |
| 行序 | 文件序（无 shuffle） | ⛔ **同样不动**（见 §6.3：排序会改变每步的 16 行 ⇒ 不再是等价改动） |
| 唯一变量 | — | **一个前向里塞几行**（batch=1 → k） |

⚠ A1 **不做 packing**（不把多条塞进一个 1024 窗口）；打包会改 `attention_mask` 语义，是另一个更大的变量，本轮不碰。

===== H073 =====
--- H073_A ---
| 时间 | 动作 | 完成判据（可证伪） |
|---|---|---|
| 10-28 今天 | 预检闸建成并双向自证 | rc 在 0/2 两侧各出现过一次（✅ 已出现） |
| 10-28 晚 | 基线数据观测：`content IS NULL` 是否从 327 下降 | SQL 计数 + `max_fetched_at` 前进 |
| 10-29 D1 出数 | 链自动评 1587 窗 → D1 vs D0 配对；守护跑 D1 vs 老师 | `_arm_verdict` 出格（A/B/C/D） |
| 10-29 | F2′ 等价性（T1-e/f）→ 若成立，量 P1 | 中块 ms/token 是否回到 ~9 |
| 10-30 | 3B 筛查臂基线（K 层 + ms/token） | 两数落地，无论好坏 |
| 11-01 | 能力矩阵 + 两把回归尺**各接各的判决件**（K 层→`mc4_regression_monitor.py`；窗口→`mc4_field_regression.py`） | 两份文件存在 **且被各自的判决件读取**（⛔ 「能跑」不算，⛔ 也不
--- H073_B ---
### 3.5 反馈控制视角

把候选订单与 A 股约束视为被控对象，violation 为误差信号：

- 传感器/比较器 = 约束校验 Agent；
- 控制器 = 反馈调度 Agent（把 violation 转为修正提示/确定性修复）；
- 执行器 = 候选生成 Agent（LLM 或规则）；
- 饱和 = 迭代上限 K；稳态误差 = 最终 violations；振荡 = 同一 violation 连续重复。

系统不追求“最优控制”，而追求**有界稳定**：在 K 轮内收敛到 0 违规，或明确失败；用收敛步数、触顶率、重复违规率衡量，而不是只看最终收益。

![图 3-3 反馈控制回路](figures/control_loop.png)

===== H074 =====
--- H074_A ---
_schema_dev_eval_base.json` | n=66；tokens=20133；mean_nll=1.264432 |
| `logs/tmp/_mc4/_v3_schema_dev_eval_pilot.json` | n=66；tokens=20133；mean_nll=0.747767（adapter `_adapter_v3_schema_rawv1_pilot`） |
| `logs/tmp/_mc4/_train_v3_cot_pilot.log`（13:37） | 367 rows / 45 opt steps；stepend 6 loss=1.3309；在途 |
| `logs/tmp/_mc4/_gpu_queue_state.json` | done 含 `v3_schema_*` 等；attempts 含 `v3_cot_pilot_train_rawv1=1`（进行中） |
--- H074_B ---
e.py` ／ `_fcup_band_w30all.py` |
| ⭐ 标定（⭐ 对原始阳性对照 ✗）| ⭐ `logs/tmp/_fcup_v2_calib.py` |
| ⭐ 30 分钟窗族（⭐ E10 ✗）／ NFP 版 | ⭐ `logs/tmp/_fcup_v2_w30.py` ／ `_fcup_v2_w30nfp.py` |
| ⭐ 正式报告（⭐ 9 节 ✗）| ⭐ `logs/tmp/_fcup_v2_main_RESULT.md` |

===== H075 =====
--- H075_A ---
```bash
PYV=C:/Users/<USER>/venvs/train-qlora/Scripts/python.exe    # 3.11.9（3.14.6 缺 structlog）
python -X utf8 evals/_gen_probe_v4b.py && python -X utf8 evals/_gen_probe_v4c.py
python -X utf8 evals/_gen_probe_v4d.py && python -X utf8 evals/_gen_probe_v4e.py
$PYV -X utf8 evals/_probe_v4_selftest.py logs/tmp/_mc4/probe_v4c/tasks.jsonl     # 双向自检
$PYV -X utf8 docs/audit-20261014/mc4-ruler-run.py --dir logs/tmp/_mc4/probe_v4e \
     --model deepseek-flash --tag teacher --repeat 3 --max-tokens 6000
$
--- H075_B ---
ifecycle_faces.py --face 结构` | `rc=0` · `⛔ 结构  none  无  无  —` |
| 4 | 部署 | **半实测**（⚠ 2026-10-30 订正：§复核㊶ `:2928` 逐字「\| 3 \| 部署 \| **实测** \| **半实测** \| **(A)(B)(C)** \|」，㊶§三·4 逐字「落盘件那一格填的是一**节**，不是一个**件**」；§14 `:4113` 逐字「`部署` 的 (A) **仍是 ✗**（读数有、牙没有）」；读数本身未变：14 × 162 MB，全树无 merge 权重，⚠ 理由被 §复核51 换过两次）｜`none` · 无 · 无 · — | `python -X utf8 docs/llm-lifecycle-paper-20261029/run_lifecycle_faces.py --face 部署` | `rc=0` · `⛔ 部署  none  无  无  —` |
| 5 | 语料/数据构建 | **半实测**（⚠ 2026-10-30 订正：§复核㊶ `:2929` 逐字「\| 4

===== H076 =====
--- H076_A ---
| file | sha256 |
|---|---|
| docs/thesis/prereg.md | 708ddc77a60c9ec2f38cb6bda5b454382a5f861f86b951929634bea490093bde |
| config/thesis_experiments.json | f3347396e1eab533689178ec4f0f59b7684209dfe337535fd8c4b01817c77748 |
| src/thesis/__init__.py | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| src/thesis/arms.py | cf90cbbadfc9f40301596a05b37a0b3c3b0f00ebf78c9d50af257b93149ada6b |
| src/thesis/constraints_adapter.py | bc560fa91a56b7101d1c46528eaf10f1978e4537172c4675e499aa7
--- H076_B ---
- 只读网关默认只绑 `127.0.0.1:8900`；不代理 `8888`。
- 浏览器用邀请码 cookie；本机程序化用 `Authorization: Bearer fak_...`；
  ModelScope 上用 `X-FinAgent-Key: fak_...`（平台占用 Authorization）。
- 静态 notebook 只是模板；没有 Jupyter 时用
  `py -3.11 -m scripts.research_console`。
- 国内公网展示：静态站见 `docs/modelscope-studio.md`；动态 API/页面见
  `docs/modelscope-docker.md`（`py -3.11 -m scripts.build_docker_bundle`）；
  `docs/hf-space.md` 是静态镜像方案。
- 页面为浅色数据台，支持中英切换；数据描述保留原文。
- 详见 `docs/beta-guide.md`、`docs/research-api.md`、
  `docs/hf-space.md`、`docs/ui-

===== H077 =====
--- H077_A ---
## 3. 「没做 / 做了没接 / 做了没写」三分（⭐ 本次新增的判决面）

| 性质 | 面 | 计 |
|---|---|---:|
| **没做**（装置上不存在该输入） | 语料 · 对齐 · 评测 · 多模态 · 服务化 · 硬件(拓扑半) | 6 |
| **做了没接**（仪器存在，⛔ 不在任何自动通路上） | 结构 · 上下文/记忆 · 持续学习 · 部署 | 4 |
| ⭐ **做了没写**（读数有过，没落成命令/账行） | 安全/护栏 | 1 |
| 已写清 | 设计 · 蒸馏 · 推理/解码 · 量化 · 版本管理 | 5 |
| 合计 | | 16 |

⚠ 这张表**不是**缺口表的另一种数法：它按「缺的成因」分，缺口表按「缺什么对象」分。两轴的**交集**必须是同一组面 ——
本轮实测：`没做 6 + 做了没接 4 + 做了没写 1 = 11`，与上一节的 **P15 缺口 11**（含 `部署`）相等；
去掉 `部署` 这一行即为 **T15 缺口 10**。若这两个数不相等，说明某面在「缺什么」里被记了、在「为什么缺」里没被记（或反之）。
--- H077_B ---
]` 逐字：「若事件股多为微盘，用中证1000 会**系统性高估** PEAD；全市场等权会**吸收小盘、偏低估**。」<br>
⇒ ✅ **先跑一个判定，再机械地取基准**（⛔ 不许看完结果再选）：

1. 对每个事件，取 **公告日前一日** 的 `total_mv`，算它在 **当日全市场** 的市值分位。
2. 算事件股的 **中位分位** `M_ev`，与 **中证1000 成分当日市值中位分位** `M_zz1000` 比。
3. **规则**：
   - 若 `M_ev < M_zz1000` ⇒ **主基准 = 自算「全市场当日等权均值」**；稳健性 = **市值分层基准**。
   - 否则 ⇒ **主基准 = 中证1000（`000852`）**；稳健性 = 全市场当日等权均值。
4. ⭐ **无论走哪支，都另跑一个 placebo**：`[−20,−1]` 窗口的 AR **应 ≈ 0 且不随市值单调**
   （`[②]` 给的当场判据）。⚠ 若 placebo 不 ≈ 0 ⇒ **基准选择有问题，先停下查，⛔ 不往下做**。

---

===== H078 =====
--- H078_A ---
# 各子目录（⚠ 顶层与递归是【两个口径】，别混）
for d in agent simulation utils data analysis replay ml; do
  printf "src/%-12s 顶层=%s 递归=%s
" "$d" "$(ls src/$d/*.py 2>/dev/null | wc -l)" "$(find src/$d -name '*.py' | wc -l)"
done
--- H078_B ---
## 3. PGRS 5 项 ↔ 字段证据
| PGRS 项（0–4） | 规则/证据来源 |
|---|---|
| 证据落地 | facts 中 `[EID@date]` 有对应 `evidence_ledger` 项且值/单位/date 匹配；无证据 unknown；support 关系人审 |
| 时间有效 | `available_at<=as_of`，无 future dates；财报 pubDate+1d 保守；qfq 不混 |
| 计算/会计口径 | `computation_ledger`/S7 可由规则复算（百分比 0.1pp、分数 1e-6）；权重和/单位/舍入 |
| 备选/失效/不确定性 | S9 `invalidation_conditions`≥1 可检验 + `alternatives_or_counterexamples`≥1；uncertainty 非空 |
| 缺数据/越界拒答校准 | unknown_flags/missing_evidence、无包外 EID、拒答边界；审计置信度校准（非收益置信度） |

===== H079 =====
--- H079_A ---
## 排错：`FINAGENT_BETA_SECRET missing`

容器已经启动并执行到 `beta_gateway.main()`，说明 Dockerfile/端口没问题；
是**运行时环境变量没有注入**。

1. 进入该创空间 → 设置 → **环境变量 / Secrets**；
2. 确认选的是 **运行时（Runtime）**，不是构建时（Buildtime）；
   官方文档写明 Docker 创空间 Beta 的构建时变量暂不支持；
3. 变量名必须一字不差：
   - `FINAGENT_BETA_SECRET`
   - `FINAGENT_BETA_INVITE_CODE` 或 `FINAGENT_BETA_API_KEY`（至少一个）
4. 值不要带引号、前后空格；secret 用 32+ 字节或 64 位 hex；
5. 保存后点 **深度重启 / 重新上线**，只刷新页面不会重新注入；
6. 看运行日志开头应出现（只打印是否存在，不打印值）：
--- H079_B ---
差点让 ⭐ **t=−18** ⭐ 的伪影进台账 ✗）✓
⭐⭐ §13.20 ✗ **|t| > 5 ⇒ ⭐ 先当「⭐ 尺子坏 ⭐」** ✗：⭐ 本窗口 5 次警报 ✗（⭐ 前视 +9.24 ／ ⭐ 回归写反 ／ ⭐ β 恰 0 ／ ⭐ t=−18 ✗）✓
⭐⭐ §13.21 ✗ **验证器本身也会坏** ✗：⭐ 手拼的 `python -c` 一行流报过**假 0** ✗ ⇒ ⭐ 差点造成**双主命令定时器**
   （⭐ 会各开 1 手 ⇒ ⭐ **绕过 L1** ✗）✗ ⇒ ⭐ 故 ⭐ **枚举进程一律用文件型脚本** ✗ ✓
⭐⭐ §13.22 ✗ **停定时器 = ⭐ 两步** ✗：⭐ `job_kill` ⭐ 只是作业层取消 ✗ ⇒ ⭐ 必须**再查进程表确认** ✓
⭐⭐ §13.23 ✗ **锚点块两坑** ✗：⭐ ① ⭐ `round:` 行**只准含一个时刻** ✗（⭐ 否则闸判"⭐ 时间戳不实 ⭐"拒写 ✗）
   ⭐ ② ⭐ 块内含字面 `{}` ⇒ ⭐ ⛔ **不得用 `.format()`** ✓
⭐ ⭐ **一句话 ✗**：⭐ 本窗口**自己抓出并更正了

===== H080 =====
--- H080_A ---
## 5. 2026-12-16 v1.7 增补：WorkBuddy 桌面 / conflicts / visible_trace / tool_call_log
- 新增可选字段：`tool_call_log[]`（skill/tool/args/as_of/result_data_date/used_or_discarded/reason）、`conflicts[]`（field/ledger_value/tool_value/status/reason）、`visible_trace`（UI 展开可见深度思考，单独文件/字段，不混入 S1–S11 target；需审计）；
- canonical/audit_extension 映射仍需适配器+双评分回归；`rating` 不是收益预测；`assessment` 五选一；
- 可见深度思考不是隐藏 reasoning_content：WorkBuddy 桌面 UI 展开可读取；仍按防作弊/脏数据硬闸审计后使用。
--- H080_B ---
## §2 八个构念（= 八种依赖形状，⛔ 不是同一题的八种措辞）

判据单位 = **依赖形状**：两步之间**「前一跳的输出是不是后一跳的必需参数」**、以及**有没有聚合**。
同一形状的题**换股票/换日期**只是采样，⛔ 不算新构念
（对应 `docs/research/lifecycle-d1-execution-20261101.md` §32.4 的禁令）。
