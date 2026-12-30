# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-23C后clean32已用尽；拟P2R-24建新doc-mini-bank（retrieval checkpoint）：从ext DB 255 docs中取未入P2R10 bank且未出现于p2r10_pairs40的185 docs，按存储BGE embedding余弦取16个互不重叠高相似配对（cos≥0.875，32 docs；非随机）；用Hy4.1 WorkBuddy（4批×4，P2R-10高质量出题规则简化版）author query+answer+quote1/2；确定性检查（JSON/usable/单问句/quote逐字在abstract、去空白20–80字符原文≤100/query无quote泄漏LCS≤15/answer无来源标签）+DeepSeek clean audit（PASS only）；<8 clean则Stop；clean queries用DeepSeek译EN（同P2R-11模板）；冻结检索栈BASE/RERANK/FUSE（MiniLM+BM25 jieba+RRF k60+BGE reranker；top100; query_en；定义v3 all_required_units@5/10、micro unit recall、any5、docrep5、candidate_all）；units=每query两quote，acceptable=对应doc中含quote的chunks（需唯一/至少1）；n≈8–16描述性exact counts，无p/CI/bootstrap；不称独立验证/确认/泛化/accuracy。问：设计成立？16 pairs/Hy4.1 author/clean gate/翻译/units/Stop/禁语缺什么？

---

## 顾问答复

原则上只能成立为描述性检索检查点，不能称独立验证。缺：①16对需预注册抽样/配对算法、BGE版本与归一化、tie-break、排除规则、185计数复核；②Hy4.1需冻结版本/温度/提示、4批顺序、与p2r10 bank及pairs40去重；③clean audit需固定模板/模型hash、双审或仲裁、PASS阈值、作者-审计盲法；④翻译需冻结DeepSeek版本/温度、query_en验收、实体数字保留、回译核验，并明确quote/answer是否保留原文；⑤units需明确两quote同/异doc、唯一性、跨chunk/重复/大小写标点匹配及零可接受chunk处理；⑥指标需定义分母/聚合、候选池、top100与rerank输入、缺失/平局；⑦Stop需给8阈值依据、8–15是否继续、停止后不分析；⑧禁语增“验证/确认/显著/准确率/泛化/可复现”，报告全部n与损耗，仅exact counts，无推断。否则存在选择与泄漏偏倚。
