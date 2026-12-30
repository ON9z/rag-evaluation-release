# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 59. 追记：P2R-33 本地 Qwen2.5-3B-Instruct 第三家族粗判探针（post-hoc；2026-12-30）
- 预注册 `p2r33_prereg.md`（local_qwen3b_third_family_coarse_judge_probe；本地 Qwen2.5-3B-Instruct snapshot aa8e7253… fp16 非量化/贪心/max_new=4/单数字 prompt；三数据集 P2R-21 120、P2R-23C 40、P2R-25 50 共 210 项；prompt 取各 judge prompt 原 item/context 顺序；token min297/median770/max1016；解析 ^[012]$；可解析率分集及总≥90%；无 p/CI/bootstrap；confirmatory_supported=0）。
- 执行：210/210 可解析（100%；raw 0/1/2：P2R21 16/84/20、P2R23C 7/26/7、P2R25 10/32/8）；单次 fp16 67.3s；源码 hash 校验。
- 一致性（exact/QWK 二次）：Qwen vs D1 P2R21 61/120=50.83%（.4138）、P2R23C 22/40=55.0%（.5116）、P2R25 25/50=50.0%（.5240）；Qwen vs H1 62/120=51.67%（.4406）、24/40=60.0%（.5366）、30/50=60.0%（.5418）；D1 vs H1 109/120=90.83%（.875）、36/40=90.0%（.9042）、44/50=88.0%（.8859）；Qwen marg 16/84/20、7/26/7、10/32/8 高度集中于 1。
- Qwen 臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：P2R21 0/6/5/6/3；P2R23C 0/2/2/1/2；P2R25 0/1/3/2/2（ORACLE2 在 P2R21 仅 3/24，与 D1/H1 21/24、20/24 方向相反）；配对转移见 results。
- 边界：Qwen 3B 弱、单数字粗分与 8 字段强 judge 格式/粒度不同、单次贪心无重测、非 human；与 P2R-32 同 42 pid/210 项不 pool；不能作为两强 judge 的替代/人类锚；不称验证/确认/复现/泛化/accuracy/因果/一致；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 85. P2R-33 第三家族探针审计与定义边界（2026-12-30）
- 模型：Qwen2.5-3B-Instruct 本地 fp16（6.17GB 加载成功、非量化、贪心、单数字 prompt）；210/210 可解析；token max 1016 <32768；无重测。
- 结果：Qwen vs D1/H1 exact 50–60%、QWK 0.41–0.54；D1 vs H1 exact 88–91%、QWK .875–.904；Qwen 边际高度压缩至 score1（P2R21 16/84/20）；Qwen ORACLE2 score2 P2R21 3/24 与 D1/H1 21/24、20/24 不同向。
- 定义边界：单数字粗分与 8 字段强 judge（含子字段/理由）格式不同；3B 规模弱；非 human；单次；与 P2R-32 同 42 pid/210 项不 pool；不称替代 human/共识/一致/验证/确认/复现/泛化/accuracy/因果；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-33 完成：Qwen2.5-3B 第三家族粗判探针（post-hoc；2026-12-30）
- 210 项（P2R-21 120/P2R-23C 40/P2R-25 50）本地 Qwen2.5-3B-Instruct fp16 单数字 prompt；210/210 可解析；token max 1016；单次贪心。
- Qwen vs D1/H1 exact 50–60%、QWK 0.41–0.54；D1 vs H1 88–91%、QWK .875–.904；Qwen 边际压缩至 1（16/84/20 等）；Qwen ORACLE2 score2 P2R21 3/24 vs D1/H1 21/24、20/24。
- 结论：3B 第三家族探针不能替代两强 judge 或 human 锚；跨家族/规模评分口径差异大；不称验证/确认/复现/泛化/accuracy/因果/一致；confirmatory_supported=0。
- 下一步：若继续 answer-layer 只有更强独立 judge + human 锚 + 多快照预注册才有意义；否则以 P2R-32/33 作为测量层限制总结，停止小样本追加。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十九次：P2R-33 Qwen3B 第三家族探针）
- 本地 Qwen2.5-3B-Instruct fp16 贪心单数字 prompt；210 项全部可解析（100%）；token 297/770/1016；67.3s。
- Qwen vs D1/H1 exact 50.8/51.7%（P2R21）、55/60%（P2R23C）、50/60%（P2R25）；D1 vs H1 90.8/90/88%；Qwen 边际集中于 1；Qwen ORACLE2 P2R21 3/24。
- 3B 探针不能替代强 judge/human；不称验证/确认/泛化/accuracy/一致；confirmatory_supported=0；下一步仅强独立 judge+human+多快照或收束。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
