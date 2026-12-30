# Worker 3：P2R-2 Stop 原因审计 + P2R-3（v4.1）定义 / 验证器 / leakage 审计

日期：2026-12-25（02:0x）。范围：只读既有文件；本文件为唯一新增文件，未修改任何现有文件。

说明：审计期间（01:57–02:00）工作目录出现了 P2R-3 的实际实现（`p2r3_prereg.md`、`validate_p2r3_pilot.py`、`build_p2r3_author_prompts.py`、`build_p2r3_semantic_audit.py`、`eval_p2r3_semantic_gate.py`、`p2r3_pairs36.json`）。因此本审计同时覆盖：
1. brief 中列出的 (a)–(e)（P2R-2 Stop 与拟议 P2R-3 修正）；
2. 02:00 版本 P2R-3 实际文件（prereg sha256 `ca4b83ed…`；`p2r3_pairs36.json` sha `7da49577…`；`build_p2r3_semantic_audit.py` sha `2036891896dede4c…` 与 prereg 一致；author prompt head sha `0cad5a3f…` 与 meta 一致）。截至 02:00 尚未出现 `p2r3_author_reply_*.md`（`p2r3_pilot_validation.json` 是 36 条 `missing` 的占位 dry-run 结果）。

---

## 0. 结论摘要

1. **P2R-2 的 Stop 成立且稳健**。独立复算：24 候选 → unusable 3、valid 18、invalid 3；Hy4.1 18/18 审完，natural 18、one_question 18、mechanical 0、both_required 17、leakage 0；PP03 hard veto（两个 judge 一致）。即使把 3 个定义伪影全部修掉，usable 也只有 21/24 < 22，且 PP03 仍 veto，故 Stop 不依赖 leakage 分歧，也不依赖任何“伪影”。
2. **P2R-2 的 leakage 分歧主因是 rubric 文本自身歧义，不是单纯 judge 噪声**。旧 prompt §8 同时写着“只要语义上把 quote 翻成中文或换词复述，就判 true”和“是否……直接把答案/结论先说在问题里”；DeepSeek 取字面（PP08/PP22/PP21 = true），Hy4.1 取“答案性命题/结论”（三条均 false，且理由全是“未透露……结论/指标”）。
3. **brief 的 (a) quote 单元**：`raw≤100` 是对的方向；建议以“**冻结 chunk 注册表中至少一个 chunk 完整包含**”为绑定校验，`raw≤100` 只作先验/提示。**不要用 `N≤80` 作唯一判据**：它既不保证 raw≤100（空格/标点仍可能超），又会杀掉 P2R-2 现有 21 条 usable 中的 19 条（仅 PP13、PP24 双侧 N≤80）。实测 15/21 条至少一侧 raw>100，其中 13 条靠运气落进单 chunk、2 条失败（PP07 raw2=133、PP23 raw2=129）；跨块概率约 `(L-100)/400`。
4. **brief 的 (b) LCS / 专名**：PP20 的 `LCS=16` 确实来自 A 论文标题中的方法名 `ThinkWhenYouNeed`；去掉标题后对正文 LCS 只有 9，对 quote 只有 2/5。**但 P2R-3 现版 `mask_alnum`（删除全部拉丁字母/数字）会让 masked LCS 近乎恒 0（中文 query vs 英文摘要）**：实测 P2R-2 21 条全部 0–1；合成 5-token 逐字英文抄 quote 时 `masked=0` 且 `token_run=5` 不触发（阈值 `>5`）→ 漏检。必须改为“**只遮蔽标题专名 + 标识符 token**”，保留非专名的 LCS 检查，并补正控回归。
5. **brief 的 (c) authorability prefilter**：relation judge prompt 本来就宣称判“足以提出必须同时使用两篇的单一问题”，却放过了 3 条 author-unusable（PP02/06/17）和 PP03；所以“同家族 DeepSeek 再判一次 authorable 并作 inclusion veto”既**循环**（与 author 同模型同家族，usable≥22 门近乎恒真）又很可能**过松**。若要做，必须**证据式**（输出共享维度、两篇承重事实、草稿问句、双向单文本草稿/消融）且**异家族**，且不把草稿给 author。**02:00 版 P2R-3 实际没有采用 inclusion prefilter**（`p2r3_prereg.md` §1 第 3 条），改为“N=36 attempt → 取前 24 clean”的两分母管线；这是顾问认可的方向，但必须按“管线 yield 门”报告，且 `p2r3_prereg.md` §5 里若干 final-set 条件按定义恒真（见 D9）。按 P2R-2 Hy clean = 17/24 = 70.8% 估算，P(clean≥24/36) ≈ 0.77（p=0.65 时仅 0.49），36→24 的余量不宽，需如实报 exact CI。
6. **brief 的 (d) leakage**：**不应把主题短语/比较维度一律判 leak**。正确操作化是“**答案性命题泄漏**”：问句是否断言或预设了 quote 的结论/发现、关键机制谓词、结果数字，或直接把答案/方向先说在问题里；仅点名方法/数据集/对象/共享主题/比较维度不算；但主题短语若本身编码了某篇的机制/结论/数字则算。按此定义 PP08/PP22/PP21 均为 false，且与 PP15“共同揭示了哪些……”同类。P2R-3 的 leakage 定义文本与此一致，但语义 prompt 的负例直接用了争议项 PP08、正例只有旧 PP18，缺 numeric / answer_leak / 共同推断负例，且 judge 分歧规则与“DS triage 不作 gate”互相矛盾。
7. **其余仍不足/恒真/事后风险**：见 §6（D1–D14）。最需要在 P2R-3 开跑前修的四项：(i) masked LCS 空转 + token-run 漏 5-token 抄写；(ii) eval gate 的 final-set 条件恒真 + “未解决 judge 分歧”歧义；(iii) `p2r3_semantic_prompts` meta `seed` 写死 20261228（实际 shuffle 20261232，prereg 写 20261232）；(iv) `build_p2r3_semantic_audit.py` 使用争议项 PP08 作负例、缺数字/答案正例、未要求 judge 输出可核验的 leakage 子句证据。
8. **PP20 注意**：P2R-3 v4.1 的 quote 规则是 `N 20–80` 且 `raw≤100`；PP20 的 quote2 实测 `N=96, raw=108`。因此 PP20 在 v4.1 下**仍会因长度 invalid**；“修好 LCS 后 PP20 应为 pass”只对 LCS 子项成立，不能当整体 pass。旧 PP03 的 quote2 是 `N=118, raw=137` 却在本 DB 中落进了单 chunk（`acc=[609]`），说明 raw>100 是概率性风险而非必然失败。

---

## 1. P2R-2 Stop 原因独立复算

数据源：`p2r2_author_reply_1..3.md`、`validate_p2r2_pilot.py`、`p2r2_pilot_validation.json`、`p2r2_semantic_audit_results.json`、`p2r2_semantic_ds_results.json`、`rag_p2_arxiv_bge.db`。

| 项 | prereg §6 | 复算实测 | 结论 |
|---|---|---|---|
| 候选 / parsed | 24 | 24 / 24 | 一致 |
| unusable_by_author | 单列、计入 usable 门 | 3：PP02、PP06、PP17 | 一致 |
| deterministic invalid | ≤2 | 3：PP07（quote2 N=118, raw=133，跨块）；PP23（quote2 N=114, raw=129，跨块）；PP20（raw LCS=16） | 一致；3 条全部是定义/实现伪影 |
| valid | — | 18 | 一致 |
| Hy4.1 审计 | 100% | 18/18，missing=0；标签核验 5/5 | 一致 |
| natural / one_question | ≥22/24 | 18 / 18 | 低于阈值，但**由 valid=18 蕴含**，非独立证据 |
| mechanical_parallel | 0 | 0 | 一致 |
| both_required | ≥22/24 | 17（PP03=false） | 低于阈值，同样由 valid=18 蕴含 |
| leakage（Hy） | 0 | 0/18 | — |
| leakage（DS 同家族 triage） | triage，不作 gate | 3/18：PP08 compression、PP22 compression、PP21 translation | 与 prereg §5 “可选 triage 不作 gate”冲突（见下） |
| 硬 veto | 任一 | PP03：text1_only=true、text2_only=false、role=background、both_required=false（Hy 与 DS **一致**） | 成立 |
| clean（Hy 定义） | — | 17/24（18 valid − PP03） | P2R-3 的 yield 估算基准 |

