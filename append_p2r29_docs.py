# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 55. 追记：P2R-29 reranker 输入 heading+body vs body-only 的冻结候选配对消融（post-hoc；2026-12-30）
- 预注册 `p2r29_prereg.md`（reranker_input_format_paired_ablation；P2R-24 n=10/旧DB、P2R-27 n=12/旧DB、P2R-28 n=13/新DB；固定 BASE top100 候选；臂 BASE/RERANK(冻结 body-only)/RERANK_H(heading+'\n'+text)/FUSE(冻结)/FUSE_H=RRF k60(BASE,RERANK_H)；同 bge-reranker-base max512 batch32 sigmoid；body 重打分 top5 正控全一致；乱序复测 maxdiff ≤1.97e-6且 top5 无差异；token max body 181/194/241、H 206/216/253、>512=0；无 p/CI/bootstrap；confirmatory_supported=0）。
- 臂汇总（all@5/all@10；micro/any/docrep/cand_all 见 results）：P2R24 BASE 1/5、RERANK 3/5、RERANK_H 3/7、FUSE 4/6、FUSE_H 3/6；P2R27 BASE 3/7、RERANK 4/8、RERANK_H 8/10、FUSE 3/7、FUSE_H 3/9；P2R28 BASE 3/11、RERANK 2/6、RERANK_H 4/9、FUSE 3/10、FUSE_H 2/10。
- 配对 all@5：P2R24 RERANK→RERANK_H 1升/8同/1降（C014升 C010降）、BASE→RERANK_H 2/8/0；P2R27 BASE→RERANK_H 5/7/0（C001,C004,C005,C009,C016）、RERANK→RERANK_H 4/8/0（C001,C005,C009,C016）、RERANK_H→FUSE_H 0/7/5；P2R28 BASE→RERANK_H 3/8/2（升 C011,C013,C016；降 C006,C015）、RERANK→RERANK_H 2/11/0（C011,C013）、RERANK_H→FUSE_H 0/11/2（C011,C016）。
- 候选级（每 bank n×100）：Δscore(H−body) 中位 ~0，p95 +0.022/+0.050/+0.036；正/负/零 297/703/0、414/786/0、360/940/0；Δrank 中位 +1、p95 +29/+33/+39；top5 进出 15/15、18/18、23/23；top10 进出 24/24、40/40、41/41。title-only chunk top5/10 数：RERANK_H 2/7、3/15、6/16（RERANK 5/9、7/15、11/17）。
- 敏感性（剔 title-only 后 all@5/all@10）：P2R24 RERANK_H 4/7；P2R27 9/11；P2R28 5/9。
- 边界：post-hoc 诊断；输入改为 heading+body 同时改变标题语义/长度/重复，不能归为修复/因果/泛化；P2R28 RERANK_H all@10 9 仍低于 BASE 11/FUSE 10；FUSE_H 未在 all@5 覆盖 FUSE；三 bank 不可并池；n=10/12/13；无 p/CI/bootstrap；不称验证/accuracy/提升/修复；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 81. P2R-29 reranker 输入格式审计与定义边界（2026-12-30）
- 定义不一致（已核 eval_p2r16_heldout.py:82）：dense/BM25 文档输入含 heading，reranker 输入仅 body；bge-reranker README 说 question+document。该不一致是既往检索栈（P2R-16/24/27/28）的固定实现；同一轮内 RERANK/FUSE 臂均用 body-only，故轮内臂间对照不受此单因素影响，但 reranker 输入与 dense/BM25 输入语义不一致。
- 结果：注入 heading 后 RERANK_H all@5：P2R24 3→3、P2R27 4→8、P2R28 2→4；all@10 5→7、8→10、6→9；title-only top5/10 下降；P2R28 all@10 仍 9<BASE 11；FUSE_H 未在 all@5 覆盖 FUSE。三 bank n=10/12/13，post-hoc，无 p/CI/bootstrap。
- 边界：不称修复/提升/因果/泛化/验证/accuracy；不把 P2R-28 下滑归因单一因素；不并池；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-29 完成：reranker 输入格式配对消融（post-hoc；2026-12-30）
- 发现 reranker body-only 输入与 dense/BM25 heading+body 不一致；固定 BASE top100，三 bank 比较 BASE/RERANK(冻结)/RERANK_H/FUSE/FUSE_H。
- RERANK_H all@5：P2R24 3→3、P2R27 4→8、P2R28 2→4；all@10 5→7、8→10、6→9；P2R28 all@10 仍 9<BASE 11；FUSE_H all@5 3/3/2 未覆盖 FUSE 4/3/3。
- 候选级 Δrank 中位 +1、top5 进出 15/18/23；title-only top5/10 下降；token>512=0；稳定性 maxdiff≤1.97e-6。
- 边界：post-hoc 诊断不可归因/修改历史结论；不称修复/验证/泛化/accuracy/因果；confirmatory_supported=0。
- 下一步：若采用 heading+body reranker 输入，需新预注册在新语料/多快照上固定管线并与当前 body-only 对比，同时报告 FUSE 交互；不据本诊断直接改主结果；维持所有结论探索性。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十五次：P2R-29 reranker 输入格式消融）
- 发现 eval_p2r16_heldout.py reranker 输入仅 body，而 dense/BM25 含 heading；README question+document。固定 BASE top100 三 bank（P2R-24/27/28）配对 body vs heading+body。
- RERANK_H all@5 3/8/4（RERANK 3/4/2；BASE 1/3/3）；all@10 7/10/9（RERANK 5/8/6；BASE 5/7/11）；FUSE_H 3/3/2（FUSE 4/3/3）。
- 候选级 Δrank 中位 +1、p95 +29/+33/+39；top5 进出 15/18/23；title-only top5/10 2/7、3/15、6/16；token>512=0；稳定性 maxdiff≤1.97e-6。
- 边界：post-hoc、三 bank 不可并池、n 10/12/13、无 p；不称修复/验证/泛化/accuracy/因果；confirmatory_supported=0。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
