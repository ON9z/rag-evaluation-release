# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 52. 追记：P2R-26 冻结重复判分规则聚合重分析（无新调用；post-hoc；2026-12-30）
- 预注册 `p2r26_prereg.md`（frozen_judge_repeat_aggregation_reanalysis；DS1=P2R-22 D1 3×120；DS2=P2R-22 H1 3×120；DS3=P2R-23C D1 3×40；DS4=P2R-23C H1 2×40；DS5=P2R-25 D1 3×50；DS6=P2R-25 H1 2×50；规则 run1/2/3、median-of-3、majority-of-3（全异→NA）；无新调用/无 p/CI/bootstrap；confirmatory_supported=0）。
- 全异项：DS1 0、DS2 1（J001/HQ20/ORACLE2 [2,0,1]，median=1/majority=NA）、DS3 0、DS5 0。
- 各规则 score2（NO/BASE/RERANK/FUSE/ORACLE）：DS1 run1 3/14/17/18/20，run2 3/14/17/18/22，run3 3/14/18/18/22，median=majority 3/14/17/18/22；DS2 run1 0/13/16/18/21，run2 3/15/15/16/21，run3 1/12/14/17/21，median=majority 1/14/16/17/21（majority NA1）；DS3 run1 0/5/6/6/7，run2 0/5/6/6/8，run3 0/4/6/6/7，median=majority 0/5/6/6/7；DS5 run1 0/2/7/9/8，run2/3 1/2/7/9/8，median=majority 1/2/7/9/8；DS4 两 run 均 0/4/5/5/7；DS6 run1 1/2/5/7/8 vs run2 0/2/6/7/7。
- 改变项数 vs run1：DS1 r2 5/r3 6/median 5/majority 5；DS2 14/12/7/6；DS3 3/2/1/1；DS5 1/3/1/1。median vs run1 exact/QWK：DS1 115/120（.9545）；DS2 113/120（.9394，majority 113/119 .9478）；DS3 39/40（.9761）；DS5 49/50（.9807）。run 间 exact/QWK 见 results（D1 高、H1 低）。
- median vs majority：三值非全异恒等；仅 DS2 全异项差 1（median=1，majority NA）。median 配对差：DS1 +11/+3/+4/+1/+8/+4；DS2 +13/+2/+3/+1/+7/+4（majority ORACLE 两对 n=23）；DS3 +5/+1/+1/0/+2/+1；DS5 +1/+5/+7/+2/+6/−1（FUSE→ORACLE 负）。
- 边界：post-hoc、无新调用、n=40/50/120 非独立、无 p/CI/bootstrap；不称规则更优/可靠/稳定/准确率/确认/因果；2-run 集不聚合；不跨 DS 合并；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 78. P2R-26 聚合重分析审计与边界（2026-12-30）
- 定义：聚合只改变三次重复的逐项汇总方式，不是真值/准确率；median=排序中项，majority=≥2 相同，全异 {0,1,2} 时两者不同（median=1、majority=NA；本四集仅 1 项）；全异不自动回退/补 0；NA 项在配对差中排除并报 n（DS2 ORACLE 两对 n=23）。
- 结果：median/majority 在 3-run 集 score2 计数相同；相对 run1 的改变项数 D1 1–5、H1 6–7；median 与 run1 exact 94.17–98.0%；H1 run 间仍低（DS2 106–108/120、DS6 41/50）；post-hoc、无新调用。
- 统计边界：item=pid×arm 非独立；无 p/CI/bootstrap；n=120/40/50；不跨数据集合并；2-run 不聚合；语义上不称更优/稳定/可靠/确认/泛化；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-26 完成：冻结重复判分规则聚合重分析（2026-12-30）
- 无新调用；6 个冻结数据集（P2R-22 D1/H1 120、P2R-23C D1/H1 40、P2R-25 D1/H1 50）；规则 run1/2/3、median-of-3、majority-of-3（全异→NA，仅 DS2 J001/HQ20/ORACLE2 1 项）。
- median/majority 在各 3-run 集 score2 计数相同；相对 run1 改项 DS1 5（D1）、DS2 7/6（H1）、DS3 1、DS5 1；median vs run1 exact 115/120（.9545）、113/120（.9394）、39/40（.9761）、49/50（.9807）；D1 run 间一致高、H1 低（DS2 106–108/120；DS6 41/50）。
- 配对差 median 与单 run 方向一致；DS5 FUSE→ORACLE −1；DS2 majority ORACLE 两对 n=23（NA 排除）。
- 边界：post-hoc、无新调用、非独立、无 p/CI/bootstrap；不称更优/稳定/可靠/准确率/确认/因果；3 次 DeepSeek 重复可报 median/majority 并同时报 run1 与改变项数；Hy4.1 需 ≥3 次且只作次要；下一步优先扩新配对至 ≥20–24 clean 查询（剩余 ~153 docs），停止在小样本上追加结论。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十二次：P2R-26 聚合重分析）
- 预注册 p2r26_prereg.md；无新调用；DS1-6（P2R-22/23C/25）；median/majority 规则；全异 DS2 仅 J001(HQ20 ORACLE2 [2,0,1]) median=1 majority=NA。
- median=majority score2 counts；改项 DS1 5、DS2 7/6、DS3 1、DS5 1；median vs run1 exact 115/120 .9545、113/120 .9394、39/40 .9761、49/50 .9807；run 间 D1 高 H1 低。
- 配对差与单 run 同向；DS5 FUSE→ORACLE −1；DS2 majority ORACLE n=23。
- 边界：post-hoc/无新调用/非独立/无 p；不称更优/稳定/可靠/确认；下一步扩新配对 ≥20 clean 或方法学研究。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
