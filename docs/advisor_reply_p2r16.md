# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文分点，≤700 字）。
> 
> 背景：P2R-15（两 frozen bank 24q，post-hoc）F1 FUSE−BASE all@5：P2R10 +4（10 vs6）、P2R6B +5（11 vs6）；F2 FUSE−RERANK all@10：P2R6B +6（20 vs14）、P2R10 0（18 vs18）；两 bank 均已被多轮复用。现拟 P2R-16：用 P2R-10 未入 bank 的 8 条 clean 查询（HQ32,33,34,35,36,38,39,40；16 units/16 docs/no shared docs/chunks；HQ35-A、HQ40-A 各 2 acceptable；1 doc 与 P2R-10 bank 重叠；6 topics）作 **held-out 查询检查点 n=8**；新翻译 8 条（DeepSeek 零 entity 示例模板；Hy4.1 审计 1 batch；任一 critical/非 critical fail → Stop）；冻结流程 BASE=EN_RRF_B100、RERANK=bge-reranker-base top100、FUSE=RRF k60(BASE,RERANK)；唯一 primary `FUSE−BASE all@5`，secondary `FUSE−RERANK all@5/all@10`、`FUSE−BASE all@10`；n=8，无 p、无推断、无 topic 推断、逐条 exact counts、`heldout_query_checkpoint_n8`、blind=false、confirmatory_supported=0；不做新 bank/无 ZH/无 BM25-only。
> 
> 请短答：
> Q1) 该 n=8 未入 bank clean 查询作 held-out 检查点是否可冻结？如何披露同 corpus/同 author/1 doc overlap/已见语义审计/极小 n？是否值得做还是会被 n=8 噪声误导？
> Q2) 翻译审计阈值（8 条“任一 fail → Stop”）是否合理？preflight/统计最小必报（16 units、multi-acceptable、permutation、token、重复、tie、无 p、无 topic）？
> Q3) 结论上限/不能说的话；是否应只报逐条 exact 而不报 bootstrap？
> Q4) Stop 线与实现陷阱。

---

## 顾问答复

**Q1｜可冻结性**  
- 可冻结为**探索性“未入bank查询检查点”**，不可称独立held-out验证或确认性实验。须预注册查询/翻译版本、冻结流程、primary/secondary、评分、Stop线；`blind=false`、`confirmatory_supported=0`。  
- 披露：同corpus/同author；作者已见语义与审计；1 doc与P2R-10 bank重叠；非盲、非外部；n=8极小，单条翻转即可改计数。建议逐条列HQ、unit、acceptable、doc/chunk重叠及是否命中。  
- 值得做仅作**错误检查与方向一致性**；不能据以改bank、调参或宣称泛化。若目标是统计验证，n=8会误导，宁可不做。

**Q2｜审计与最小必报**  
- “任一fail→Stop”保守且可接受，但须先定fail rubric与分级；critical必停，非critical也停须预注册，避免事后解释。零entity示例模板可用，但审计须查entity/数字/否定/比较/可接受答案/语言；单batch建议留审计记录与复核。  
- 最小必报：16 units及逐条unit/acceptable数（HQ35-A、HQ40-A各2）；doc/chunk重叠与去重规则；多可接受答案计分；排列/运行顺序或标签置换方案及处理；token/截断与预算；重复/缓存/确定性；tie与RRF并列规则；all@k定义；无p、无topic推断；exact counts；失败/缺失清单。  
- 预检：库快照、模型/reranker版本、top100、k60、查询ID、去重、旧bank泄漏检查。

**Q3｜结论上限**  
- 只能报“该8条、该冻结流程下的描述性exact计数差异”。不能称显著、泛化、独立验证、因果、bank污染、优于、无效应、topic级结论或确认性支持。  
- 是，优先只报逐条exact及汇总计数（百分比可附注描述）；不做bootstrap/p/CI推断。若做bootstrap也只能探索性敏感性，且不作为结论，建议不做。必须同时报告全部预设primary/secondary，避免选择性。

**Q4｜Stop线与陷阱**  
- Stop：任一预设审计fail、审计未决、查询/库重叠超预设、快照或版本漂移、n≠8/16 units、缺doc/chunk、tie规则未定、运行异常；结果后不得换查询/指标/模型或加bank。  
- 陷阱：RRF并列/截断、同doc多chunk去重、all@k单位不一致、reranker并列、多acceptable计分、tokenizer/查询长度、缓存与旧bank泄漏、审计者知情偏倚、翻译后挑查询、把one-doc overlap隐去、选择性报告secondary。
