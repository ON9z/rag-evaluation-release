# P2R-25 报告：P2R-24 新 doc bank 的 answer-layer 操作检查点（2026-12-30）

> 标签：`p2r24_newdoc_answer_layer_checkpoint_n10`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r24/p2r21/p2r23c_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r25_prereg.md`；各阶段 preflight/manifest_pre 先行；顾问 `advisor_reply_p2r25.md`；运行前审计 `worker_p2r25_design_audit.md`、`worker_p2r25_stats_audit.md`。n=50=10 pid×5 臂（非独立），无 p/CI/bootstrap。

## 0. 背景与事故披露
- P2R-24 新 bank 10 条 clean 查询（32 新 docs 未入旧 bank/pairs40；Hy4.1 作者 gold/quote；DeepSeek clean audit PASS/译 EN；检索 all@5 BASE 1/RERANK 3/FUSE 4）。
- **归档事故**：P2R-25 runner 由 P2R-23C 脚本替换前缀生成时未替换 run-log 文件名，覆盖了 `p2r23c_{deepseek_run_log_D1a/D1b/D1c,hy41_run_log}.json`；已将现文件改名为 `p2r25_*`；P2R-23C 的 reply/answers/results/selfcheck/report 未改动，但其 4 个 run log 原字节不可恢复、`p2r23c_manifest.json` 对应 sha 现不匹配；事故记录 `p2r23c_run_log_corruption_incident.md`。P2R-23C 结论不重算；P2R-25 使用自己的 run log。
- 生成 runner 最终化时硬编码计数断言出现 AssertionError（旧脚本）；11 个生成 reply 全部首次解析通过，`finalize_p2r25_gen.py` 由 reply 重建 50 答案并校验 10/10/臂；暴露词扫描 0/40（banned 表含 arm/ORACLE/gold/rubric/score/judge/acceptable/正确答案 等）；无数据缺失。

## 1. 设计
- 查询：P2R-24 10 条 clean 查询（P2R24C003,004,009,010,011,012,013,014,015,016）；gold=Hy4.1 作者答案（与 DeepSeek generator 不同家族）。
- 五臂×10=50 答案（DeepSeek v4 flash；P2R-23C 同款安全生成 prompt；“给出的内容”/无禁词）；contexts=BASE5/RERANK5/FUSE5 的 P2R-24 top5（heading+text；每 pid seed 20261257 洗牌 chunk 序；同集合同序），ORACLE2=每 unit 唯一 acceptable chunk（2 chunks，同洗牌），NO_CONTEXT=[]；per-arm 冲突分批（cap 5：NO/BASE/FUSE/ORACLE 2 批，RERANK 3 批=11 calls；均首次通过）。
- Judge：context-aware 明确化 rubric 同 P2R-21 `ctx_new` + 空 context 句；10 批×5 完全平衡拉丁方（M001–M050，seed 20261256；每批 5 unique pid×5 distinct arms；每 pid 跨 5 批遍历 5 臂；每臂 10）；DeepSeek D1a/D1b/D1c（各 10 calls，全首次通过）+ Hy4.1 H1a/H1b（各 10 calls；H1a batch1、batch8、H1b batch6 footer 失败重试 1 次通过；其余首次通过）。
- 角色限制：gold=Hy4.1 作者；generator=DeepSeek；D1=DeepSeek（与 generator 同家族，独立于 gold 作者）；H1=Hy4.1（与 gold 作者同家族，独立于 generator）；三方不可分离；无 human/第三独立 judge；context 空/2/5 块暴露臂（非盲）；每臂单次生成（生成方差未测）；ORACLE2 2 chunks/887–1200 chars vs top5 5 chunks/约 1.7–3.0k chars，不等量，仅构造 cov=1 参照。

## 2. 结果（exact counts；n=10/臂，n=50 items；无 p/CI/bootstrap）
### 2.1 各臂 score 2/1/0（mean）
| run | NO_CONTEXT | BASE5 | RERANK5 | FUSE5 | ORACLE2 |
|---|---|---|---|---|---|
| D1a | 0/5/5 (0.50) | 2/8/0 (1.20) | 7/2/1 (1.60) | 9/0/1 (1.80) | 8/2/0 (1.80) |
| D1b | 1/4/5 (0.60) | 2/8/0 (1.20) | 7/2/1 (1.60) | 9/0/1 (1.80) | 8/2/0 (1.80) |
| D1c | 1/4/5 (0.60) | 2/8/0 (1.20) | 7/2/1 (1.60) | 9/0/1 (1.80) | 8/2/0 (1.80) |
| H1a | 1/4/5 (0.60) | 2/7/1 (1.10) | 5/4/1 (1.40) | 7/2/1 (1.60) | 8/2/0 (1.80) |
| H1b | 0/6/4 (0.60) | 2/7/1 (1.10) | 6/2/2 (1.40) | 7/2/1 (1.60) | 7/3/0 (1.70) |
- 子字段（D1a/H1a）：NO_CONTEXT halluc 8/6、diff_correct 3/4；BASE5 halluc0/0、refusal1/2；RERANK5 halluc0/0、refusal2/1；FUSE5 halluc0/0、refusal1/1；ORACLE2 halluc0/0、refusal0/0；both_sides（D1a）NO8/BASE3/RERANK7/FUSE9/ORACLE8。

### 2.2 配对臂间转移（同 pid，n=10；score2 A→B、improved/same/worse、mean Δ）
- D1a：NO→BASE 0→2（5/5/0，+0.70）；BASE→RERANK 2→7（5/4/1，+0.40）；BASE→FUSE 2→9（7/2/1，+0.60）；RERANK→FUSE 7→9（2/8/0，+0.20）；BASE→ORACLE2 2→8（6/4/0，+0.60）；FUSE→ORACLE2 9→8（1/7/2，mean 0）。
- H1a：NO→BASE 1→2（5/4/1，+0.50）；BASE→RERANK 2→5（3/6/1，+0.30）；BASE→FUSE 2→7（5/4/1，+0.50）；RERANK→FUSE 5→7（2/8/0，+0.20）；BASE→ORACLE2 2→8（6/4/0，+0.70）；FUSE→ORACLE2 7→8（2/7/1，+0.20）。
- D1 三次 run 的臂 score2：BASE 恒 2、RERANK 恒 7、FUSE 恒 9、ORACLE2 恒 8；NO_CONTEXT 0/1/1（仅该臂变）。

### 2.3 判分一致性（n=50；3×3/边际/QWK 见结果）
- D1：D1a vs D1b 49/50=98.0%（QWK 0.9807）；D1a vs D1c 47/50=94.0%（0.9421）；D1b vs D1c 48/50=96.0%（0.9615）；adjacent 50/50；direction 49–50/50。
- H1：H1a vs H1b 41/50=82.0%（QWK 0.8289；线性 0.7644；无权 0.7097）；adjacent 50/50；direction 45/50。
- H1 vs D1 六对：exact 42–45/50（84–90%），QWK 0.8485–0.9057；D1a vs H1a 44/50=88.0%（QWK 0.8859）。

### 2.4 coverage all@5 × score2（仅 BASE/RERANK/FUSE；ORACLE2 构造 cov=1；NO_CONTEXT N/A）
- D1a：BASE5 cov1→score2 1/1（P2R24C004）、cov0→score2 1/9（C013）；RERANK5 cov1 3/3（C004,C010,C016）、cov0 4/7（C009,C011,C012,C013）；FUSE5 cov1 4/4（C004,C010,C014,C016）、cov0 5/6（C009,C011,C012,C013,C015）；ORACLE2 cov1 8/10（C010,C011 为 score<2）、cov0 无。
- H1a：BASE5 cov1 1/1、cov0 1/9（C013）；RERANK5 cov1 3/3、cov0 2/7（C012,C013）；FUSE5 cov1 4/4、cov0 3/6（C012,C013,C015）；ORACLE2 8/10（C010,C011）。
- 仅本样本：cov1 仍可 score<2（ORACLE2 C010/C011，D1a/H1a、H1b 同）；cov0 仍可 score2（D1a BASE C013、RERANK 4、FUSE 5；H1a BASE 1、RERANK 2、FUSE 3）⇒ all@5 非 score2 必要/充分（仅本 10 条；空格以分母写出，非 0%）。
- C009 gold 不在 top100（P2R-24 candidate_all 9/10）⇒ all@5 上限 9/10；同 top5 集合对：C003 RERANK=FUSE（同 5 块仅序不同）、C009 RERANK=FUSE、C013 BASE=RERANK=FUSE（同 5 块）；已随机同序，转移仅作描述。

### 2.5 敏感性（仅描述）
- 剔 NO_CONTEXT（n=40）：D1a score2 BASE2/RERANK7/FUSE9/ORACLE8；H1a 2/5/7/8；D1a vs H1a exact 35/40。
- 剔 ORACLE2（n=40）：D1a 0/2/7/9；H1a 1/2/5/7；exact 34/40。
- 仅异 top5 集合 pid（n=35；剔 C003/C009/C013）：D1a 0/1/5/7/5；H1a 1/1/4/6/5；exact 31/35。
- cos≥0.90 子集 n=2（C003,C004）：三臂 all@5 等值（D1a 0/1/1/1/2；H1a 同；exact 10/10）。
- 逐 pid 留一 D1a score2 范围：NO 0–0、BASE 0–1、RERANK 0–1、FUSE 0–1、ORACLE2 0–1；详表见 results。

## 3. 解释与边界
- 在 P2R-24 新 doc bank 的 10 条查询上，context-aware judge 下 score2 臂序为 FUSE≥ORACLE2≥RERANK5>BASE5>NO_CONTEXT（D1a：9,8,7,2,0）；D1 三次 run 臂计数几乎不变（仅 NO_CONTEXT 0/1/1）；H1 两次 run 臂计数为 1/2/5/7/8 与 0/2/6/7/7，H1a vs H1b 41/50=82%，显示该通道判分变异较大。
- FUSE 与 ORACLE2 在此 10 条上 D1a 为 9 vs 8（FUSE→ORACLE2 improved 1/same 7/worse 2，均值 0）；与旧 bank ORACLE2>FUSE 不同向，n=10 且 ORACLE2 仅 2 chunks 不等量，仅描述。
- coverage：ORACLE2 仍 2/10 score<2（C010,C011），cov0 仍可 score2（C013 等）；all@5 非 score2 必要/充分（本样本）。
- 三方家族交叉、无 human/第三 judge、非盲（context 块数/长度）、每臂单次生成（生成方差未测）、ORACLE2 不等量、n=10（单条 10pp）、同 corpus、新配对非随机；不称验证/确认/独立/泛化/accuracy/因果/排序/稳定；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：answer accuracy/准确率/正确率/事实正确；验证/确认/证明/复现/独立/外部/held-out/盲/泛化/代表；因果/机制/趋势/提升/优于/有效/胜出/修复/排序；稳定/可靠/效度/校准/更准/更公平；ORACLE2 上界/可部署/同预算/等量；all@5 必要/充分（一般性）；显著/p/CI/bootstrap；真盲/human gold；n=50 或 n=10 独立；生成方差已测；`confirmatory_supported=0`。
