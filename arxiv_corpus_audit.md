# 公开 arXiv 摘要 corpus：重启 5 闸门审计（2026-12-24；条件性 Go / 尚未授权 author）

> 依据 `advisor_reply_rag_arxiv_go.md`：独立公开 + 泄漏 + family/pairs 条件基本满足，但 **license 未闭合、B088 缺失/同family semantic审计、ICC 敏感性（ICC=.20 n360 power .738）、pair 跨 family 冻结 manifest** 等仍待补；当前 **No-Go to authoring**，先冻结 corpus + audit + 新预注册。

## 数据来源与构建
- DeepSeek Search `--content --json` 18 个 arXiv 主题查询（cs.CL/IR/LG/q-fin 等）取 357 unique abs → 抽取 title+abstract、去重、长度≥200 → **342 docs / 1583 chunks**（BGE-small-zh-v1.5 GPU；500/100/min10，skip heading-only 2）；chunk/doc min2 median5 max8；old quote leak chunks0；doc_id 与 v2_77/FinAgent/ext 不重叠；`rag_p2_arxiv_bge.db`；docs sha256 `b85933...`；raw 357/其中 342 valid；public arXiv abs（license 未逐篇审计）。
- family（embedding>.95 connected components）：**333 families**（edges9, largest2 docs）；rep chunks1539；cap4 max pairs666；unique-chunk dry-run pairs：cap3=512、cap4=676（均≥n_req360）；但 pair 必须跨 family 且 manifest 未冻结。

## 审计结果
- **旧答案泄漏**：159 old gold_answer 13gram any **3/159=1.89%**；旧 query 13gram any **0/159**；**cross-old embedding**：arxiv chunks vs v2_77 max **0.8732**（p50 .7913、p95 .8366、p99 .8519、>0.9=0；>0.8 620 chunks，仅背景相似，不自动判泄漏）；需人工/LLM 审 3 个阳性与高相似 top 背景。
- **Semantic 可答性审计**（同 65 sample：29 阳性+36 阴性；DeepSeek same-family screening，64/65 parsed，missing **B088**）：**Full 0/64、Partial 0/64、Not 64/64**；即使 missing 算 worst-case Full/Partial 1/65=1.54% 仍 ≤5%/≤2%；**B088 需补审/人工看**；未做独立 judge/human κ。按阈值**通过（screening）**。
- **Family/ICC/ power**：333 families，pair cap4 max666；n360 无 ICC power .90（sim .884–.89）；ICC 敏感性（m≈720/333=2.16，DE=1+(m-1)ICC）：ICC .05 DE1.058 neff340 power .857；.10 neff322 power .823；**.20 neff292 power .738 <.80 → 若 ICC=.20，n360 不足（需更大 n 或证明 ICC<~.15）**；pair 跨 family 需强制。
- **模型配置**：同 P1 配置（DeepSeek author + Hy4.1 flash decomp）在新外部 corpus 且预注册后可称“新外部预注册复现”，**不能称 independent model-family confirmation**（family 同 P1）；Hy4.1 author+DeepSeek decomp 仅 role-swapped（两 family P1 已出现）；若称新 model-family 需新 family（当前 WorkBuddy 用户指定 Hy4.1 flash，无新 family）。
- **License/ToS**：仅知 arXiv 公开摘要；未逐篇审计 license/再分发；只能记 provenance/terms，不能称逐篇许可已审计或可自由再分发；跨公开使用需按 arXiv ToS/逐篇检查。

