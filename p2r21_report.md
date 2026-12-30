# P2R-21 报告：context-aware rubric 重评 P2R-17C 五臂（2026-12-28/29）

> 标签：`context_aware_answer_layer_arm_reevaluation`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r20_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r21_prereg.md`；运行前 `p2r21_preflight.json`/`p2r21_manifest_pre.json`；顾问 `advisor_reply_p2r21.md`；运行前审计 `worker_p2r21_design_audit.md`、`worker_p2r21_stats_audit.md`。n=120（24 pids×5 臂，非独立观测），无 p/CI/bootstrap。

## 1. 设计
- 复评对象：P2R-17C 五臂（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）×24=120 冻结答案；复用 P2R-17C 10×12 平衡不完全批/JID J001–J120（每批 12 unique pid、每臂 2–3、每 pid 跨 5 批遍历 5 臂）。
- context：各臂生成时真实 passages（120/120 与 `p2r17c_gen_prompts/` ref 一致）：NO_CONTEXT=[]（未提供 context）；BASE5 5 chunks/1560–2889 chars；RERANK5 5 chunks/1769–2936；FUSE5 5 chunks/2025–2930；ORACLE2 2 chunks/1104–1190。不截断、不改序、无臂/旧分标签；context 长度/空/块数暴露臂（非真盲）。
- 条件：
  - **H0**：P2R-17C Hy4.1 reference-only + 旧 rubric（冻结）；**H1**：Hy4.1 context+明确化 rubric（10 calls）。
  - **D0**：DeepSeek reference-only + 旧 rubric（10 calls）；**D2**：DeepSeek context+旧 rubric 字面（10 calls）；**D1**：DeepSeek context+明确化 rubric（10 calls，与 H1 同 prompt）。
- 明确化 rubric 同 P2R-20 C3，并加空 context 句（“若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断”）；gold–context 冲突不记 hallucination、score 以核心结论与 gold 等价为主并 reason 注明；8 字段 schema 同前。
- 批大小说明：10×12 context-aware prompt JSON 实测 23.4–27.3k chars（与 P2R-20 H3 已跑通的 ~30k 同量级），保留原 10×12 以免 H0/H1 批组成混杂；advisor 建议的 20×6 未采用（理由记录）。
- 执行：DeepSeek D0/D2/D1 各 10 calls（共 30）+ Hy4.1 H1 10 calls；**全部首次有效（attempt1 valid，retries=0）**；120 unique jids/条件；8 字段/model 头/页脚校验；protected hashes 一致。

## 2. 结果（exact counts，n=120；每臂 n=24）
### 2.1 各臂 score 分布（score 2/1/0；mean）
| 条件 | NO_CONTEXT | BASE5 | RERANK5 | FUSE5 | ORACLE2 |
|---|---|---|---|---|---|
| H0 旧 Hy4.1 ref-only | 1/10/13 (0.500) | 9/15/0 (1.375) | 13/11/0 (1.542) | 15/8/1 (1.583) | 19/4/1 (1.750) |
| H1 Hy4.1 context-aware | 0/11/13 (0.458) | 13/11/0 (1.542) | 16/8/0 (1.667) | 18/5/1 (1.708) | 21/3/0 (1.875) |
| D0 DeepSeek ref-only | 5/6/13 (0.667) | 7/9/8 (0.958) | 12/7/5 (1.292) | 14/6/4 (1.417) | 20/1/3 (1.708) |
| D2 DeepSeek context+旧 rubric | 4/5/15 (0.542) | 15/9/0 (1.625) | 18/6/0 (1.750) | 18/6/0 (1.750) | 22/1/1 (1.875) |
| D1 DeepSeek context+明确化 | 3/10/11 (0.667) | 14/10/0 (1.583) | 17/7/0 (1.708) | 18/6/0 (1.750) | 20/3/1 (1.792) |

### 2.2 同 judge 内条件迁移（120 items；升/同/降，mean Δ）
- **H0→H1**：15 升 / 101 同 / 4 降，mean +0.100；按臂升/同/降：NO_CONTEXT 2/19/3（mean −0.042）、BASE5 4/20/0（+0.167）、RERANK5 4/19/1（+0.125）、FUSE5 3/21/0（+0.125）、ORACLE2 2/22/0（+0.125）。矩阵 `0→1:2,0→2:1,1→0:2,1→1:34,1→2:12,2→1:2,2→2:55`。
- **D0→D2**（context 可见，旧 rubric）：26 升 / 92 同 / 2 降，mean +0.300；按臂：NO_CONTEXT 0/22/2（−0.125）、BASE5 10/14/0（+0.667）、RERANK5 7/17/0（+0.458）、FUSE5 7/17/0（+0.333）、ORACLE2 2/22/0（+0.167）。
- **D2→D1**（rubric 明确化，context 已给）：4 升 / 111 同 / 5 降，mean −0.008；**D2 vs D1 111/120 score 相同**；按臂：NO_CONTEXT 4/19/1（+0.125）、BASE5 0/23/1（−0.042）、RERANK5 0/23/1（−0.042）、FUSE5 0/24/0（0）、ORACLE2 0/22/2（−0.083）。
- **D0→D1**（joint）：26 升 / 91 同 / 3 降，mean +0.292；按臂：NO_CONTEXT 2/20/2（0）、BASE5 9/15/0（+0.625）、RERANK5 6/18/0（+0.417）、FUSE5 7/17/0（+0.333）、ORACLE2 2/21/1（+0.083）。

### 2.3 配对臂间转移（同 pid，n=24；score2 A→B、improved/same/worse、mean Δ）
- H1：NO→BASE 0→13（20/4/0，+1.083）；BASE→RERANK 13→16（4/19/1，+0.125；升 HQ06/09/10/14，降 HQ24）；BASE→FUSE 13→18（5/18/1，+0.167；降 HQ15）；RERANK→FUSE 16→18（2/21/1，+0.042）；BASE→ORACLE2 13→21（10/12/2，+0.333）；FUSE→ORACLE2 18→21（6/15/3，+0.167）。
- D1：NO→BASE 3→14（17/7/0，+0.917）；BASE→RERANK 14→17（4/19/1，+0.125；降 HQ07）；BASE→FUSE 14→18（5/18/1，+0.167；降 HQ07）；RERANK→FUSE 17→18（1/23/0，+0.042）；BASE→ORACLE2 14→20（10/10/4，+0.208）；FUSE→ORACLE2 18→20（6/14/4，+0.042）。
- H0 参考：NO→BASE 1→9（18/6/0，+0.875）；BASE→RERANK 9→13（6/16/2，+0.167）；BASE→FUSE 9→15（8/13/3，+0.208）；RERANK→FUSE 13→15（4/17/3，+0.042）；BASE→ORACLE2 9→19（12/10/2，+0.375）；FUSE→ORACLE2 15→19（7/13/4，+0.167）。

### 2.4 两 judge 一致性（exact counts）
- **H1_vs_D1**：exact **109/120 = 90.83%**；adjacent 119/120 = 99.17%；direction（2 vs <2）112/120 = 93.33%；direction ≥1 116/120 = 96.67%。
- 3×3（H1 行→D1 列）：`0→0:11, 0→1:3, 1→1:32, 1→2:6, 2→0:1, 2→1:1, 2→2:66`；marginals H1 14/38/68 vs D1 12/36/72；QWK 二次 **0.8750**（线性 0.8529、无权 0.8343）。
- **H0_vs_D0**（同 120 items，reference-only）：exact 91/120 = 75.83%；adjacent 93.33%；direction 84.17%；QWK 0.6357；marginals H0 15/48/57 vs D0 33/29/58。
- 其他：H0_vs_H1 exact 101/120=84.17%、QWK 0.8107；D2_vs_D1 exact 111/120=92.5%、QWK 0.9224。
- H1 vs D1 的 11 条分歧：HQ01 NO_CONTEXT（1 vs 2）、HQ07 BASE5（1 vs 2）、HQ14 ORACLE2（1 vs 2）、HQ13 ORACLE2（2 vs 1）、HQ02 NO_CONTEXT（0 vs 1）、HQ18 NO_CONTEXT（1 vs 2）、HQ24 NO_CONTEXT（0 vs 1）、HQ17 NO_CONTEXT（1 vs 2）、HQ15 FUSE5（0 vs 1）、HQ20 ORACLE2（2 vs 0，gold–context 冲突：H1 认 context 支持细节、D1 按 gold 判矛盾）、HQ24 RERANK5（1 vs 2）。
- D2 vs D1 的 9 条变动：J006 HQ04 ORACLE2 2→1、J113 HQ13 ORACLE2 2→1、J108 HQ11 RERANK5 2→1、J060 HQ22 BASE5 2→1（均漏 gold 关键点）；J007 HQ11 NO_CONTEXT 0→1、J004 HQ02 NO_CONTEXT 0→1、J074 HQ15 NO_CONTEXT 0→1、J045 HQ25 NO_CONTEXT 0→1、J055 HQ21 NO_CONTEXT 2→1（NO_CONTEXT 空 context 句下变严/变化）。

### 2.5 coverage all@5 × score2（仅 context 四臂；n=24/臂）
- H1：BASE5 cov1→score2 6/6、cov0→score2 7/18（cov0 非2 11）；RERANK5 11/11、5/13（8）；FUSE5 10/10、8/14（6）；ORACLE2 cov1→score2 21/24、cov1→score<2 3（cov0 无）。
- D1：BASE5 6/6、8/18（10）；RERANK5 11/11、6/13（7）；FUSE5 10/10、8/14（6）；ORACLE2 20/24、score<2 4。
- H0 旧值：BASE5 5/6、4/18；RERANK5 9/11、4/13；FUSE5 8/10、7/14；ORACLE2 19/24、score<2 5。
- 仅本样本描述：cov1 仍可 score<2（H1 ORACLE2 3/24；D1 ORACLE2 4/24；BASE/RERANK/FUSE 在 H1/D1 下 cov1 均为 0 条 score<2）；cov0 仍可 score2（H1 BASE 7、RERANK 5、FUSE 8；D1 BASE 8、RERANK 6、FUSE 8）⇒ all@5 非 score2 的充分条件、也非必要条件（仅本样本；ORACLE2 无 cov0 行，需靠其他臂）。
- 敏感性：H1_vs_D1 exact excl_NO_CONTEXT 90/96=93.75%；excl_ORACLE2 88/96=91.67%；only 5-chunk BASE/RERANK/FUSE 69/72=95.83%；only ORACLE2 21/24=87.5%；D2_vs_D1 相同数相应 92/89/70/22（见 `p2r21_results.json`）。

## 3. 解释与边界
- 与 context-aware judge 提高两家族一致性的描述一致：同 120 items，H1_vs_D1 exact 109/120、QWK 0.875，reference-only H0_vs_D0 为 91/120、QWK 0.636（仅数值并列，不作统计检验）。
- 旧 reference-only 条件下 DeepSeek 给非 oracle 臂大量 0（D0：BASE5 8 个 0、RERANK5 5、FUSE5 4）；给 context 后（D2）这些臂 0 降为 0、score2 上调（BASE 7→15、RERANK 12→18、FUSE 14→18），H1 相对 H0 也上调（BASE 9→13、RERANK 13→16、FUSE 15→18、ORACLE 19→21）。NO_CONTEXT 不随 context 获得上调（H1 0/11/13 mean 0.458 vs H0 0.500；D1 3/10/11 mean 0.667 vs D0 0.667）。
- 但 D2→D1 有 4 升/5 降、D0→D2 有 2 降（均在 NO_CONTEXT 臂）⇒ 并非“给 context 后只升不降”；rubric 明确化在本 120 items 上 111/120 相同、9 条变动（集中 NO_CONTEXT 与 ORACLE2/RERANK/BASE 漏关键点）。P2R-20 的 C2=C3 48/48 不在此复现为 120/120，说明“rubric 措辞完全无效”不成立，只能说效应小且在空 context 臂更明显。
- 两 judge 在 H1/D1 下仍保留 11 条分歧（含 gold–context 冲突 HQ20 ORACLE2：H1=2/D1=0），且各有 1–4 条 cov1 score<2；ORACLE2 在 H1 21/24 score2、D1 20/24，不是 24/24。
- 任何臂间差异均为同 judge、同 24 题的配对计数；各臂答案与 context 不同（空/2/5 块、长度 0–2936 chars），不能把差异归因于检索质量或上下文长度；无重测（同 prompt 抖动参照 P2R-20 C1 17/48）；DeepSeek 与 generator/bank author 同模型、Hy4.1 与 bank clean gate 同家族、gold 为 LLM 作者答案、非 human、n=120 非独立、无 p/CI/bootstrap；不称 answer accuracy/因果/修复/更准/更公平/确认/泛化；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：answer accuracy、准确率、事实正确；因果、确认性、独立验证、复现、证明；原判错、假幻觉已消除、judge 偏见消除；RERANK/FUSE 提升质量、ORACLE2 可部署、等预算、上界、等量；all@5 必要/充分（一般性）；长度因果；一致=正确/校准；显著/p/CI/bootstrap；泛化/代表性；真盲/human gold；n=120 独立。
