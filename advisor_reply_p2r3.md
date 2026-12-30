# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 评测实验审稿人。P2R-2 新 24-pair pilot 按你 Gate 实测：
> - 24 candidates -> author prompt v4：unusable 3/24（PP02/PP06/PP17，作者判断关联过弱/无法双文承重）；deterministic invalid 3/24：PP07/PP23 因 quote 原文长 118/114 > chunk=500/overlap=100（跨 chunk，无任一 chunk 含全 quote）→quote_not_in_any_chunk；PP20 LCS=16 恰为方法名 ThinkWhenYouNeed（raw LCS≤15 误伤）；valid 18/24；即使修掉3伪影，usable=21<22（3弃题仍拦门）。
> - 独立 Hy4.1 flash（18/18 complete，标签核验）：natural 18/18、one_question 18/18、mechanical 0/18、both_required 17/18、leakage 0/18；PP03 hard veto（text1_only_can_answer=true, text2 background, both_required=false）。同家族 DeepSeek triage：both_required 17/18（PP03 一致）；leakage 3/18（PP08/PP22 判“主题短语 compression”、PP21 判 translation；Hy4.1 均判 false）。Gate Stop：usable<22、invalid>2、PP03 veto、leakage 分歧未第三裁决。
> - 顾问你此前：Compare single-doc sufficiency veto 为主；relation prefilter 辅助；任何 valid both_required false/leakage true 硬 fail；新 pilot 需新 seed/新 prereg；同家族 screening 只 triage。
> - MDA-QA 文献（EMNLP 2025）实际流程：8573 生成→LLM single-doc Answer+Compare 过滤→6804 保留（79.3%），并只保留“多文档答案严格优于单文档答案”。这提示 compare filtering 可作为管线组成，但你的 pilot Gate 要求 raw 24 中 ≥22 usable 且任一 both_required false 即 fail。
> 
> 拟 P2R-3（新 prereg/新 seed，不 pool P2R-2）：
> 1) 复用 P2R-2 relation-yes 137 中**未用于旧 pilot 的 113 对**（pair 不重叠，文档可复用披露；同 relation judge prompt）作为新候选池；对其加 **authorability prefilter**（DeepSeek 同 author family；只判“该 pair 能否形成单一自然且双文承重问题，拒框架+组件/宽泛同主题/benchmark+method无直接比较”；yes 才入池；需 authorable & doc-disjoint≥24；不补样）。
> 2) 修定义（新 prereg，非事后改 P2R-2）：quote raw≤100 或 N≤80 保证落单 chunk；LCS 先遮蔽题名/方法名专名（**PP20 应为 pass**）或改 token-run；保留 chunk 定位校验。
> 3) Prompt v4.1：在 v4 上明确 quote 20–80 N / raw≤100，强化“两篇各自具体机制/结果共同承重，若核心答案可由单篇构成另一篇仅背景则 usable=false”；其余单问/反泄漏/7键 schema 不变。
> 4) 语义 gate：Hy4.1 独立全审（题目+Compare 字段）；DeepSeek 同家族 triage 仅诊断不 veto；**leakage 操作化定义**：仅在问句泄漏 quote 的结论/结果/关键谓词（逐字/翻译/改写/压缩）、结果数字或答案结论时 true；仅点出主题/对象名/比较维度（如“A与B在X上有何不同”）不算 leakage；给正反例。若想消除 DS 对 PP08/PP22 的“主题压缩”分歧，这是否合理？还是要更严把主题短语也判 leak？
> 5) Gate 是否仍用 usable≥22/24、invalid≤2、natural≥22、one_question≥22、both_required≥22、leakage=0、独立审计100%、**任一 both_required false/单文足够/mechanical/leakage 硬 veto**？还是应把 Compare 过滤作为管线（生成>24候选，过滤后≥22 clean）？若改，如何避免“事后筛选/无补样”的指责？
> 问短答：P2R-3 方案是否成立？authorability prefilter 是否足够/需要更强？leakage 操作化与 Gate 应怎么定？最小下一步与停止线；不能说的话。

