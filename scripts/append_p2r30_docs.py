# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 56. 追记：P2R-30 reranker 输入格式消融扩至 P2R-13(n=24) 与 P2R-16(n=8)（post-hoc；2026-12-30）
- 预注册 `p2r30_prereg.md`（reranker_input_format_ablation_extension_n32；P2R-13 n=24 旧DB raw base_top100/rerank_top100/gold p2r11_gold_units（冻结 acceptable；无冻结 FUSE，重建 RRF60(BASE,RERANK)）；P2R-16 n=8 旧DB raw BASE/RERANK/FUSE/gold p2r16_gold_units；臂 BASE/RERANK/RERANK_H/FUSE/FUSE_H；正控 body 重打分 100 候选与冻结 scores maxdiff=0.0 且序==冻结；乱序复测 maxdiff body 1.55e-6/2.68e-6、H 6.71e-7/7.45e-9；token max body 206/196、H 225/215 >512=0；P2R-16 RRF 重建 8/8 一致；无 p/CI/bootstrap；confirmatory_supported=0）。
- 臂汇总（all@5/all@10）：P2R13 BASE 6/16、RERANK 11/18、RERANK_H 11/21、FUSE 10/18、FUSE_H 11/20（micro 54.17/68.75/72.92/68.75/70.83；any 20/22/24/23/23；docrep 18/23/22/22/22）；P2R16 BASE 3/6、RERANK 5/7、RERANK_H 6/7、FUSE 4/8、FUSE_H 5/7（micro 50/81.25/87.5/75/81.25；any 5/8/8/8/8；docrep 6/8/8/8/8）。
- 配对 all@5：P2R13 BASE→RERANK 6/17/1；BASE→RERANK_H 7/15/2（升 HQ01,06,10,15,16,18,19；降 HQ03,21）；RERANK→RERANK_H 3/18/3（升 HQ01,15,16；降 HQ09,14,21）；BASE→FUSE 5/18/1；RERANK→FUSE 1/21/2。P2R16 BASE→RERANK 3/4/1；BASE→RERANK_H 3/5/0；RERANK→RERANK_H 1/7/0（HQ40）；BASE→FUSE 2/5/1；RERANK→FUSE 0/7/1。
- 候选级：P2R13 2400 对 Δscore 中位 −1.48e-5、p95 +0.0495、正/负/零 768/1632/0；Δrank 中位 +1、p95 +30、top5 进出 45/45、top10 64/64。P2R16 800 对 Δscore 中位 −1.22e-6、p95 +0.0070、正/负/零 273/527/0；Δrank 中位 +1、p95 +32、top5 进出 10/10、top10 23/23。
- 五 bank 并列（RERANK→RERANK_H all@5/all@10）：P2R13 11→11 / 18→21；P2R16 5→6 / 7→7；P2R24 3→3 / 5→7；P2R27 4→8 / 8→10；P2R28 2→4 / 6→9。不 pool。
- 敏感性（剔 title-only 后 all@5/all@10）：P2R13 BASE 8/17、RERANK 12/18、RERANK_H 14/21、FUSE 11/19、FUSE_H 11/22；P2R16 3/6、5/7、6/7、4/8、5/8。
- 边界：post-hoc；两 bank 同旧 DB 候选交 445/同 chunk 632 不独立不双计；五 bank 不可并池；n=8/24/10/12/13；不称验证/复现/泛化/accuracy/提升/因果/修复；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 82. P2R-30 扩展审计与定义边界（2026-12-30）
- 扩展两 bank 后 RERANK_H vs RERANK：all@5 P2R13 11→11（3升3降）、P2R16 5→6；all@10 18→21、7→7；五 bank all@5 差 0,+1,0,+4,+2；all@10 +3,0,+2,+2,+3。正控 maxdiff_frozen=0.0、RRF 重建 8/8、token>512=0。
- 定义边界：冻结 acceptable 原样使用（不用 heading-included 版）；P2R13 FUSE 重建（非冻结）；两 bank 同旧 DB 共享 chunk 632；候选对非独立；不并池；post-hoc；不称验证/泛化/accuracy/因果/修复；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-30 完成：reranker 输入消融扩至 P2R-13/P2R-16（post-hoc；2026-12-30）
- P2R13 n=24：BASE 6/16、RERANK 11/18、RERANK_H 11/21、FUSE 10/18、FUSE_H 11/20；RERANK→RERANK_H all@5 3升/18同/3降；all@10 +3。
- P2R16 n=8：BASE 3/6、RERANK 5/7、RERANK_H 6/7、FUSE 4/8、FUSE_H 5/7；RERANK→RERANK_H all@5 1升/7同/0降；all@10 持平。
- 五 bank 并列 RERANK→RERANK_H all@5 差 0,+1,0,+4,+2；all@10 +3,0,+2,+2,+3（不 pool）；正控 maxdiff=0.0；token>512=0；title-only 敏感性见 results。
- 边界：post-hoc；两 bank 同旧 DB；五 bank 不可并池；n 8–24；不称验证/复现/泛化/accuracy/因果/修复；confirmatory_supported=0。
- 下一步：所有五 bank 证据仍为 post-hoc；若要固定 heading+body reranker 管线，须新预注册在新快照上同时冻结输入格式/模型/候选并报告 FUSE 交互；不据本结果直接改主结论；维持探索性。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十六次：P2R-30 reranker 输入消融扩展）
- 预注册 p2r30_prereg.md；P2R-13 n=24、P2R-16 n=8 两 bank；固定 BASE top100；正控 maxdiff_frozen=0.0；乱序 maxdiff≤2.68e-6；token max 225/215；P2R-16 RRF 重建 8/8。
- P2R13 RERANK→RERANK_H all@5 11→11（3升3降）、all@10 18→21；P2R16 5→6、7→7；五 bank all@5 差 0,+1,0,+4,+2；all@10 +3,0,+2,+2,+3。
- 边界：post-hoc；同旧 DB；不 pool；n 8–24；不称验证/泛化/accuracy/因果/修复；confirmatory_supported=0。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
