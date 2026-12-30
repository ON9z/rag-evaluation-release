# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-18B（48 items=ORACLE2+ORACLE_DOCS×24，Hy4.1 judge）发现同 rubric 重测 4/24 不一致；ORACLE_DOCS score2 19 vs ORACLE2 16（同 run +3）与 judge 不一致同量级。拟 P2R-19：复用同 48 个冻结 items/同一 8×6 batch 设计与同 rubric（score 0/1/2 + 7 子字段/D3），改用 **DeepSeek v4 flash API judge**（第二 judge 家族；与 generator/bank author 同模型，披露非生成独立）；8 calls，每批6 unique pid/3 each arm/无同题双臂同批（沿用 p2r18b batches/jid map；judge 不知 arm）；primary=Hy4.1 vs DeepSeek 48 items 评分一致性（exact/adjacent/direction agreement、QWK 描述性、3×3 matrix）；secondary=DeepSeek 下 ORACLE2 与 ORACLE_DOCS score2 counts/配对 3×3/子字段，及与 Hy4.1 方向是否同号；n=24 pairs（48 items 来自 24 query 各有2臂，非独立）；无 p/CI/bootstrap；不称 answer accuracy/human gold/因果/独立验证/confirmatory。问：可否冻结？缺什么/禁语？

---

## 顾问答复

可有条件冻结，暂不宜原样冻结。须补：①DeepSeek 精确模型版本/endpoint、温度、top_p、max_tokens、seed、重试/超时；②冻结 prompt、rubric、输出 schema、解析及缺测/无效分规则；③冻结 8 批 jid map、呈现顺序与盲法核验；④预注册主次分析、3×3 表、direction agreement 与“同号”判定、子字段汇总；⑤披露 judge 与 generator/bank author 同模型而非独立，24 query 配对不独立。补齐后可冻结。

禁语/禁断：answer accuracy、human gold、因果、独立验证/独立 judge/独立复现、confirmatory、显著/p/CI/bootstrap；不得将一致称“正确”，或将方向同号称“支持/验证/可泛化”。
