# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-29发现reranker输入body-only与dense/BM25 heading+body不一致；三bank上RERANK_H(heading+body)相对冻结RERANK all@5为3→3(P2R-24 n=10)、4→8(P2R-27 n=12)、2→4(P2R-28 n=13)；all@10 5→7、8→10、6→9。拟P2R-30将同一冻结候选配对消融扩到剩余两bank（无新作者/检索调用，仅重评分）：P2R-13 bank（旧DB，n=24，raw base_top100/rerank_top100，gold p2r11_gold_units）与P2R-16 held-out（n=8，raw BASE/RERANK/FUSE，gold p2r16_gold_units）；臂BASE/RERANK(冻结)/RERANK_H/FUSE(冻结)/FUSE_H=RRF60(BASE,RERANK_H)；同模型/token/正控（body重打分top5=冻结top5）/乱序稳定性；primary=P2R-13 RERANK_H vs RERANK all@5（并报all@10）；secondary=P2R-16、五bank并列表（n=24/8/10/12/13，不pool）；无p/CI/bootstrap；post-hoc；不称验证/泛化/accuracy/修复/因果。问：设计成立？P2R-13 raw字段/正控/两bank重叠/候选池/Stop/禁语缺什么？

---

## 顾问答复

可成立，但仅限事后描述性配对计数；无p/CI可接受，不得作推断。开跑前须补齐并设硬门槛：①P2R-13 raw逐条核验query、稳定doc/unit id、可重建heading+body的字段及rank/score；空字段、重复、截断、旧DB版本须与p2r11_gold_units可映射，否则主终点停止。②正控须逐query规定：同候选、模型/token/截断/ties下，body重打分全列表与冻结一致，至少top5集合顺序及分数一致；失败即停，不能只看汇总。③核P2R-13、P2R-16及五bank间query/doc/gold重叠并单列；固定快照，不pool，重叠项不作独立计数。④候选池须冻结为各自rerank_top100，不并集、不补召回；明确BASE/RERANK/FUSE深度、RRF60 ties及all@5/10去重和多gold计法。⑤Stop预注册：字段/对齐/正控/重叠任一失败即停；固定两bank五臂后不追加调参。⑥禁语还应避开held-out、提升、证明、复现等；统一称描述性差值。
