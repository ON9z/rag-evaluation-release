# P2R-22 预注册：context-aware judge 同 prompt 三次重复（重测变异审计；2026-12-29）

> 依据 `advisor_reply_p2r22.md`、`worker_p2r22_design_audit.md`、`worker_p2r22_stats_audit.md`。**本 prereg + preflight + manifest_pre 落盘后才调用 judge。** 不改旧 answers/prompts/results；P2R-17C/20/21 只读。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="context_aware_judge_test_retest_variability_audit"`；`blind_to_trigger_evidence=false`；`p2r21_result_visible=true`；`design_origin="post_hoc_after_p2r21_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 120 items = P2R-21 同一 5 臂×24（J001–J120，10×12 批）；prompts 与 P2R-21 完全同文件同 sha（D1/H1：`p2r21_judge_ctx_new_{bi}.md`；D2：`p2r21_judge_ctx_old_{bi}.md`），不改一字、不改批/JID/顺序。
- 条件/重复（每条件 3 次独立调用 run1/2/3）：
  - **D1**：DeepSeek context+明确化 rubric；run1 = P2R-21 D1（冻结）；新 run2=D1b、run3=D1c（各 10 calls）。
  - **D2**：DeepSeek context+旧 rubric 字面；run1 = P2R-21 D2（冻结）；新 run2=D2b、run3=D2c（各 10 calls）。
  - **H1**：Hy4.1 context+明确化 rubric；run1 = P2R-21 H1（冻结）；新 run2=H1b、run3=H1c（各 10 calls，WorkBuddy）。
- 新调用合计：DeepSeek 40 calls（D1b/D1c/D2b/D2c 各 10）+ Hy4.1 20 calls（H1b/H1c 各 10）。同 prompt、同批次、同 JID、同模型/通道；b/c 调用按同批顺序执行，记录时间/model 头/页脚。技术失败同 prompt 重试 1 次；第二次仍失败 → **Stop**，不补判、不分析部分、不改分母。
- 角色限制同 P2R-21：generator/bank author DeepSeek；DeepSeek judge 同模型（非独立）；Hy4.1 WorkBuddy（与 clean gate 同家族）；gold 为 LLM 作者答案；无 human anchor、无第三 judge 家族（本环境披露）；context 长度/空/块数暴露臂；n=120=24pid×5臂非独立；无 p/CI/bootstrap；不是 answer accuracy。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary P1（同条件重测）**：对 D1、D2、H1 各自三次 run 的全部 3 对（(1,2),(1,3),(2,3)）报告：exact/adjacent/|diff|≤1、direction（score=2 vs <2）、direction（≥1 vs 0）、3×3、marginals、升/同/降、mean Δ；QWK 二次/线性/无权 kappa；不平均、不 pool。逐臂（n=24）报告每次 run 的 score 2/1/0、mean、score2 范围（max−min）。
- **Primary P2（跨条件对照）**：
  - D2 vs D1：3×3=9 个跨条件 run 对（D2a×D1a 等）的 exact/adjacent/direction/QWK 分布；与 within-D2、within-D1 的 3 对重测 exact 分布数值并列（范围/最小/中位/最大）。
  - H1 vs D1：9 个跨条件 run 对，与 within-H1、within-D1 重测 exact 分布并列。
  - **预写判读规则（仅描述，不作检验）**：若某跨条件对的 exact 落在同 judge 重测 exact 的 [min,max] 区间内 → 写“不可区分（与本次重复变异范围重叠）”；若全部跨条件对 exact 均高于全部重测对 exact → 才可写“超出本次重复变异范围”；其他写“混合”。不得写“噪声内/纯噪声/因果/家族效应”。
- **Primary P3（臂级重复）**：每次 run 的五臂 score2 counts 及 range；配对臂差（同 pid，n=24）每次 run 的 score2 diff：FUSE−RERANK、RERANK−BASE、BASE−NO_CONTEXT、ORACLE2−FUSE；报告 3 次 run 的数值与符号（含 0 写死），符号翻转即写“翻转”，不称稳定。
- **Secondary**：子字段（both/diff/halluc/refusal）各 run 计数；探索性确定性词法锚——gold_answer 的 ASCII token（regex `[A-Za-z][A-Za-z0-9_-]{2,}`，小写，剔除固定停用表 {the,and,for,with,from,that,this,token,tokens,using,based,large,language,model,models}）在 candidate_answer 中出现的比例（每 pid/臂 1 值，分母 24/臂；按 judge score 0/1/2 分组均值，样本量列出）；该锚与 judge 同源 gold 且受 context/臂混杂，仅探索，不称效度或正确性。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并 judge 为真值；不 pool 到其他轮。

## 2. Stop 与措辞
- 执行 Stop：prompt/hash/answers/context/批次/JID 不符；任一 call 缺失/parse fail/模型头或页脚不符/重试后仍失败；事后改 prompt/rubric/items/model/批次/权重/分母；protected 改动。
- 主张 Stop：若同条件重测 QWK 与 exact 反向或 marginals 明显漂移，撤回任何“一致/稳定”类措辞；若跨条件 exact 落在重测范围内，不得称条件差异；H1 不足 3 次不称重复稳定（本 prereg 设为 3 次，达成则仅报三次观测）。
- 不能说的话：accuracy/准确率/正确率/真值/ground truth；可靠/稳定/有效/效度/校准/更准/更公平；噪声内/噪声外/纯噪声/上界；因果/家族效应/确认/验证/证明/复现/独立；提升/原判错/修复/偏见或假幻觉消除；显著/p/CI/bootstrap/泛化/代表性/真盲/human gold/n 独立；`confirmatory_supported=0`。
