# P2R-26 报告：冻结重复判分的规则聚合重分析（无新调用；post-hoc；2026-12-30）

> 标签：`frozen_judge_repeat_aggregation_reanalysis`；`exploratory_only`；`post_hoc=true`；`confirmatory_supported=0`。
> 预注册 `p2r26_prereg.md`；预检 `p2r26_preflight.json`；顾问 `advisor_reply_p2r26.md`；运行前审计 `worker_p2r26_design_audit.md`、`worker_p2r26_stats_audit.md`。无新模型/检索调用；仅读冻结结果。

## 1. 数据与规则
- 3-run 集：DS1=P2R-22 D1（DeepSeek）3×120 项；DS2=P2R-22 H1（Hy4.1）3×120；DS3=P2R-23C D1 3×**40**（8 pids×5 臂；纠正审计提示中的 50）；DS5=P2R-25 D1 3×50（10 pids×5 臂）。
- 2-run 集（只成对，不聚合）：DS4=P2R-23C H1 2×40；DS6=P2R-25 H1 2×50。
- 规则（3-run）：run1/run2/run3、median-of-3（三值排序中项）、majority-of-3（值出现≥2；若三值全异 {0,1,2} 则 NA，不自动回退、不补 0）。全异项：DS1 0、DS2 **1**（J001 / HQ20 / ORACLE2，值 [2,0,1]；median=1、majority=NA）、DS3 0、DS5 0；预检断言一致。
- 指标：聚合 vs 各 run 的 exact/adjacent/direction(2 vs <2)/direction_ge1、3×3 矩阵、marginals、QWK 二次/线性/无权（den=0 记 NA）；相对 run1 改变项数；逐臂 score 0/1/2 计数/百分比/mean（NA 不计入分母并单列）；配对臂间差（NO→BASE、BASE→RERANK、BASE→FUSE、RERANK→FUSE、BASE→ORACLE2、FUSE→ORACLE2；完整同 pid 对，报 n 与 NA 排除数）。无 p/CI/bootstrap。

## 2. 结果
### 2.1 各规则逐臂 score2 计数（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）
| 数据集 | run1 | run2 | run3 | median | majority |
|---|---|---|---|---|---|
| DS1 (120) | 3/14/17/18/20 | 3/14/17/18/22 | 3/14/18/18/22 | 3/14/17/18/22 | 3/14/17/18/22 |
| DS2 (120) | 0/13/16/18/21 | 3/15/15/16/21 | 1/12/14/17/21 | 1/14/16/17/21 | 1/14/16/17/21 (NA1) |
| DS3 (40) | 0/5/6/6/7 | 0/5/6/6/8 | 0/4/6/6/7 | 0/5/6/6/7 | 0/5/6/6/7 |
| DS5 (50) | 0/2/7/9/8 | 1/2/7/9/8 | 1/2/7/9/8 | 1/2/7/9/8 | 1/2/7/9/8 |
| DS4 (40, 2-run) | 0/4/5/5/7 | 0/4/5/5/7 | — | — | — |
| DS6 (50, 2-run) | 1/2/5/7/8 | 0/2/6/7/7 | — | — | — |

### 2.2 相对 run1 的改变项数与聚合 vs run 一致性（n=参与计算项）
- DS1：run2 改 5、run3 改 6、median 改 5、majority 改 5；median vs run1 exact 115/120=95.83%（QWK 0.9545）、vs run2 120/120（1.0）、vs run3 119/120（0.9911）；run 间 115/114/119（95.83/95.00/99.17%，QWK .9545/.9455/.9911）。
- DS2：run2 改 14、run3 改 12、median 改 7、majority 改 6（NA1）；median vs run1 113/120=94.17%（QWK .9394）、vs run2 112/120（.932）、vs run3 115/120（.9573）；majority 对 valid 119：vs run1 113/119=94.96%（.9478）、vs run2 112/119（.9393）、vs run3 114/119（.9572）；run 间 106/108/107（88.33/90.00/89.17%，QWK .8553/.8974/.8909）。
- DS3：run2 改 3、run3 改 2、median 改 1、majority 改 1；median vs run1 39/40=97.5%（QWK .9761）、vs run2 38/40（.9563）、vs run3 39/40（.9771）；run 间 37/38/37（92.5/95.0/92.5%，QWK .9317/.9522/.9344）。
- DS5：run2 改 1、run3 改 3、median 改 1、majority 改 1；median vs run1 49/50=98.0%（QWK .9807）、vs run2 50/50（1.0）、vs run3 48/50（.9615）；run 间 49/47/48（98.0/94.0/96.0%，QWK .9807/.9421/.9615）。
- DS4（2-run）：exact 36/40=90.0%（QWK .9064；marginals 均 6/13/21）；改 4 项。
- DS6（2-run）：exact 41/50=82.0%（QWK .8289）；改 9 项。

