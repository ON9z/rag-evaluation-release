你是 RAG 实验审稿人。请短答（中文分点，≤800 字）。

背景：P2R-13（P2R-10 bank，24q）固定 EN_RRF_B100 top100 池 bge-reranker-base 重排：all@5 6→11、all@10 16→18；P2R-14（旧 P2R-6B bank，24q）同流程：all@5 6→8（+2）但 all@10 18→14（−4）；逐 unit rank 显示 rerank 既把 base rank 6–20 的 acceptable chunk 提升进 top5，也把 base top1–top10 的 acceptable chunk 推到 top10 外（如 1→14、2→18、3→44）。拟 P2R-15（post-hoc exploratory repair，两 bank 分开，无模型调用/无新检索）：用已冻结 raw 的 BASE 顺序与 RERANK 顺序再做 RRF k=60：`FUSE_RRF_B100 = RRF(k=60)(BASE_top100, RERANK_top100) -> top100`；候选集仍同一 top100 permutation。预注册 family：F1 primary（两 bank 各自）`FUSE_RRF − BASE` on all@5;B=100；F2 secondary `FUSE_RRF − RERANK` on all@5/all@10；F3 secondary `FUSE_RRF − BASE` on all@10；全报、不择优、无 p、不 pool、same-bank/历史暴露 blind=false、confirmatory_supported=0；敏感性沿用两 bank 冻结清单；机制诊断 rank changes/churn。

请短答：
Q1) 这是否可作为 post-hoc two-bank exploratory repair 冻结？一个固定 RRF k=60 融合是否比网格/权重调参更可取？需要怎样标注“事后/两 bank 复用/非确认”？
Q2) 预注册 family/primary 是否合理（F1 primary 两 bank；F2 修 all@10 回退）？是否应只留一个主要 endpoint 或改 primary 为 `FUSE vs RERANK all@10`？如何避免“修 all@10”听起来像事后选指标？
Q3) 预检/负控/统计最小必报（候选 permutation、融合复算、两 bank 分开、不 pool、LODO doc 43/46、bootstrap、无 topic for old bank）？
Q4) Stop 线/不能说的话（尤其不能把 FUSE 描述性结果说成修复成功/rerank 有效/跨 bank 一致）请给可执行修改。