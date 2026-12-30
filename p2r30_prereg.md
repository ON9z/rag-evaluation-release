# P2R-30 预注册：reranker 输入格式消融扩至 P2R-13(n=24) 与 P2R-16(n=8)（post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r30.md`、`worker_p2r30_design_audit.md`、`worker_p2r30_stats_audit.md`。**本 prereg + preflight/manifest_pre 先行。** 不改冻结 raw/gold/DB。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 数据与披露
- P2R-13 bank：旧 DB `rag_p2_arxiv_ext_bge_b.db`（1241 chunks），n=24（HQ01–HQ24）；raw `p2r13_rerank_raw.json`（`base_top100`、`rerank_top100`、`scores_aligned_to_base`、`query_en`）；gold `p2r11_gold_units.json`（units 键 `acceptable`；不用 `acceptable_if_heading_included`；HQ09-B 含 heading 多 903 仍以冻结 `acceptable` 为准）。**P2R-13 无冻结 FUSE** → FUSE 用 RRF k60(BASE,RERANK) 重建，FUSE_H = RRF k60(BASE,RERANK_H)。
- P2R-16 held-out：旧 DB 1241 chunks，n=8（HQ32…）；raw `p2r16_retrieval_raw.json`（BASE/RERANK/FUSE/query_en）；gold `p2r16_gold_units.json`（多 acceptable 按 unit 一次）；FUSE 冻结，另验 RRF(BASE,RERANK)==冻结 FUSE 8/8。
- 两 bank 同旧 DB 存在候选交 445、同 chunk 632，**不独立、不双计、不并池**；与 P2R-24/27（同旧 DB）亦不并池；只并列描述。
- `design_label="reranker_input_format_ablation_extension_n32"`；post-hoc；`blind_to_trigger_evidence=false`；`p2r29_result_visible=true`；`confirmatory_supported=0`。

## 1. 臂与方法
- 固定候选：各 query 的 BASE top100（100 unique；P2R-13 `base_top100`，P2R-16 `BASE`）；query_en 取 raw 并核对。模型 `models/bge-reranker-base`（config `289adf7a…`/safetensors `ced967c4…`/tokenizer `9eb652ac…`）；Python 3.11/fp32/cuda/batch32/max512/默认 Sigmoid。
- 臂（五臂，各 bank 分开）：BASE（冻结）；RERANK（冻结 body-only）；**RERANK_H**（同候选输入 heading+'\n'+text，按 (-score,id)）；FUSE（P2R-16 冻结；P2R-13 重建 RRF60(BASE,RERANK)）；**FUSE_H**（RRF60(BASE,RERANK_H)）。
- 正控：body-only 重打分 100 个候选的分数与冻结 `scores_aligned_to_base`/raw 对齐误差 ≤1e-4，且完整排序（`(-score,id)`）与冻结 top100 一致；不满足 → Stop。乱序候选复测：分数 max|Δ|≤1e-4 且 top5 同。
- token/截断：query+doc 总 token（不截断）body 与 H 分别记录；>512 → Stop。title-only chunk 定义 N(text)==N(heading)；报各臂 top5/10 中数量；敏感性：剔除 title-only 后取前 5/10。
- 候选级配对：同 query 同候选 id 对齐 Δscore=s_H−s_body、Δrank=r_H−r_body（rank 1–100，正=降）；报中位/p95/最小/最大、正/负/零计数、top5/10 进出。

## 2. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary（post-hoc）**：P2R-13（n=24）RERANK_H vs RERANK 的 all_required_units@5（同时报 all@10）；转移 improved/same/worse 与 pids。
- **Secondary**：P2R-16（n=8）同表；两 bank 全部五臂 all@5/10、micro（2n）、any、docrep、cand_all@100；五 bank（P2R-13/16/24/27/28，n=24/8/10/12/13）并列表（不 pool）；候选级 Δscore/Δrank。
- 不报 p/CI/bootstrap/显著性；不跨 bank 合并/比差值；不把候选对当样本量。

## 3. Stop / 措辞
- Stop：hash/模型/query/候选/金标不符；正控全 100 排序/分数不符；RRF 验证 P2R-16 不符；token>512；NaN/缺候选/非 100 unique；乱序不稳；事后改口径/加臂。
- 不能写：验证/确认/证明/复现/独立/外部/held-out/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/上线/胜出/修复/排序；P2R-28 掉队=漏 heading；标题语义有效；FUSE_H 更优；`confirmatory_supported=0`。
