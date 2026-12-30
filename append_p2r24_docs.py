# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 50. 追记：P2R-24 新 doc 配对 + Hy4.1 出题的检索检查点（2026-12-29）
- 预注册 `p2r24_prereg.md`（new_doc_pair_mini_bank_retrieval_checkpoint；ext DB 255 docs 排除 P2R-10 bank 43 docs 与 p2r10_pairs40 docs → 185 docs；存储 bge-small-zh-v1.5 512 维均值归一化余弦降序不重叠贪心取 16 对（cos .875–.921，32 docs 零重叠；pairs16 sha 440d336f…；A/B_text 用 p2r9b_ext_docs 原始全文）；Hy4.1 WorkBuddy 4 批×4 出题；确定性 gate + DeepSeek clean audit PASS；DeepSeek 译 EN；冻结检索栈 BASE/RERANK/FUSE；units=2 quotes/query；all@5 primary；无 p/CI/bootstrap；confirmatory_supported=0）。
- 损耗：16 pairs → author usable 10（unusable 6：C001/C002/C005/C006/C007/C008）→ deterministic pass 10（0 excluded）→ DeepSeek audit PASS 10 → eligible 10（每 unit quote 在 doc chunk body N 匹配恰 1 chunk，20/20；无 multi/0 命中）。author batch1 首次解析失败重试 1 次通过，batch2–4 首次通过；audit 2 批首次通过；translation 10/10，QA 无 CJK/无缺 token/无新数字。检索 maxdiff 1.97e-6、top5 无差异、ties 11 sorted、token>512=0、candidate 100 unique。
- 结果（n=10，units=20）：BASE all@5 1/10、all@10 5、micro 45%、any 8、docrep 5、cand_all 9；RERANK 3/10、5、60%、9、8、9；FUSE 4/10、6、60%、8、9、9。配对 all@5：BASE→RERANK improved 2（C010,C016）/same 8/worse 0；BASE→FUSE improved 3（C010,C014,C016）/same 7/worse 0；RERANK→FUSE improved 1（C014）/same 9/worse 0。
- 敏感性：cos≥.90 子集 n=2（C003,C004）：三臂 all@5=1、micro BASE 75/RERANK 50/FUSE 50；LOO all@5 范围 BASE 0–1、RERANK 2–3、FUSE 3–4；multi 无。
- 边界：配对非随机高相似、同 corpus、作者 Hy4.1 见文本、audit/翻译 DeepSeek（不同家族）、无 human、翻译无回译、每 unit 单 chunk、candidate_all 9/10（池上界非 recall）；n=10 单条=10pp；与旧 bank 仅数值并列不 pool；不称独立/外部/验证/复现/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 76. P2R-24 新 doc mini-bank 审计与定义边界（2026-12-29）
- 修正硬伤：旧 pairs16 用 body-chunks join 非真全文（重叠/断词），已改用 p2r9b_ext_docs 原始全文并锁 hash；quote 匹配用 N=NFKC→casefold→去空白，在 doc chunk body 中恰 1 chunk（20/20）；acceptable 以 v3 unit 原子；all@5/10、micro=2n、any、docrep、candidate_all 分母/定义按 definitions_v3。
- 结果：BASE 1/10、RERANK 3/10、FUSE 4/10 all@5；BASE→RERANK +2、BASE→FUSE +3、RERANK→FUSE +1，均无 worse；all@10 5/5/6；micro 45/60/60%；docrep 5/8/9。
- 边界：非随机 cos≥.875 配对（185 pool 中 16 对，32 docs 未入旧 bank/pairs40）；同 corpus；Hy4.1 作者；DeepSeek audit/译；无 human/回译；n=10；无 p/CI/bootstrap；不称验证/独立/复现/泛化/accuracy/因果；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-24 完成：新 doc 配对 + Hy4.1 出题检索检查点（2026-12-29）
- 185 未入旧 bank/pairs40 docs 中取 16 个高相似不重叠新配对（32 docs，cos .875–.921）；Hy4.1 出题；损耗 16→usable 10→det 10→audit PASS 10→eligible 10（20 units 全单 chunk）。
- 检索 n=10：BASE all@5 1、RERANK 3、FUSE 4；all@10 5/5/6；micro 45/60/60%；docrep 5/8/9；cand_all 9/9/9；配对 BASE→RERANK +2（C010,C016）、BASE→FUSE +3（C010,C014,C016）、RERANK→FUSE +1（C014），均无 worse；cos≥.90 n=2 三臂 all@5=1。
- 边界：非随机高相似配对、同 corpus、Hy4.1 作者、DeepSeek audit/译（无回译）、无 human、n=10、单条 10pp；与旧 bank 只并列不 pool；不称验证/复现/泛化/accuracy/因果/reranker 有效；confirmatory_supported=0。
- 下一步（新预注册 P2R-25）：在 P2R-24 新 bank 上做 answer-layer 检查点（Hy4.1 作者 gold 与 DeepSeek generator 跨家族；DeepSeek D1×3 + Hy4.1 H1×2；n=10）；或先扩新配对到 ~20+ queries 再评估；仍非独立/非盲/无 human；不称验证/确认/泛化。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-29（第六十次：P2R-24 新 doc 配对 Hy4.1 出题检索检查点）
- 预注册 p2r24_prereg.md；185 docs（ext DB 排除 bank/pairs40）→16 新配对（cos .875–.921，32 docs）；Hy4.1 4 批×4 出题（batch1 重试 1 次）；确定性 gate 10 pass（6 unusable）；DeepSeek audit 10/10 PASS；翻译 10/10 QA 过；检索冻结栈 BASE/RERANK/FUSE（maxdiff 1.97e-6，token>512=0）。
- 结果 n=10：all@5 BASE 1、RERANK 3、FUSE 4；all@10 5/5/6；micro 45/60/60%；docrep 5/8/9；cand_all 9/9/9；配对 +2/+3/+1 无 worse；cos≥.90 n=2 all@5 均 1。
- 边界：非随机高相似、同 corpus、Hy4.1 作者、DeepSeek audit/译无回译、无 human、n=10；不称验证/复现/泛化/accuracy/因果；confirmatory_supported=0；下一步 P2R-25 新 bank answer-layer 或扩配对。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
