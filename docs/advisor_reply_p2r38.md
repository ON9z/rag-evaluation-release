# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。已累计P2R-1..37：retrieval六bank（n24/8/10/12/13/9）post-hoc，answer层多组小样本且仅两强LLM judge（+Qwen3B第三探针失败）；P2R-32定义审计、P2R-34/37 body-only索引（BASE all@5 5升1平0降；RERANK/FUSE 3/2/1）、P2R-35/36因authoring/miniLM token Stop。拟P2R-38不再加实验，做“claims/definitions closure audit”：自动重算全部关键claims（P2R-17C/18B/19/20/21/22/23C/25/26/27/28/29/30/31/32/34/37）与账本/报告数字逐一比对，列mismatch；产出最终定义/必要-充分边界与停止/下一步条件（不再小样本追加；需多快照大规模+独立author/gate/judge或human锚）；无新调用/无p。问：这种“收束审计”该查哪些最易错项、是否可称负结果、还缺什么？

---

## 顾问答复

**查最易错项**：①分母/聚合：六bank样本数合计76（24/8/10/12/13/9）；BASE“5升1平0降”和RERANK/FUSE“3/2/1”是bank级还是样本级、是否同分母/同基线；all@5与per-bank口径。②缺失与配对：token Stop样本、judge失败、Qwen3B第三探针失败、重复/遗漏、四舍五入、版本/哈希。③偏差：post-hoc切片、多组小样本、仅两强judge、body-only是否改变候选/公平、是否把相关当因果。④定义闭合：必要/充分边界、claims引用表行与P2R-17C…37版本逐一对应。

**能否称负结果**：不宜。这是非实验性closure audit；无mismatch仅表示内部一致，不构成效果阴性证据；无新调用/无p也不能做显著性/阴性判定。发现mismatch应称“审计不一致/claim降级或撤回”；最多说“未支持外推、停止追加小样本的边界结论”。

**还缺**：冻结快照与审计协议、机器可读claim-数字真值表、独立复核/双人签核、mismatch分级与修复记录；下一步须预注册大样本多快照、独立author/gate/judge或human锚、盲评、功效/CI与多重比较。停止条件：0 mismatch且边界闭合→停小样本；有mismatch→修复；外部有效性未验不得称阴性。
