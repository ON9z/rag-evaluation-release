# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 49. 追记：P2R-23 Stop / P2R-23B Stop / P2R-23C P2R-16 未入 bank 8 查询 answer-layer 操作检查点（2026-12-29）
- **P2R-23 Stop**：预注册要求生成答案暴露词 0/8/臂；实际 3/40（BASE5 HQ38/HQ39、RERANK5 HQ38 含“未提供”）→ Stop，未 judge、未分析；`p2r23_stop_report.md`。
- **P2R-23B Stop**：首生成调用两次 rc=1 无输出；后核实为 runner 路径拼接 bug（目录 `p2r23b_gen_prompts/`、文件名仍 `p2r23_gen_*`，FileNotFoundError），非 API 故障；按 prereg Stop、无答案；`p2r23b_stop_report.md` 含追记。
- **P2R-23C 完成**：预注册 `p2r23c_prereg.md`（p2r16_excluded_answer_layer_checkpoint_n8；8 查询 HQ32–40、5 臂×8=40；context-aware 明确化 rubric 同 P2R-21 ctx_new；10×4 批 L001–L040 seed 20261254；DeepSeek D1a/D1b/D1c 3 runs + Hy4.1 H1a/H1b 2 runs；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：生成 10/10 attempt1 有效、暴露词 0/40；judge DeepSeek 30 calls + Hy4.1 20 calls；D1c batch8 parse 重试 1 次有效、H1a batch1 jid_mismatch:12 重试 1 次有效；其余首次；无 Stop；protected hashes 一致；selfcheck 通过。
- 各臂 score2（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）：D1a 0/5/6/6/7；D1b 0/5/6/6/8；D1c 0/4/6/6/7；H1a 0/4/5/5/7；H1b 0/4/5/5/7。score2/1/0 与 mean 见 `p2r23c_results.json`。
- 配对（n=8）：D1a NO→BASE 0→5（5/3/0，+1.000）；BASE→RERANK 5→6（3/4/1，+0.250）；BASE→FUSE 5→6（3/4/1，+0.250）；RERANK→FUSE 6→6（0/8/0，0）；BASE→ORACLE2 5→7（3/5/0，+0.375）；FUSE→ORACLE2 6→7（1/7/0，+0.125）。H1a 同向：NO→BASE 0→4（6/2/0）；BASE→RERANK/FUSE 4→5（3/4/1）；RERANK→FUSE 5→5（0/8/0）；BASE→ORACLE2 4→7（4/4/0）；FUSE→ORACLE2 5→7（2/6/0）。
- 一致性：D1 三次 exact 37/38/37 of 40（92.5/95.0/92.5%，QWK .9317/.9522/.9344）；H1a vs H1b 36/40=90.0%（QWK .9064）；H1 vs D1 34–36/40（85–90%，QWK .8613–.9042）；D1a vs H1a 36/40=90.0%，4 条分歧（HQ36 BASE/RERANK/FUSE D1a=2/H1a=1；HQ39 NO_CONTEXT D1a=1/H1a=0）。
- coverage×score2：D1a BASE5 cov1 3/3、cov0 2/5 score2；RERANK 5/5、1/3；FUSE 4/4、2/4；ORACLE2 cov1 7/8（HQ38 score<2）。H1a BASE5 cov1 2/3（HQ36<2）、cov0 2/5；RERANK 4/5（HQ36）、1/3；FUSE 3/4（HQ36）、2/4；ORACLE2 7/8（HQ38）。仅本样本：all@5 非 score2 必要/充分。
- 敏感性：剔 HQ34：D1a 0/4/5/5/6、H1a 0/3/4/4/6；仅新 topic HQ33/36/40：D1a 0/3/2/2/3、H1a 0/2/1/1/3；余见 results。
- 边界：n=40=8pid×5臂非独立；同 corpus/author、1 doc/2 chunk 重叠、5/8 topic 共享、7/8 同 author 批；非盲（context 长度暴露臂）；D1=generator/gold 同模型自评；Hy4.1=clean gate 同家族；LLM gold；无 human/第三家族；ORACLE2(first) 2 chunks vs top5 5 chunks 不等量；生成方差未测（每臂 1 次生成）；不称 held-out/验证/独立/accuracy/因果/泛化；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 75. P2R-23C 操作检查点审计与定义边界（2026-12-29）
- 定义：score=2 是 context-aware rubric 下与 LLM gold 核心等价且允许 context 支持细节的 LLM-judge 分数，不是 accuracy；ORACLE2(first) 每 unit 首个 acceptable chunk，非上界；coverage all@5 为任一 acceptable chunk 的 quote-anchor 覆盖，非 score2 必要/充分（本 8 条：H1a cov1 仍 HQ36 三臂 score<2、ORACLE2 HQ38 score<2；cov0 仍 BASE/RERANK/FUSE 各 2/1/2 score2）。
- 结果：n=8 操作样本上臂序 NO<BASE<RERANK≈FUSE<ORACLE2 与 P2R-21 bank24 同向；RERANK=FUSE score2 全部 5 run 相同（无 FUSE 优势）；BASE→RERANK/FUSE 3 升/4 同/1 降；D1 三次 exact 92.5–95.0%、H1 两次 90.0%、H1 vs D1 85–90%；n=8 单条=12.5pp。
- 边界：同 author/corpus/重叠（1 doc/2 chunk、5/8 topic、7/8 同批、18/18 chunks 旧候选）；非盲；D1 同 generator/gold；Hy4.1 同 clean gate；LLM gold；无 human/第三家族；ORACLE2 不等量；生成方差未测；无 p/CI/bootstrap；`confirmatory_supported=0`；P2R-23/23B Stop 不翻案。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-23C 完成：P2R-16 未入 bank 8 查询 answer-layer 操作检查点（2026-12-29）
- P2R-23 Stop（暴露词 3/40 含“未提供”，未 judge）；P2R-23B Stop（runner 路径 bug，非 API；未生成）；P2R-23C 完成（生成 10/10、暴露词 0/40；judge 50 calls；D1c/H1a 各重试 1 次）。
- 臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：D1a 0/5/6/6/7；D1b 0/5/6/6/8；D1c 0/4/6/6/7；H1a/H1b 0/4/5/5/7。
- 配对：D1a BASE→RERANK/FUSE 各 3 升/4 同/1 降；RERANK→FUSE 0/8/0；BASE→ORACLE2 3/5/0；H1a 同向（BASE→ORACLE 4/4/0）。
- 一致性：D1 37/38/37 of 40（QWK .9317/.9522/.9344）；H1 36/40（.9064）；H1 vs D1 34–36/40（.8613–.9042）。
- coverage：H1a cov1 score<2：BASE/RERANK/FUSE HQ36、ORACLE2 HQ38；cov0 score2：BASE/RERANK/FUSE 2/1/2；all@5 非必要/充分（仅本 8 条）。
- 边界：n=8 极小、同 author/corpus/重叠、非盲、D1 同 generator、LLM gold、无 human、生成方差未测；不称 held-out/验证/accuracy/因果/确认；confirmatory_supported=0。
- 下一步：clean32 已全用（24 bank + 8 检查点）；停止在本 corpus/author 上再补小样本。真正推进需新独立 bank/corpus（新 docs/author/topics、预注册 power/簇设计，且生成/评判家族分离）或做重复次数/聚合规则方法学研究；在此之前只保留描述性结果。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-29（第五十九次：P2R-23 Stop → 23B Stop → 23C held-out 8 answer-layer 操作检查点）
- 文献：RAGChecker arXiv 2408.08067（细粒度 retrieval/generation 诊断，检索与生成分开评估）；沿用 RAGAS/G-Eval/MT-Bench。
- P2R-23 Stop：暴露词 3/40（未提供）违反 0/8/臂；未 judge。P2R-23B Stop：runner 路径 bug（目录/文件名前缀不一致，FileNotFoundError）；未生成。P2R-23C 修正后完成。
- P2R-23C：8 查询×5 臂=40 答案（DeepSeek 生成暴露词 0/40）；context-aware judge 10×4；DeepSeek D1×3 + Hy4.1 H1×2；D1c/H1a 各重试 1 次。
- 臂 score2：D1a 0/5/6/6/7；D1b 0/5/6/6/8；D1c 0/4/6/6/7；H1a=H1b 0/4/5/5/7。一致性：D1 37/38/37 of 40（QWK .9317/.9522/.9344）；H1 36/40（.9064）；H1 vs D1 34–36/40（.8613–.9042）。
- 配对：BASE→RERANK/FUSE 3升/4同/1降；RERANK→FUSE 0/8/0；BASE→ORACLE2 3/5/0（D1a）/4/4/0（H1a）。coverage：H1a cov1<2 HQ36/ORACLE HQ38；cov0 score2 BASE/RERANK/FUSE 2/1/2 ⇒ all@5 非必要/充分（本 8 条）。
- 边界：n=8、同 author/corpus/重叠、非盲、D1 自评、LLM gold、无 human/生成方差未测；confirmatory_supported=0；下一步需新独立 bank/corpus 或停止。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