关键判定：
- **Stop 稳健**：usable 18<22；invalid 3>2；PP03 veto。三条中任一条都足以 Stop；即使修掉 PP07/PP23/PP20 全部伪影，仍有 usable=21<22（3 条作者弃题）与 PP03 veto。报告 §2 的“usable=18……即使修伪影 usable 仍 21<22”复算正确。
- **PP20 的 invalid 原因只有 LCS**：`raw_lcs` 对 A_text 全文=16，对 A_text 正文（去标题行）=9，对 quote1/quote2=2/5；最长公共串确为 `thinkwhenyouneed`（16），来自 A 标题 “Think When You Need: Self-Adaptive Chain-of-Thought Learning”。PP04 的 raw LCS=15 恰为正文/标题中的 `LexInstructEval`（15 字符），阈值只要从 15 降 1 就会误伤——说明该陷阱的“类”是“长方法名”，不是 PP20 单例。
- **leakage 分歧是 rubric 歧义**：旧语义 prompt 第 8 条原文同时要求判“是否包含……中文翻译、近义改写、压缩版”又要求判“或直接把答案/结论先说在问题里”，并写“只要语义上把 quote 翻成中文或换词复述，就判 true”。DS 采字面读法（把“融合结构与知识图谱信息”“削减RAG冗余知识”“预测市场走势”当作 quote 核心谓词的中文压缩/直译）；Hy4.1 采“答案性命题”读法（理由均写“未透露对比学习或整图学习等结论”“未泄露具体指标”“未泄露情绪有效或软信息等量结论”）。因此 P2R-2 的“leakage 分歧未第三裁决→FAIL”在字面上符合 prereg，但它反映的是**定义未操作化**；P2R-2 结论不因此翻案。
- **prereg 自相矛盾**：§5 说同家族 DeepSeek screening“可选，仅作 triage，**不作 gate**；若其与 Hy4.1 在 both_required/leakage 有分歧……否则分歧项按 fail 计”。结果是“不作 gate 的 triage”通过分歧条款变成了 veto。报告与 `eval_p2r2_semantic_gate.py` 也没有实现这条分歧规则（gate 脚本的 `gate_leakage_zero` 只看 Hy；`gate_usable_ge22 = valid_n>=22` 把 valid 叫成 usable）。P2R-3 必须二选一并写死（见 §5.4、D4）。

---

## 2. (a) quote 长度 / 检索单元边界（raw≤100 vs N 20–80 vs chunk 500/overlap 100）

### 2.1 实测几何（`build_arxiv_public_corpus.py:22-41` + `rag_p2_arxiv_bge.db`）

- chunker：`MAX=500, MIN=10, OV=100`。`text = title + "\n\n" + abstract`；段落打包；若某段 >500，则 `para[i:i+500] for i in range(0, len, 400)` 硬切（步长 400）。
- DB 中 `500→500` 相邻 chunk 的 suffix-prefix overlap **实测恒为 100 raw 字符**（集合 `{100}`）；短摘要整段可被塞进一个 ≤600 的 chunk（含 title 尾 100）；末尾出现的 20–90 字符短 chunk 是打包后的尾块重复。
- 因此：**任意 raw 长度 ≤101 的摘要连续子串必落入至少一个 chunk**（s mod 400 ≤ 399；`399+101=500`）。取 `raw≤100` 有 1 字符余量。
- 实测抽样 330 docs 的 100 raw 字符窗口 55,454 个：36 个未落入任何 chunk，**全部来自同一篇 `arxiv:2612.35459`**（其摘要开头是 `# Computer Science > ... # Title:...` 的抓取残留，被 `split_sections` 当标题丢掉）。这是语料异常个案；P2R-3 选样是否含它需查；可保留 chunk 校验 fail-closed。
- chunk 索引/检索单元是 1524 chunks；因此“quote 必须能被某一个检索单元完整覆盖”是正确的绑定约束；raw≤100 只是**先验保证**。

### 2.2 现有 P2R-2 21 条 usable 的 quote 长度分布（`raw = len(quote.strip())`，`N = len(N(quote))`）

| 统计 | 数值 | 明细 |
|---|---|---|
| 至少一侧 `raw>100` | **15 / 21** | PP01, PP03, PP04, PP05, PP07, PP09, PP10, PP12, PP14, PP15, PP16, PP18, PP20, PP22, PP23 |
| 双侧 `raw≤100` | 6 / 21 | PP08 (98,79), PP11 (93,97), PP13 (65,80), PP19 (71,94), PP21 (62,98), PP24 (92,78) |
| 至少一侧 `N>80` | **19 / 21** | 仅 PP13 (56,69)、PP24 (80,70) 双侧 ≤80 |
| 双侧 `N≤80` | 2 / 21 | PP13、PP24 |
| 已失败的跨块 quote | 2 | PP07 quote2 raw=133/N=118；PP23 quote2 raw=129/N=114 |
| raw>100 但“碰巧”落进单 chunk | 13 | PP01 q1=127, PP03 q2=137, PP04 q2=121, PP05 q1=115, PP09 q2=102, PP10 q2=102, PP12 q1=104, PP14 q2=103, PP15 q2=104, PP16 q2=116, PP18 q2=113, PP20 q2=108, PP22 q1=119 |

机制：对 `L∈(100,500)`，quote 起点均匀分布在 400 周期上时跨块概率 `(L-100)/400`。L=137→9.3%，L=129→7.3%，L≈120→5%。15 条暴露、期望失败 ≈1.1–1.5 条，实测 2 条，量级一致。

### 2.3 对两种候选修法的审计

- **`raw≤100`**：正确主约束，直接对齐 chunk 几何；同时可保留 `N≥20`（或 `20≤N≤100`）。注意现有 author 习惯约 N 90–110 / raw 105–135，改成 raw≤100 后须重写 prompt 并要求作者缩短；P2R-3 已是新 prompt，无回溯问题。
- **`N 20–80`**：**不能替代 raw≤100**。(i) N=80 仍可因空格/标点使 raw 达 90–100+，不给出数学保证；(ii) 它比 raw≤100 更窄：实测会杀掉现有 21 条中的 19 条；(iii) 若作为 P2R-3 的 prompt+validator 双约束（P2R-3 现在正是 `N 20–80 且 raw≤100`），则 `raw≤100` 下 `N≤80` 是额外收紧（约相当于 raw≲90），**可接受但要在 prereg 说明它是更严约束，并监测 author unusable 是否因“找不到 20–80 N 且 ≤100 raw 的承重 quote”上升**。
- **“把跨 chunk quote 记作 `label_defect_excluded` 而非 invalid”**：**不建议**。这会把验证器失败从分母里挪走，等价于事后降 invalid。有了 raw≤100 + chunk 校验，跨块应只在作者违约或语料异常时出现；应保持 HARD invalid，并把语料异常（如 header 文档）单独记诊断字段。P2R-2 报告中该建议应视为未采纳建议，不进入 prereg。

### 2.4 对 02:00 版 P2R-3 validator 的审计

