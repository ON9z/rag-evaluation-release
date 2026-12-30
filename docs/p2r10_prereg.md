# P2R-10 fresh-for-P2R-9B query bank 预注册（2026-12-26；ext-only P2R-9B 255 docs；探索性，非 confirmatory）

> 依据 `advisor_reply_p2r10.md`：P2R-9B ext-only corpus Audit Pass with caveats；本轮仅作 exploratory fresh bank；固定390候选清单/hash、relation judge 全判、seed/cap、v4.2 prompt/validator、Hy4.1审计、clean target 24/actual-N 规则；不改旧 P2R-6B/final24；不补样；bank 冻结前不检索/decomp。

## 1. 候选 pair（frozen）
- 语料：`p2r9b_ext_docs.json` 255 docs / 20 topic_batches；`rag_p2_arxiv_ext_bge_b.db`（仅 ext docs）。
- 候选：每个 doc 在同 topic_batch 内 BGE mean-chunk embedding 取 top-2 邻居，无向并集 → **390 pairs**（覆盖255 docs；`p2r10_candidate_pool.json`；pool_sha `6eb4d3c3…`）；不是1738同topic全集（披露）；与旧 P2R-6B/final24/P2R-9 ext pair/doc 0 overlap（docs ext-only 与旧0）。
- Relation judge：DeepSeek v4 flash，同 prompt head `12ed5e43…`；26 batches×15（390全判）；记录 parsed/missing/yes；不抽样/不扩展。
- Attempt 抽样：从全部 relation-yes，seed **20261239** 随机排列，greedy doc cap≤2；若不足40则同 seed 重抽 cap≤3（唯一降级）；仍不足 Stop；不手工挑；pids HQ01..HQ40；`p2r10_pairs40.json`/meta。

## 2. Author prompt v4.2 + Validator（同 P2R-6B）
- Author v4.2：v4.1 + self-contained 规则（禁“这/该/上述/前述+两种/两类/两项/两套/两篇”指代；必须点名摘要对象；无法点名 usable=false）；DeepSeek v4 flash 5×8；prompt head hash 记录；固定顺序；仅传输/截断重试一次。
- Validator v4.2：严格7键/schema、quote N20–80/raw≤100/chunk binding、title/identifier masking LCS≤15、token-run≥4、single question、anti-leakage、usable=false 分栏、generic deictic regex HARD、final24 duplicate query/quote check、intra-bank duplicate query/quote guard；不静默删。
- Attempt N=40 全跑；不补样/不替换；usable/invalid/actual 均如实报。

## 3. 独立语义审计与 bank 规则
- WorkBuddy Hy4.1 flash（标签核验；异于 author）；审计全部 deterministic-valid attempt pairs；batch4，seed **20261240**；prompt LEAK-DEF-v1；完成率100%，missing/partial → Stop，不补；同家族 triage 不作 gate。
- clean 定义同前：natural/one_question true、mechanical false、text1/2_only false、role=required_fact、both_required true、leakage false。
- 若 clean≥24：固定顺序取前24冻结为 `p2r10_bank.json`（fresh-for-P2R-9B，非confirmatory）；20–23 如实报 actual N（低于目标，不作强结论）；<20 仅 feasibility；不补样/不换seed/不删题。
- bank 冻结前不做检索/decomp/answer；后续验证另预注册；不触碰旧 bank/P2R-7/P2R-8。

## 4. 停止线/不能说的话
- Stop：relation-yes 不足40（cap≤3）、审计 incomplete/争议、旧 pair/doc overlap、clean<20、实现偏离未记录、事后改 seed/cap/prompt/validator；Stop 后不手工挑/补样/换语料。
- 不能说：P2R-10 confirmatory/代表性/有功效/20 topic或全corpus泛化；relation-yes=人工真值；390=全部同topic pairs；已证明零污染；未做后续检索/QA验证即称性能；actual<24称 N=24；`confirmatory_supported=0`。


