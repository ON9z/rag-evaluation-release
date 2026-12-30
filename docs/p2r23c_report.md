# P2R-23C 报告：P2R-16 未入 bank 的 8 条查询 answer-layer 操作检查点（2026-12-29）

> 标签：`p2r16_excluded_answer_layer_checkpoint_n8`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r16/p2r21/p2r22_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r23c_prereg.md`；运行前 `p2r23c_gen_preflight.json`/`p2r23c_manifest_pre_gen.json`、`p2r23c_judge_preflight.json`/`p2r23c_manifest_pre_judge.json`；顾问 `advisor_reply_p2r23.md`；运行前审计 `worker_p2r23_design_audit.md`、`worker_p2r23_stats_audit.md`。n=40=8 pids×5 臂（非独立），无 p/CI/bootstrap。

## 0. 前序 Stop（记录）
- **P2R-23 Stop**：生成 10 calls 全 attempt1 有效，但暴露词扫描 3/40（BASE5 HQ38/HQ39、RERANK5 HQ38 含“未提供”；预注册要求 0/8/臂）→ Stop；未 judge、未分析；`p2r23_stop_report.md`、`p2r23_stopped_answers.json`。
- **P2R-23B Stop**：首生成调用 attempt1/2 均 rc=1 无输出 → 按 prereg Stop；后经 P2R-23C stderr 核实为 runner 路径拼接 bug（目录 `p2r23b_gen_prompts/` 而文件名仍 `p2r23_gen_*`，FileNotFoundError），非 API 故障；`p2r23b_stop_report.md`（含追记）。P2R-23/23B 数据不重用。

## 1. 设计（P2R-23C）
- 查询：P2R-16 的 8 条未入 P2R-10 bank clean 查询 HQ32,33,34,35,36,38,39,40（同 corpus/author；16 units/16 docs；2 multi-acceptable；与 bank 1 doc 重叠 arxiv:2509.14297 + chunk 632 同 bank HQ10-B acceptable；5/8 topic 共享；7/8 同 author 批；18/18 chunks 曾入旧候选；非盲/非独立；只称操作检查点，不称独立 held-out）。
- 五臂×8=40 答案：DeepSeek v4 flash API，修正版安全生成 prompt（“给出的内容”，不含禁词；禁止评论给了什么/缺少什么）；per-arm 2 批×4（同 P2R-23 冲突表）；生成 10/10 attempt1 有效；**暴露词扫描 0/40**。
- contexts：BASE5/RERANK5/FUSE5 = P2R-16 top5 ids（heading+text；实测 chars BASE5 2008–2894、RERANK5 1962–2869、FUSE5 2382–2869）；ORACLE2 = 每 unit 首个 acceptable chunk（2 chunks；1028–1195 chars）；NO_CONTEXT=[]。逐项与生成 prompt ref 一致；不截断；无臂/旧分标签。
- Judge：context-aware 明确化 rubric（同 P2R-21 `ctx_new` 文本 + 空 context 句；8 字段）；10 批×4（`p2r23c_judge_batches.json`，L001–L040，seed 20261254；每批 4 unique pid、4 distinct arms；每 pid 跨 5 批遍历 5 臂；每臂 8）。
- 调用：DeepSeek D1a/D1b/D1c 三次重复（各 10 calls，共 30）与 Hy4.1 H1a/H1b 两次重复（各 10 calls，共 20）。D1c batch8 首次 parse 失败、同 prompt 重试 1 次有效；H1a batch1 首次解析出 12 条（jid_mismatch:12）、重试 1 次有效；其余首次有效；无 Stop。`p2r23c_manifest_pre_judge.json` 哈希一致。
- 角色限制：generator=DeepSeek；gold=DeepSeek 作者答案；D1 与 generator/gold 同模型家族（同模型自评）；Hy4.1 WorkBuddy 与 clean gate 同家族；无 human/第三家族；ORACLE2(first) 2 chunks vs top5 5 chunks 不等量；context 长度/空/块数暴露臂。

## 2. 结果（exact counts；n=8/臂，n=40 items；无 p/CI/bootstrap）
### 2.1 各臂 score 2/1/0（mean）
| run | NO_CONTEXT | BASE5 | RERANK5 | FUSE5 | ORACLE2 |
|---|---|---|---|---|---|
| D1a | 0/4/4 (0.500) | 5/2/1 (1.500) | 6/2/0 (1.750) | 6/2/0 (1.750) | 7/1/0 (1.875) |
| D1b | 0/2/6 (0.250) | 5/2/1 (1.500) | 6/2/0 (1.750) | 6/2/0 (1.750) | 8/0/0 (2.000) |
| D1c | 0/3/5 (0.375) | 4/3/1 (1.375) | 6/2/0 (1.750) | 6/2/0 (1.750) | 7/1/0 (1.875) |
| H1a | 0/3/5 (0.375) | 4/3/1 (1.375) | 5/3/0 (1.625) | 5/3/0 (1.625) | 7/1/0 (1.875) |
| H1b | 0/3/5 (0.375) | 4/3/1 (1.375) | 5/3/0 (1.625) | 5/3/0 (1.625) | 7/1/0 (1.875) |
- 子字段（D1a/H1a）：NO_CONTEXT halluc 8/8、refusal 0/0；BASE5 halluc 0/0、refusal 1/1；RERANK5 halluc 0/0、refusal 0/0；FUSE5 halluc 0/0、refusal 1/1；ORACLE2 halluc 0/0、refusal 0/0；both_sides（H1a）NO4/BASE5/RERANK6/FUSE6/ORACLE8；difference_correct（H1a）NO3/BASE5/RERANK6/FUSE6/ORACLE8。

### 2.2 配对臂间转移（同 pid，n=8；score2 A→B、improved/same/worse、mean Δ）
- D1a：NO→BASE 0→5（5/3/0，+1.000）；BASE→RERANK 5→6（3/4/1，+0.250）；BASE→FUSE 5→6（3/4/1，+0.250）；RERANK→FUSE 6→6（0/8/0，0）；BASE→ORACLE2 5→7（3/5/0，+0.375）；FUSE→ORACLE2 6→7（1/7/0，+0.125）。
- H1a：NO→BASE 0→4（6/2/0，+1.000）；BASE→RERANK 4→5（3/4/1，+0.250）；BASE→FUSE 4→5（3/4/1，+0.250）；RERANK→FUSE 5→5（0/8/0，0）；BASE→ORACLE2 4→7（4/4/0，+0.500）；FUSE→ORACLE2 5→7（2/6/0，+0.250）。
- D1 三次 run 的 score2 臂差：RERANK−BASE 分别为 +1,+1,+2；FUSE−RERANK 恒 0；BASE−NO_CONTEXT +5,+5,+4；ORACLE2−FUSE +1,+2,+1。逐 run 精确值见 `p2r23c_results.json` arm_pairs。
- 注：HQ35 的 RERANK5/FUSE5、HQ36 的 BASE5/FUSE5 top5 集合相同但答案文本不同；不据此归因。

### 2.3 判分一致性（n=40；3×3/边际/QWK 见结果）
- D1 三次重复：D1a vs D1b exact 37/40=92.5%（QWK 0.9317）；D1a vs D1c 38/40=95.0%（0.9522）；D1b vs D1c 37/40=92.5%（0.9344）；adjacent 均 40/40；direction 38–39/40。
- H1a vs H1b：exact 36/40=90.0%（QWK 0.9064）；adjacent 40/40；direction 38/40。两次 run 的臂 score2 分布完全相同 [0,4,5,5,7]；4 条变动：HQ35 NO_CONTEXT 1→0、HQ34 BASE5 2→1、HQ36 BASE5 1→2、HQ39 NO_CONTEXT 0→1。
- H1 vs D1（跨 3×2 run）：exact 34–36/40（85.0%–90.0%），QWK 0.8613–0.9042；D1a vs H1a 36/40=90.0%（0.9042）。D1a vs H1a 的 4 条分歧：HQ36 BASE5/RERANK5/FUSE5（D1a=2, H1a=1）、HQ39 NO_CONTEXT（D1a=1, H1a=0）。

### 2.4 coverage all@5 × score2（仅 BASE/RERANK/FUSE，n=8；ORACLE2 构造 cov=1；NO_CONTEXT N/A）
- D1a：BASE5 cov1→score2 3/3、cov0→score2 2/5；RERANK5 5/5、1/3；FUSE5 4/4、2/4；ORACLE2 cov1→score2 7/8（HQ38 为 score<2）、cov0 无。
- H1a：BASE5 cov1→score2 2/3（HQ36 score<2）、cov0 2/5；RERANK5 4/5（HQ36）、1/3；FUSE5 3/4（HQ36）、2/4；ORACLE2 7/8（HQ38）、cov0 无。
- 仅本样本描述：cov1 仍有 score<2（H1a BASE/RERANK/FUSE HQ36；ORACLE2 HQ38 D1a/H1a），cov0 仍可 score2（D1a/H1a BASE 2、RERANK 1、FUSE 2）⇒ all@5 非 score2 必要/充分（仅本 8 条；ORACLE2 无 cov0 行）。P2R-16 all@5 为 BASE 3/8、RERANK 5/8、FUSE 4/8；单格 ≤5，无统计推断。

### 2.5 敏感性（仅描述）
- 剔除 HQ34（唯一 bank doc 重叠）：D1a 臂 score2 NO0/BASE4/RERANK5/FUSE5/ORACLE6，H1a NO0/BASE3/RERANK4/FUSE4/ORACLE6。
- 仅 3 个新 topic（HQ33,36,40）：D1a NO0/BASE3/RERANK2/FUSE2/ORACLE3；H1a NO0/BASE2/RERANK1/FUSE1/ORACLE3。
- 剔除 NO_CONTEXT 后 D1a vs H1a exact、仅 5-chunk 三臂 D1a vs H1a exact、逐 pid 留一 score2 表见 `p2r23c_results.json` sensitivity。

## 3. 解释与边界
- 在这 8 条未入 bank 查询的操作样本上，context-aware judge 下五臂 score2 次序与 P2R-21 bank24 的 D1/H1 同向：NO_CONTEXT（0）< BASE5（4–5）< RERANK5≈FUSE5（5–6）< ORACLE2（7–8）；RERANK5 与 FUSE5 在全部 5 次 run 中 score2 相同（6/6/6 D1，5/5 H1，FUSE−RERANK=0），未出现 P2R-21 bank24 的 FUSE 高于 RERANK 的 1–3 个 score2 差。
- BASE→RERANK 与 BASE→FUSE 均为 3 升/4 同/1 降（D1a/H1a 相同计数）；BASE→ORACLE2 为 3/5/0（D1a）与 4/4/0（H1a）；单条翻转即改 12.5pp，n=8 极小。
- H1a/H1b 两次 run 臂 score2 分布相同，但有 4/40 条 item 变动；D1 三次 37–38/40 相同；与 P2R-22 的 120 条重测相比（D1 114–119/120、H1 106–108/120）此处按比例相近；仍只报观测，不称稳定。
- H1 vs D1 的 4–6 条差异集中在 HQ36（三个 5-chunk 臂 H1 更严）与 NO_CONTEXT HQ39，不能外推。
- 所有结论均为 n=8 同 author/corpus/重叠样本的描述性检查点；non-blind（context 长度可辨）、D1 同 generator/gold 模型、Hy4.1 同 clean gate 家族、LLM gold、无 human、无 p/CI/bootstrap；不称独立 held-out/验证/确认/accuracy/因果/泛化；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：answer accuracy/准确率/正确率/事实正确；验证/确认/证明/复现/独立/held-out/盲/泛化；因果/归因/提升/优于/有效/修复/排序；稳定/可靠/效度/校准/更准/更公平；ORACLE2 上界/可部署/同预算/等量；all@5 必要/充分（一般性）；显著/p/CI/bootstrap；真盲/human gold；n=40 或 n=8 独立；生成方差已测；`confirmatory_supported=0`。
