# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 60. 追记：P2R-34 剔除 title-only chunks 重建 body-only 检索索引的配对消融（post-hoc；2026-12-30）
- 预注册 `p2r34_prereg.md`（title_only_chunk_exclusion_retrieval_ablation；五 bank P2R-13 n24/P2R-16 n8/P2R-24 n10/P2R-27 n12（旧 DB 1241：title 253/body 988）/P2R-28 n13（新 DB 760：title 141/body 619），共 67 query-bank；金标 acceptable∩title=0；冻结臂 BASE/RERANK/FUSE vs body-only 重建臂 BASE_nf(dense+BM25_body重算IDF RRF)/RERANK_nf(body输入)/FUSE_nf(RRF60)；正控全 chunks：BASE ID 全等、RERANK 排序全等+全100分数 maxdiff=0.0、FUSE 全等（P2R13 FUSE 比 top5/10）；乱序 maxdiff≤2.68e-6；token max 255；无 p/CI/bootstrap；confirmatory_supported=0）。
- 结果（五 bank all@5/all@10，frozen→nf）：P2R13 BASE 6/16→8/17、RERANK 11/18→12/18、FUSE 10/18→11/19；P2R16 3/6→4/6、5/7→5/7、4/8→4/8；P2R24 1/5→2/5、3/5→4/5、4/6→3/6；P2R27 3/7→3/8、4/8→6/8、3/7→3/7；P2R28 3/11→4/12、2/6→2/6、3/10→4/10。
- 配对（frozen→nf all@5；improved/same/worse）：P2R13 BASE 2/22/0（HQ06,HQ09）、RERANK 1/23/0（HQ02）、FUSE 1/23/0（HQ18）；P2R16 BASE 1/7/0（HQ39）、RERANK 0/8/0、FUSE 0/8/0；P2R24 BASE 1/9/0（C014）、RERANK 1/9/0（C015）、FUSE 0/9/1（C004 降）；P2R27 BASE 0/12/0、RERANK 2/10/0（C009,C016）、FUSE 0/12/0；P2R28 BASE 1/12/0（C020）、RERANK 0/13/0、FUSE 1/12/0（C020）。all@10 见 results。
- bank 级（n=5 bank，不推断）：BASE→BASE_nf all@5 4升/1平/0降（+2,+1,+1,0,+1）、all@10 3/2/0；RERANK→RERANK_nf all@5 3/2/0（+1,0,+1,+2,0）、all@10 0/5/0；FUSE→FUSE_nf all@5 2/2/1（+1,0,−1,0,+1）、all@10 1/4/0。nf 臂 title_top5 恒 0；docrep 自动 non-title（如 P2R13 RERANK 23→21、P2R28 RERANK 13→12）。
- 订正：P2R-32 报告中 RERANK 仅靠 title-only 满足 docrep 的行数由 3/76 订正为 **5/76**（BASE 2/76、FUSE 3/76 不变；P2R32 报告/账本/审计已改）。
- 边界：post-hoc；五 bank 旧 DB 4 同库重叠、新 DB 1 库；不独立/不 pool；n=8–24；BM25 body 重算 IDF；dense/reranker 文本约定不变；只描述差异；不称修复/提升/验证/确认/泛化/准确率/因果/稳健；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 86. P2R-34 审计与定义边界（2026-12-30）
- 预注册先行；五 bank（n=67）都有 full-100 raw；正控全通过（BASE ID 全等、RERANK 排序全等+分数 maxdiff 0.0、FUSE 全等/top5-10、乱序 ≤2.68e-6、token≤255）；金标 acceptable∩title=0。
- 结果：body-only 索引（剔 title-only，BM25 IDF 重算）后 BASE all@5 4升/1平/0降、RERANK 3/2/0、FUSE 2/2/1（P2R24C004 降）；all@10 BASE 3/2/0、RERANK 0/5/0、FUSE 1/4/0；nf title_top5=0。
- 订正：P2R-32 RERANK title-only-only docrep 3/76→5/76。
- 边界：post-hoc、五 bank 旧4同库+新1库、n=8–24、无 p/CI/bootstrap；不称修复/提升/验证/确认/泛化/accuracy/因果/稳健；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-34 完成：剔除 title-only chunks 重建 body-only 索引（post-hoc；2026-12-30）
- 五 bank（67 query-bank；旧DB title253/body988；P2R28 title141/body619）；冻结 vs body-only 重建；正控全过（RERANK 分数 maxdiff 0.0、乱序≤2.68e-6、token≤255）。
- BASE all@5 4升/1平/0降（+2,+1,+1,0,+1）；RERANK all@5 3/2/0（+1,0,+1,+2,0）；FUSE all@5 2/2/1（P2R24C004 降）；all@10 BASE 3/2/0、RERANK 0/5/0、FUSE 1/4/0；nf title_top5=0。
- 订正 P2R-32 RERANK title-only docrep 3/76→5/76。
- 边界：post-hoc、五 bank 不独立不 pool、无 p/CI/bootstrap；不称修复/提升/验证/确认/泛化/accuracy/因果/稳健；confirmatory_supported=0。
- 下一步：body-only 索引方向（BASE/RERANK all@5 无降、4升/3升）仍 post-hoc；若采用需新快照预注册（固定索引定义/BM25 body IDF/正控/多快照）；否则维持描述性并收束。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第七十次：P2R-34 title-only 剔除重建索引）
- 五 bank（P2R13/16/24/27/28；n=67）；正控全过（BASE ID、RERANK 排序+分数 0.0、FUSE、乱序≤2.68e-6、token≤255）；金标 acceptable 无 title。
- BASE all@5 6→8、3→4、1→2、3→3、3→4（4升1平0降）；RERANK 11→12、5→5、3→4、4→6、2→2（3/2/0）；FUSE 10→11、4→4、4→3、3→3、3→4（2/2/1）。
- all@10 BASE 3/2/0、RERANK 0/5/0、FUSE 1/4/0；nf title_top5 0。
- 订正 P2R-32 RERANK title-only-only 3/76→5/76。
- 边界：post-hoc/五 bank 重叠/无 p；不称修复/提升/验证/确认/泛化/accuracy/因果/稳健；confirmatory_supported=0。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
