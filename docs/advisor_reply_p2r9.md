# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-8 已按你的停止线在检索前 Stop（v2 关系保留 prompt fidelity bad 11/24）。按你 p2r8 建议：停止 decomposition 推广，回到扩 corpus / 构建更大 fresh query bank。现拟 **P2R-9 corpus 扩容**（仍非 confirmatory；本轮只取新 docs+审计，不 author/不检索）：
> - 现有语料：330 docs / 1524 chunks / 18 topic searches（`ds_arxiv_batch_1..18.json`；arXiv title+abstract metadata CC0）；relation 预筛/held-out 已显示 330-doc 候选池不足（1028 pairs，relation yes 137，P2R-6B 后剩 154 unjudged 且触及 final24 docs）。
> - 拟新增 18–20 个**新主题** DeepSeek Search `site:arxiv.org/abs`（cs.CL/cs.LG/cs.CV/cs.IR 2025-2026；避免复用旧 18 主题；如 long context、agents/tool use、hallucination/factuality、instruction following/LLM judge、low-resource multilingual、efficient fine-tuning、diffusion/generative vision、GNN/molecular、federated/privacy、causal/uncertainty、video/multimodal reasoning、speech/audio LLM、safety/jailbreak、math/formal reasoning、recommender、conversational search 等）；每主题 count≈20，`_ds_search --content --json`；收集 title+abstract；arXiv ID canonical 去重 vs 330 existing + within new；只保留 metadata、不下载全文。
> - 构建 `rag_p2_arxiv_ext_bge.db`（新 docs only；同 chunk 500/100/min10；BGE-small-zh-v1.5 embedding；记录 docs/chunks stats、hash、license/ToU）；审计：旧 quotes 在新 chunks 泄漏（0？）、旧 queries/answers 13gram、旧答案可答性（至少 screening）、duplicate/family、每 doc chunks；不把旧 330 docs 混入新 ext DB（或另建 combined 供后续新 bank？）。
> - 后续（下一轮新 prereg）：在新 docs/ext corpus 上构关系候选 pairs → relation judge → author v4.1/v4.2 → Hy4.1 audit → fresh held-out bank；不触碰旧 P2R-7 结论。
> 问短答：
> 1) 此扩容方案/目标 docs 数是否合理？为达 24 clean held-out + 未来 480，需新增多少 docs/主题（估计 & 是否分阶段）？
> 2) ext DB 应该只含新 docs 还是新旧合并？旧答案/旧 query 泄漏审计做到什么程度才可称 fresh（不称 confirmatory）？
> 3) 主题选择/去重/抽样细节、停止线、不能说的话。请给可执行 prereg 条款。

---

## 顾问答复

**短答结论：方案方向合理，但只能算 Phase A pilot；18–20 主题×20 是“扩一档”，不是足够支撑 480。ext DB 应只含新 docs，combined 另建且不用于 fresh 声明。fresh 必须靠硬门槛审计，且仍只能写“non-confirmatory fresh-for-P2R-9”。**

### 1) 规模/目标 docs
- **Phase A 取 20 个新主题**，每主题 `count≈20`，原始 360–400；arXiv ID/title/abstract 去重后预计**净 300–360 docs**。合理，但余量小。
- 现有 relation-yes 产率约 `137/330≈0.42/doc`。若 **24 clean held-out 是最终 query/pair**，按 author/Hy4.1 审计保留率 0.3–0.5，需 relation-yes 约 48–80，即净 docs 约 **120–200**；Phase A 够但稳妥应到 **450–600 净 docs**。若 24 是 docs，则 300–360 足够。
- 若 **480 是未来最终可用 query/pair**：按 0.4 审计保留率，需 relation-yes≈1,200，净 docs≈**2,500–3,000**；若 480 只是 relation-yes 候选，则净 docs≈**1,200–1,500**。因此必须分阶段：A（20 主题/≈350 净）→ 审计与产率估计 → B 再加 60–100 主题到 1,500 净；若 480 指最终可用则继续到 2,500+。不要一次拍 18–20 主题就宣称可到 480。

### 2) DB 与 fresh 标准
- **主产物 `rag_p2_arxiv_ext_bge.db` 只含新 docs**；旧 330 docs 不混入。另建 `combined` 时加 `source=old|ext`、原始 ID/版本、hash，仅作后续系统语料，**不得用 combined 宣称 fresh/held-out**。
- 称 fresh 的最低审计：`ext-only`；canonical arXiv ID 与旧 330 零重合；归一化 title 零重合；旧 quote 归一化后 ≥6–8 token 连续片段在新 chunks **零命中**；旧 query/answer 的 13-token shingle **零命中**（短 query 用全串精确匹配）；命中即剔除该 doc/chunk 并记录。旧答案审计用**仅审计用** BM25/embedding top-k + 判定，不算实验检索：精确旧答案跨度零命中；语义可答率目标 ≤5%，命中 docs 从 fresh 池剔除；>5% 则 fail 重做。Near-duplicate：ID/title 精确去重 + abstract 8-gram Jaccard≥0.8 或 BGE cosine≥0.95 人工复核；family 审计报告同一作者/近似标题簇。
- 做到上述也只能说 **“fresh-for-P2R-9, non-confirmatory”**；不能说 confirmatory、独立总体、泛化验证、无泄漏（未测维度）、P2R-7 复现。

### 可执行 prereg 条款
1. **范围冻结**：P2R-9 只取 metadata、建 ext DB、审计；不 author、不跑实验检索、不触碰 P2R-7 结论；非 confirmatory。
2. **主题冻结**：预先列 20 个新主题及精确 query 串、日期 2025–2026、允许 arXiv 类别（cs.CL/LG/CV/IR；音频主题如用 eess.AS/cs.SD 须预先列明）。记录旧 18 主题清单并做近义主题人工审查；后补主题必须升版本并重审。
3. **检索与抽样**：每主题 `_ds_search --content --json`，`count=20`（API 允许则存 30–40 再取）；保存 query、时间戳、rank、raw JSON SHA256。过滤非 abs/非目标年份/类别/标题摘要缺失；去重后若超 20 用 `sha256(arxiv_id+salt)` 确定性抽样；不得手工挑文档。每主题 <12 个合格 docs 记 underpowered。
4. **去重**：canonical ID 去 `arXiv:`、版本号、URL 化；vs 旧 330 + within new。标题 NFKC/小写/去标点精确；摘要相似上述阈值；重复保留确定性优先项并记录。
5. **建库**：同 chunk 500/100/min10，BGE-small-zh-v1.5（记录模型 hash）；输出 docs/chunks 统计、DB/文件 hash、license/ToU、来源 URL/rank；不下载全文。
6. **审计硬门槛**：ID/title/旧 quote/13gram 零泄漏；旧答案精确跨度零、语义 screening 命中≤5% 且命中 docs 剔除；duplicate/family 报告；每 doc chunks 分布；审计脚本与版本 hash。任一硬门槛失败：停止，不进入 next-round authoring。
7. **停止线**：Phase A 净 docs<250、或 ≥1/3 主题合格 docs<10、或旧答案 screening>5%、或泄漏门槛失败 → 停，先改检索/主题，不扩 author。只有审计通过且产率估计稳定才开 Phase B。
8. **不得说**：不得说 confirmatory/最终 held-out/可支持 480；不得把 combined 当 fresh；不得以 13gram 零命中代替全部泄漏审计；不得把审计 top-k 当实验检索结果；不得在 Phase A 后报告 relation/author 最终结论。
