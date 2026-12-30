# -*- coding: utf-8 -*-
import pathlib
ledger="""

## 51. 追记：P2R-25 P2R-24 新 doc bank answer-layer 操作检查点（2026-12-30）
- 预注册 `p2r25_prereg.md`（p2r24_newdoc_answer_layer_checkpoint_n10；10 clean 查询 P2R24C003..016 ×5 臂=50 答案；DeepSeek 安全生成；contexts=top5（每 pid seed 20261257 洗牌同序）与 ORACLE2 每 unit 唯一 acceptable chunk 2 块；暴露词 0/40；judge=P2R-21 ctx_new context-aware rubric；10×5 完全平衡拉丁方 M001–M050 seed 20261256；DeepSeek D1a/D1b/D1c + Hy4.1 H1a/H1b；无 p/CI/bootstrap；confirmatory_supported=0）。
- 事故：P2R-25 runner 未替换 run-log 文件名，覆盖 `p2r23c_{deepseek_run_log_D1a/D1b/D1c,hy41_run_log}.json`；现改名 `p2r25_*`；P2R-23C reply/answers/results/selfcheck/report 未动，4 个 run log 原字节不可恢复、`p2r23c_manifest.json` 对应 sha 不匹配；`p2r23c_run_log_corruption_incident.md` 记录，不静默重写旧 manifest。
- 生成：11 个生成 call 全首次通过；最终化断言 bug 后由 reply 重建 50 答案（10/10/臂）并复核；暴露词 0/40。Judge：DeepSeek 30 calls 全首次通过；Hy4.1 20 calls，H1a batch1/8、H1b batch6 footer 失败重试 1 次通过，其余首次通过。
- 各臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：D1a 0/2/7/9/8；D1b 1/2/7/9/8；D1c 1/2/7/9/8；H1a 1/2/5/7/8；H1b 0/2/6/7/7。score2/1/0 与 mean 见 results。
- 配对（n=10，D1a）：NO→BASE 0→2（5/5/0，+0.70）；BASE→RERANK 2→7（5/4/1，+0.40）；BASE→FUSE 2→9（7/2/1，+0.60）；RERANK→FUSE 7→9（2/8/0，+0.20）；BASE→ORACLE2 2→8（6/4/0，+0.60）；FUSE→ORACLE2 9→8（1/7/2，0）。H1a：NO→BASE 1→2（5/4/1）；BASE→RERANK 2→5（3/6/1）；BASE→FUSE 2→7（5/4/1）；RERANK→FUSE 5→7（2/8/0）；BASE→ORACLE 2→8（6/4/0）；FUSE→ORACLE 7→8（2/7/1）。
- 一致性：D1 exact 49/47/48 of 50（98/94/96%，QWK .9807/.9421/.9615）；H1a vs H1b 41/50=82.0%（QWK .8289）；H1 vs D1 42–45/50（84–90%，QWK .8485–.9057）；D1a vs H1a 44/50=88.0%。
- coverage×score2：D1a BASE cov1 1/1、cov0 1/9 score2；RERANK 3/3、4/7；FUSE 4/4、5/6；ORACLE2 cov1 8/10（C010,C011 <2）。H1a BASE 1/1、1/9；RERANK 3/3、2/7；FUSE 4/4、3/6；ORACLE2 8/10（C010,C011）。仅本样本 all@5 非必要/充分；C009 gold 不在 top100（cand_all 9/10）。
- 敏感性：剔 NO_CONTEXT n=40 D1a 2/7/9/8、H1a 2/5/7/8（exact 35/40）；剔 ORACLE2 n=40 D1a 0/2/7/9、H1a 1/2/5/7（34/40）；仅异 top5 集合 pid n=35 D1a 0/1/5/7/5、H1a 1/1/4/6/5（31/35）；cos≥.90 n=2 三臂 all@5 等值（10/10）。
- 边界：gold=Hy4.1 author；generator/D1=DeepSeek；H1=Hy4.1；三方不可分离；无 human/第三 judge；非盲（空/2/5 块）；每臂单次生成（生成方差未测）；ORACLE2 2 chunks vs top5 5 不等量；n=10（单条 10pp）、同 corpus、非随机配对；不称验证/确认/独立/泛化/accuracy/因果/排序/稳定；`confirmatory_supported=0`。
"""
p=pathlib.Path('claims_ledger_v3_1.md'); p.write_text(p.read_text(encoding='utf-8')+ledger,encoding='utf-8',newline='\n')
audit="""

## 77. P2R-25 新 bank answer-layer 操作检查点审计与边界（2026-12-30）
- 定义：score=2 为 context-aware rubric 下与 Hy4.1 作者 gold 核心等价且允许 context 支持细节的 LLM-judge 分数；非 accuracy。crossed family：gold=Hy4.1、generator/D 判=DeepSeek、H 判=Hy4.1，三方不可分离；无 human/第三独立 judge。
- 结果：D1 三次臂 score2 几乎不变（0/1/1, 2,7,9,8）；H1 两次 1/2/5/7/8 与 0/2/6/7/7；D1 exact 49/47/48、H1 41/50、H1 vs D1 42–45/50。FUSE≥ORACLE2 在 D1a（9 vs 8，FUSE→ORACLE 1/7/2 mean 0）与旧 bank 不同向，仅描述。
- coverage：ORACLE2 cov1 8/10（C010,C011<2）；cov0 score2 BASE 1/RERANK 4/FUSE 5（D1a）与 1/2/3（H1a）⇒ all@5 非必要/充分（本 10 条）；同 top5 集合 C003/C009/C013 标注。
- 归档事故：P2R-25 runner 覆盖 P2R-23C 4 个 run-log 文件（已改名 p2r25_*；P2R-23C 数据/report 未动；原 log 字节不可恢复、旧 manifest 对应 sha 不匹配；incident 记录）；P2R-25 生成最终化脚本 bug 由 reply 重建并校验。
- 统计：exact counts；无 p/CI/bootstrap；n=50=10pid×5臂非独立；单条 10pp；生成方差未测；ORACLE2 不等量；`confirmatory_supported=0`。
"""
p=pathlib.Path('definitions_audit.md'); p.write_text(p.read_text(encoding='utf-8')+audit,encoding='utf-8',newline='\n')
ns="""

## P2R-25 完成：P2R-24 新 doc bank answer-layer 操作检查点（2026-12-30）
- 10 条 P2R-24 clean 查询×5 臂=50 答案（DeepSeek 生成，暴露词 0/40）；context-aware judge（DeepSeek D1×3 + Hy4.1 H1×2，10×5 拉丁方）。
- 臂 score2（NO/BASE/RERANK/FUSE/ORACLE）：D1a 0/2/7/9/8；D1b/D1c 1/2/7/9/8；H1a 1/2/5/7/8；H1b 0/2/6/7/7。
- D1 三次 exact 49/47/48 of 50（QWK .9807/.9421/.9615）；H1 两次 41/50（.8289）；H1 vs D1 42–45/50（.8485–.9057）。
- 配对 D1a：BASE→RERANK +5（5/4/1）、BASE→FUSE +7（7/2/1）、RERANK→FUSE +2（2/8/0）、BASE→ORACLE +6（6/4/0）、FUSE→ORACLE −1（1/7/2 mean 0）。
- coverage：ORACLE2 cov1 8/10（C010,C011<2）；cov0 score2 BASE 1/RERANK 4/FUSE 5（D1a）⇒ all@5 非必要/充分（本 10 条）。
- 边界：gold=Hy4.1、generator/D=DeepSeek、H1=Hy4.1 交叉；无 human/第三 judge；非盲；单次生成（生成方差未测）；ORACLE2 不等量；n=10；事故：P2R-25 覆盖 P2R-23C 4 个 run-log 文件（已记录，数据未动）；不称验证/确认/独立/泛化/accuracy/因果/排序；confirmatory_supported=0。
- 下一步（新预注册）：停止在 n≈10 小样本上追加结论；先把新配对扩到 ≥20–24 clean 查询（剩余 ~153 未用 docs 可继续按冻结余弦算法取配对、混用多 author/独立 audit/gate），或做 judge 重复次数/聚合规则方法学研究；任何确认性推断需更大独立 bank/corpus 与 human/第三家族锚。
"""
p=pathlib.Path('next_step_decision.md'); p.write_text(p.read_text(encoding='utf-8')+ns,encoding='utf-8',newline='\n')
notes="""

## 2026-12-30（第六十一次：P2R-25 新 bank answer-layer 检查点）
- 预注册 p2r25_prereg.md；10 查询×5 臂=50 答案（DeepSeek 生成，暴露词 0/40）；judge context-aware 10×5 拉丁方；DeepSeek D1×3 + Hy4.1 H1×2；Hy4.1 3 次 footer 重试通过。
- 臂 score2：D1a 0/2/7/9/8；D1b/D1c 1/2/7/9/8；H1a 1/2/5/7/8；H1b 0/2/6/7/7。D1 exact 49/47/48（QWK .9807/.9421/.9615）；H1 41/50（.8289）；H1 vs D1 42–45/50。
- coverage：ORACLE2 8/10（C010,C011<2）；cov0 score2 BASE/RERANK/FUSE 1/4/5（D1a）；all@5 非必要/充分（本 10 条）。
- 边界：gold=Hy4.1、generator/D=DeepSeek、H1=Hy4.1；无 human；非盲；单次生成；ORACLE2 不等量；n=10；confirmatory_supported=0。事故：覆盖 P2R-23C 4 个 run-log 文件（incident 记录，数据未动）。
- 下一步：扩新配对至 ≥20–24 或做重复/聚合方法学研究；停止小样本追加结论。
"""
p=pathlib.Path('research_notes.md'); p.write_text(p.read_text(encoding='utf-8')+notes,encoding='utf-8',newline='\n')
print('docs appended')
