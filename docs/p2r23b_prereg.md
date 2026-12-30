# P2R-23B 预注册：P2R-23 生成协议修正后重跑（2026-12-29）

> 依据 `p2r23_stop_report.md`：P2R-23 生成答案暴露词 3/40（BASE5 HQ38/HQ39、RERANK5 HQ38 含“未提供”）违反预注册 0/8/臂，已 Stop、未 judge、不分析。P2R-23B 仅修正生成 prompt 头部措辞（去掉“参考信息”字样、禁止评论内容来源/完整性），设计、查询、五臂、contexts、批次、judge 协议、DeepSeek D1×3 与 Hy4.1 H1×2、分析口径与 Stop 规则均与 P2R-23 相同；不修改 P2R-23 停止数据、不重用其答案。**`confirmatory_supported=0`；`exploratory_only`。**

## 0. 与 P2R-23 相同部分
- 8 查询（HQ32,33,34,35,36,38,39,40）；5 臂×8=40 答案；contexts = P2R-16 top5（BASE/RERANK/FUSE）与 ORACLE2(first acceptable per unit, 2 chunks)；生成 DeepSeek v4 flash API；per-arm 2 批×4（`p2r23_gen_batches.json` 同）；judge 10 批×4（L001–L040，seed 20261254，`p2r23b_judge_batches.json`）；DeepSeek D1 3 runs + Hy4.1 H1a/H1b 2 runs；context-aware 明确化 rubric 同 P2R-21 ctx_new（加空 context 句）；8 字段；技术失败同 prompt 重试 1 次，仍失败 → Stop；无 p/CI/bootstrap；n=40=8pid×5臂非独立；DeepSeek=generator/gold 同源（自评披露）；Hy4.1 与 clean gate 同家族；无 human/第三家族；非盲；不称 held-out/验证/独立/accuracy/因果/确认/泛化；`confirmatory_supported=0`。

## 1. 生成 prompt 修正（P2R-23B 唯一变更）
- head_ref_v2：`你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。`
- head_none 同 P2R-23（NO_CONTEXT 无 ref）。
- 生成后仍做禁词扫描（材料/passages/passage/检索/系统提示/未提供），要求 0/8 per arm；再次非 0 → Stop（P2R-23B 停止，不再补跑）；答案非空/pid 顺序校验；生成 batch 冲突表与 P2R-23 相同（build 时断言）。
- judge prompt/批次/分析口径不变；judge 前重新 preflight/manifest_pre。

## 2. Stop / 不能说的话
- 同 P2R-23：执行 Stop（hash/prompt/context/批次/JID/解析/模型头/页脚/重试后失败/批平衡/事后改动/暴露词非零）；不能写 accuracy/验证/确认/独立/held-out/盲/泛化/因果/提升/有效/修复/排序/稳定/可靠/效度/ORACLE 上界/必要充分/显著/p/CI/bootstrap/生成方差已测；`confirmatory_supported=0`。