## 结论（Conditional Go / 当前 authoring No-Go）
- 通过：独立公开来源（arXiv abs）、doc 不重叠、old quote leak0、旧 query 13gram0、semantic screening通过（B088 worst-case仍过）、family/pairs结构（333 families/cap4 676 pairs ≥360）。
- 未闭合（Go 前置）：① license/ToS 处理与记录；② B088 补审/人工看 3 个13gram阳性及 cross-old 高相似（>0.8 620 chunks 仅背景待审）；③ ICC=.20 时 n360 power .738<.80 → 需预注册 ICC 先验/增大 n（或测 family ICC）并确保 cap4 pair capacity ≥新 n；④ pair 必须跨 family、冻结 source pair manifest/hash；⑤ 新 P2 预注册（唯一 primary 建议 C_top10 vs RR_top10 或 mirror P1 C_top5 vs RR_top5 二选一；n≥360；固定模型/prompt/validation；无 interim peek）。未全过不得 author。
- 不能说的话：“license 已逐篇审计/可自由再分发”；“semantic leak 真为0”（B088 missing + same-family judge）；“cross-old leak=0”（未人工审 3 阳性）；“family ICC=0”；“n360 无视 ICC 必 powered”；“新 model-family confirmation”；“role-swap=新 family”；“restart 已完全通过”。

## 产物
- `fetch_arxiv_corpus.py`、`arxiv_public_corpus_raw.json`、`build_arxiv_public_corpus.py`、`arxiv_public_docs.json`、`rag_p2_arxiv_bge.db`、`corpus_stats_p2_arxiv.json`
- `results_arxiv_for_old_queries.json`、`arxiv_answerability_judge_mapping.json`、`arxiv_answerability_audit_results.json`、`arxiv_answerability_prompt_1..9.md`、`arxiv_answerability_reply_1..9.md`
- `advisor_reply_rag_arxiv_go.md`、`arxiv_corpus_audit.md`

## 7. 订正（2026-12-25）：canonical arXiv ID 去重 bug 与补齐审计
- 发现并修复数据 bug：原 URL 含 version/fragment/query（如 `2503.16974v2?...#1`）导致 342 docs 中同一论文重复；按 base arXiv ID `([0-9]{4}\.[0-9]{4,5})` 规范化去重 → **330 docs / 1524 chunks**（docs sha `26e00c...`）；family >.95 **330 families（largest1, edges0）**；阈值 .90/.95/.97/.99 → 259/330/330/330 families；cap3/cap4 cross-family dry-run pairs **494/652 ≥360**；冻结 **560 candidate pairs**（doc cap4 min2/max4、unique chunks；pair sha `4a00c6...`；目标 n=480，缓冲560）。
- 泄漏/语义重审：old quote leak0；old answer 13gram 3/159（B015,B084,B113）经新语义 judge 全 Not；old query 13gram0；cross-old embedding max .8732（>0.9=0、p95 .8364）；dedup 后 old-query top5 变化11条 + missing B088 共12条重审全 Not；最终 **65/65 parsed：Full0/Partial0/Not65**（含3阳性+B088）→ 阈值通过（DeepSeek same-family screening；非独立 judge/human）。
- License：arXiv API Terms of Use `https://info.arxiv.org/help/api/tou.html`：title/abstract/identifiers 等 descriptive metadata 为 CC0 1.0，可 retrieve/store/share；不存储/再分发 full e-print；本项目仅 title+abstract metadata；记录 terms/链接，不作法律意见。
- Power/ICC：n360 ICC .0/.05/.10/.20 → .89/.857/.823/.738；若 n=480（m≈2.91, DE1.382, neff347）ICC .20 power .868≥.80；**目标 n=480**（候选560=480+80 invalid buffer；invalid>80 stop）。
- 预注册：`p2_arxiv_prereg.md` + `p2_arxiv_prereg_hashes.json` 已冻结；**尚未 author/decomp/检索 P2**；须独立 semantic judge/人工审 close 后才能称 confirmatory；同 P1 model family 只能称“新外部预注册复现（non-independent model family）”，不是 independent model-family confirmation。
- 产物新增：`arxiv_public_docs.json`（dedup后的330）、`rag_p2_arxiv_bge.db`（dedup rebuilt）、`results_arxiv_for_old_queries_dedup.json`、`arxiv_audit_patch_*`、`arxiv_answerability_audit_results_dedup.json`、`arxiv_source_pairs_560.json`、`arxiv_source_pairs_560_meta.json`、`p2_arxiv_prereg.md`、`p2_arxiv_prereg_hashes.json`、`advisor_reply_rag_arxiv_go2.md`。
