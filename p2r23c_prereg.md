# P2R-23C 预注册：P2R-23B 首调用技术失败后重跑（2026-12-29）

> 依据 `p2r23_stop_report.md`、`p2r23b_stop_report.md`。P2R-23 因生成暴露词 3/40 停止；P2R-23B 因首调用 rc=1/无输出两次停止（原因未核）。P2R-23C 设计与 P2R-23B 完全相同（同 8 查询、5 臂、contexts、生成批次、修正版生成 prompt、judge rubric/10×4 设计、DeepSeek D1×3 + Hy4.1 H1a/H1b、分析/敏感性/Stop/禁语）；唯一变更：生成 runner 记录每次调用的 stderr 与返回码，重试一次仍失败即 Stop；不重用 P2R-23/23B 停止数据。**`confirmatory_supported=0`；`exploratory_only`。**

## 0. 设计与标签
- `design_label="p2r16_excluded_answer_layer_checkpoint_n8"`；`blind_to_trigger_evidence=false`；`p2r16_result_visible=true`；`p2r21_result_visible=true`；`p2r22_result_visible=true`；`design_origin="post_hoc_after_p2r22_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 8 查询（HQ32,33,34,35,36,38,39,40；P2R-16 未入 bank clean 查询；同 corpus/author；16 units/16 docs；2 multi-acceptable；1 doc/2 chunk bank 重叠；5/8 topic 共享；7/8 同 author 批；18/18 chunks 曾入旧候选；非盲/非独立；不称 held-out/验证）。
- 五臂×8=40 答案：NO_CONTEXT / BASE5 / RERANK5 / FUSE5 / ORACLE2(first)。contexts = P2R-16 top5 ids（BASE/RERANK/FUSE；heading+text；实测 chars 见 preflight）；ORACLE2(first)=每 unit acceptable[0]（2 chunks；HQ35/HQ40 备选不换入，限制披露）。
- 生成：DeepSeek v4 flash API（`_ask_advisor.py --domain other`，默认参数，max_tokens=32000），head_ref_v2（“给出的内容”，不含禁词；禁止评论给了什么/缺少什么），head_none 同前；per-arm 2 批×4（`p2r23_gen_batches.json`）；JSON `[{"pid","answer"}]`；技术失败同 prompt 重试 1 次，仍失败 → Stop；记录 stderr/rc；暴露词扫描（材料/passages/passage/检索/系统提示/未提供）要求 **0/8/臂**，非 0 → Stop。
- Judge：context-aware 明确化 rubric 同 P2R-21 ctx_new + 空 context 句；10 批×4（L001–L040，seed 20261254，`p2r23c_judge_batches.json`）；DeepSeek D1 3 runs（30 calls）+ Hy4.1 H1a/H1b 2 runs（20 calls）；所有 run 同 JID/批/顺序；8 字段/model 头/页脚；技术失败重试 1 次仍败 → Stop；无 p/CI/bootstrap；n=40=8pid×5臂非独立；DeepSeek=generator/gold 同源（自评披露）；Hy4.1=clean gate 同家族；无 human/第三家族；非盲。

## 1. 主/次分析（同 P2R-23）
- Primary P1：D1 三次 run 各臂 score 2/1/0、mean（n=8/臂）；同 pid 配对臂间转移（BASE→RERANK、BASE→FUSE、RERANK→FUSE、BASE→ORACLE2、FUSE→ORACLE2、NO→BASE；n=8）improved/same/worse、mean Δ；D1 run 间 exact/adjacent/direction/QWK（3×3/marginals/线性/无权）与 score2 范围。
- Primary P2：H1a/H1b 各臂汇总/配对转移/两次 run exact/adjacent/direction/QWK（仅描述）。
- Secondary：H1 vs D1 跨 run 一致；coverage all@5×score2 2×2（仅 BASE/RERANK/FUSE，n=8；NO_CONTEXT N/A；ORACLE2 cov=1 构造 8/8，cov0 空；仅“任一 acceptable”）；与 P2R-21 bank24 仅并列不 pool；逐题表。
- 敏感性：剔 NO_CONTEXT；剔 ORACLE2；剔 HQ34；仅 3 新 topic（HQ33,36,40）；逐 pid 留一（仅列 score2 变化）；同集合异序项标注（HQ35 R=F、HQ36 B=F）；不事后改分母/不插补。
- 不报 p/CI/bootstrap；不选 best；不合并两 judge 为真值；不 pool。

## 2. Stop / 不能说的话
- Stop：hash/prompt/context/批次/JID/解析/模型头/页脚/重试后失败/批平衡/暴露词非零/事后改动；不补不析部分。
- 不能写：accuracy/准确率/正确率/事实正确；验证/确认/证明/复现/独立/held-out/盲/泛化；因果/归因/提升/优于/有效/修复/排序；稳定/可靠/效度/校准/更准/更公平；ORACLE2 上界/可部署/同预算/等量；all@5 必要/充分（一般性）；显著/p/CI/bootstrap；真盲/human gold；n 独立；生成方差已测；`confirmatory_supported=0`。
