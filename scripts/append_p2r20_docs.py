# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 46. 追记：P2R-20 context-aware judge rubric 校准诊断（2026-12-28）
- 预注册 `p2r20_prereg.md`（context_aware_judge_rubric_calibration_diagnostic；同 P2R-18B 48 items/同 8×6 批/JID K001–K048/同 8 字段；条件：D0=P2R-19 DeepSeek ref-only 旧 rubric；C1=DeepSeek ref-only 旧 rubric 重测；C2=DeepSeek context+旧 rubric 字面；C3=DeepSeek context+明确化 rubric；H0=P2R-18B Hy4.1 ref-only；H3=Hy4.1 context+明确化 rubric（prompt 与 C3 同文本）；context=生成时真实 passages（ORACLE2 2 chunks/1104–1190 chars；ORACLE_DOCS 8–11 chunks/3390–5178 chars），逐项核对 48/48；不截断、无臂/旧分标签；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：DeepSeek 24 calls（C1/C2/C3×8）+ Hy4.1 8 calls（H3），全部 attempt1 valid、retries=0；48 unique jids；8 字段/页脚/model 头校验；protected hashes 一致；selfcheck 独立复算通过；report scan 通过（注入必红）。
- Primary P1：H3_vs_C3 exact 43/48=89.58%（C0 34/48=70.83%，仅并列）、adjacent 47/48=97.92%、direction 43/48=89.58%；3×3 H3 行→C3 列 1→1:2,1→2:4,2→0:1,2→2:41；marginals H3 0/6/42 vs C3 1/2/45；QWK 二次描述性 0.2727（C0 0.4079）、线性 0.3514、无权 kappa 0.4030（exact 上升而 QWK 下降=边际向 2 压缩/kappa 悖论，两者并列不得单引其一）。剩余 5 分歧：HQ14 ORACLE2、HQ14 DOCS、HQ13 ORACLE2、HQ20 ORACLE2、HQ06 ORACLE2。
- Primary P2：**C2_vs_C3 48/48 score 完全相同**（0 上调/0 下调；reasons 文本 48/48 不同）；D0→C2 与 D0→C3 同：18 升/30 同/0 降，mean +0.6875；D0→C1 重测：8 升/31 同/9 降，mean +0.0208（17/48 改变；exact 31/48、QWK 0.4088）；C1→C2：19 升/29 同/0 降，mean +0.6667；H0→H3：8 升/40 同/0 降，mean +0.25（exact 40/48、QWK .322）；原 9 条 Hy4.1=2→DeepSeek=0 项在 C2/C3 下 9/9 回 2、H0→H3 9/9 保持 2、C1 下 4/9 回 2。
- 臂汇总（score 2/1/0，mean）：D0 ORACLE2 14/4/6(1.333) vs DOCS 13/1/10(1.125) 差 −1；C1 12/6/6 vs 15/0/9 差 +3；C2、C3 均 21/2/1(1.833) vs 24/0/0(2.000) 差 +3；H0 16/5/3(1.542) vs 19/3/2(1.708) 差 +3；H3 19/5/0(1.792) vs 23/1/0(1.958) 差 +4。
- 事后关键词检查：12 条 DeepSeek=0 分歧项在各自 context 的固定关键词 literal 命中 12/12（非语义证明）。
- 边界：仅描述性；两 judge 均 LLM；gold 为 LLM 作者答案；DeepSeek 与 generator/author 同模型；Hy4.1 WorkBuddy 通道/家族混淆；ORACLE2⊂DOCS 不等量且 context 长度暴露臂（非真盲）；无 human anchor；n=48 非独立；不称 answer accuracy/因果/修复/更准/更公平/确认/泛化；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 72. P2R-20 context-aware judge 审计与定义边界（2026-12-28）
- 定义缺陷（P2R-19 原 rubric）：`hallucinated_or_unsupported` 按“gold 与 question 不支持”判定，但 judge 输入未给生成 context ⇒ 将 context 支持的细节误归为 gold 外编造；该操作化把“gold 未提及”与“context 不支持/矛盾”混为一个集合。P2R-20 给出 context 后才可区分。
- 结果：C2（context+旧 rubric 字面）=C3（context+明确化 rubric）48/48 score 相同 ⇒ 在 context 已可见时 rubric 措辞明确化未再改变分数；D0→C2 18 升/0 降；D0→C1 重测 17/48 变动 ⇒ 单次 judge 抖动大；H0→H3 8 升/0 降。
- 度量边界：H3_vs_C3 exact 43/48 升但 QWK 0.2727 降（marginals 42/48 与 45/48 为 2，kappa 悖论）⇒ 必须同时报 exact/adjacent/margins/QWK；不得单称一致性改善。
- 统计：exact counts；无 p/CI/bootstrap；n=48=24题×2臂非独立；ORACLE2/DOCS 不等量；DeepSeek=generator 家族；LLM gold/LLM judge；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-20 完成：context-aware judge rubric 校准诊断（2026-12-28）
- 同 48 items 四条件（D0/C1/C2/C3）+ H0/H3：全部首次有效；C2（context+旧 rubric 字面）与 C3（context+明确化 rubric）score 48/48 完全相同；D0→C2/C3 18 升/0 降、D0→C1 重测 17/48 变动（8 升/9 降）；C1→C2 19 升/0 降；H0→H3 8 升/0 降；9/9 原 2→0 项在 C2/C3 回到 2。
- H3_vs_C3 exact 43/48=89.58%、adjacent 47/48、direction 43/48；QWK 0.2727（原 0.4079；marginals 向 2 压缩的 kappa 悖论）；剩余 5 分歧 HQ14×2/HQ13/HQ20/HQ06。
- 12 条 DeepSeek=0 分歧项关键词在各自 context 12/12 命中（事后，非语义证明）。
- 判断：P2R-19 的低一致至少部分来自 judge 模板未给 context，而非仅家族严格性；context-aware 应成为后续 answer-layer judge 默认；但单次 API judge 抖动 17/48、LLM gold、DeepSeek 同 generator、无 human anchor，仍无确认性。
- 下一步（新预注册 P2R-21）：把 context-aware rubric 用于 P2R-17C 五臂/关键臂重评（BASE5/RERANK5/FUSE5/ORACLE2±NO_CONTEXT），给每个 item 生成时真实 passages，明确 gold-context 冲突规则；预注册多家族 + human anchor 校准子集、等预算 oracle（同 chunks/chars）或明确不等量限制；在此之前不称 answer accuracy/提升/因果；`confirmatory_supported=0`。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-28（第五十六次：P2R-20 context-aware judge 校准诊断）
- 预注册 p2r20_prereg.md；同 48 items：D0(P2R-19 DS ref-only)/C1(DS ref-only repeat)/C2(DS context+旧 rubric)/C3(DS context+明确化)/H0(P2R-18B Hy4.1 ref-only)/H3(Hy4.1 context+明确化)；DeepSeek 24 calls + Hy4.1 8 calls 全 attempt1 valid。
- H3_vs_C3 exact 43/48(89.58%)、adj 47/48(97.92%)、dir 43/48；QWK .2727 vs 原 .4079（marginals 向 2 压缩）。5 剩余分歧 HQ14×2、HQ13、HQ20、HQ06。
- C2_vs_C3 score 48/48 相同（reasons 全不同）→ context 给定后 rubric 措辞明确化不再改变分数；D0→C2/C3 18 升/0 降；D0→C1 17/48 变动（8 升/9 降）；C1→C2 19 升/0 降；H0→H3 8 升/0 降；9/9 原 2→0 项回 2。
- 臂 score2：D0 14/13、C1 12/15、C2/C3 21/24、H0 16/19、H3 19/23（ORACLE2/DOCS）。
- 12/12 DS=0 分歧项关键词在 context 命中（事后）。边界：LLM/非独立/无 human/无 p；confirmatory_supported=0；下一步 P2R-21 context-aware 重评 P2R-17C 五臂。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
