# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 47. 追记：P2R-21 context-aware rubric 重评 P2R-17C 五臂（2026-12-28/29）
- 预注册 `p2r21_prereg.md`（context_aware_answer_layer_arm_reevaluation；P2R-17C 五臂×24=120 冻结答案；复用 10×12 批/JID J001–J120；H0=P2R-17C Hy4.1 ref-only；H1=Hy4.1 context+明确化；D0=DeepSeek ref-only 旧 rubric；D2=DeepSeek context+旧 rubric 字面；D1=DeepSeek context+明确化；context=各臂生成时真实 passages，NO_CONTEXT=[]；120/120 与 gen prompts ref 一致；空 context 句；8 字段；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：DeepSeek D0/D2/D1 各 10 calls（30）+ Hy4.1 H1 10 calls；全部 attempt1 valid、retries=0；120 unique jids；protected hashes 一致；selfcheck 通过。
- 臂 score2（2/1/0 见 results）：H0 1/9/13/15/19；H1 0/13/16/18/21；D0 5/7/12/14/20；D2 4/15/18/18/22；D1 3/14/17/18/20（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）。
- 迁移：H0→H1 15 升/101 同/4 降（NO_CONTEXT 2/19/3 mean −0.042；BASE 4/20/0；RERANK 4/19/1；FUSE 3/21/0；ORACLE 2/22/0）；D0→D2 26/92/2（NO_CONTEXT 0/22/2 −0.125；BASE 10/14/0 +0.667；RERANK 7/17/0 +0.458；FUSE 7/17/0 +0.333；ORACLE 2/22/0 +0.167）；D2→D1 4/111/5（NO_CONTEXT 4/19/1 +0.125；BASE 0/23/1 −0.042；RERANK 0/23/1 −0.042；FUSE 0/24/0；ORACLE 0/22/2 −0.083）；D0→D1 26/91/3。D2 vs D1 score 相同 111/120（非 120/120）。
- 一致性：H1_vs_D1 exact 109/120=90.83%、adj 119/120=99.17%、direction 112/120=93.33%、QWK 0.875（线性 .8529，无权 .8343；marginals H1 14/38/68 vs D1 12/36/72）；H0_vs_D0 exact 91/120=75.83%、QWK 0.6357。H1/D1 11 分歧（含 HQ20 ORACLE2 H1=2/D1=0 gold-context 冲突）。
- 配对臂间（H1）：BASE→RERANK 13→16（4/19/1）；BASE→FUSE 13→18（5/18/1）；RERANK→FUSE 16→18（2/21/1）；BASE→ORACLE2 13→21（10/12/2）；FUSE→ORACLE2 18→21（6/15/3）。D1 同向：14→17、14→18、17→18、14→20、18→20。
- coverage×score2：H1 cov1 score<2 仅 ORACLE2 3/24；cov0 score2 BASE 7/RERANK 5/FUSE 8；D1 ORACLE2 4/24、cov0 score2 BASE 8/RERANK 6/FUSE 8 ⇒ 仅本样本描述 all@5 非 score2 必要/充分。
- 边界：旧 ref-only 条件下 D0 非 oracle 臂多 0（BASE 8/RERANK 5/FUSE 4）；给 context 后 D2 这些 0 消失、score2 上调；NO_CONTEXT 无上调（H1 0/11/13；D1 3/10/11）；但 D2→D1 在 context 臂 0 升/4 降、NO_CONTEXT 4 升/1 降 ⇒ rubric 明确化有小效应；不能称 context 效应因果/更准/原判错；同 prompt 抖动参照 P2R-20 C1；DeepSeek=generator 家族、Hy4.1=clean gate 家族、LLM gold、无 human、n=120 非独立；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 73. P2R-21 context-aware 五臂重评审计与定义边界（2026-12-28/29）
- 定义：answer score=2 是 context-aware rubric 下与 LLM gold 核心等价且允许 context 支持细节的 LLM-judge 分数，不是 answer accuracy/fact correctness；`hallucinated_or_unsupported` 操作化为 relative to given context+gold（RAGAS 2309.15217 区分 faithfulness to retrieved context 与 answer relevance）；空 context 的 NO_CONTEXT 由空列表+句说明披露；gold–context 冲突不记 hallucination、score 以 gold 核心为准（HQ20 ORACLE2 H1=2/D1=0 显示 judge 对冲突解释仍分歧）。
- 结果：H1_vs_D1 exact 109/120（QWK .875）vs H0_vs_D0 91/120（.6357）；旧 ref-only D0 非 oracle 臂多 0（BASE 8/RERANK 5/FUSE 4），context 后 D2 0 消失、score2 上调 7/12/14→15/18/18；H1 相对 H0 15 升/4 降；NO_CONTEXT 在 H1/D1 为 0/3 score2。
- rubric 措辞：P2R-20 C2=C3 48/48 在此不复现为 120/120——D2_vs_D1 111/120（4 升/5 降，NO_CONTEXT 4 升/1 降；context 臂 0 升/4 降）⇒ “措辞完全无效”不成立；仅能说效应小且臂异质。
- coverage：H1/D1 下 ORACLE2 cov1 仍 3/24、4/24 score<2；BASE/RERANK/FUSE cov0 仍可 score2（H1 7/5/8；D1 8/6/8）⇒ all@5 非 score2 必要/充分（仅本样本；ORACLE2 无 cov0）。
- 统计边界：exact counts；无 p/CI/bootstrap；n=120=24pid×5臂非独立；context 长度/空/块数暴露臂；无重测（抖动参照 P2R-20 C1 17/48）；DeepSeek=generator、Hy4.1=clean gate、LLM gold、非 human；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-21 完成：context-aware 重评 P2R-17C 五臂（2026-12-28/29）
- 120 items（5 臂×24）经 H1（Hy4.1 ctx+明确化）、D0（DS ref-only）、D2（DS ctx+旧 rubric）、D1（DS ctx+明确化）重评；50 calls 全 attempt1 valid。
- 各臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：H0 1/9/13/15/19；H1 0/13/16/18/21；D0 5/7/12/14/20；D2 4/15/18/18/22；D1 3/14/17/18/20。
- 迁移：H0→H1 15 升/101 同/4 降；D0→D2 26/92/2（非 oracle 臂 score2 上调、0 消失）；D2→D1 4/111/5（111/120 相同；NO_CONTEXT 4 升/1 降，context 臂 0 升/4 降）；D0→D1 26/91/3。
- 一致性：H1_vs_D1 exact 109/120=90.83%、adj 119/120、dir 112/120、QWK .875；H0_vs_D0 91/120=75.83%、QWK .6357。11 条分歧含 HQ20 ORACLE2 gold-context 冲突。
- 配对臂间 H1：BASE→RERANK 13→16（4/19/1）、BASE→FUSE 13→18（5/18/1）、RERANK→FUSE 16→18（2/21/1）、BASE→ORACLE2 13→21（10/12/2）、FUSE→ORACLE2 18→21（6/15/3）；D1 同向但幅度略小。
- coverage：H1/D1 下 ORACLE2 cov1 仍 3/24、4/24 score<2；BASE/RERANK/FUSE cov0 仍可 score2（H1 7/5/8；D1 8/6/8）⇒ all@5 非 score2 必要/充分（仅本样本）。
- 判断：context-aware judge 使两 families 更一致（109/120）、旧 ref-only 下非 oracle 臂的低分部分来自模板未给 context；但 rubric 明确化在空 context 臂/少数漏点项仍有 9/120 变动；无 accuracy/因果/确认；confirmatory_supported=0。
- 下一步（新预注册 P2R-22）：先量 context-aware 同 prompt 重测抖动（重复 D1/H1 或子集；参照 C1 17/48）再判 D2→D1/臂间小差异是否可分辨；加 human anchor 校准子集（rubric 干预、非 persona）与第三 judge 家族；新独立 bank/corpus 前不做确认性推断。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-29（第五十七次：P2R-21 context-aware 五臂重评）
- 文献：RAGAS arXiv 2309.15217（reference-free RAG evaluation；faithfulness to retrieved context vs answer relevance）、G-Eval 2303.16634、MT-Bench 2306.05685。
- 预注册 p2r21_prereg.md；120 items 5 臂；H0/H1/D0/D2/D1；50 calls 全 attempt1 valid；selfcheck 通过；report scan 通过。
- 结果：H1_vs_D1 exact 109/120=90.83%、adj 99.17%、dir 93.33%、QWK .875（H0_vs_D0 91/120、.6357）。臂 score2 H0 1/9/13/15/19；H1 0/13/16/18/21；D0 5/7/12/14/20；D2 4/15/18/18/22；D1 3/14/17/18/20。H0→H1 15/101/4；D0→D2 26/92/2；D2→D1 4/111/5；D0→D1 26/91/3。
- coverage：H1/D1 ORACLE2 cov1 score<2 3/4；cov0 score2 BASE 7/8、RERANK 5/6、FUSE 8/8 ⇒ all@5 非必要/充分（仅本样本）。
- 边界：LLM gold/judge、DeepSeek=generator、n 非独立、无 p/CI/bootstrap、无 human；confirmatory_supported=0；下一步 P2R-22 context-aware 重测抖动 + human anchor 子集 + 第三家族。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
