# P2R-16 提案草案：P2R-10 未入 bank 的 8 条 clean 查询作 held-out 查询检查点（BASE / RERANK / FUSE；2026-12-28）

## 0. 触发证据与目标
- 目前 P2R-13/14/15 都在两 bank 的已见 24 条上探索；需要至少一个**未参与检索/重排/融合评估的新查询集**做小型 held-out 检查点，检验冻结的 BASE / RERANK / FUSE 流程在未见查询上是否出现方向性变化。P2R-10 author 的 40 attempt 中 semantic clean=32，前 24 入 bank；**剩余 8 条 clean 查询（HQ32,HQ33,HQ34,HQ35,HQ36,HQ38,HQ39,HQ40）从未出现在 P2R-11..15 的检索/重排/融合中**。
- 8 条查询静态核对（`p2r10_pilot_validation.json` valid + `p2r10_semantic_audit_results.json` clean_ids − `p2r10_bank.json`）：16 units / 16 unique docs（无 shared doc/chunk）；multi-acceptable：HQ35-A（[1026,1027]）、HQ40-A（[785,786]）；A_doc≠B_doc 8/8；文档与 P2R-10 bank 重叠 **1 个**（`arxiv:2509.14297`，HQ34-B 与 bank HQ10-B）披露；topics 6 个（12×2,17×2,20/11/16/14各1）；无 topic 推断。
- 为什么仍不是独立验证：同 corpus（ext 255 docs）、同 author/模型家族、同 topic 邻接、8 条来自同一 clean 32、1 doc 复用、P2R-10 语义审计已见；标 `heldout_query_checkpoint_n8`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`、exploratory_only；n=8 只报 exact counts/逐条，无 p、无推断、不外推。

## 1. 固定流程（与 P2R-12/13/15 相同）
- 语料：`rag_p2_arxiv_ext_bge_b.db`（255 docs/1241 chunks）；chunk `heading+"\n"+text`；MiniLM snapshot `e8f8c211…` max_seq_length=256/tokenizer 256；BM25 精确同前（jieba/STOP/k1=1.5/b=0.75/heading+text/score>0/tie `(-score,chunk_id)`）。
- 翻译：新 8 条用 DeepSeek v4 flash、P2R-11 零 query-specific entity 示例模板（只传 id+text；无 gold/docs/旧结果）；输出 `p2r16_translation_prompt.md` / `p2r16_translation_reply.md`；Hy4.1 翻译审计 1 batch（扩展字段含 critical_error）；**任何 critical error 或任何非 critical fail → Stop（不检索）**；QA pid 顺序 8、无 CJK/单行/实体数字保留。
- Arms（每 query）：
  - `BASE = EN_RRF_B100`：EN 翻译 query dense top100 + 同 query_en BM25 top100 → RRF k60 top100；
  - `RERANK`：BASE top100 用 `models/bge-reranker-base`（离线 CUDA Sigmoid、max_length=512、batch32、输入 `(query_en, body text)`、tie `(-score,chunk_id)`）重排；
  - `FUSE_RRF_B100 = RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100, RERANK_top100)`。
- 无 ZH rerank/无 ZH 对比/无 BM25-only/无新 bank authoring/无重译/无参数搜索。
- 预注册 contrasts（n=8；仅描述、无 p、不择优）：**F1 primary** `FUSE_RRF_B100 − BASE` on `all_required_units@5;B=100`；F2 secondary `FUSE − RERANK` on all@5/all@10；F3 secondary `FUSE − BASE` on all@10；F4 三臂全表/逐条。
- 预检：gold 用 Python3.14 definitions_v3.N + ext DB body text 重算 16/16 与 valid 的 acc1/acc2 一致；0 空；1-based 负控 0/16；multi-acceptable 2；16 unique docs/no shared；doc overlap 1 记录；翻译 QA/审计通过；MiniLM 256 断言；rerank 800 pairs token stats n_gt512=0 否则 Stop、合成 >512 负控；rerank permutation/candidate 恒等（800 pairs，候选集 8×100）；重复评分（原序+换序）max|Δ|≤1e-4/top5 稳定；常数 tie/真实 RRF 平局按 chunk_id、hand fixture；protected 文件 hash；报告扫描（标签/禁词/注入必红）。
- 统计：n=8 只报 exact counts、逐 query、paired counts；无 p/McNemar；可报 query bootstrap 仅作显示（标 n=8 不可推断）；不做 LODO 推断（仅描述）；effective clusters ≤8<10 → exploratory_only；无 topic 推断。
- 不能说的话：confirmatory/独立验证/外部验证/泛化/held-out 验证成功/验证 P2R-13/14/15；reranker 有效/提升/优于/显著/证明；修复成功；跨 bank 一致；把 n=8 当稳定证据；all@5=answer accuracy；`confirmatory_supported=0`。
