你是 RAG 实验审稿人。P2R-6 held-out bank 尝试：40 attempt（剩余 relation-yes 77，seed20261234 doc cap2）→ valid27/invalid12（12/12 duplicate_final24_quote；22/40 pairs 触及 final24 docs）+unusable1 → Hy4.1 27/27 → clean22<24 target；5 unclean（4 not_natural 因“这两种”指代，1 mechanical）。按预注册不补样，actual N=22 未触碰检索。根因：剩余77中仅26对双方docs都在final24外，doc reuse导致quote重用；generic指代。

现拟 **P2R-6B** 新预注册（新 held-out bank；不补 P2R-6 40、不复用22当24）：
- 候选池：`p2r2_candidate_pool.json`（1028）中未判 relation 的 548 对，筛出**双方 docs 都不在 final24 48 docs 内** → **394 pairs**（实测；预计 relation-yes ~? 需判）。
- Relation judge：先固定 sample 240（seed 20261236，从394随机无放回）→ DeepSeek v4 flash 同 relation prompt（判具体可核验连接）；若 relation-yes 不足以抽 40（doc cap≤2）则按固定 seed 扩审剩余154；仍不足则 Stop。
- 新 attempts：从 relation-yes 中 seed 20261237 抽 40（doc cap≤2；若不足 40，则同 seed 允许 cap≤3，记录 max doc use；不手工挑）；pair 与旧 pilot/36/40 均不重叠（unjudged 自动），docs 与 final24 docs 完全无交集（避免 duplicate_final24_quote）。
- **Author prompt v4.2**：在 v4.1 上增加自我包含硬规则——不得使用“这/该+两种/两类/两项/两套”等依赖上下文指代，必须从摘要点名具体方法/数据集/机制/对象；validator 增加 regex `(?:这|该)(?:两|二)(?:种|类|项|套|篇)` HARD fail；其余 v4.1 规则不变（quote N20-80/raw≤100、entity masking LCS、7-key schema、single question、both-required、anti-leakage）。
- Attempt N=40；固定 40 全跑；Hy4.1 独立语义审计全部 valid（new prompt v4.2 semantic rubric LEAK-DEF-v1）；clean 定义同前；target 24 clean：若 clean≥24 取固定顺序前24冻结为 bank；若 <24 如实报告 actual N，不补样；clean<20 仅 feasibility。bank 冻结前不做检索/decomp；decomp 另名 P2R-7。
请短答：1) 该方案是否成立？2) relation sample 240 vs 直接判394？3) v4.2 的 generic 指代硬规则是否合理（会不会误伤）？4) doc cap≤2→cap≤3 fallback 是否可接受？5) 停止线/不能说的话。