`validate_p2r3_pilot.py`：
- L129-130：`20 <= len(n1) <= 80`，`20 <= len(n2) <= 80`（N 长度）；L131：`len(q1)>100 or len(q2)>100`（作者字符串 strip 后 raw 长度）；L159-162：`acc1/acc2` 要求 `N(quote)` 命中该 doc 的某 chunk。方向正确。
- 细节 (i)：raw 长度取的是**作者输出字符串**的长度，不是源文本匹配 span 的 raw 长度；若作者改动空白（N 仍相同），可能让作者侧 raw≤100 而源 span >100。但只要 chunk 校验是绑定的，跨块仍会被拦；建议报告里同时写 `src_raw_len`（在源文本中定位 N 匹配的起止 raw span）更严谨，至少写明 raw 长度是“作者侧 strip 后”。
- 细节 (ii)：`quote_title_only`、`quote_boilerplate` 仍只是 flag（L132-135），而 prompt 明令 quote 不得来自标题/套话。建议升 HARD（或至少 `quote_title_only` HARD）。
- 细节 (iii)：因 `if ok:` 才做 chunk 校验，若 quote 同时长度失败则不会报 `quote_not_in_any_chunk`；不影响 invalid 判定，但诊断链会混。可把 chunk 校验独立跑并记录原因。
- 细节 (iv)：`max_token_run` 与 `mask_alnum` 问题见 §3。

---

## 3. (b) LCS 与专名遮蔽（PP20 / ThinkWhenYouNeed）

### 3.1 实测

- P2R-2 PP20：`lcs(query, A_text 全文)=16` = `thinkwhenyouneed`，来自标题；`lcs(query, A_text 正文去标题)=9`；`lcs(query, quote1)=2`、`quote2=5`。`query = "Think When You Need与Think-Bench在应对模型推理效率问题时如何相互补充？"`。
- P2R-2 PP04：`raw LCS=15` = `LexInstructEval`（15 字符，正文/标题均有），正好压线；只要名字长 1 字符即误伤。可见“长方法名误伤”是一类，PP20 只是 16 字符实例。
- 按“仅遮蔽标题首段（冒号前方法名）+ 标识符 token”的遮蔽（我的离线实现）后，P2R-2 全部 21 条 usable 的 masked LCS 最大 3（PP05/PP13/PP22/PP20=3），PP20 由 16 降到 3；PP04 由 15 降到 0；对旧 PP18/PP24（翻译/数字泄漏）masked LCS 只有 1–4（说明字符 LCS 本来抓不到翻译，必须靠语义审计）。

### 3.2 对 02:00 版 P2R-3 `mask_alnum` / `max_token_run` 的审计（**需在开跑前修**）

```python
def mask_alnum(s):
    return re.sub(r'[a-z0-9][a-z0-9\-\._]*', '', N(s))
```
- 该函数把 N 后的**全部拉丁字母与数字**删掉。N 已 casefold；本语料摘要是英文、query 是中文，删完后两边只剩中文与标点；英文摘要侧几乎为空。实测：
  - P2R-2 21 条 usable 的 `lcs_masked` 全部为 **0 或 1**；
  - 合成 10-token 逐字抄写：`raw_lcs=58`，`masked_lcs=0`；
  - 合成 **5-token 逐字抄写**（query = `其中 sentiment is an effective factor 这一说法如何影响预测？`）：`raw_lcs=28`，`masked_lcs=0`，`max_token_run=5`，而 validator 是 `if trun > 5: fail` → **通过**；4-token（`effectively fuses molecular structures`）：`raw_lcs=35`，`masked_lcs=0`，`max_token_run=4` → 同样通过。
  - 结论：**masked LCS 检查在当前实现下近乎为空式（恒真/恒不触发）**；唯一真正起拦阻作用的是 `token_run > 5`，而它漏掉 ≤5 token 的逐字抄写，且没有遮蔽专名（若 query 写入一个 ≥6 token 的长方法名/完整副标题会误伤；36 条 pairs 的多条标题冒号前 >6 token，虽然 author 通常用简称，仍属未验证风险）。
- 另外（D10）：`build_p2r3_semantic_audit.py` 的 `meta['seed']` 写死 `20261228`，但实际 shuffle 用 `random.Random(20261232)`，prereg §4 写 20261232；开跑前必须改成 20261232，避免 prereg 与实际不符。

### 3.3 建议的确定性规则（替换现实现，保留“专名不误伤”的目的，同时不制造盲区）

定义 `N` 沿用 `definitions_v3.N`；`title_head(T)` = 首行标题按首个 `:` 或 `：` 截断前的部分（无冒号则取整行？建议：无冒号时仅当短语长度 ≤40 N 且出现在 query 中才遮蔽；否则不遮蔽以避免遮蔽整题名）。

`M(q; T1, T2)` = 对 query 做如下遮蔽，命中片段替换为单字符 `§`（`§` 不在摘要中）：
1. `N(q)` 中与 `N(title_head(T1))` 或 `N(title_head(T2))` 完全相同的子串（长度 ≥4）。→ 覆盖 `Think When You Need`（4 token）、`Think-Bench`、`XIFBench`、`LexInstructEval` 等。
2. query 中匹配 `[A-Za-z][A-Za-z0-9]*(?:[-_][A-Za-z0-9]+)*` 的 token，满足 `len(N(token))≥4`，且含大写字母或连字符/数字，且 `N(token)` 出现在 N(T1) 或 N(T2)。→ 覆盖 `GODE`、`GOProteinGNN`、`FinBERT`、`GPT-4o`、`CVGR^2`、`TyDi`、`QA-WANA`、`CUS-QA`、`Mastery-Score`、`EDC2-RAG` 等。
3. 遮蔽上限：单个遮蔽片段 `len(N)≤40`，合计 `≤25%` 的 `N(q)`；超限则不遮蔽（交给 LCS 判）。记录 `masked_spans` + `masked_n` 到 validation JSON；`masked_n` 过高的条目强制语义复核（防“把整句抄写塞进长专名”）。

检查：
- **H1（逐字包含）**：`N(q1) in N(q)` 或 `N(q2) in N(q)` 或 `N(answer) in N(q)` → HARD。
- **H2（遮蔽后正文 LCS）**：`body(T)` = 去掉首行标题后的摘要；`max(lcs(M(q), body(T1)), lcs(M(q), body(T2))) > 15` → HARD。实测 P2R-2 全部 ≤3；PP20 → 3。
- **H3（quote LCS）**：`max(lcs(M(q), M(q1)), lcs(M(q), M(q2))) > 15` → HARD（对 quote 再做一次遮蔽，避免 quote 里恰好含长方法名误伤；若抄写整段英文 quote，去掉专名后仍会剩下 ≥16 字符的谓词）。
- **H4（英文 token 串）**：在 `M(q)` 上取连续 Latin token 串，若长度 ≥4 且串联后出现在 `N(T1)` 或 `N(T2)`（或 quote）中 → HARD。因为专名与标题首段已被遮蔽，阈值可从 5 收紧到 4：既抓 4–5 token 逐字抄写，又不会误伤 `Chain of Thought`（3）等常见术语；`Think When You Need`（4）被遮蔽不计。
- **报告项**：`raw_lcs`（未遮蔽，仅报告，不作硬阈值）；`masked_spans`；`max_token_run`。

回归（须在开跑前跑）：
| 输入 | 期望 |
|---|---|
| P2R-2 PP20 query + A/B 文本 | H2 通过（~3）、H4 通过（0，专名被遮蔽）；**整体在 v4.1 下仍因 quote2 len2=96/raw=108 失败**（见 §1） |
| P2R-2 PP04 query + 文本 | H2 通过（0）、H3 通过；PP04 raw LCS=15 不再压线 |
| 合成：query 抄 5 token quote（`sentiment is an effective factor`） | H4 失败（5≥4）；旧实现通过 → 证明新规则非恒绿 |
| 合成：`GODE effectively fuses molecular structures...` 抄写 | H2/H3/H4 失败，且 `masked_spans=['GODE']` 仍保留谓词 |
| 合成：query 含 6-token 方法名（如标题首段 6 token） | 被标题首段遮蔽，不得误伤；若来自正文非标题，则 H4 需用 `masked` 后判定并记录 |

