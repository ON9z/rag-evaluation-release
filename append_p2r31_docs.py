# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 57. 追记：P2R-31 新快照前瞻检验 heading+body reranker（primary all@10；2026-12-30）
- 预注册 `p2r31_prereg.md`（new_snapshot_heading_reranker_prospective_check；5类 cs.CL/LG/CV/AI/IR 各 start=40/80 两页 max40=400 raw，XML 冻结；旧池 1099 ids（ext255∪p2r9_ext364∪arxiv_public330∪P2R-28 150）；400→dup 49→old_id 29→322→盐哈希截 150（截172；类目 38/38/33/21/20；published 12-21…28）；新 DB 744 chunks；20 对（cos .834–.883）；DeepSeek 作者 5/5；gate usable 9/20（unusable 11）；audit 2 批 9/9 PASS；eligible 9（0 命中 0；multi 1：C002-A[537,538]）；译 9/9；冻结栈 BASE/RERANK(body)/RERANK_H(heading+body)/FUSE/FUSE_H；primary all@10 RERANK_H vs RERANK；无 p/CI/bootstrap；confirmatory_supported=0）。
- 结果（n=9，units=18）：BASE all@5 5、all@10 7；RERANK 5/9；RERANK_H 6/9；FUSE 5/8；FUSE_H 6/7；micro 77.78/66.67/83.33/77.78/83.33%；any 9/7/9/9/9；docrep 6/9/8/8/8；cand_all 9/9/9/9/9；title@5/10 3/11、9/13、3/10、6/12、2/12。
- Primary all@10 RERANK→RERANK_H：**0 升/9 同/0 降**（9→9）。Secondary all@5：2 升（C002,C006）/6 同/1 降（C005）（5→6）；BASE→RERANK all@5 3/3/3；BASE→RERANK_H 2/6/1；BASE→FUSE 2/5/2；RERANK_H→FUSE_H 0/9/0；all@10 BASE→RERANK 2/7/0、BASE→RERANK_H 2/7/0、BASE→FUSE 1/8/0、RERANK_H→FUSE_H 0/7/2。
- 候选级 900 对：Δscore 中位 −2.83e-6、p95 +0.000383、正/负/零 230/669/1；Δrank 中位 0、p95 +38、top5 进出 16/16、top10 27/27；token max body 237/H 248；乱序 maxdiff 9.54e-7/6.40e-10；P2R-28 正控通过。剔 title-only 后 all@5/10：BASE 5/7、RERANK 5/9、RERANK_H 6/9、FUSE 6/8、FUSE_H 6/8。
- 六 bank 并列（RERANK→RERANK_H all@10 差）：P2R-13 +3、P2R-16 0、P2R-24 +2、P2R-27 +2、P2R-28 +3、P2R-31 0（n=24/8/10/12/13/9；不 pool）。
- 边界：新快照非随机/非代表、单批；DeepSeek 同族作者/审计/译；无 human/回译；n=9 单条 11.1pp；新 DB 不同；不称确认/验证/复现/泛化/accuracy/因果/提升/修复；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 83. P2R-31 新快照检验审计与定义边界（2026-12-30）
- 预注册先行；抓取 10 页每页40、同类页间无重复；400→49 dup→29 old_id→322→截150；旧池零 title/fp 匹配；新 DB 744 chunks；eligible 9。
- 结果：primary all@10 RERANK_H vs RERANK 9→9（0/9/0）；secondary all@5 5→6（2升1降）；BASE 5/7、FUSE 5/8；六 bank all@10 差 +3,0,+2,+2,+3,0。
- 含义边界：新快照上未观察到前五 bank 的 all@10 方向；n=9、单快照、同族作者/审计/译、非随机；不称确认/验证/复现/泛化/accuracy/因果/修复；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-31 完成：新快照前瞻检验 heading+body reranker（2026-12-30）
- 新快照 400 raw→去重 322→截 150 docs；新 DB 744 chunks；20 对→usable 9→audit PASS 9→eligible 9。
- n=9：BASE all@5 5/all@10 7；RERANK 5/9；RERANK_H 6/9；FUSE 5/8；FUSE_H 6/7；primary all@10 RERANK_H vs RERANK 0 升/9 同/0 降；secondary all@5 2 升/6 同/1 降。
- 六 bank 并列 all@10 差 +3,0,+2,+2,+3,0（不 pool）；新快照未观察到前五 bank 方向。
- 边界：n=9、单快照、非随机、DeepSeek 同族；不称确认/验证/复现/泛化/accuracy/因果/修复；confirmatory_supported=0。
- 下一步：停止 post-hoc 调 reranker 输入；若采用 heading+body 管线需多快照预注册 + 独立 author/audit/judge；当前所有 retrieval/answer 结论维持探索性描述。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十七次：P2R-31 新快照前瞻）
- 预注册 p2r31_prereg.md；5类 start=40/80 两页=400 raw；dup 49、old_id 29；322→截150；新DB 744 chunks；20对→usable 9→audit 9 PASS→eligible 9；译 9/9。
- 结果：BASE 5/7、RERANK 5/9、RERANK_H 6/9、FUSE 5/8、FUSE_H 6/7（all@5/all@10）；primary all@10 RERANK→H 0/9/0；all@5 2/6/1（C002,C006升；C005降）。
- 六 bank all@10 差 +3,0,+2,+2,+3,0；新快照上未观察到前五 bank 方向。
- 边界：n=9、单快照、DeepSeek 同族、非随机；不称确认/验证/复现/泛化/accuracy/因果/修复；confirmatory_supported=0；停止 post-hoc reranker 输入追调。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
