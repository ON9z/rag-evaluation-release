# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 58. 追记：P2R-32 跨研究定义充要条件审计与六 bank 证据综述（无新调用；post-hoc；2026-12-30）
- 预注册 `p2r32_prereg.md`（cross_study_definition_necessity_sufficiency_audit；六检索 bank 冻结 BASE/RERANK/FUSE：P2R-13 n24、P2R-16 n8、P2R-24 n10、P2R-27 n12、P2R-28 n13、P2R-31 n9，不 pool；三答案层数据集映射：P2R-21↔P2R-13 n120、P2R-23C↔P2R-16 n40、P2R-25↔P2R-24 n50；42 pid；主 judge H1 run1，D1 敏感性；NO_CONTEXT N/A，ORACLE2 构造 cov=1 单列；无 p/CI/bootstrap；confirmatory_supported=0）。
- 蕴含（228 行=3 臂×76 query-bank）：all@5⇒docrep@5 支持 80/反例 0；all@5⇒cand_all@100 支持 80/反例 0；any@5=0⇒all@5=0 支持 27/反例 0（定义/结构恒真，仅码检；含 _H 臂 stats 审计为 0/380）。
- all@5×score2（H1 run1，BASE/RERANK/FUSE 合并）：P2R-21 cov1 27/0、cov0 20/25；P2R-23C cov1 9/3（HQ36 三臂）、cov0 5/7；P2R-25 cov1 8/0、cov0 6/16；H1 合计 cov1 44/3、cov0 31/48（126 行）；D1 合计 cov1 47/0、cov0 37/42。ORACLE2（cov=1 构造）H1 score2/<2：21/3（HQ04,HQ14,HQ24）、7/1（HQ38）、8/2（C010,C011）合计 36/6；D1 35/7。NO_CONTEXT score2 H1 0/0/1、D1 3/0/0。
- title-only docrep（六 bank）：docrep/notitle/仅 title-only 满足：P2R13 BASE18/18/0 R23/21/2 F22/20/2；P2R16 6/6/0,8/7/1,8/8/0；P2R24 5/4/1,8/8/0,9/9/0；P2R27 9/8/1,11/11/0,11/10/1；P2R28 11/11/0,13/12/1,13/13/0；P2R31 6/6/0,9/8/1,8/8/0（BASE 2/76、RERANK 3/76、FUSE 3/76 仅靠标题满足）。
- 六 bank 方向（n=6 bank，不推断）：RERANK−BASE all@5 4升/1平/1降（+5,+2,+2,+1,−1,0），all@10 4/1/1；FUSE−BASE all@5 3/3/0（+4,+1,+3,0,0,0），all@10 4/1/1；FUSE−RERANK all@5 2/1/3，all@10 3/1/2。
- 结论边界：all@5 非 judge score2 必要/充分（本样本反例）；docrep 可被 title-only 满足；六 bank 非随机/顺序探索/重叠/小 n，不可称稳健/一致/复现/确认；所有结论探索性；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 84. P2R-32 定义审计与边界（2026-12-30）
- 仅 3/6 检索 bank 可映射答案层（21↔13、23C↔16、25↔24；42 pid 非独立；27/28/31 无 judge）；NO_CONTEXT N/A，ORACLE2 构造 cov=1 单列。
- 三条定义蕴含在 228 行冻结 BASE/RERANK/FUSE 无反例（80/80/27 支持）；all@5 vs H1 score2：cov1<2 3/94（HQ36 三臂）、cov0 score2 31/79（P2R-21/23C/25）→ neither sufficient nor necessary；ORACLE2 cov1 36/42 score2、6/42<2。
- docrep 被 title-only chunk 单独满足：BASE 2/76、RERANK 3/76、FUSE 3/76；剔除 title-only 后 docrep 下降；title-only 非 acceptable。
- 方向：六 bank RERANK−BASE 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3；顺序 post-hoc、非独立、重叠、小 n；不称稳健/一致/确认/验证/复现/泛化/accuracy/因果；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-32 完成：跨研究定义充要条件审计（无新调用；2026-12-30）
- 六检索 bank（n 24/8/10/12/13/9）与三答案层数据集（n 120/40/50；42 pid）冻结表；无新调用。
- 定义蕴含 228 行：all@5⇒docrep、all@5⇒cand_all、any0⇒all0 反例均 0（支持 80/80/27）；定义恒真。
- all@5 vs H1 score2：cov1<2 3/94（HQ36 三臂），cov0 score2 31/79 → 本样本非必要/非充分；ORACLE2 cov1 36/42 score2、6/42<2；D1 反例同向。
- docrep 可仅由 title-only chunk 满足（BASE 2/76、RERANK 3/76、FUSE 3/76）；剔 title-only 后 docrep 下降。
- 六 bank 方向：RERANK−BASE 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3（all@5）；all@10 4/1/1、4/1/1、3/1/2；顺序 post-hoc 非独立，不称稳健/确认/复现/泛化。
- 下一步：停止小 bank 追加/挑指标；要么预注册多快照大规模 + 独立 author/gate/judge + human 锚，要么以本审计作为探索性限制总结收束；confirmatory_supported=0。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十八次：P2R-32 跨研究定义审计）
- 无新调用；六 bank（n 24/8/10/12/13/9）与三答案层映射（21↔13、23C↔16、25↔24；42 pid）。
- 蕴含 228 行 0 反例（80/80/27 支持；定义恒真）；all@5 vs H1 score2 cov1<2 3/94（HQ36）、cov0 score2 31/79；ORACLE2 6/42 <2。
- docrep 仅 title-only 满足 BASE 2/RERANK 3/FUSE 3 of 76；六 bank 方向 RERANK−BASE 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3。
- 结论：all@5 非必要/非充分；docrep 口径被 title-only 污染；方向混合且后见/非独立；不称稳健/确认/复现；confirmatory_supported=0；建议停止小样本追加。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