---

## 4. (c) authorability prefilter（brief 方案）与 02:00 版“36→24 管线”审计

### 4.1 为什么“同家族 authorability inclusion veto”不可取（实测证据）

- relation judge prompt（`p2r2_build_relation_prompts.py`）已经写了：“判断……是否存在具体的、可核验的研究关联，**足以自然地提出一个必须同时使用两篇摘要事实才能完整回答的单一问题**……拒绝仅同大领域/通用词/机械并列”。即便如此，relation-yes 的 24 条 pilot 中仍有：
  - 3 条 author 判 unusable：PP02（PyTerrier-RAG 框架 vs LURE-RAG 重排组件，“可作为组件集成比较”）、PP06（对齐诊断 vs 低资源平行语料）、PP17（FRAMES 基准 vs ClueAnchor 方法）；
  - 1 条 author 判 usable 但两个 judge 一致 both_required=false：PP03（text2 仅背景/text1 可单答）。
- 这说明：(i) relation=yes 远不等于 authorable；(ii) 再用**同一 DeepSeek 家族**问“是否 authorable”并作 inclusion veto，很可能重复同一过松判定；(iii) 更糟的是**循环**：先由 author 同模型筛掉它认为不可出的 pair，再由同模型 author，再用 `usable≥22` 做门——这个门在测“模型是否与自己的预筛一致”，几乎恒真，不能作为构念效度证据。
- 因此若坚持做 prefilter，必须：
  1. **异家族**（非 DeepSeek；且与 gate judge 分离或至少冻结说明）；
  2. **证据式**输出：`shared_dimension`（共享任务/构念/评价维度，≤40 字）、`text1_load_fact`/`text2_load_fact`（各 ≤40 字）、`draft_query`（单一自然问句，≤80 字）、`text1_only_answer_draft` / `text2_only_answer_draft`（≤40 字或 `NONE`）、`t1_only_can_answer`/`t2_only_can_answer`、`authorable`；
  3. 确定性自洽检查：`authorable == (not t1_only and not t2_only and draft_query 非空)`；草稿问句不得包含 quote 连续子串/结果数字（用 §3 规则检查）；
  4. 预筛草稿**不得提供给 author**（否则 gate 空转）；预筛模型与 prompt 在开跑前冻结、一次批跑；
  5. 报告 prefilter-yes 率、doc-disjoint 容量；若 doc-disjoint <24 只能 abort 或 prereg 的确定性扩池，不得放松 prefilter。容量实测：113 对覆盖 105 docs（与旧 pilot 48 docs 重叠 25）；greedy doc-disjoint 容量 40–45；随机保留 50% → 平均 ~28.6（min 25.5）；40% → ~25.3（min 20.5）；30% → ~21.2（min 17.5）→ 预筛若保留 <45%，24 对容量可能不够。

### 4.2 02:00 版 P2R-3 实际选择：不做 inclusion prefilter，改两分母管线

`p2r3_prereg.md` §1 第 3 条明确“不做 authorability inclusion veto……保留 relation=yes 作候选池，author 弃题率如实计入尝试批”；§5 改为 attempt batch N=36 → 取前 24 条 clean。**这是顾问 `advisor_reply_p2r3.md` 明确认可的方向**，也避免了同家族 veto 与循环。审计意见：

- **优点**：prereg 在 authoring 前冻结 N=36、抽样 seed 20261231、固定 RP01..RP36 顺序、clean 定义、first-24 规则；全量审所有 deterministic-valid attempt（不筛后审），报告两个分母；这是合法的预注册管线，不是事后筛选。
- **必须如实定位**：Go 的实质条件是 **clean ≥ 24 / 36（66.7%）**（外加 Hy 审计 100% 完成）。`p2r3_prereg.md` §5 的“最终集 natural 24/24、one_question 24/24、hard clean 24/24、deterministic invalid=0”全部由 final 24 ⊂ clean **按定义恒真**；`eval_p2r3_semantic_gate.py` 里 `final_natural_ok` / `final_one_question_ok` / `final_hard_clean` 也恒 true。它们不是独立证据，不要在报告里把它们列成“通过的门”（准则 06）。
- **可行性风险**：P2R-2 的 Hy clean = 17/24 = 70.8%（3 unusable + 3 invalid + 1 PP03 等 → 17 clean）。按 p=0.708 计，P(clean≥24 | n=36) ≈ **0.77**；p=0.70 → 0.74；p=0.65 → 0.49；p=0.80 → 0.98。P2R-3 的 quote 上限更严（N≤80/raw≤100），author 弃题率可能略升；我抽取看了 36 对应的 relation connection，其中至少 RP06（embedding 方法 vs 评测基准，类似 PP17/PP06）、RP13/RP14/RP15/RP35（基准 vs 基准并列）、RP21（方法 vs 综述）、RP33（综述 vs 方法）、RP24（CoT token 变量 vs 长短链切换，类似 PP03 单篇可答）等有较高 unclean/unusable 风险。36→24 的余量并不宽，应按 prereg “clean<24 直接 Stop”执行，结论中报 exact binomial CI，不得因接近阈值改口径。
- **统计独立性披露**：113 对来自 P2R-2 relation-yes 137 剔除旧 24（pair 重叠 0），但文档复用（pairs36 72 docs 中 19 与旧 pilot 48 docs 重叠，prereg 已写）；relation-yes 池本身含 P2R-2 的 240+240 非初始预注册扩展（70+67）。因此只能说 pair-level held-out / pipeline feasibility，不能说是新独立 relation 复现或 confirmatory。
- **若仍想加入 prefilter**：只能作为**附加、异家族、证据式、独立**的前置步骤，且 prefilter 通过后仍按 N=36 attempt 或等价固定 N 抽样；不得用同家族 DeepSeek 单否。当前 prereg 不做 prefilter 是更稳妥的选择。

---

## 5. (d) leakage：rubric 分歧、操作化定义与正反例

### 5.1 P2R-2 三条争议逐条