---

## 顾问答复

**结论：P2R-2 维持 FAIL，不因伪影修复翻案。P2R-3 方向成立，但当前写法还不能锁版；条件是改掉“同家族预筛单独否决、过滤/补样口径、分歧裁决”三处。**

- **P2R-3 预筛**：复用 113 对只是 pair 级 held-out，不是新的独立 relation seed；文档复用会带来聚类依赖，须披露。若做不到 24 对文档簇互斥，就不能说“doc-disjoint/独立样本”。DeepSeek 同 author family **不得单独做 inclusion veto**；按既定原则只能 triage，硬排除需独立评委/人工复核或双评+裁决。authorability 预筛本身不够，仍须题级独立审；但它可显著降低弃题率。固定候选清单、顺序/seed、prompt 版本、模型、拒绝类别和分母，一次批跑；不得看结果后补样。
- **quote/LCS**：可以。长度上限只是先验，最终以“锁版 chunk 注册表中存在唯一/任一完整包含”的确定性校验为准；tokenizer/字符口径先冻结。专名遮蔽表先冻结，同时报告 raw 与 masked LCS；PP20 只能算校准案例，不能当新测试证据。
- **leakage**：你的操作化基本合理，**不要把所有主题短语一律判 leak**。判据应是“问句是否含答案性命题”：结论、关键机制谓词、结果数字、逐字/翻译/改写/压缩后足以还原答案的断言为 leak；仅实体、主题对象、比较维度不算。若被压缩的主题短语本身编码了机制/结论，则仍算 leak。给正反例并冻结；Hy 与 DS 分歧须预注册第三裁决（独立于两家或人工），未裁决即停。不要为了消除 PP08/PP22 分歧事后重定义。
- **Gate**：不能同时保留“raw 24 中≥22 + 过滤后再取24 + 不补样”。建议把 Compare/single-doc 过滤正式作为**预注册管线**，分两个分母：
  1. **尝试批**：固定 N、固定顺序；报告 authorability、chunk invalid、single-doc/both_required、mechanical、leakage 的原始淘汰率；N 在开跑前按 yield 要求锁死，不足即 FAIL，不临时补。
  2. **最终集**：独立审计 100%，硬项零失败（both_required=false、单文可答、mechanical、leakage），最终 deterministic invalid=0；自然度/单问可保留≥22/24 的软阈值。原“invalid≤2”只能作为尝试批筛查容差，不应留在最终集。若用过滤剔除 both_required false，就不能再把“最终 24/24 both_required”当独立效度证据，必须靠独立审计与误收率证明。
  - 这样不是事后筛选：规则、N、阈值、裁决均在生成前锁版；全量报告拒绝；一次失败只能新 prereg/新 seed，不能同批调 prompt 或阈值。
- **最小下一步/停止线**：先把 P2R-2 的 leakage 分歧仅作 rubric 校准并第三裁决，不重开 P2R-2；冻结 P2R-3 prereg 后，先只跑固定 113 的 authorability 预筛并独立审计/估 yield。若合格且文档条件不足24、固定 N 达不到预注册 accepted 数、无法100%审计、任一最终硬项失败或 leakage 分歧未裁决，立即停。不要在用 MDA-QA 的79.3%直接推本管线阈值。
- **不能说的话**：不能说 P2R-2 修复伪影后合格；不能说复用113对是独立 relation 复现或全新 seed；不能说同家族预筛/审计是独立证据；不能说最终过滤集“24/24 clean”证明了原始构造效度或零总体错误率；不能说“主题短语一律 leak”是唯一正确口径；不能在补样后称“无补样”；不能说 MDA-QA 证明可放宽本 Gate；不能把模型审计说成人工金标。