## 5. 执行后/审计补记（Worker15；2026-12-26）
- **时序**：候选池/relation prompts 23:06:11 与 reply_1 23:06:39 早于本 prereg 23:07:13；relation 完成 23:11:26；仅 pair 抽样（23:11:35起）/author/Hy4.1 为前瞻；pool+relation 为事后补记，披露。
- **Validator 版本序列**：v1 错连旧DB（valid0/38 quote_not_in_chunk）→23:14:22 修 ext DB（valid32）→23:14:55 author 40/40 后修 title_head 全标题+≤3 token Latin 短语 mask（valid34；HQ13/14/23进、HQ28出 title_only）→冻结为 v4.2-ext（sha 40c97e5b…；validation f306176b…）；事后混合方向修订已披露；25% mask cap未实现（21/34 >25% max73%）继承；不再改。
- **P2R-9B Partial docs 未剔除**：arxiv:2503.11127/2601.23149 仍在390池7 pairs；HQ37含前者但已 invalid；后者未进pairs40；发布 bank 前须断言 final bank∩{这两doc}=∅；p2r9b_report “judge行错误”已订正为实质 Partial。
- **依赖/共享doc**：ext→nearest-old cos median .842；105/255≥.85、6/255≥.90；265/390 pairs触≥.85；12/20 topics<12；10 shared docs、4 duplicate_bank_quote invalid、15/34 valid触shared、HQ10/HQ21 quote LCS30；bank non-doc-disjoint。
- **Yield**：valid34 → P(clean≥24)≈0.69@0.727；20–23 actual N 实质可能；按 prereg 不补样；Hy4.1 prompts 9 batches seed20261240 head e4f603c5；semantic audit 因 WorkBuddy Hy4.1 额度暂停（仅4/34），无 clean/bank/gate。

## 6. 审计完成补记（2026-12-27；不改 §1–§5 的预注册规则）
- **笔误披露**：§3 写“batch4, seed 20261240”；冻结的 `p2r10_semantic_prompts_meta.json` 实为 **9 batches**（34 valid），本轮按 9 batches 全量完成；不涉及 seed/样本改动。
- **模型核验**：接受入 gate 的 9 个 reply 文件，其“已消耗 | 成本 | 模型”页脚均为 `Hy4.1 flash` 或 `hy4.1-flash-paid`；batch3/4 为 2026-12-26 23:24/23:25 的付费额度输出，batch1/2/5/6/7/8/9 为 2026-12-27 13:50–13:56 限时免费输出（消耗 0）。13:33–13:46 因 WorkBuddy 主页模型菜单行坐标错配产生的 **MiniMax-M4 四批 + Hy4/均衡 两次**均隔离为 `*_INVALID*.md`，不入 clean 统计；已修正 `wb_send_prompt.py` 菜单行坐标（hy4flash 主页相对坐标 (1380,303)）并加入页脚模型断言。
- **评估脚本冻结前修正**：`eval_p2r10_semantic_gate.py` 原 glob 会读入 `*_INVALID*.md`，排序在合法文件之后并覆盖 batch1/2/5/6 的 pid（clean 暂报 33、HQ23 为 clean）；改为仅匹配 `p2r10_semantic_reply_<数字>.md` + 逐文件页脚断言 Hy4.1 flash 后重跑。
- **最终结果**：audit expected/completed 34/34、missing 0；**clean 32**；unclean 2：HQ23 `leakage_compression`、HQ29 `mechanical`。按固定顺序取前 24 clean 冻结为 `p2r10_bank.json`（sha256 `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87`）。
- **Bank 检查**（`p2r10_bank_checks.json`）：Partial docs {2503.11127, 2601.23149} 交集为空（断言通过）；旧 doc ID 交集空；43 unique docs/48 slots、5 docs 复用 2 次；13/20 topics；唯一近重复 quote HQ10/HQ21（同 doc 2507.05248，N-LCS 30）；bank docs nearest-old cos 中位 .857、≥.85 26/43、≥.90 2/43、18/24 pairs 触 ≥.85。结论仅 exploratory fresh-for-P2R-9B；`confirmatory_supported=0`；未检索/decomp。