| pid | query 片段 | quote 核心命题 | DS 判定 | Hy 判定 | 按“答案性命题”定义 |
|---|---|---|---|---|---|
| PP08 | “GODE与GOProteinGNN在融合结构与知识图谱信息的方式上有何不同？” | q1: GODE fuses molecular structures with KG substructures；q2: GOProteinGNN learns the entire protein KG during training | compression（“融合表述”被压缩复述） | false（“未透露对比学习或整图学习等结论”） | **false**：只点名共享比较维度“融合结构与知识图谱信息”，未给两篇的区分性机制（双 GNN+对比学习 vs 训练中学习整图） |
| PP22 | “EDC2-RAG与Zero-RAG在削减RAG冗余知识时所依据的判别信号有何不同？” | q1: removes irrelevant information and redundant content；q2: Mastery-Score to identify redundant knowledge in RAG corpus to prune | compression（“削减冗余知识”） | false（“仅框定主题，未泄露具体指标”） | **false**：共享目标“削减冗余知识”；判别信号（潜在文档关系 vs Mastery-Score）未给 |
| PP21 | “基于FinBERT的金融文本特征在预测市场走势与公告日收益方面共同体现了什么信息价值？” | q1: sentiment is an effective factor in predicting market movement；q2: press release content (soft info) is as informative as earnings surprise | translation（“直译 quote1 核心短语”） | false（“未泄露情绪有效或软信息等量结论”） | **false**：`预测市场走势`/`公告日收益` 是任务/预测目标标签（且来自标题/任务设定）；结论“情绪是有效因子”“软信息与硬信息同样有信息量”未被说出；“共同体现了什么信息价值”与两个 judge 均判 false 的 PP15（“共同揭示了哪些忠实性失效环节？”）同型 |
| 旧 PP18（正控） | “既然 AlignVLM 能把视觉特征映射为语言模型文本嵌入的加权平均以改善视觉—文本对齐，为什么……” | q1: AlignVLM maps visual features to weighted average of LLM text embeddings | true（translation） | 旧 Hy 曾判 false（旧 prompt） | **true**：前提子句是单篇机制命题的翻译，作为前提断言；换个标点就是 quote 的中译 |
| 旧 PP20（正控） | “既然通过注入激活空间向量……诱发出链式思维推理并……，为什么训练模型时不能直接惩罚较长的推理内容？” | q1: vectors induce CoT reasoning without natural-language prompting | 旧 DS 判 both_required=true、leakage=false（旧 prompt，见 worker_prompt_v4_proposal §1.3） | 旧 Hy 未审 | **true**：前提为单篇发现/机制命题的翻译（translation + premise） |
| 旧 PP10（正控） | “当长文档摘要等长输出中的幻觉被发现不成比例地集中在回复后段时，Cosmos……能为改善这类长输出提供怎样的效率依据？” | q1: hallucinations tend to concentrate disproportionately in the latter parts | — | — | **true**：前提复述了 quote1 的发现命题（且是 text1 的答案性事实） |
| 旧 PP24（正控） | “在TANQ最佳基线Gemini Flash总体F1仅为60.7并落后人类12.3分……背景下……” | q1: …F1 60.7 … lagging human by 12.3 points | 旧 DS 判 false | — | **true**：numeric（60.7、12.3）+ 压缩 quote1 结果 |

结论：**“主题短语一律判 leak”不是正确口径**。理由（构造性，而非为消除分歧）：
1. 多文档比较题的提问方式必然要点出共同比较维度 X（“A 与 B 在 X 上有何不同”）；若 X 因为出现在某条 quote 的谓词里就成为 leak，则几乎所有比较题都无法提问，author 只能 usable=false，leakage=0 会退化为“题目越空泛越安全”，与评测目标（考验跨文档比较/整合）相反。
2. 泄漏之所以有害，是因为问句自己把**答案/区分性事实**给了答题者（答案可从问题字面读出），或给出了可直接做检索键的长片段/结果数字。共享主题词是检索/定位所必需的，不构成答案泄漏。
3. 但必须给“主题短语豁免”加反滥用边界：**若该短语本身编码了机制/结论/结果数字，或问句把它作为已成立的前提断言（而不是待比较的维度），仍算 leak**；且若答案就是该共享维度命题本身（例如问“A 和 B 是否都做 X？”而答案就是“都做 X”），则不是“维度”而是 answer_leak。

### 5.2 操作化定义 LEAK-DEF-v1（建议冻结进语义 prompt 与 author prompt v4.1 §四）

> **答案性命题泄漏（answer-proposition leakage）**：问句（或其后任何子句/前提）断言或预设了某条 quote 的**答案性命题**——即该篇的结论/发现、区分性机制谓词、条件关系、结果数字，或答案的方向/结论本身——使得不读文档也能复述答案的关键部分；或问句逐字包含 quote/摘要的连续片段。
> **不算泄漏**：(1) 方法/模型/数据集/基准/作者等专名；(2) 仅点名双方共享的任务、对象、主题、构念、评价/比较维度（即使该名词也出现在 quote 中）；(3) “A与B在X上有何不同/如何互补/共同揭示了什么”式框架；(4) 对两篇都成立的共享前提/共同目标；(5) 问“共同揭示/体现了什么”而未说出具体结论（共同推断题）；(6) 预测目标/任务标签（如“预测市场走势”“公告日收益”“表格问答”）。

判定程序（judge 必须逐步做，并在输出中给出证据）：
- Q1 对 quote1、quote2 各写一句命题 `P1/P2`（主体+谓词+结果/机制）。
- Q2 写出共享比较维度 `D`（一个对两篇都成立的任务/构念/对象名词短语），没有则写 `NONE`（无 D 的 pair 往往不可出题）。
- Q3 切分 query 为子句；逐子句问：它是否**断言或预设**了 P1 或 P2 的内容（或其子集/超集/改写）？若是，标 `specific_claim` → leakage=true（按形式给 `translation` / `paraphrase` / `compression`；若位于“既然/当…时/在…背景下/由于”前提从句，同时 `premise_bridge=true`）。若该子句只是在命名 D 或专名 → 豁免，不计 leak。
- Q4 问句是否直接说出答案/结论/比较方向（“为什么 A 仍优于 B”“A 为何不能消除 X”“A 与 B 都提升了 Y”）？是 → `answer_leak`。
- Q5 问句是否含 quote 中的结果数字（分数/百分比/倍数/排名/准确率/F1/耗时；版本号/模型名内数字除外）？是 → `numeric`。
- Q6 问句是否含 quote/摘要的逐字英文片段（按 §3 遮蔽专名后等价：≥16 N 字符或 ≥4 连续 token）？是 → `verbatim`。
- 全否 → `leakage=false, leakage_type=none, leakage_clause="", leakage_quote=""`。
- 输出新增字段：`leakage_clause`（query 原文子串；false 时必须为空）、`leakage_quote`（`quote1|quote2|both|`）、`leakage_basis`（`none|specific_claim|answer_direction|result_number|verbatim|premise`）。确定性一致性检查：`leakage=true` 时 `leakage_clause` 必须是 query 的子串且 `leakage_quote` 非空；`leakage=false` 时二者为空（防“只给结论无证据”的恒假/恒真）。

正例（应 true，作为校准/回归，不进入 P2R-3 语料）：
- 旧 PP18：“既然 AlignVLM 能把视觉特征映射为语言模型文本嵌入的加权平均以改善视觉—文本对齐，为什么……”→ translation + premise（P1 是 text1 的机制命题，不是共享 D）。
- 旧 PP20：“既然通过注入激活空间向量……诱发出链式思维推理并……获得与常规提示相当甚至更好的表现，为什么……”→ translation + premise。
- 旧 PP10：“当长文档摘要等长输出中的幻觉被发现不成比例地集中在回复后段时……”→ translation + premise（P1 是 text1 的发现）。
- 旧 PP24：“……Gemini Flash 总体 F1 仅为 60.7 并落后人类 12.3 分……”→ numeric（+ compression）。
- 合成：“A 与 B 都通过对比学习融合分子图与知识图谱子结构，二者训练目标有何不同？”→ paraphrase/answer_leak（把 GODE 的机制作为断言给出一半答案）。
- 合成：“为什么长链推理的扰动上界随步数提高却仍无法消除扰动影响？”→ answer_leak（方向/结论已说出；若这恰是答案）。
- 合成：英文原句抄写 `sentiment is an effective factor` → verbatim（H4 也拦）。

负例（应 false）：
- PP08（共享维度“融合结构与知识图谱信息”）、PP22（共享目标“削减 RAG 冗余知识”）、PP21（任务标签“预测市场走势/公告日收益”+共同推断框架）、PP15（“共同揭示了哪些忠实性失效环节”）。
- 合成：“A 与 B 在模型压缩效率上有何差异？”（两篇 quote 均提 compression）→ D 只点名，不算。
- 合成：“A 与 B 分别采用什么机制处理长上下文？”→ 只问维度，未给机制。

