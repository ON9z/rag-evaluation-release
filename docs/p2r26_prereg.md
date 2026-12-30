# P2R-26 预注册：冻结重复判分的规则聚合重分析（无新调用；post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r26.md`、`worker_p2r26_design_audit.md`、`worker_p2r26_stats_audit.md`。**无新模型/检索调用；仅读取冻结结果。** **`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 数据（冻结映射）
- 3-run 集（每项 score 0/1/2）：
  - **DS1**：P2R-22 D1（DeepSeek）`D1_r1,D1_r2,D1_r3`，120 项（24 pids×5 臂）。
  - **DS2**：P2R-22 H1（Hy4.1）`H1_r1,H1_r2,H1_r3`，120 项。
  - **DS3**：P2R-23C D1（DeepSeek）`D1a,D1b,D1c`，**40 项**（8 pids×5 臂；纠正审计提示中的 50）。
  - **DS5**：P2R-25 D1（DeepSeek）`D1a,D1b,D1c`，50 项（10 pids×5 臂）。
- 2-run 集（只成对，不聚合）：
  - **DS4**：P2R-23C H1 `H1a,H1b`，40 项；**DS6**：P2R-25 H1 `H1a,H1b`，50 项。
- 源文件：`p2r22_results.json`（item_scores）、`p2r23c_results.json`、`p2r25_results.json`；哈希在 preflight 记录；不改源。post-hoc（看到这些 run 后设计）；不挑选 run。

## 1. 规则与指标
- 对 3-run 集，逐项规则：`run1`、`run2`、`run3`、`median`（三值排序中项）、`majority`（值出现≥2；若三值全异 {0,1,2} 则 **NA**，不自动回退、不补 0；报全异项数与 pid/arm/jid 列表；预检断言全异数 DS1/DS2/DS3/DS5 = 0/1/0/0）。`median` 在全异时为 1。
- 2-run 集只报 `run1` vs `run2` 成对一致、逐臂计数与配对差；**不构造**中位/众数/平均。
- 一致性（聚合结果 vs 每个 run，以及各 run 间）：exact（a=b）、adjacent（|a−b|≤1）、direction（score=2 vs <2）、direction_ge1（≥1 vs 0）、3×3 矩阵、marginals；QWK 二次（w=(i−j)²/4）、线性（|i−j|/2）、无权 kappa；分母期望为 0 或单类时记 NA（不补 0），报有效 N。
- 改变项数：聚合（median/majority 各自，NA 项不计入分母并报）与 run1 的 exact 不同项数（并报与 run2/run3 的不同项数）。
- 逐臂：每规则（每 run、median、majority；NA 不补 0）score 0/1/2 计数与百分比（分母=该臂完整项数；NA 另报）、mean（对非 NA 项；报 n）、score2 计数；仅 3-run 集算 median/majority。
- 配对臂间差（6 对：NO_CONTEXT→BASE5、BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2）：同 pid 两臂均非 NA 的完整对（报 n；NA 导致的排除报数）；score2 差（B−A）与 improved/same/worse（按 B vs A 的 score 比较）；全部规则各报。
- 不报 p/CI/bootstrap；不择优；不跨数据集合并/pool；不把 2-run 当 3-run；不改分母/源数据。

## 2. Stop / 措辞
- Stop（执行）：源哈希/项数/值域/run 映射不符；全异数不符（预期 0/1/0/0）；prompt/规则/分母事后改动；任何新模型调用。
- 主张 Stop：若把聚合称“更优/更准/可靠/稳定/真值/确认”，停止该措辞；若 QWK 与 exact 反向，撤回一致/稳定类措辞。
- 不能写：accuracy/准确率/正确率/真值；可靠/稳定/有效/效度/校准/更准/更公平；验证/确认/证明/复现/独立/泛化；因果/机制/趋势/提升/优于/胜出/最优；显著/p/CI/bootstrap；cross-DS 合并/代表；2-run 聚合推断；`confirmatory_supported=0`。
