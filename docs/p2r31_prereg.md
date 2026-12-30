# P2R-31 预注册：新快照前瞻检验 heading+body reranker（primary all@10）（2026-12-30）

> 依据 `advisor_reply_p2r31.md`、`worker_p2r31_design_audit.md`、`worker_p2r31_stats_audit.md`。**本 prereg + 各阶段 preflight/manifest_pre 先行。** 不写旧 DB/旧 docs。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="new_snapshot_heading_reranker_prospective_check"`；`blind_to_trigger_evidence=false`；`p2r29/30_result_visible=true`；`design_origin="post_hoc_hypothesis_on_new_snapshot"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 假设来源（post-hoc）：P2R-29/30 五 bank 上 body-only vs heading+body reranker 的 all@10 差为 +3,0,+2,+2,+3（全非负），all@5 差 0,+1,0,+4,+2（混合）；本试验在**新快照新 docs** 上检验该 all@10 方向（primary），all@5 次要。新快照时间≠确认。
- 抓取：5 类（cs.CL,cs.LG,cs.CV,cs.AI,cs.IR）× 2 页（start=40 与 80，max_results=40，sortBy=submittedDate desc），共 10 请求（间隔 3s，固定 UA，失败重试 1 次仍败 → Stop）；保存原始 XML `p2r31_raw/`、URL、UTC 时间、HTTP 状态、sha256；记录实际页条数与 published 范围；**同一类别两页间如有重复条目 → Stop**（跨类别重复允许并去重）。
- 去重：旧池 = ext DB 255 ∪ p2r9_ext_docs 364 ∪ arxiv_public_docs 330 ∪ P2R-28 docs 150（按 canonical id 去 vN、归一标题 NFKC/casefold/仅 a-z0-9、摘要指纹 sha256(N(abstract))；旧摘要取 text 去 title 前缀）；排除与旧池 id/标题/指纹匹配者；fetch 内按 id/标题/指纹去重；若 >150 用冻盐 `p2r31-20261230` sha256 升序取前 150；docs<40 → Stop。保存 `p2r31_corpus_docs.json` 与 meta（损耗逐级、类别计数、published 范围）。
- 新 DB：`rag_p2r31_corpus_bge.db`（只含新 docs；旧 DB 不动）；P2R-9B 同代码（MAX500/MIN10/OV100；text=title+'\n\n'+abstract；heading=第一行[:120]；bge-small-zh-v1.5 max512 batch64 normalize，输入 heading+'\n'+chunk）；chunk id 连续；N_chunks≥100；与旧池 id/title/摘要指纹零交；保存 DB/bge 哈希。
- 配对：新 DB 存储 bge embedding 均值 L2 归一化余弦；doc 两两 cos 降序不重叠贪心 20 对（40 docs，报 cos 带）；不足 20 对 → Stop；`p2r31_pairs20.json` 锁全文+hash。
- 作者：DeepSeek v4 flash API 5 批×4（seed 20261262；P2R-10 规则，pid P2R31Cxxx；7 键）；失败重试 1 次仍败 → Stop。
- 确定性 gate：同 P2R-28（quote 逐字在 A/B 正文、非仅标题；长度/单问句/无来源标签/无泄漏 LCS≤15；answer 非空）；不合者排除并记因。
- clean audit：DeepSeek v4 flash（同作者家族，非独立，披露；模板不含“独立”）；4 批×5（或 ceil(n/5)）；7 字段 `pid,verdict,both_required,no_leak,relation_real,quotes_support,reason`；仅 PASS 入选；技术失败重试 1 次仍败 → Stop。
- 资格：clean PASS 且每 unit quote 在其 doc chunk body 中 N 匹配 ≥1（0 命中/跨 chunk/跨 doc → ineligible 计损耗；multi 允许并报）。**eligible <8 → Stop，不检索、不分析、不补题/不换对**。
- 翻译：DeepSeek v4 flash（1 call；同 P2R-28 模板；QA=JSON/pid/非空/无 CJK/实体子串保留/无新数字）；失败重试 1 次仍败 → Stop；无回译（限制）。
- 检索（新 DB；冻结栈）：MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75（query_en）；BASE top100（dense+BM25 RRF k60）；RERANK（同 BASE 候选，CrossEncoder 输入 `(query_en, body text)`，body-only）；**RERANK_H**（同候选输入 `(query_en, heading+'\n'+body)`）；FUSE（RRF k60(BASE,RERANK)）；**FUSE_H**（RRF k60(BASE,RERANK_H)）；bge-reranker-base max512 batch32 sigmoid，tie `(-score,id)`；token>512/NaN/候选非100 unique → Stop；乱序复测 max|Δ|≤1e-4 且 top5 同；正控：在 P2R-28 首个 query 上 body 重打分 top5 必须等于冻结 RERANK top5（否则 Stop）。
- 定义 v3：units=quote1/2；acceptable=doc body 含 N(quote) chunks；all@5/10（n）、micro（2n）、any@5、docrep@5、candidate_all@B（报 B/N）；title-only chunk 分层与剔除后敏感性。
- 角色限制：新快照单次；作者/审计/翻译 DeepSeek 同族；冻结检索栈本地模型；无 human/第三家族；不并池/不与旧 bank 比差值。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary**：RERANK_H vs RERANK 的 **all_required_units@10**（分母 n；2×2 转移 improved/same/worse + pids；另报 all@5 同表）。
- **Secondary**：五臂 BASE/RERANK/RERANK_H/FUSE/FUSE_H 的 all@5、all@10、micro（2n）、any、docrep、candidate_all@100；其余配对转移；候选级 Δscore/Δrank（同 query 同候选 100 对：H−body 分数/秩，报中位、p95、正/负/零、top5/10 进出）；title-only chunk top5/10 计数与剔除后敏感性；token 统计。
- 损耗表：400 raw→页/重复→旧池→截 150→20 对→usable→det→audit PASS→eligible（逐因）。
- 不报 p/CI/bootstrap；不跨 bank 并池/比差值；不把候选对当样本量。

## 2. Stop / 措辞
- Stop：抓取/解析失败或重试仍败；页条数≠40 或同类两页重复>0；旧池匹配>0；docs<40；chunks<100；pairs<20；eligible<8；hash/模型/prompt 漂移；token>512/NaN/候选非100 unique；正控/乱序失败；翻译 QA 失败；事后改臂/指标/分母。
- 不能写：确认/验证/证明/复现/独立/外部/held-out/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/胜出/修复/排序/稳健/支持；前瞻≠确认；`confirmatory_supported=0`。
