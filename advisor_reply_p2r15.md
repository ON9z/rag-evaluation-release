# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文分点，≤800 字）。
> 
> 背景：P2R-13（P2R-10 bank，24q）固定 EN_RRF_B100 top100 池 bge-reranker-base 重排：all@5 6→11、all@10 16→18；P2R-14（旧 P2R-6B bank，24q）同流程：all@5 6→8（+2）但 all@10 18→14（−4）；逐 unit rank 显示 rerank 既把 base rank 6–20 的 acceptable chunk 提升进 top5，也把 base top1–top10 的 acceptable chunk 推到 top10 外（如 1→14、2→18、3→44）。拟 P2R-15（post-hoc exploratory repair，两 bank 分开，无模型调用/无新检索）：用已冻结 raw 的 BASE 顺序与 RERANK 顺序再做 RRF k=60：`FUSE_RRF_B100 = RRF(k=60)(BASE_top100, RERANK_top100) -> top100`；候选集仍同一 top100 permutation。预注册 family：F1 primary（两 bank 各自）`FUSE_RRF − BASE` on all@5;B=100；F2 secondary `FUSE_RRF − RERANK` on all@5/all@10；F3 secondary `FUSE_RRF − BASE` on all@10；全报、不择优、无 p、不 pool、same-bank/历史暴露 blind=false、confirmatory_supported=0；敏感性沿用两 bank 冻结清单；机制诊断 rank changes/churn。
> 
> 请短答：
> Q1) 这是否可作为 post-hoc two-bank exploratory repair 冻结？一个固定 RRF k=60 融合是否比网格/权重调参更可取？需要怎样标注“事后/两 bank 复用/非确认”？
> Q2) 预注册 family/primary 是否合理（F1 primary 两 bank；F2 修 all@10 回退）？是否应只留一个主要 endpoint 或改 primary 为 `FUSE vs RERANK all@10`？如何避免“修 all@10”听起来像事后选指标？
> Q3) 预检/负控/统计最小必报（候选 permutation、融合复算、两 bank 分开、不 pool、LODO doc 43/46、bootstrap、无 topic for old bank）？
> Q4) Stop 线/不能说的话（尤其不能把 FUSE 描述性结果说成修复成功/rerank 有效/跨 bank 一致）请给可执行修改。

---

## 顾问答复

**Q1** 可以冻结为 post-hoc two-bank exploratory repair，但须在计算 FUSE 前冻结脚本/清单/hash，且明示无模型调用、无新检索、候选仍同一 top100 permutation。固定 RRF k=60 优于网格/权重调参：避免二次调参和多重比较；但须说明 k=60 是约定先验，不做择优网格，敏感性仅按既有冻结清单。标注：`post-hoc exploratory`、`two-bank reuse`、`non-confirmatory`、`same-bank/history exposure`、`blind=false`、`confirmatory_supported=0`、无 p、不 pool、全 family 全报、不择优。

**Q2** F1 作为 primary（两 bank **各自** `FUSE−BASE all@5`）可作 reporting hierarchy，但不可把两 bank 合池；无 p 时 primary 主要防止事后挑指标。建议保留一个主终点：每 bank 的 `FUSE−BASE all@5`；F2/F3 均 secondary。不要在看到 rerank 回退后把 primary 改为 `FUSE−RERANK all@10`，那更像事后换臂/换指标。可将 all@10 明名为“回退护栏/安全性终点”，而非“修复目标”。若必须只留一个主要 endpoint，仍留 F1。

**Q3** 最小必报：候选集逐 bank 完全相同且仅重排；由冻结 raw 复算 BASE/RERANK/FUSE，固定 tie-break、checksum，并做 self-fusion 恒等负控（BASE+BASE=BASE、RERANK+RERANK=RERANK）；两 bank 全部分开、不 pool；报告逐 unit rank/churn、acceptable chunk 移动；预注册 LODO doc 43/46（分开报）；按 unit/query 的 paired bootstrap 给描述性区间（无 p）；old bank 不报 topic 分析；全报 all@5/all@10 及差值，含负结果。

**Q4** Stop：候选集改变、复算不一致、tie-break/清单缺失、跨 bank pooling、任何未登记变体或调参即停。表述上限：FUSE 相对 RERANK 改善只能写“缓解/相对 RERANK 未回退”，不可写“修复成功”；只有同时优于 BASE 才可写“相对 BASE 改善（探索性）”；不得写“rerank 有效”“跨 bank 一致/泛化/确认”。可执行修改：标题和字段统一改为 `post-hoc exploratory two-bank repair`，附冻结协议与全 family 结果表，保留 null/negative，`confirmatory_supported=0`。
