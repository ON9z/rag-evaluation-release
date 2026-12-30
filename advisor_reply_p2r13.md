# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文分点，≤800 字）。
> 
> 背景：P2R-12（same-bank follow-up，P2R-10 24-query bank）结果：EN_RRF_B100 6/24 vs ZH_RRF_B100 5/24 all@5（Δ+1，b=2/c=1），两臂 candidate_all@100=24/24；BM25-only all@5 7/24（描述性）；dense_en_B50 candidate 22/24 但 all@5 2/24。说明候选覆盖高、top5 排序是 gap。拟 P2R-13（另一轮 same-bank exploratory）：固定 `EN_RRF_B100` top100 候选池，用本地 `models/bge-reranker-base`（CrossEncoder，CUDA，max_length=512，batch32，输入英文 query_en + chunk body text，tie (-score,chunk_id)，同 P2R-5 E 输入配方但 top100 vs 旧 top50）仅重排，primary `EN_RRF_rerank_B100 − EN_RRF_B100` on all@5;B=100；secondary 对称 `ZH_RRF_rerank_B100 − ZH_RRF_B100`（同 reranker/英文 query，仅描述）；candidate_all@100 恒等；预检含模型 hash/离线/加载/截断（body text 预计 max<512；若 >0 截断则 Stop）、permutation 断言、重复评分一致、无 p/无确认性、same-bank 标签与全部 P2R-11/12 边界；不做任何融合/权重/阈值/分解/翻译改动。
> 
> 请短答：
> Q1) 这个以固定候选池仅重排为唯一干预的设计能否作为 same-bank exploratory follow-up 冻结？是否应只做 EN 一条 primary，删掉 ZH 对称 secondary 以最小多重性？仍称“reranker 有效”禁语边界？
> Q2) 预检/负控是否漏项（截断测量用 query_en+body、>0 Stop、permutation、重复评分、模型 revision/hash、candidate 恒等）？
> Q3) 统计/分层/敏感性最小必报；同一 bank 第三次探索如何标注/禁止哪些说法？
> Q4) Stop 线/实现陷阱（BGE reranker 加载/显存/确定性/分数 tie/离线/旧文件保护）请给可执行修改。

---

## 顾问答复

**Q1** 可作为 same-bank exploratory 冻结，但须先写死配置、代码/数据/模型 hash 后再跑；固定 top100 候选、仅重排是干净单干预，candidate_all@100 恒等可作护栏。建议只保留 `EN_RRF_rerank_B100−EN_RRF_B100` 为 primary，删 ZH 对称 secondary：同一 24-query bank 已多次看，任何额外臂只增多重性与事后挑选空间。仍禁用“reranker 有效/提升/优于/显著/证明/泛化/确认”；只可写“该 bank、固定池、该配置下 all@5 的探索性点估计/描述性变化”，不作有效性或因果推断。

**Q2** 基本覆盖，补：①截断须按该 reranker tokenizer 的 `(query_en, body)` 配对模板计 token，含 special tokens，记录 max 与 >512 条数；仅 body<512 不够；>0 即 Stop。②permutation 须做候选顺序置换后 top5、排序及候选集不变；同时查 100/100、无重复/丢失、top5⊂原 top100、ID 顺序可追溯。③重复评分须全流程重复（同 batch 与换序）并报告 NaN/Inf、最大分差及 top5 稳定性；不只重复单条。④补 tokenizer/config/revision、模型文件 hash、离线标志、CUDA/库版本、配对模板版本。⑤无操作基线即原 EN_RRF_B100；常数分数+chunk_id tie 可作排序逻辑负控。

**Q3** 最小必报：24 条配对表与 2×2（b/c）、Δall@5、top5 churn/名次变化、candidate_all@100=24/24 恒等；只描述性，不报 p、不作确认性推断，区间若给须标探索性。分层仅按原 EN/ZH 描述，不作亚组结论；敏感性报 tie 规则、重复/换序、截断=0、batch 固定。标注“P2R-13：同 bank 第 3 次 exploratory/reuse，非独立验证”；禁“reranker 有效、显著提升、优于 BM25/旧臂、可泛化、确认”及事后选配置。

**Q4** Stop 线：截断>0、hash/tokenizer/模板不匹配、离线加载失败、候选≠100、置换/重复不稳定、NaN/Inf、OOM（不得静默改 batch/精度即续跑）、任何需融合/权重/阈值/翻译改动。实现：本地 `local_files_only`；eval+inference_mode、固定 fp32/无 autocast、单 CUDA、固定 seed/确定性设置；batch32 冻结，OOM 即 Stop；排序键严格 `(-score, chunk_id)`，不四舍五入分数；输出独立新目录并原子写 manifest；输入只读+sha256，保护/不覆盖 P2R-12 旧文件；禁止自动重试调参。
