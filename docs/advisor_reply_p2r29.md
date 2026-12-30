# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。发现管线定义不一致：P2R-16/24/27/28 检索栈里 dense(MiniLM)与BM25输入是 heading+'\n'+text（含标题），但 CrossEncoder reranker score 用 (query_en, chunks[c]['text']) 仅正文，漏 heading；bge-reranker README 说 reranker 输入 question+document。P2R-28新语料 n=13 上 RERANK all@10 6/13 低于 BASE 11/13、FUSE 10/13；标题 chunk 在 RERANK top10 出现17/130（12/13 queries）。拟P2R-29受控配对消融：冻结候选 top100（BASE 列表）、query_en、merges；同 bge-reranker-base(max512,batch32)；只改 reranker 输入：body-only（原冻结 RERANK）vs heading+'\n'+body（RERANK_H）；在两旧bank(P2R-24 n=10,P2R-27 n=12)与新语料(P2R-28 n=13)上重算 all@5/10/micro/any/docrep/cand_all 与配对转移；并算 FUSE_H=RRF k60(BASE,RERANK_H)；无 p/CI/bootstrap；post-hoc；不称验证/泛化/accuracy。问：设计成立？输入格式/title chunk/截断/token/模型hash/paired对比/Stop/禁语缺什么？

---

## 顾问答复

有条件成立：这是**post-hoc诊断性受控消融**，只回答“reranker输入加标题是否改变排序”，不作验证/泛化。

须补清：
1. **输入格式**：明确bge-reranker-base实际模板（query+document是否tokenizer pair、分隔符、special tokens），不能只写字符串拼接；确认query_en一致。
2. **标题chunk**：定义title-only/正文重复标题；单列title-only及是否heading==title；分层报告17/130来自哪些候选，避免双计/格式伪影。
3. **截断/token**：max512是query+doc总长还是doc长；记录token长度、截断率、截断侧与长度分层；H输入可能因标题挤占正文预算，需说明。
4. **复现**：模型/权重hash、tokenizer版本、device、dtype、max_length、batch32、推理脚本与随机性；同候选同分计算顺序。
5. **paired对比**：逐query-候选配对score/rank差，报转移矩阵、翻转数、分数差分布、候选召回上限；旧bank与新语料分开；cand_all分母/缺失冻结；RRF候选池与缺失处理需同规则。
6. **Stop/口径**：预注册停止规则与主指标，失败不改口径；明确探索性、多重比较不推断。
7. **禁语**：除验证/泛化/accuracy，还应禁“显著、证明、提升、可靠、上线、优越、稳定”等；仅称描述性差异/排序变化。