### 2.3 median vs majority
- 四个 3-run 集的逐臂 score2 计数 median 与 majority 完全相同（DS2 majority 有 1 个 NA 项；DS2 median vs majority 在 119 个有效项上 exact 119/119）；差异仅在全异项如何定义（median=1 vs majority=NA）。所有非全异三元组两规则相同。

### 2.4 配对臂间差（median 规则；score2 B−A / improved-same-worse / n）
- DS1：NO→BASE +11（18/6/0）；BASE→RERANK +3（4/19/1）；BASE→FUSE +4（5/18/1）；RERANK→FUSE +1（1/23/0）；BASE→ORACLE2 +8（10/12/2）；FUSE→ORACLE2 +4（6/16/2）。（majority 同）
- DS2：NO→BASE +13（20/4/0）；BASE→RERANK +2（4/18/2）；BASE→FUSE +3（5/16/3）；RERANK→FUSE +1（2/20/2）；BASE→ORACLE2 +7（9/13/2，n=24）；FUSE→ORACLE2 +4（6/16/2，n=24）。majority 的 ORACLE 两对 n=23（排除 HQ20 ORACLE2 NA），BASE→ORACLE2 +8（9/13/1），FUSE→ORACLE2 +4（6/15/2）。
- DS3：NO→BASE +5（6/2/0）；BASE→RERANK +1（3/4/1）；BASE→FUSE +1（3/4/1）；RERANK→FUSE 0（0/8/0）；BASE→ORACLE2 +2（3/5/0）；FUSE→ORACLE2 +1（1/7/0）。（majority 同）
- DS5：NO→BASE +1（5/4/1）；BASE→RERANK +5（5/4/1）；BASE→FUSE +7（7/2/1）；RERANK→FUSE +2（2/8/0）；BASE→ORACLE2 +6（6/4/0）；FUSE→ORACLE2 −1（1/7/2）。（majority 同）
- 2-run 集：DS4 两 run 臂计数相同（0/4/5/5/7）；DS6 run1 vs run2：RERANK 5→6、ORACLE 8→7、NO 1→0，其余同。

## 3. 解释与边界
- 规则聚合（median 或 majority）在同一 judge 的三次重复上通常把逐项变动压到接近三次中的多数位置：D1 的 median 相对 run1 改变 5（DS1）/1（DS3）/1（DS5）项，H1 改变 7（DS2）项；D1 median 与 run1 的 exact 为 95.83%/97.5%/98.0%，与 run2/run3 也在 94–100%。H1 的 run 间一致较低（DS2 exact 106–108/120、QWK .855–.897），median/majority 相对单 run 改 6–7 项，但臂 score2 计数在 DS2 变为 1/14/16/17/21（介于三 run 之间）。
- median 与 majority 在三值非全异时等价；仅全异项（DS2 J001 HQ20 ORACLE2 [2,0,1]）不同：median=1、majority=NA；若采用 majority 需接受该项在配对中排除（ORACLE 两对 n=23）。
- 聚合不改变各数据集内的臂方向（如 DS1 BASE→ORACLE +8、DS5 FUSE→ORACLE −1、DS3 RERANK→FUSE 0）；但它是 post-hoc 规则重分析，n 小（DS3/DS4=8 pids，DS5/DS6=10 pids），不能把聚合称“更正确/更可靠/最优”，也不能跨数据集合并或把 2-run 当 3-run。
- 无新调用；post-hoc；无 p/CI/bootstrap；item=pid×arm 非独立；仅描述性 exact counts；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：accuracy/准确率/正确率/真值；可靠/稳定/有效/效度/校准/更准/更公平；验证/确认/证明/复现/独立/泛化；因果/机制/趋势/提升/优于/胜出/最优；显著/p/CI/bootstrap；跨数据集合并/代表；2-run 聚合推断；`confirmatory_supported=0`。
