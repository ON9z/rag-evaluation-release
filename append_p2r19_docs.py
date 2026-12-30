# -*- coding: utf-8 -*-
import pathlib
ledger = """

## 45. 追记：P2R-19 第二 judge 家族（DeepSeek v4 flash API）重评同一 48 items（2026-12-28）
- 预注册 `p2r19_prereg.md`（second_judge_family_reliability_diagnostic；同一 P2R-18B 48 items = ORACLE2+ORACLE_DOCS×24；同 8×6 批/jid K001–K048/同 8 字段 rubric/同 D3；盲于臂标签但 `blind_to_trigger_evidence=false`；primary=Hy4.1 vs DeepSeek 一致率（exact/adjacent/direction/QWK 描述性）；secondary=DeepSeek 臂汇总与配对转移；无 p/CI/bootstrap；confirmatory_supported=0；DeepSeek 与 generator/bank author 同模型，非独立）。
- 执行：8/8 DeepSeek API judge replies（`model=deepseek-v4-flash` 头）parse 完整 48 unique jids；protected hashes 一致；report scan 通过（注入必红）。
- 结果（exact counts，n=48）：inter-judge exact 34/48=70.83%，adjacent 39/48=81.25%，direction 38/48=79.17%，QWK(quadratic, descriptive) 0.4079；3×3 Hy4.1 行→DeepSeek 列：0→0 4,0→1 1;1→0 3,1→1 4,1→2 1;2→0 9,2→2 26；marginals Hy4.1 5/8/35 vs DeepSeek 16/5/27；14 disagreements 中 9 条为 Hy4.1=2→DeepSeek=0（DeepSeek 把 gold 未支持的额外细节按 hallucination 判 0）；其余 0→1:1,1→0:3,1→2:1。
- DeepSeek 臂汇总：ORACLE2 14/4/6 mean1.333（both24,diff23,halluc6,refusal0）；ORACLE_DOCS 13/1/10 mean1.125（both24,diff24,halluc10,refusal0）。配对 DOCS−ORACLE2 score2 13 vs14 = −1（improved HQ13,HQ22,HQ25；worse HQ04,HQ06,HQ12,HQ14,HQ15,HQ16,HQ24；same14；mean Δ−0.208）；与 Hy4.1 +3 方向相反（`same_sign_descriptive=false`）。
- 边界：n=48 非独立（24 题×2 臂）；DeepSeek 与 generator/author 同模型 ≠ 独立 judge；LLM gold/LLM judge 非 human；QWK 仅描述；judge 家族/严格性差异（额外细节是否算 hallucination）主导分歧；ORACLE_DOCS 与 ORACLE2 长度不等量；不得称 answer accuracy/reranker 提升/因果/必要充分/泛化；`confirmatory_supported=0`；P2R-18B 原 Hy4.1 结果保留但仅描述性。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit = """

## 71. P2R-19 第二 judge 家族审计与定义边界（2026-12-28）
- 设计：同 48 P2R-18B items/同批同 jid/同 rubric 换 DeepSeek v4 flash API judge；8/8 replies parse 48 jids；protected hashes 一致；selfcheck 复算 agreement/matrix/marginals/DeepSeek summaries/paired；report scan 通过。
- 定义检查：rubric score 的「额外 gold 未支持细节」在两个 judge 家族判法不同（Hy4.1 多容忍为细节；DeepSeek 按 hallucinated_or_unsupported 判 0），故 judge-family agreement 不是 answer correctness 的独立证据；QWK 0.4079 低一致；DeepSeek 与 generator/bank author 同模型，存在家族/自偏好混淆；n=48 非独立；无 human anchor。
- 结论边界：仅描述性 exact counts/agreement；ORACLE_DOCS vs ORACLE2 方向在 judge 家族间翻转（Hy4.1 +3 vs DeepSeek −1）；不得称 answer accuracy/提升/因果/必要充分/确认；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns = """

## P2R-19 第二 judge 家族重评完成（2026-12-28）
- 同一 48 items（ORACLE2+ORACLE_DOCS×24）由 DeepSeek v4 flash API 按同 8 字段 rubric 重评（8×6 批、K001–K048、盲臂标签）。
- Inter-judge（48）：exact 34/48=70.83%、adjacent 39/48=81.25%、direction 38/48=79.17%、QWK 0.4079；marginals Hy4.1 5/8/35 vs DeepSeek 16/5/27；14 分歧中 9 条 Hy4.1=2→DeepSeek=0（额外细节/hallucination 判法不同）。
- DeepSeek 臂：ORACLE2 14/4/6 mean1.333（halluc6）；ORACLE_DOCS 13/1/10 mean1.125（halluc10）；配对 DOCS−ORACLE2 −1（improved3/worse7/same14；meanΔ−0.208）与 Hy4.1 +3 方向相反。
- 判断：answer-layer 当前主瓶颈是 judge 可靠性/严格性定义（同 run 重测不一致 4/24、跨家族 QWK 0.41、严格性反转方向），不是继续在该 24 题上调 pipeline；ORACLE 不等量、DeepSeek 同 generator 家族、LLM gold、n=24/48 非独立。
- 下一步（若继续 answer-layer）：先做 judge 校准研究（≥3 家族 + human anchor + gold-extra-detail 规则明文 + 等预算 oracle + 新独立 bank/corpus + 预注册），在此之前停止在同一 24 题/两 oracle 上再判；保留 P2R-17C/18B/19 全部为描述性，不把任一家 judge 当答案 accuracy；`confirmatory_supported=0`。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes = """

## 2026-12-28（第五十五次：P2R-19 第二 judge 家族）
- 预注册 p2r19_prereg.md；DeepSeek v4 flash API 重评同 48 items（同批/jid/rubric/8字段）；8/8 有效，headers model=deepseek-v4-flash。
- 一致率：exact 34/48 70.83%、adjacent 39/48 81.25%、direction 38/48 79.17%、QWK 0.4079。matrix Hy4.1→DS：0→0 4,0→1 1;1→0 3,1→1 4,1→2 1;2→0 9,2→2 26；marginals 5/8/35 vs 16/5/27；14 disagreements 中 9 条 2→0（额外细节判 hallucination）。
- DS 臂：ORACLE2 14/4/6 (1.333)，ORACLE_DOCS 13/1/10 (1.125)；配对 −1（+3 vs −1 方向翻转）；halluc 6→10。
- 结论：judge 可靠性/严格性口径主导 answer-layer 读数；不称 accuracy/提升/确认；confirmatory_supported=0；归档 p2r19_report/results/selfcheck/report_check/manifest。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('appended')
