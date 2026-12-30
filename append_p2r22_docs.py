# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 48. 追记：P2R-22 context-aware judge 同 prompt 三次重复（重测变异审计；2026-12-29）
- 预注册 `p2r22_prereg.md`（context_aware_judge_test_retest_variability_audit；同 P2R-21 的 120 items/10×12 批/J001–J120/prompts；D1、D2、H1 各 3 次独立调用：run1 为 P2R-21 冻结，新 D1b/D1c/D2b/D2c（DeepSeek 40 calls）+ H1b/H1c（Hy4.1 20 calls）；技术失败重试 1 次；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：60 new calls；D1c batch5 首次 jid_mismatch:11 → 重试 1 次有效（retries=1）；其余 59 次首次有效；prompt sha 与 P2R-21 一致；protected hashes 一致；selfcheck 通过。
- 同条件重测（3 对，exact/QWK 二次）：D1 115,114,119（.9545,.9455,.9911）；D2 115,114,117（.9603,.9524,.9765）；H1 106,108,107（.8553,.8974,.8909）。D1/D2 114–119/120；H1 106–108/120。
- 跨条件 9 对 exact：D2_vs_D1 = 111,114,115,112,113,112,113,112,111（中位 112；7/9 <114，2/9 重叠）；H1_vs_D1 = 109,108,107,107,112,111,102,105,104（中位 107；与 H1 重测 106–108 同量级）；H1_vs_D2 = 104,105,106,110,109,108,103,104,103。预写规则三组均 `mixed`（非不可区分/非超出）。
- 逐臂 score2 每次 run（NO/BASE/RERANK/FUSE/ORACLE）：D1 [3,14,17,18,20],[3,14,17,18,22],[3,14,18,18,22]（range 0/0/1/0/2）；D2 [4,15,18,18,22],[4,14,17,17,21],[4,14,17,17,18?] 实证 [4,14,17,17,21],[4,14,17,18,19]（range 0/1/1/1/3）；H1 [0,13,16,18,21],[3,15,15,16,21],[1,12,14,17,21]（range 3/3/2/2/0）。
- 臂差每次 run（n=24）：D1 FUSE−RERANK +1,+1,0；RERANK−BASE +3,+3,+4；BASE−NO +11,+11,+11；ORACLE−FUSE +2,+4,+4。D2 0,0,+1；+3,+3,+3；+11,+10,+10；+4,+4,+1。H1 +2,+1,+3；+3,0,+2；+13,+12,+11；+3,+5,+4（无负值；0 出现）。
- 探索性词法锚（gold ASCII token 召回，非效度）：臂均值 NO .688/BASE .818/RERANK .847/FUSE .797/ORACLE .832；按 score run1：score0 .640–.651、score1 .848–.889、score2 .789–.798；**score1>score2 三 judge 一致** ⇒ 词法锚非单调，不能当正确性/效度代理。
- 解释边界：同 prompt/items，DeepSeek 三次彼此 114–119/120、QWK .945–.991；Hy4.1 三次彼此 106–108/120、QWK .855–.897 ⇒ Hy4.1 单次 run 变动 12–14/120，与 P2R-21 H1_vs_D1 109/120 同量级；D2/D1 跨条件 7/9 低于重测下界但 2/9 重叠 → mixed；不能作因果/家族/可靠/稳定/accuracy；无 human/第三家族；n=120 非独立；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 74. P2R-22 重测变异审计与定义边界（2026-12-29）
- 定义：同一 prompt/items 的 run 间变化只度量调用/通道观测变异，不是 accuracy/error；QWK 与 exact 并列（D1 114–119/QWK .945–.991；H1 106–108/QWK .855–.897）；marginals 并列，不平均/pool。
- 结果：Hy4.1×3 变 12–14/120，DeepSeek×3 变 1–6/120；跨 harness H1_vs_D1 102–112 与 H1 重测 106–108 同量级；D2_vs_D1 111–115 中 7/9 低于重测下界 114、2/9 重叠 → 三组 `mixed`（预写规则），不能称不可区分或超出。
- 臂级：BASE−NO_CONTEXT 9/9 run 正（+10~+13）；RERANK−BASE D1/D2 正、H1 出现 0；FUSE−RERANK D1/D2 出现 0；ORACLE−FUSE 正但 1–5；均同 judge 同 24 题描述性。
- 词法锚：gold ASCII token recall 在 score1>score2（三 judge），非单调 ⇒ 不能替代 judge score 或当效度；只是探索性负面结果。
- 统计：exact counts；无 p/CI/bootstrap；n=120=24pid×5臂非独立；无 human/第三家族；DeepSeek=generator、Hy4.1=clean gate、LLM gold；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-22 完成：context-aware judge 三次重复（2026-12-29）
- 120 items，D1/D2/H1 各 3 次；60 new calls（DeepSeek 40 + Hy4.1 20）；D1c batch5 重试 1 次后有效，其余首次有效。
- 同条件 exact（3 对）：D1 115/114/119，D2 115/114/117，H1 106/108/107；QWK 分别 .9545/.9455/.9911、.9603/.9524/.9765、.8553/.8974/.8909。
- 跨条件 9 对 exact：D2_vs_D1 111–115（中位 112；7/9 低于重测下界 114，2/9 重叠）；H1_vs_D1 102–112（中位 107，与 H1 重测 106–108 同量级）；预写规则三组均 mixed。
- 逐臂 score2 range：D1 0/0/1/0/2；D2 0/1/1/1/3；H1 3/3/2/2/0。臂差多次 run 值见 ledger；无负值，D1/D2 FUSE−RERANK 与 H1 RERANK−BASE 出现 0。
- 词法锚（gold ASCII token 召回）臂均值 .688/.818/.847/.797/.832（NO/BASE/RERANK/FUSE/ORACLE）；score1>score2 三 judge 一致 ⇒ 非单调，不能当效度。
- 判断：Hy4.1 单次 run 变异（12–14/120）> DeepSeek（1–6/120）；P2R-21 的单次 H1 vs D1 与 H1 自身重测同量级；D2/D1 差异落在重测范围/边界混合；所有结论仍描述性，无 human/第三家族，n=120 非独立；confirmatory_supported=0。
- 下一步（新预注册）：冻结 answer-layer 测量协议（context-aware rubric + DeepSeek API 多次重复报 run 分布；Hy4.1 只作次要且需≥3 次）；停止在既有 24 题上做小差比较；建立新独立 bank/corpus（新 author/docs/topics，预注册 power/簇设计），或做方法学研究（judge 重复次数/聚合规则预注册比较，但不称真值）。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-29（第五十八次：P2R-22 重测变异审计）
- 预注册 p2r22_prereg.md；同 P2R-21 prompts 重复 D1/D2/H1 各 3 次；DeepSeek 40 + Hy4.1 20 new calls；D1c batch5 重试 1 次有效。
- 同条件 exact：D1 115/114/119、D2 115/114/117、H1 106/108/107；QWK .945–.991（D） vs .855–.897（H1）。跨条件 9 对：D2_vs_D1 111–115，H1_vs_D1 102–112；三组 mixed（预写规则）。
- 逐臂 score2 range：D1 0/0/1/0/2；D2 0/1/1/1/3；H1 3/3/2/2/0。词法锚非单调（score1>score2）⇒ 不能当效度。
- 结论：Hy4.1 单次 run 变异 12–14/120；P2R-21 的 H1 vs D1 109 与 H1 自身重测同量级；D2/D1 差异边界混合；无 accuracy/因果/确认；confirmatory_supported=0。
- 下一步：冻结 context-aware 测量协议（DeepSeek 多次重复）；新独立 bank/corpus 或预注册重复次数/聚合方法研究。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
