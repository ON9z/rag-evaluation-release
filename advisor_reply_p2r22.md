# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-21：120 items（P2R-17C五臂×24）context-aware重评；H1(Hy4.1) vs D1(DeepSeek) exact 109/120=90.8%、QWK .875；D2(context+旧rubric) vs D1(context+明确化) 111/120相同（4升/5降）；H0→H1 15升/4降；D0→D2 26升/2降；旧ref-only H0 vs D0 仅91/120。现拟P2R-22测 context-aware 自身重测可靠性：复用完全相同的 p2r21 ctx_new 10×12 prompts/J001–J120，新增 D1b、D1c（DeepSeek同prompt再跑2次=20 calls）与H1b（Hy4.1同prompt再跑1次=10 calls）；D1/H1为已有run1。Primary=各重复间 exact/adjacent/direction/QWK、逐臂score2计数范围、升/同/降，并与 test-retest exact 并列比较 D2_vs_D1 111/120、H1_vs_D1 109/120（不作显著性）；Secondary=子字段稳定性、配对臂差（FUSE−RERANK/RERANK−BASE）跨重复符号、以及探索性确定性词法锚（gold_answer ASCII实体token在candidate出现率 vs score）。无p/CI/bootstrap；n=120非独立；无human anchor/第三家族（披露）；不称accuracy/因果/确认。问：设计是否成立？需要几次重复/如何报QWK与marginals/kappa悖论？重测噪声与Judge家族差异如何措辞？Stop/禁语？

---

## 顾问答复

成立，但仅可作“探索性重测噪声审计”。每个prompt×臂至少3次独立重复：D1现有run1+b/c共3次可行；H1仅2次只能报成对重测，建议补至3次（更稳4–5次），否则勿称重复间稳定性。QWK应逐重复对报告并给范围/中位，同时报exact/adjacent/direction、混淆阵、每次score2计数与边际分布、升/同/降；QWK受偏斜边际影响可现kappa悖论，不得单用，边际移动或QWK不稳即停止可靠性主张。D2_vs_D1 111、H1_vs_D1 109仅与重测exact并列描述，不作显著性；重复差称“run间噪声/漂移”，跨臂仅称“观察到的judge/prompt差异”，勿称家族效应/因果。子字段、配对臂差符号、词法锚均描述性；披露n=120非独立、无human anchor/第三家族、无p/CI/bootstrap。Stop：重复不足、QWK或边际不稳、配对臂差符号翻转。禁语：accuracy、显著、证实/确认、因果、泛化、ground truth、可靠有效、家族因果效应。