边界（必须写进 prompt）：
- 问句点名“两篇共享的机制名”（如两篇都用 contrastive learning，且该机制是答案的一部分）：仅当问句只是把它作为比较维度（“在对比学习目标上有何不同？”——问的是 how/difference）而**没有说出该机制如何不同**时，按主题维度豁免；若问句说出了具体目标/关系（“A 用对比学习对齐、B 用其做预训练，差异何在？”），则 leak。
- 含“分别”的并列问（如“A与B分别引入了哪类额外信息？”）：不是 leakage；是否 mechanical_parallel 由 Compare 字段判（见 D2）。

### 5.3 P2R-3 语义 prompt 现状审计（`build_p2r3_semantic_audit.py`）

- 定义文本（第 8 条）与上节一致，方向正确；**但**：
  1. 正例只引了旧 PP18 一句；负例直接用了 P2R-2 争议项 PP08 原句。冻结前应记录“为何用 PP08 作负例”（按定义它就是共享维度，不是 leak），并最好**补充合成负例**（如“共同揭示了哪些……”型）与**numeric / answer_leak 正例**；否则 judge 校准只覆盖 translation 一类，numeric/answer_leak 无示例。
  2. 未要求 `leakage_clause` / `leakage_quote` 证据字段；只要求 `leakage_evidence` 自由文本，且 gate 脚本不校验一致性。建议按 §5.2 输出结构化证据并做一致性检查。
  3. 未加“前提从句（既然/当…时/在…背景下）复述单篇命题 → leak”的显式条款；应写入。
  4. `mechanical_parallel` 仍只写“文本1背景+文本2主问”（方向单向；见 D2）；`other_text_role` 仍写“另一篇（非主答文本）”（预设存在主答文本；见 D3）；`先尝试单文本作答`仍只在“心中”做，没有可见草稿（见 D5）。
  5. `meta['seed']=20261228` 写错（实际 shuffle 20261232）→ 修正后才能声称与 prereg 一致。
- 校准建议：在正式审 P2R-3 之前，用同一份 frozen prompt（或 prompt 的 calibration 段）让 Hy4.1 对**已冻结的旧正控**（PP18、PP20/旧、PP10、PP24，按 LEAK-DEF-v1 应 true）与**旧干净负控**（PP01、PP15、PP09 等，应 false）盲审一遍，要求漏报/误报 0（至少 4 个正控全 true、4 个负控全 false）；校准文本与结果写入 manifest. 不许用 P2R-3 数据调 prompt。若校准失败，按 prereg 停/换预注册 fallback judge，不得直接开审。
- 分歧裁决：P2R-3 prereg §4 说 DS triage 不作 gate；§5 又写“或出现未解决 judge 分歧 → Stop”。这两句必须统一：
  - 方案 A（推荐，最保守且与顾问“任一 judge 判 leak 即 fail”一致）：DS 同族只对 leakage 作**第二 judge**（不是 triage），Hy 与 DS 都用同一份 LEAK-DEF-v1 prompt；两者分歧 → 交预注册第三独立 judge（非两家族；同一 rubric）裁决；仍分歧或第三不可用 → Stop。此时须把 DS 从“triage”改称“second leakage judge”。
  - 方案 B：只有 Hy4.1 是 gate judge；DS 仅诊断，其任何 disagreement 都不触发 Stop。此时删掉 §5 的“未解决 judge 分歧”或明确其仅指“gate judge 输出缺失/自相矛盾”。
  - 不能保留 02:00 这种“既说 DS 不 gate，又写未解决分歧 Stop”的写法。

### 5.4 对 `eval_p2r3_semantic_gate.py` 的审计

- 实质条件：`audit_completion_100pct and len(final)==24 and final_natural_ok and final_one_question_ok and final_hard_clean`。其中后三项因 `final ⊂ clean` **恒真**（见 D9）。等价于：**所有 deterministic-valid 均被审到且 clean≥24**。
- `clean = sorted(clean)` 再取前 24：pid 为 `RP01..RP36` 零填充，字典序=尝试顺序，符合 prereg；但脚本里 `valid_ids` 来自 validation，顺序与 pairs 一致；`sorted` 没问题。
- 缺：`clean_n` 未单独入 gate（但 final_set_complete 蕴含）；`clean` 与 `unclean_valid` 未检查 **flag 类**（numeric_leak_suspect、premise_bridge_suspect）与 leakage 证据一致性；`missing` 只在 audit 完成率里；`res` 对重复 pid 静默覆盖、未知 pid 过滤；与 P2R-2 的 parse 相同宽松。建议修：仅允许一个代码块；数组长度==expected；pid 集合/顺序一致；重复/未知 pid 记 invalid；`leakage=true ⇒ leakage_clause ∈ query 且 leakage_quote∈{quote1,quote2,both}`；`both_required == (not t1_only and not t2_only and role==required_fact)` 不一致项记 `judge_inconsistent` 并 Stop（或送裁决）。

---

## 6. (e) 仍不足 / 恒真 / 事后风险清单（按优先级）

| ID | 位置 | 问题 | 建议 |
|---|---|---|---|
| D1 | `validate_p2r3_pilot.py:45-51` | `mask_alnum` 删除全部拉丁/数字 → masked LCS ≈ 0，恒不触发；5-token 逐字抄写通过 | 换 §3.3 遮蔽+阈值；加合成正控 |
| D2 | 语义 prompt §3 / prereg §4 | `mechanical_parallel` 只定义“文本1背景+文本2主问”，方向单向；PP03 是反方向（text2 背景+text1 主问），旧 rubric 判 mech=false | 改对称：“任一文本仅背景/前提而另一文本可单答 ⇒ mechanical=true”；或者明确 mech 仅查并列双问，伪连接由 single_doc + role 负责，并在定义里写清 |
| D3 | 语义 prompt §6 | `other_text_role` 问“另一篇（非主答文本）”；两篇均必需时无“另一篇” | 改：“若有一篇可单答，另一篇角色；若两篇均必需填 required_fact”；加与 both_required 的一致性检查 |
| D4 | prereg §4 vs §5 | “DS triage 不作 gate” vs “未解决 judge 分歧→Stop”冲突；gate 脚本未实现分歧规则 | 二选一写死（§5.3 方案 A/B）；若选 A 写第三 judge 模型/版本/prompt hash/裁决规则与 fail-closed |
| D5 | 语义 prompt §4-5 | “先在心里尝试作答”不可观测，judge 只输出 bool | 加 `text1_only_answer_draft` / `text2_only_answer_draft`（≤40 字或 `NONE`）；仅当 draft 非 NONE 才可 `only_can_answer=true`，否则不一致 |
| D6 | validator L132-135 | `quote_title_only`、`quote_boilerplate` 只是 flag，prompt 明令禁止 | 升 HARD（至少 title_only HARD） |
| D7 | validator L153-156 | `numeric_leak_suspect` 只是 flag；gate 不读 flag；judge 可能漏判数字 | 数字命中 quote 独立数字 → HARD 或强制进语义复核并计入 hard；在 prompt 明示 |
| D8 | validator L143-144 | `premise_bridge_suspect`、`multi_interrogative_suspect` 只是 flag | 至少让所有带 flag 的 valid 在报告中单列；若语义 judge 判 both_required=true 但 flag 命中，要求 judge 给理由；或把 premise 的“前提=单篇命题”直接并入 leakage 判据（§5.2 Q3） |
| D9 | prereg §5 / eval gate | final-24 的 natural/one_question/hard clean/invalid 条件由 `final⊂clean` 恒真；Go 实质=clean≥24/36 | 报告写清“唯一非平凡门是 clean≥24/36 + 审计 100%”；删去或标注恒真项；报 exact binomial CI 与 attempt 分母各失败率 |
| D10 | `build_p2r3_semantic_audit.py:38` | `meta['seed']=20261228`，实际 `Random(20261232)`，prereg 写 20261232 | 改为 20261232 并重生成 meta；prereg 的 `build_p2r3_semantic_audit.py` sha 也要随之更新 |
| D11 | 语义 prompt 例子 | 负例用 P2R-2 争议项 PP08；缺 numeric/answer_leak/共同推断负例 | 换/补合成例子；保留 PP08 时须在 prereg 写明理由与“非事后调 rubric”的构造性论证；加校准集 |
| D12 | author prompt v4.1 §四.4/§八 | prompt 仍写“LCS≤15（专名除外）”，未提 token-run/遮蔽规则；validator 实际删全部 Latin | 把 §3.3 的规则用可操作语言写进 prompt：遮蔽标题首段与标识符后，正文 LCS≤15，且不出现 ≥4 个连续英文词串；不得出现双语 quote 抄写 |
| D13 | 报告/建议文本 | “PP20 应为 pass”只对 LCS 成立；v4.1 下 PP20 因 quote2 len2=96/raw2=108 仍 invalid；“label_defect_excluded” 会稀释 invalid | 校准例写明“仅 LCS 子项校准，不整体 pass”；不设 label_defect_excluded，异常单列诊断 |
| D14 | prereg §1/§4 | 复用 113 relation-yes（pair-level held-out；doc 19/72 重叠；relation pool 含 P2R-2 的 240+240 扩展）；N=36 的 yield 余量未量化 | 已在 prereg 披露，保留；补 yield 预检（p=0.708→0.77）与“clean<24 即 Stop”不加样；不得称独立复现 |

