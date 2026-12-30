# P2 新外部预注册：公开 arXiv 摘要 corpus 上 C_top10 vs RR_top10（2026-12-25）

> 依据 `advisor_reply_rag_arxiv_go2.md`：**Conditional Go for authoring；No-Go for confirmatory claim**。本预注册、pair hash、corpus/audit 必须在 author/outcome 前锁定；最终数据集锁定与主结论须等独立 key 家族 semantic judge（或人工全审）完成；同 P1 model family，只能称“新外部预注册复现（non-independent model family）”，不能称 independent/新 model-family confirmatory。

## 1. 冻结 corpus 与 pairs（author 前）
- 来源：公开 arXiv 摘要（title+abstract，descriptive metadata；arXiv API Terms of Use `https://info.arxiv.org/help/api/tou.html` 记录为 CC0 metadata，仅 title+abstract，不再分发全文；非法律意见）。18 主题 DeepSeek Search `--content` 取 357 raw → canonical base arXiv ID 去重（修复 version/fragment/query 重复 bug）→ **330 docs / 1524 chunks**；`rag_p2_arxiv_bge.db`；docs sha256 `26e00c...`；BGE-small-zh-v1.5 GPU，500/100/min10，skip heading-only 2；chunk/doc min2 median5 max8。
- Family：embedding >0.95 连通分量 = **330 families（largest1, edges0）**；阈值 .90/.95/.97/.99 敏感性见 `arxiv_corpus_audit.md`（.95/.97/.99 330；.90 259）。
- Pair：`arxiv_source_pairs_560.json`（**560 candidate pairs**，330 docs，doc cap4、min2/max4，跨 family/跨 doc，unique chunks，seed 20261224）；pair sha256 `4a00c63be14de4d8c54f0e9aa04eb4f42304a31ef30e5bf300a04174fb06c2cb`；`arxiv_source_pairs_560_meta.json`。**author 前锁定；author 后不改 pair/不替换/不按结果筛**。
- 目标 **n=480 valid**（缓冲 560；invalid ≤80 可接受，>80 停止，不静默降到 <480/不声称 powered）。Power：目标 ICC .20、family m≈2.91、DE 1.382、neff347，n480 exact McNemar sim **power .868≥.80**；ICC 0 power .983。n360 在 ICC .20 下 .738<.80，不作目标。
- 旧答案泄漏审计：old quote leak chunks0；old query 13gram 0/159；old answer 13gram 3/159（B015/B084/B113），11 个 dedup 变化 + B088 已重审，最终 65/65 semantic **Full0/Partial0/Not65**（含3阳性+B088）；cross-old embedding max .8732（>0.9=0）。**语义 judge 为 DeepSeek 同 author family screening；独立 semantic judge/人工审未完成 → 最终 confirmatory 声明待补，不得称 leakage-free/human-verified。**

## 2. Author（冻结模型/模板）
- 模型：DeepSeek API `deepseek-v4-flash`（domain=other；与 P1 author 同 family；service-level；记录 model/request/raw output）；模板 `sealed_b_author_prompt_template.md` sha256 `0752b1...`（中性、不强制双子问、quote1/2 20–120 Unicode 字符、只输出 JSON）；每批 14 pairs ×40 批（560 pairs）；固定批序/重试规则（仅网络/传输失败重试；验证失败不得重跑择优）。
- 自动验证：usable=true、pid 对齐、quote1/2 在各自源 chunk 中 N_v3 匹配、去空白长度 20–120、无标签、query 不含完整 quote、LCS≤30、两 doc 不同、acceptable nonempty；无效计入 attrition（≤80 停止线）；valid ≥480 后按预注册固定随机 seed（20261225）抽 480（如 valid>480）；冻结 `p2_arxiv_queries.jsonl` hash 后才可 decomp/检索。

## 3. Decomposition（冻结模型/模板）
- WorkBuddy **Hy4.1 flash**（用户指定；8/8 输出须含 Hy4.1 flash 标签；service-level snapshot 不可锁）；模板 `sealed_b_decomp_prompt_template.md` hash `65732e...`（k∈{1,2}）；每批 8 条；每条一次分解；workbuddy 失败/空/非法按预注册 ITT 回退 baseline top5 并记录 invalid/fallback；valid k=1 fallback baseline；输出冻结 `p2_arxiv_decomp.jsonl`+hash 后才可检索。

## 4. Retrieval/arms（关键端点唯一）
- 同一 `rag_p2_arxiv_bge.db`；BGE-small-zh-v1.5+query instruction；BM25(jieba,k1=1.5,b=0.75)；RRF k=60；BGE-reranker-base；GPU 单一部署；B=50；top10 per subquery（从 rerank top50 取前10，保存 top10 分数；与 top5 共享 rerank 模型调用但候选/存储预算不同，注明）。
- Arms：
  - A0 baseline：原 query B50→BGE rerank top5。
  - A2 decomp+**RR_top10**：每个子查询 rerank top10；k=2 按 S1r1,S2r1,...,S1r5,S2r5? 需明确 RR_top10 规则：round-robin 取子查询前10直到 5 slots：S1r1,S2r1,S1r2,S2r2,S1r3（与 P1 RR 相同；若 top10 不足/重复用 baseline 补；k=1 fallback baseline）。
  - A3 decomp+**C_top10**：每子查询 rerank top10；每子查询内 min-max 归一 z；必选 S1r1/S2r1，余 slot 按 next z 最大贪心（跳过已选，并列 chunk id 小、再 S1），不足 baseline 补；k=1 fallback baseline。
  - 唯一 **primary endpoint/contrast**：A3 vs A2 的 `all_required_units@5;B=50`；A3/A2 vs A0 为 secondary；top5 版本（C_top5/RR_top5）为 secondary/exploratory；不得把 secondary 升 primary。
- 统计：query-level paired exact McNemar（仅 descriptive_unclustered 若 family/doc 共享）；主推断 doc-family cluster bootstrap（pigeonhole/node）+ LODO + doc/family reuse；独立不一致簇数报告；无 ICC 直接测则用预注册 ICC 敏感性；目标 power≥.80；不做 interim look/optional stopping；单次分析。
- 停止：invalid>80；无法冻结 pair/corpus hash；final valid<480；独立 semantic judge 冲突/高 leak；schema/解析失败超阈值；模型/索引漂移；违反预注册；以上任一停止并报 No-Go/underpowered，不降 n 追 p。
- 声明边界：若最终无独立 judge/人工审 → 仅 exploratory/新外部预注册复现；即使审计通过，同 P1 model family 不能称 independent model-family confirmation；不写 human-calibrated/answer accuracy/显著/趋势/泛化到所有公开 corpus；role-swap 仅 secondary。
