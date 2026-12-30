# P2R-9 外部 arXiv 新主题扩容 Phase A 预注册（2026-12-26；新 docs + 审计；非 confirmatory）

> 依据 `advisor_reply_p2r9.md`：Phase A 20 新主题×count20；净 docs 预计 250–360；ext-only DB；不上 combined 当 fresh；审计门槛；不 author/不跑实验检索；不称 confirmatory/480 ready。

## 1. 冻结范围
- 仅取 arXiv title+abstract metadata（metadata CC0/ToU 记录，不下载全文）；输出新 docs/chunks DB 与审计；不 author、不 relation judge、不检索实验、不改 P2R-7/P2R-8 结论；非 confirmatory。

## 2. 冻结主题（20 个；避开旧 18 主题；cs.CL/LG/CV/IR/SD）
1. `site:arxiv.org/abs cs.CL 2025 2026 long context window language models`
2. `site:arxiv.org/abs cs.CL 2025 2026 LLM agents tool use planning`
3. `site:arxiv.org/abs cs.CL 2025 2026 hallucination factuality verification`
4. `site:arxiv.org/abs cs.CL 2025 2026 instruction following LLM as judge`
5. `site:arxiv.org/abs cs.LG 2025 2026 efficient fine-tuning LoRA quantization`
6. `site:arxiv.org/abs cs.CV 2025 2026 diffusion models image video generation`
7. `site:arxiv.org/abs cs.LG 2025 2026 graph neural networks molecular protein`
8. `site:arxiv.org/abs cs.LG 2025 2026 federated learning privacy preserving`
9. `site:arxiv.org/abs cs.LG 2025 2026 causal inference uncertainty quantification`
10. `site:arxiv.org/abs cs.CV 2025 2026 video understanding multimodal reasoning`
11. `site:arxiv.org/abs cs.SD 2025 2026 speech audio language models`
12. `site:arxiv.org/abs cs.CL 2025 2026 safety jailbreak red teaming`
13. `site:arxiv.org/abs cs.CL 2025 2026 math formal theorem proving`
14. `site:arxiv.org/abs cs.IR 2025 2026 sequential recommendation systems`
15. `site:arxiv.org/abs cs.IR 2025 2026 conversational search query understanding`
16. `site:arxiv.org/abs cs.CL 2025 2026 document layout OCR understanding`
17. `site:arxiv.org/abs cs.LG 2025 2026 time series forecasting foundation models`
18. `site:arxiv.org/abs cs.LG 2025 2026 embodied AI robot planning`
19. `site:arxiv.org/abs cs.LG 2025 2026 AI for scientific discovery`
20. `site:arxiv.org/abs cs.CL 2025 2026 data contamination benchmark leakage`
- 每主题 `_ds_search.py --query Q --count 20 --content --json --out p2r9_batch_i.json`；记录 query/timestamp/raw JSON SHA；过滤 arxiv.org/abs、有摘要/title、非重复；去重后每主题若有 >20 用 sha256(id+salt) 确定性抽样；<12 合格记 underpowered。

## 3. 去重/建库（ext-only）
- canonical arXiv ID（去版本/URL/query）vs 旧 330 + within new；归一化 title NFKC lower 去标点零重复；摘要近重 8-gram Jaccard≥0.8 或 BGE embedding cos≥0.95（记录复核）；不手工挑 docs。
- chunk 500/100/min10 同 build script；BGE-small-zh-v1.5（记录模型 hash）；生成 `rag_p2_arxiv_ext_bge.db`（**仅新 docs**）；不混旧 docs；combined 另建仅后续，不作为 fresh。
- 记录 docs/chunks 统计、DB/文档 hash、URL/rank/date、license/ToU（metadata CC0）。

## 4. 审计硬门槛（通过才可下一轮新 bank）
- ID/title/old quotes（N 后连续 ≥6–8 token）在新 chunks 零泄漏；
- 旧 query/answer 13-token shingle 零命中（短 query 用全串精确匹配）在新 docs/chunks；
- 旧答案精确跨度零命中；旧答案语义可答性 screening（仅审计用 BM25/embedding top-k + DeepSeek/Hy4.1 judge，不算实验检索）：命中率 ≤5%，命中 docs 从 fresh 池剔除；>5% Stop；
- duplicate/family 报告（同作者/近似标题簇）；每 doc chunks 分布；每主题合格 docs 数；审计脚本 hash。
- 停止线：Phase A 净 docs<250；或任一旧泄漏硬门槛失败；或 ≥1/3 主题合格 docs<10；或旧答案 screening>5% → Stop，不进入 author；不扩大 author 直到审计通过且产率估计稳定。

## 5. 不能说的话
- 不能称 confirmatory/最终 held-out/可支持 480；不能把 combined 当 fresh；不能以 13gram 零命中代替全部泄漏审计；不能把审计 top-k 当实验检索结果；不能在本轮后报告 relation/author 最终结论；`confirmatory_supported=0`。
