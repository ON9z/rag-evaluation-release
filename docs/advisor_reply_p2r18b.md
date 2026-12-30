# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-18 在 judge batch2 WorkBuddy Hy4.1 超时空回复（25字符无jids）按 prereg Stop；已有有效生成：P2R-18 ORACLE_DOCS 24 answers（p2r18_answers_docs.json，preflight 后生成，暴露flag0）与 P2R-17C ORACLE2 24 answers；无 ORACLE_DOCS judge结果。拟 P2R-18B 新预注册：复用这两份冻结 answers（不重生成）；judge 改 8 batches×6（24 pids 分4组×6，每组2批 k=0,1，arm=(j+k)%2 → 每批6 unique pid、3 each arm、每pid两批各一次两臂、48对覆盖；random jid seed20261253；同 rubric 8键/页脚/完整性断言）；**技术性失败（超时/空/parse/错jid/页脚错）同 prompt 新任务重试一次（max-wait 300s），第二次仍失败则 Stop，不分析部分**；primary=同 run ORACLE_DOCS vs ORACLE2 score=2 exact paired count/3×3；secondary score counts/mean/子字段/与旧 P2R-17C ORACLE2 一致性；n=24 无 p/CI/bootstrap；禁称 answer accuracy/因果/部署/必要充分。问：能否冻结？还缺什么？

---

## 顾问答复

不能现在直接冻结；补齐后可冻结为 P2R-18B（并声明停止/取代 P2R-18）。还缺：①两份 answers 的 SHA256、pid 清单、版本与生成时间；②写死 judge 模型/版本/参数、8 键 rubric、页脚/完整性断言、seed 20261253 与 jid 映射；③重试规则的可执行定义：失败判定、max-wait 300s、attempt 计数、二次失败即 Stop 且不分析部分；④primary 精确定义：score 量纲、`score=2 exact paired count/3×3` 的分子分母、配对键、缺失处理，以及 48 次 judge/24 配对关系；⑤secondary 及与旧 P2R-17C ORACLE2 一致性的算法；⑥ORACLE_DOCS 暴露 flag0 是否构成泄漏/污染及处理；⑦预注册时间戳、分析脚本、禁止表述。另须写清每 pid 两批各一次两臂、每批 6 unique/3 each arm。补齐后可冻结。
