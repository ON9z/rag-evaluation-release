# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-32发现docrep可被title-only chunk满足（BASE2/76、RERANK3/76、FUSE3/76行）；P2R-29/30/31剔title-only后取前5/10从未降低六bank BASE/RERANK/FUSE的all@5/10。拟P2R-34新检索干预（无新作者/judge调用）：在六bank（P2R-13 n24、P2R-16 n8、P2R-24 n10、P2R-27 n12、P2R-28 n13、P2R-31 n9；旧DB 1241 chunks∩body988、新DB2个）上，把title-only chunks（N(text)==N(heading)；金标acceptable均非）从检索候选池剔除，重跑冻结检索栈：BASE_nf(dense+BM25 RRF top100 over body chunks)、RERANK_nf(body输入)、FUSE_nf=RRF60(BASE_nf,RERANK_nf)；对照冻结BASE/RERANK/FUSE（各自top5/10/all metrics）；正控：全chunks重算BASE/RERANK top5==冻结top5；primary=每bank all@5 BASE_nf/RERANK_nf/FUSE_nf vs冻结对应（逐query转移；bank级升/平/降计数）；次=all@10/micro/any/docrep/cand_all/候选池body100；token/稳定；无p/CI/bootstrap；post-hoc；不称修复/提升/确认/泛化/accuracy。问：设计成立？候选池/IDF/embedding/正控/重叠/分母/Stop/禁语缺什么？

---

## 顾问答复

暂不成立，属条件性post-hoc描述设计，须先冻结补全：①候选池：预注册title-only判定、规范化、ID/去重/tie；明确“body语料重建”还是“top100后过滤”，不可混称；新DB2同法且不跨库合并。②BM25须在body-only重算IDF；embedding可复用，但ANN索引须重建或改精确检索；模型、tokenizer、索引冻结。③正控须比BASE/RERANK/FUSE完整top100 ID与分数及可复现性；仅top5不足。④核查title-only与body/金标/docrep重叠、同doc多chunk、跨bank泄漏。⑤分母固定：冻结与nf同query/金标集；明确无金标、any、docrep去重、cand_all、body100、空bank及升/平/降规则。⑥预注册stop：正控失败、body候选<100、重叠或可接受title-only即停；token/稳定性阈值先定，不改口径。⑦禁语：不写修复/提升/确认/泛化/accuracy/证明/显著/因果，只报描述性差异。另六bank数须与登记一致；P2R-34明确为post-hoc。
