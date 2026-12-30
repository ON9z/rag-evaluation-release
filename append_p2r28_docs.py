# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 54. 追记：P2R-28 新外部语料检索检查点（2026-12-30 UTC 快照；150 docs/760 chunks；20 对→13 clean；2026-12-30）
- 预注册 `p2r28_prereg.md`（new_external_corpus_retrieval_checkpoint_dec2026；arXiv API 2026-12-30 UTC 快照 cs.CL/cs.LG/cs.CV/cs.AI/cs.IR 各 top40=200 条；原始 XML 冻结；canonical id/标题/摘要指纹去重 vs 949 旧池；fetch 内重复 33→167→冻盐哈希截 150（各类目 32/32/29/23/34）；新 DB rag_p2r28_corpus_bge.db 760 chunks（P2R-9B 500/100 同代码，bge-small-zh-v1.5 嵌入）；新 DB 余弦贪心 20 对（cos .839–.883，40 docs）；DeepSeek 作者 5 批×4；确定性 gate（含 title-only quote 检查）；DeepSeek clean audit（同族披露）；<8 Stop；译 EN；冻结检索栈 BASE/RERANK/FUSE；all@5 primary；无 p/CI/bootstrap；confirmatory_supported=0）。
- 损耗：抓取 200→missing 0→dup_within 33→旧池匹配 0→截 150（去重后 167，截 17）；20 对→usable 13（unusable C002,C004,C005,C007,C012,C017,C018）→det pass 13→audit PASS 13→eligible 13（0 命中 0；multi units 4：C006-B,C009-A,C013-A,C020-B）。author 5/5 首次通过；audit 3 批首次通过；翻译 13/13 QA 过（C019 LLM 在 LLM-based 中，连字符切分误报经子串复核）；检索 maxdiff 7.75e-7、ties 6、token>512=0、候选 100 unique、B/N=100/760。
- 结果（n=13，units=26）：BASE all@5 3/13、all@10 11/13、micro 53.85%、any 11、docrep 11、cand_all 13；RERANK 2/13、6/13、50.00%、11、13、13；FUSE 3/13、10/13、53.85%、11、13、13。配对 all@5：BASE→RERANK improved 1（C016）/same 10/worse 2（C006,C015）；BASE→FUSE improved 2（C013,C016）/same 9/worse 2（C006,C015）；RERANK→FUSE improved 1（C013）/same 12/worse 0。
- 敏感性：cos≥.86 n=3：BASE all@5 1、RERANK 0、FUSE 0；all@10 3/1/1；剔 multi n=9：all@5 1/1/1、all@10 7/3/7；LOO all@5 BASE 2–3、RERANK 1–2、FUSE 2–3。
- 边界：单快照 5 类 top-40、非随机/非代表；DeepSeek 兼作者/审计/翻译（同族）；无 human/第三家族；无回译；新 DB 池大小不同（760 vs 1241）；与旧 bank/P2R-24/P2R-27 仅并列不 pool；n=13 单条 7.7pp；不称独立/外部验证/复现/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 80. P2R-28 新语料审计与定义边界（2026-12-30）
- 语料：200 原始（5 类×40，2026-12-24…28 提交）→去重 33、旧池（949 ids/951 titles/949 fps）匹配 0→167→冻盐截 150 docs→760 chunks 新 DB；旧 DB 哈希未变；与旧池 id/title/fp 零交；新语料单快照/固定类目/非随机。
- 损耗/结果：20 对→usable 13→det 13→audit PASS 13→eligible 13（multi 4 units）；all@5 BASE 3/RERANK 2/FUSE 3；all@10 11/6/10；micro 53.85/50/53.85%；docrep 11/13/13；cand_all 13/13/13（B/N=100/760）；配对 BASE→RERANK +1/2；BASE→FUSE 2/2；RERANK→FUSE 1/0。
- 边界：RERANK all@10 低于 BASE/FUSE 仅描述（新 DB/新语料/翻译/同族等混淆不可归因）；DeepSeek 作者=审计=翻译同族；无 human/第三家族；n=13；无 p/CI/bootstrap；与旧 bank 不同库不同 n 仅并列不 pool/比差值；不称独立/外部验证/复现/泛化/accuracy/因果；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-28 完成：新外部语料检索检查点（2026-12-30 UTC；150 docs/760 chunks；n=13；2026-12-30）
- 新快照 200→去重 33→旧池 0→截 150 docs；新 DB 760 chunks；20 对（cos .839–.883）→usable 13→audit PASS 13→eligible 13（multi 4 units）。
- 检索 n=13：BASE all@5 3、RERANK 2、FUSE 3；all@10 11/6/10；micro 53.85/50/53.85%；docrep 11/13/13；cand_all 13/13/13；配对 BASE→RERANK +1/2、BASE→FUSE 2/2、RERANK→FUSE 1/0。
- 敏感性：cos≥.86 n=3 1/0/0；剔 multi n=9 1/1/1（all@10 7/3/7）；LOO BASE 2–3、RERANK 1–2、FUSE 2–3。
- 边界：单快照、非随机/非代表；DeepSeek 同族作者/审计/译；无 human/回译；新 DB 池大小不同；与旧 bank 仅并列不 pool；n=13；不称独立/外部验证/复现/泛化/accuracy/因果/reranker 有效；confirmatory_supported=0。
- 下一步：停止再抓快照小样本；若要确认性结论需预注册多快照/更大规模 + 独立 author/gate/judge + human 锚；当前所有 retrieval/answer 结论均为探索性描述，维持 confirmatory_supported=0。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十四次：P2R-28 新语料检索）
- 抓取 5 类×40=200（2026-12-24…28 提交）；去重 33；旧池 0；截 150 docs；新 DB 760 chunks；20 对（cos .839–.883）；DeepSeek 作者 5/5；gate 13 pass；audit 13/13；译 13/13；检索冻结栈。
- 结果 n=13：BASE all@5 3、RERANK 2、FUSE 3；all@10 11/6/10；micro 53.85/50/53.85%；docrep 11/13/13；配对 +1/2、2/2、1/0；cos≥.86 n=3 1/0/0；剔 multi n=9 1/1/1（all@10 7/3/7）。
- 边界：单快照/非随机；DeepSeek 同族；无 human/回译；新 DB/池大小不同；n=13；与旧 bank 不 pool；不称独立/外部验证/复现/泛化/accuracy/因果；confirmatory_supported=0。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
