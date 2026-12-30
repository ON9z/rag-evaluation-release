# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 62. 追记：P2R-36 全新快照 + 关系预筛配对 → 检索前不变量失败 Stop（2026-12-30）
- 预注册 `p2r36_prereg.md`（new_snapshot_bodyonly_index_check；采用审计意见，**不复用 P2R-35 同快照重挑**；fresh pages 200/240 5 类 400 raw；每页40/同类页间无重；旧池 1769 ids/1771 titles/1774 fps（含 P2R-28/31/35 全部 raw）；400→dup21→old_id42→337→盐截150（类目 39/33/32/32/14；published 12-10…27）；新 DB rag_p2r36_corpus_bge.db 765 chunks；40 候选对 cos .815–.880；DeepSeek 关系预筛 6 批×7（含 CTRL_POS/CTRL_NEG）→ related=yes 9/40，controls True/False 符合；全部 9 对作者 DeepSeek 3 批 4/4/1；gate pass 8（C008 answer_label excluded）、unusable0；clean audit 2 批 8/8 PASS；quote 0 命中 0、multi 3 units（C003-B,C007-A,C009-A）→ eligible 8；翻译 8/8 QA 过；检索前不变量 MiniLM≤256 等）。
- **Stop**：检索前 MiniLM token 检查 765 chunks 中 2 个 >256（DB 1-based id 757=262、758=260，max 262）→ 按预注册不变量 Stop；不运行检索、无 full vs body-only 结果、不截断/不改阈值/不补样。
- 诊断：本快照/配对构建（关系预筛）在 authoring/audit/翻译阶段全过（9 related→8 eligible），但 P2R-9B 切块（500 字符）与 MiniLM 256 token 上限在英文长词/标题下会偶发越界（2/765）；此前 P2R-28/31 未越界是运气/文本分布；未来若用 MiniLM 256 需把 token 上限写进语料构建/切块 gate 或显式约定截断。
- 边界：Stop 不翻案；P2R-34 body-only 方向未在新快照检验；不称确认/验证/前瞻/泛化；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 88. P2R-36 Stop 审计与边界（2026-12-30）
- 抓取 fresh pages 200/240、去重 337→150、DB 765；40 对关系预筛（9 yes；controls 正/负符合）→9 作者→gate 8→audit 8 PASS→eligible 8→译 8/8。
- Stop：检索前 MiniLM token max 262（2/765 chunks 超 256）；预注册不变量失败，停止，无检索结果；不静默截断。
- 诊断：切块 500 字符与 MiniLM 256 token 的换算不是恒成立（前两新库 760/744 未越界，本库 765 有 2 条越界）；需在语料构建阶段加 token gate 或明确截断规则；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-36 Stop：全新快照关系预筛后检索前 MiniLM token 2/765 超 256（2026-12-30）
- fresh pages 200/240；400→去重337→截150；DB765；40 对预筛→9 related yes；9 作者→gate8→audit8 PASS→eligible8→译8/8；检索前不变量 MiniLM≤256 失败（id 757=262, 758=260）→ Stop；无 full/body-only 结果。
- 诊断：关系预筛使 authoring/audit 通过率远高于 P2R-35（9→8 eligible vs 3/20），但 MiniLM 256 token 与 500 字符切块偶发冲突；未来需把 token 上限写入语料构建 gate。
- 边界：Stop 不翻案；不复用本轮数据补跑；不称确认/验证/前瞻/泛化；confirmatory_supported=0。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第七十二次：P2R-36 Stop）
- 新快照 pages 200/240；400→337→150；DB765；40对余弦→关系预筛9 yes（controls正/负符合）→9作者→gate8→audit8 PASS→eligible8→译8/8。
- 检索前 MiniLM token max262（2/765>256）→ prereg Stop；无检索结果；关系预筛有效但 token gate 需前置。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
