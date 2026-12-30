# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 53. 追记：P2R-27 新 doc 配对扩样（DeepSeek 作者；20 对→12 clean；2026-12-30）
- 预注册 `p2r27_prereg.md`（new_doc_pair_expansion_deepseek_author_retrieval_checkpoint；ext DB 255−pairs40 70（含 bank 43）−P2R-24 32=153 docs；同存储 bge-small-zh-v1.5 均值归一化余弦降序不重叠贪心 20 对，cos .854–.874，40 docs 零重叠；pairs20 sha 9f8b50e…；DeepSeek 作者 5 批×4 全首次通过；确定性 gate；DeepSeek clean audit（同族披露）3 批×4 全 PASS；<8 Stop；译 EN DeepSeek 12/12 QA；冻结检索栈 BASE/RERANK/FUSE；v3 units=24；无 p/CI/bootstrap；confirmatory_supported=0）。
- 损耗：20 pairs → usable 16（unusable 4：C006,C008,C013,C017）→ deterministic pass 12（excl 4：C002 answer_label、C010 quote1_len、C011 quote2_len、C015 query_quote_lcs）→ audit PASS 12 → eligible 12（0 命中 0；multi units 4：C003-A[497,498]、C007-A[290,291]、C014-A[64,65]、C014-B[60,61]）。检索 maxdiff 9.24e-7、top5 无差异、ties 8 sorted、token>512=0。
- 结果（n=12，units=24）：BASE all@5 3/12、all@10 7/12、micro 58.33%、any 11、docrep 9、cand_all 11；RERANK 4/12、8/12、58.33%、10、11、11；FUSE 3/12、7/12、58.33%、11、11、11。配对 all@5：BASE→RERANK improved 1（C004）/same 11/worse 0；BASE→FUSE 0/12/0；RERANK→FUSE 0/11/1（C004 变差）。
- 敏感性：cos≥.86 n=8：BASE all@5 2、RERANK 3、FUSE 2；all@10 5/5/4；micro 56.25/68.75/62.5；剔除 multi（n=9）：BASE 1、RERANK 2、FUSE 1；LOO all@5 BASE 2–3、RERANK 3–4、FUSE 2–3。
- 边界：cos 更低/标题异质、20 对是同一相似排序续段；DeepSeek 兼作者/审计/翻译（非独立，clean 率可能偏高）；无 human/第三家族；翻译无回译；n=12 单条 8.3pp；与 P2R-24（n=10，Hy4.1 作者，cos .875–.921）仅并列不 pool；不称复现/验证/泛化/accuracy/因果/趋势/reranker 有效；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 79. P2R-27 扩样审计与定义边界（2026-12-30）
- 池核对：255−70−32=153；20 对 40 docs 零重叠、零旧/pairs40/P2R-24 重叠；cos .854–.874；与 P2R-24 非复现/非同质，仅并列。
- 损耗 20→usable 16→det 12→audit PASS 12→eligible 12（multi 4 units；quote 单 chunk 20/24）；检索栈冻结，maxdiff 9.24e-7；v3 定义 all@5/10、micro 2n、any、docrep、cand_all。
- 结果：BASE 3/RERANK 4/FUSE 3 all@5；BASE→RERANK +1（C004）、BASE→FUSE 0、RERANK→FUSE −1（C004）；all@10 7/8/7；micro 均 58.33%；docrep 9/11/11；与 P2R-24 数值方向不同（P2R-24 FUSE 4>RERANK 3>BASE 1），仅描述。
- 边界：DeepSeek 作者=审计=翻译同族；无 human/第三家族；翻译无回译；cos 低/异质；n=12；无 p/CI/bootstrap；不称验证/独立/复现/泛化/accuracy/因果；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-27 完成：新 doc 配对扩样（DeepSeek 作者，20 对→12 clean；2026-12-30）
- 20 新配对（cos .854–.874，40 新 docs）；DeepSeek 作者/审计/翻译（同族披露）；损耗 20→usable 16→det 12→audit PASS 12→eligible 12；多 chunk units 4。
- 检索 n=12：BASE all@5 3、RERANK 4、FUSE 3；all@10 7/8/7；micro 均 58.33%；docrep 9/11/11；配对 BASE→RERANK +1（C004）、BASE→FUSE 0、RERANK→FUSE −1（C004）。
- 敏感性：cos≥.86 n=8：2/3/2；剔 multi n=9：1/2/1；LOO BASE 2–3、RERANK 3–4、FUSE 2–3。
- 边界：同 corpus、cos 更低异质、续段配对；DeepSeek 同族审计；无 human/回译；n=12；与 P2R-24 只并列不 pool；不称复现/验证/泛化/accuracy/因果/reranker 有效；confirmatory_supported=0。
- 下一步：池内剩余 docs 余弦继续下降，继续在 255 池扩样收益递减；若要真正突破需新语料（新 arXiv 文档/主题）+ 预注册规模与独立 author/gate/judge 锚；或在 P2R-27 n=12 做 answer-layer 但仅描述；停止将小样本方向差异当结论。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十三次：P2R-27 扩样）
- 预注册 p2r27_prereg.md；153 docs 余池取 20 对（cos .854–.874，40 docs）；DeepSeek 作者 5/5、gate 12 pass、audit 12/12 PASS、译 12/12；检索冻结栈。
- n=12：BASE all@5 3、RERANK 4、FUSE 3；all@10 7/8/7；micro 均 58.33%；docrep 9/11/11；配对 +1（C004）/0/−1（C004）；cos≥.86 2/3/2；multi 剔 1/2/1。
- 边界：DeepSeek 同族作者/审计/译；无 human；cos 低异质；n=12；与 P2R-24 不 pool；不称复现/验证/泛化/accuracy/因果；confirmatory_supported=0；下一步新语料或停扩样。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
