# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 63. 追记：P2R-37 body-only 索引检验扩至 P2R-31 新快照 bank（n=9；post-hoc；2026-12-30）
- 预注册 `p2r37_prereg.md`（bodyonly_index_extension_p2r31；P2R-31 bank n=9/18 units，DB rag_p2r31_corpus_bge.db 744 chunks：title139/body605，MiniLM token max230≤256，gold acceptable∩title=0；从零重建 full（BASE/RERANK/FUSE）与 body-only（BASE_nf/RERANK_nf/FUSE_nf，BM25 body IDF）；正控仅比冻结 p2r31_results rows top5/top10 IDs（逐 query 三臂全同，未存 full-100 raw/分数，称“仅 top5/10 逐条相同、非等价/复现”）；reranker token max237、乱序 maxdiff 1.61e-6、候选100；无 p/CI/bootstrap；confirmatory_supported=0）。（preflight/manifest_pre 于运行后补录，源哈希未变；prereg 先行。）
- 结果（n=9）：BASE all@5/10 5/7、BASE_nf 6/7；RERANK 5/9、RERANK_nf 4/9；FUSE 5/8、FUSE_nf 6/8；micro 77.78/83.33/66.67/66.67/77.78/83.33；any 9/9/7/8/9/9；docrep 6/7/9/8/8/9；cand_all 9；title@5 nf 全 0（top10 亦 0）。
- 配对 all@5（full→nf）：BASE 1/8/0（C013 升）；RERANK 0/8/1（C005 降）；FUSE 1/8/0（C002 升）；all@10 三对均 0/9/0。
- 六 bank 并列（P2R-34 五 + P2R-37；不 pool）：BASE_nf−BASE all@5 +2,+1,+1,0,+1,+1（5升/1平/0降）；RERANK_nf−RERANK +1,0,+1,+2,0,−1（3/2/1）；FUSE_nf−FUSE +1,0,−1,0,+1,+1（3/2/1）；all@10 BASE 3/3/0、RERANK 0/6/0、FUSE 1/5/0。
- 边界：P2R-31 为第六 bank 首次使 RERANK_nf all@5 出现 −1 → “body-only 对 RERANK 不降”在六 bank 不成立；六 bank post-hoc/旧4同库+新2/不独立/n8–24；不称修复/提升/验证/确认/泛化/复现/等价；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 89. P2R-37 审计与定义边界（2026-12-30）
- P2R-31 n=9：full 三臂 top5/10 逐条等于冻结 rows（有限正控；非等价/复现）；token 230/237；乱序 1.61e-6；title@5/10 nf=0；gold acceptable∩title=0（18 units）。
- 结果：BASE 5→6、RERANK 5→4（C005 降）、FUSE 5→6 all@5；all@10 全平；六 bank 并列 BASE 5/1/0、RERANK 3/2/1、FUSE 3/2/1。
- 边界：post-hoc；preflight/manifest 后补录（源未变）；六 bank 不独立不 pool；无 p/CI/bootstrap；不称修复/提升/验证/确认/泛化/复现/等价；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-37 完成：body-only 索引检验扩至 P2R-31（n=9；post-hoc；2026-12-30）
- P2R-31 n=9：BASE 5/7→BASE_nf 6/7；RERANK 5/9→RERANK_nf 4/9（C005 降）；FUSE 5/8→FUSE_nf 6/8（C002 升）；all@10 全平。
- 六 bank 并列（不 pool）：BASE_nf all@5 5升/1平/0降；RERANK_nf 3/2/1；FUSE_nf 3/2/1；all@10 BASE 3/3/0、RERANK 0/6/0、FUSE 1/5/0。
- 结论：body-only 索引（剔 title-only + BM25 body IDF）对 BASE 在六 bank 无降、5 升；对 RERANK/FUSE 出现降例（P2R-31 C005；P2R-24 C004），不能称修复/提升；未来若采用应作为语料构建修复（不生成 title-only chunk）而非检索算法结论；仍需新预注册多快照。
- 边界：post-hoc；不独立不 pool；无 p/CI/bootstrap；不称验证/确认/泛化/复现/等价；confirmatory_supported=0。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第七十三次：P2R-37 P2R-31 body-only 扩展）
- P2R-31 n=9；full 重建 top5/10 与冻结 rows 逐条同（有限正控）；token230/237；乱序1.61e-6；nf title@5/10=0。
- BASE 5/7→6/7；RERANK 5/9→4/9（C005降）；FUSE 5/8→6/8（C002升）；all@10 全平；六 bank BASE 5/1/0、RERANK 3/2/1、FUSE 3/2/1。
- 边界：post-hoc、不 pool、无 p；不称修复/提升/验证/确认/泛化/等价；confirmatory_supported=0。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
