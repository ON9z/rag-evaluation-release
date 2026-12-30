# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-20 发现：同48 items，judge 给生成时真实 context 后 DeepSeek 18升/0降（9/9原“gold外细节→0”回2），rubric措辞明确化在context可见后0迁移；Hy4.1 context-aware 8升/0降；同prompt重测抖动17/48。拟P2R-21：对 P2R-17C 五臂（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）×24=120冻结答案，用 P2R-20 C3 同款 context-aware rubric 重评：每item给其臂生成时真实 passages（NO_CONTEXT=[]空；BASE/RERANK/FUSE各5 chunks约2.9k chars；ORACLE2=2 chunks约1.2k chars），复用 P2R-17C 10×12 平衡不完全批/JID J001–J120；DeepSeek context-aware 10 calls + DeepSeek reference-only基线 10 calls + Hy4.1 context-aware 10 calls（WorkBuddy）；技术失败同prompt重试1次仍败→Stop。Primary=context-aware 下 H1/D1 各臂 score2/1/0、mean、子字段及配对转移（BASE→RERANK/FUSE/ORACLE2等）与旧H0(P2R-17C)逐项迁移；D0→D1 同judge内context效应；Secondary=H1 vs D1 一致性、coverage×score 2×2（仅描述）、NO_CONTEXT披露。n=120非独立(24pid×5臂)；无p/CI/bootstrap；不称answer accuracy/因果/确认。问：设计是否成立？10×12批含contexts(~35k chars)对WorkBuddy是否应改20×6？NO_CONTEXT空context、臂暴露/长度差、gold-context冲突、必须预注册的Stop/禁语？

---

## 顾问答复

条件成立，但须预注册：①NO_CONTEXT记为“未提供context”，不等于空上下文，披露judge可见信息；②五臂context长度/相关度/暴露不同，只作描述性配对迁移，禁因果、提升、确认、answer accuracy等措辞；③gold-context冲突预设规则：按题面+可见passages评分，冲突另标flag，不静默改gold；④旧H0→新H1迁移须与同rubric、同judge的D0无context基线分离，否则无法解释context效应；⑤技术失败仅同prompt重试1次，仍败即Stop；预定义停该臂或全研究、不替补、记JID。

WorkBuddy宜改20×6：35k chars加rubric易触限或长上下文漂移；若硬限充足且平衡可保留10×12，但须锁定批次并重平衡，防批大小混杂。n=120非独立，仅描述；不做p/CI/bootstrap，不称确认。