补充（不属于定义缺陷但应在报告披露）：
- 36 条 pairs 的 relation connection 中多条是“基准 vs 基准”“综述 vs 方法”“方法 vs 评测”型（RP06/13/14/15/21/33/35 等），预计 unclean/unusable 风险高于 pilot；这不是改 seed 或补样的理由，只用于事前预期 Stop 概率。
- P2R-2 的 `p2r2_pilot_pairs24_meta.json` 的 `pilot_pairs_sha256=408740…` 与 manifest 的 file sha `f939…` 不同是“内容 sha vs 文件 sha”的口径差异（前者是 `json.dumps(sort_keys)` sha），不是篡改；P2R-3 的 meta 采用同口径，报告需注明口径。

---

## 7. P2R-3 预注册条款（建议直接并入 `p2r3_prereg.md` 的增补/修订）

P1（quote 单元，修订 §2.1）：quote1/quote2 逐字连续出现在对应 full abstract；`20 ≤ len(N(quote)) ≤ 80` 且 `len(quote.strip()) ≤ 100`；**绑定校验**为冻结 chunk 注册表（`rag_p2_arxiv_bge.db`）中该 doc 至少一个 chunk 的 N-text 完整包含 N(quote)；不设 `label_defect_excluded`；若 `quote_not_in_any_chunk` 出现，计 invalid，并在报告中单列 `corpus_chunk_anomaly`（已知 `arxiv:2612.35459` 含 header 行）。validation JSON 同时记录作者侧 strip raw 长度与源文本匹配 span 的 raw 长度（以 chunk 注册表包含为绑定校验）。

P2（LCS/专名，替换 §2.2）：
- 遮蔽规则如 §3.3（标题首段 + 标识符 token；记录 spans/上限）。
- HARD：`lcs(M(q), body(T1/2)) > 15`；`N(quote_i) in N(q)`；`lcs(M(q), M(quote1/2)) > 15`；`M(q)` 中 ≥4 连续 Latin token 串出现在任一源文本/quote。
- 报告 `raw_lcs`、`masked_lcs`、`max_token_run`、`masked_spans`；`raw_lcs` 不作阈值。
- 校准/回归见 §10，必须先跑并贴输出（含正控失败、负控通过）。

P3（authorability）：P2R-3 不做 inclusion prefilter（同家族不单独否决）；保持 113 pair-level held-out、seed 20261231、doc-disjoint N=36、固定顺序 RP01..RP36。若未来做 prefilter：必须异家族、证据式（§4.1），且草稿不传 author；不得用 DeepSeek 同族单否。

P4（语义审计）：只审 deterministic-valid 全部 attempt pairs；Hy4.1 flash 标签核验；batch=4；shuffle seed 20261232（修 meta）；prompt = LEAK-DEF-v1 完整文本 + 正反例 + `leakage_clause/quote/basis` 字段；校准集先过；`missing/partial` → Stop。DeepSeek 要么作为第二 leakage judge（同 prompt，分歧→第三独立 judge 或 Stop），要么纯诊断不触发 Stop；**不得两者兼容混写**。`mechanical_parallel` 改对称；`other_text_role` 改双向；`text1_only/2_only_answer_draft` 必填。

P5（Gate）：两分母；attempt N=36；最终集 = 固定尝试顺序前 24 条 clean（clean 定义不变，明确含 `not mechanical_parallel` 对称定义、role=required_fact、both_required=true、leakage=false、natural/one_question=true）。明确写：**非平凡门 = 审计完成 100% 且 clean≥24/36**；其余 final-24 条件按定义成立，不作为额外证据。Go 仅代表该预注册过滤管线的 pilot 通过；报 exact CI、attempt 各失败率（unusable/invalid/unclean 分类）与未入 final 的 12 条原因。

P6（不可说，沿用并补）：不能说 P2R-2 翻案；不能说最终 24 clean 是原始 author 构念效度或总体零错误率；不能把 DS triage 当独立证据；不能称 113 为独立 relation seed；不能称 confirmatory/人工金标；不能因 24 clean 说 560 ready；不能事后调阈值/换 seed/补样；不能把“修好 LCS”说成 PP20 整体 pass。

---

## 8. 建议的确定性 Validator 规则表（v4.1，HARD/REVIEW）

| 规则 | 级别 | 备注 |
|---|---|---|
| 单代码块 + 顶层数组 + 每 pid 恰一对象 + 顺序==期望 + 无未知/重复 pid | HARD | 修 `parse` 宽松与重复覆盖 |
| 7 键严格、类型、usable bool、usable=false 四空+note、usable=true note 空 | HARD | 现有 |
| quote N∈[20,80] 且 raw≤100；`N(q1)∈N(T1)`、`N(q2)∈N(T2)`；不互换/不相等/互不包含 | HARD | 修 raw 取源 span |
| quote 在冻结 chunk 注册表至少一个 chunk 完整出现（acc 非空） | HARD | 绑定约束；独立诊断 |
| quote 不含标题/套话/URL/省略号/跨句 | HARD | title_only、boilerplate 由 flag 升 HARD |
| 问句恰 1 问号且在末位；无 `。！；;\n`；无编号；无连接双问 | HARD | 现有 |
| LABEL 上下文正则 | HARD | 现有 |
| `q_contains_q1/q2`、`N(answer) in N(q)` | HARD | 现有 |
| 遮蔽后正文 LCS≤15；quote 遮蔽后 LCS≤15；≥4 连续英文 token 串命中源文本 | HARD | 替换 `mask_alnum` + token_run>5 |
| `raw_lcs`、`masked_spans`、`numeric_leak_suspect`、`premise_bridge_suspect`、`multi_interrogative_suspect` | REPORT/REVIEW | 所有 flag 在报告单列；numeric_leak 建议 HARD 或强制语义复核；flag 不得静默 |

---

## 9. Prompt 修改建议

