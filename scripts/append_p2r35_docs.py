# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 61. 追记：P2R-35 新快照 body-only 索引检验 → authoring 阶段 Stop（2026-12-30）
- 预注册 `p2r35_prereg.md`（new_snapshot_bodyonly_index_check；5类 start=120/160 两页 max40=400 raw；每页 40、同类页间无重复；旧池 1436 ids/1438 titles/1441 fps（含 P2R-28/31 全部 raw）；400→dup 28→old_id 39→333→盐 `p2r35-20261230` 截 150（类目 39/34/32/30/15；published 12-15…28）；新 DB 767 chunks；20 对 cos .840–.896；DeepSeek 作者 5/5 首过；确定性 gate 含 title-only quote 检查；<8 eligible → Stop；无 p/CI/bootstrap；confirmatory_supported=0）。
- 结果：确定性 gate usable **3/20**（P2R35C007,C008,C016；其余 17 对作者判无共同评价维度/可验证关系）；deterministic excluded 0；eligible 不足 8 → 按预注册 **Stop**，不运行 audit/翻译/检索，不产出 two-index 结果；保留 `p2r35_author_answers.json`、`p2r35_deterministic_gate.json`、`rag_p2r35_corpus_bge.db`、`p2r35_stop_report.md`。
- 诊断：更深分页（12-15…28）的候选对按存储 bge-small-zh-v1.5 余弦仍 0.840–0.896，但 LLM 作者判 17/20 无真实可比关系 ⇒ 该余弦配对算法在深层页的精确率低；P2R-34 的 body-only 索引方向在本新快照未获检验。
- 边界：Stop 不翻案；不能称 body-only 方向在新快照成立或失败；不补题/不重挑配对；后续若继续须先改进配对构建并新预注册。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 87. P2R-35 Stop 审计与边界（2026-12-30）
- 抓取 10 页 200OK、每页 40、同类页间无重复；去重 333→截150；DB 767；20 对 cos .840–.896；作者 5/5 首过；gate usable 3/20（17 unusable），<8 预注册 Stop；未 audit/翻译/检索，无 two-index 结果。
- 诊断：bge-small-zh-v1.5 余弦配对在深层页精确率低（17/20 对无真实关系），是配对构建缺陷的证据；不得据此对 P2R-34 方向下结论；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-35 Stop：新快照配对 usable 3/20（<8；2026-12-30）
- 抓取/去重/DB/20 对/作者均完成；gate usable 3/20，17/20 被判无真实可比关系 → 按预注册 Stop，未 audit/翻译/检索，无 body-only vs full 新结果。
- 诊断：余弦配对在深层页精确率低；P2R-34 方向未在新快照检验；不补题/不换对；不称确认/验证/泛化；confirmatory_supported=0。
- 下一步：若继续，先改进配对构建（关系预筛/多模型/主题约束+人工/独立审计）并新预注册；否则停在 P2R-34 的 post-hoc 描述与 P2R-32/33 的限制总结。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第七十一次：P2R-35 Stop）
- 新快照 pages start=120/160；400→dup28→old_id39→333→截150；DB767；20对 cos .84–.896；作者5/5；gate usable 3/20（17 unusable）→ <8 Stop；无 audit/翻译/检索。
- 诊断：余弦配对深层页精确率低；P2R-34 body-only 方向未在新快照检验；不补样；confirmatory_supported=0。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