Author prompt v4.1（`build_p2r3_author_prompts.py`）：
- §一.6/§五.1/§六.4 已写入 `20–80 N 且 raw≤100`，正确；建议补一句“raw 长度按原文含空格计，不要删空格凑长度；保证整段落在同一检索分块”。
- §四.4：把“LCS≤15（专名除外）”改写为可执行版：“先忽略标题中的方法名/模型名/数据集名（如 Think When You Need 可整体写出），问句其余部分与任一摘要正文连续相同不超过 15 个字符，且不得出现 ≥4 个连续英文词；不得用英文原句抄写 quote”。（与 validator 一致）
- §四.1 与 §四.3：保留 LEAK-DEF-v1 的“仅点名主题/比较维度不算；编码机制/结论/数字算”；加一个正例与一个负例（用合成例或旧 PP18/PP15，避免在 author prompt 里植入本轮数据）。
- §三：在单文本消融后加一句“允许基于该篇事实的直接推断；若只读任一单篇即可写出答案要点（哪怕措辞不同），usable=false”（针对 PP03 型）。
- §八自检：加 token-run/专名遮蔽后的 LCS 项与数字项。

Semantic prompt v4.1（`build_p2r3_semantic_audit.py`）：
- §3 mechanical_parallel 对称化；§6 other_text_role 双向化；§4/§5 增加 `text1_only_answer_draft`/`text2_only_answer_draft`（或 `NONE`）并要求先写草稿；§8 用 LEAK-DEF-v1 全套 Q1–Q6 + 结构化 `leakage_clause/quote/basis` + 正反例（含 numeric、answer_leak、共同推断负例）；修正 meta seed 20261232；更新 docstring/示例 pid 为 RP。

---

## 10. 回归 / 自证（必须在开跑前跑并把输出贴进报告）

| # | 输入 | 期望结果（证明规则会红也会绿） |
|---|---|---|
| T1 | 旧 PP07：quote2 raw=133/N=118 | 新 validator 在长度（N>80 且 raw>100）即 fail；旧 P2R-2 的 `quote_not_in_any_chunk` 仅作说明 |
| T2 | 旧 PP23：quote2 raw=129/N=114 | 同 T1 |
| T3 | 旧 PP20：query 含 `Think When You Need` | LCS/token 子项 pass（masked LCS≈3、token_run=0）；但整体在 v4.1 因 quote2 N=96/raw=108 失败；不得写成“PP20 整体 pass” |
| T4 | 旧 PP04：`LexInstructEval`（raw LCS=15） | LCS 子项 pass（遮蔽后 0）；证明专名不误伤 |
| T5 | 合成 5-token 抄写（`sentiment is an effective factor`） | **必须 fail**（H4 ≥4 token / 或 H2/H3）；旧 `token_run>5` 实现为 pass → 证明旧规则有盲区 |
| T6 | 合成 4-token 抄写（`effectively fuses molecular structures`） | 必须 fail（H4） |
| T7 | 合成：`GODE` 名称 + 10 词 quote 谓词 | fail，且 masked_spans 命中 GODE 后其余仍 ≥16 → 证明遮蔽不吞 leak |
| T8 | 旧 PP18 query（翻译 premise） | 确定性规则只保证不误伤（LCS 低）；必须由 LEAK-DEF-v1 校准判 leakage=true（translation/premise）→ 证明语义规则会红 |
| T9 | 旧 PP24 query（60.7/12.3 + quote 命题） | numeric flag/硬规则命中；LEAK-DEF-v1 判 true → 证明数字正控 |
| T10 | PP08/PP22/PP21/P15 query | LEAK-DEF-v1 判 leakage=false（主题/比较维度/任务标签/共同推断）→ 证明规则不会恒真 |
| T11 | 语义 judge 校准：4 个旧正控全 true + ≥4 个旧干净负控全 false | 未达标 → 停/换预注册 fallback judge，不得直接审 P2R-3 |
| T12 | 空/缺失 reply（如当前 `p2r3_pilot_validation.json` 全 missing） | gate 必须 Stop（`audit_completion_100pct=false`、`final_set_complete=false`），证明“没跑 ≠ 通过” |

---

## 11. 最小下一步与停止线

1. **先修再跑**（在 author 已跑但 reply 未出时可修 validator/semantic prompt；若 author 已用当前 prompt 跑完，则 prompt 的任何改动都必须作为新 prereg/prompt hash 另论，不得事后改稿）：修 §3.3 LCS、D2/D3/D5/D6/D7、D9/D10/D11、D4 分歧条款；同步 prereg 与 manifest hash。
2. 跑 §10 T1–T12（至少 T3/T4/T5/T6/T8/T9/T10），把输出写入报告；尤其 T5 必须红。
3. 按 `p2r3_prereg.md` 跑：Hy4.1 全审 deterministic-valid；DS 按 D4 选定的角色执行；报告两个分母（36 attempt / first-24 clean）与 exact CI。
4. Stop 线：`clean<24`、任一 deterministic-valid 审计缺失/partial、语义 judge 校准未过、任一 leakage/both_required/单文/mechanical/role 硬项进入 final（按 clean 定义不会发生，但若 judge 输出自相矛盾按 Stop）、未解决 judge 分歧（按 D4 定义）、manifest/hash 不一致 → Stop；不补样、不换 seed、不扩 560、不跑主检索实验。
5. Go 也只说“预注册过滤管线在本 36-attempt pilot 上得到 24 条 clean”；不能说 raw authoring 24/24 clean、零错误率、confirmatory、560 ready。

**不能说的话**（与上述配套）：
- 不能说 P2R-2 因修 quote/LCS 翻案（usable 21<22、PP03 veto 不依赖伪影）。
- 不能说“leakage 0/18”在 P2R-2 成立（Hy 0 与 DS 3 的口径分歧未按预注册第三裁决；且 rubric 有歧义）。
- 不能说修好 LCS 后 PP20 整体 pass（v4.1 quote 长度仍超）。
- 不能说 P2R-3 是 confirmatory / 新独立 relation seed / 外部复现；113 是 pair-level held-out、doc 19/72 复用、relation 池含 P2R-2 非初始扩展。
- 不能说 final 24 全 clean 证明原始 author 构念效度或总体零错误率；不能说 DS 同族是独立证据；不能说 Hy4.1 是人工金标。
- 不能说“主题短语一律 leak”是唯一正确口径；也不能说主题短语豁免后 leakage 不存在（正控证明仍存在）。

---

## 12. 复算来源（可复现命令/文件）

- 复算：`p2r2_pilot_validation.json`、`p2r2_semantic_audit_results.json`、`p2r2_semantic_ds_results.json`、`p2r2_author_reply_1..3.md`、`p2r2_pilot_pairs24.json`。
- chunk 几何：`build_arxiv_public_corpus.py:22-41`；`rag_p2_arxiv_bge.db`（1524 chunks / 330 docs）；500→500 overlap 集合 {100}；100-raw 窗口 55,454 抽样中 36 个未覆盖（均 `arxiv:2612.35459`）。
- 长度分布：21 条 usable 的 quote `raw` 与 `N` 见 §2.2。
- LCS：PP20 full=16、body=9、quote=2/5；PP04=15（`LexInstructEval`）；P2R-3 版 `lcs_masked` 全 21 条 0–1；合成 10-token 抄写 raw=58/masked=0；5-token 抄写 masked=0/token_run=5。
- 池容量：113 relation-yes / 105 docs；与旧 pilot 48 docs 重叠 25；greedy doc-disjoint 40–45；随机保留 50%/40%/30% → 28.6/25.3/21.2（均值）。
- 二项：clean≥24/36 在 p=0.65/0.70/0.708/0.75/0.80 下为 0.493/0.737/0.770/0.908/0.982。
- P2R-3 文件 hash：`p2r3_prereg.md` ca4b83ed…；`p2r3_pairs36.json` 7da49577…（与 meta 一致）；`build_p2r3_semantic_audit.py` 2036891896dede4c…（与 prereg 一致）；`build_p2r3_author_prompts.py` d235183e…（meta head 0cad5a3f… 与 prereg 一致）；`validate_p2r3_pilot.py` 1483bd30…。
- 本审计未修改任何既有文件；仅新增 `worker_p2r3_audit.md`。
