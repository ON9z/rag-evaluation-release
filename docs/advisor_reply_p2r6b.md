# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-6 held-out bank 尝试：40 attempt（剩余 relation-yes 77，seed20261234 doc cap2）→ valid27/invalid12（12/12 duplicate_final24_quote；22/40 pairs 触及 final24 docs）+unusable1 → Hy4.1 27/27 → clean22<24 target；5 unclean（4 not_natural 因“这两种”指代，1 mechanical）。按预注册不补样，actual N=22 未触碰检索。根因：剩余77中仅26对双方docs都在final24外，doc reuse导致quote重用；generic指代。
> 
> 现拟 **P2R-6B** 新预注册（新 held-out bank；不补 P2R-6 40、不复用22当24）：
> - 候选池：`p2r2_candidate_pool.json`（1028）中未判 relation 的 548 对，筛出**双方 docs 都不在 final24 48 docs 内** → **394 pairs**（实测；预计 relation-yes ~? 需判）。
> - Relation judge：先固定 sample 240（seed 20261236，从394随机无放回）→ DeepSeek v4 flash 同 relation prompt（判具体可核验连接）；若 relation-yes 不足以抽 40（doc cap≤2）则按固定 seed 扩审剩余154；仍不足则 Stop。
> - 新 attempts：从 relation-yes 中 seed 20261237 抽 40（doc cap≤2；若不足 40，则同 seed 允许 cap≤3，记录 max doc use；不手工挑）；pair 与旧 pilot/36/40 均不重叠（unjudged 自动），docs 与 final24 docs 完全无交集（避免 duplicate_final24_quote）。
> - **Author prompt v4.2**：在 v4.1 上增加自我包含硬规则——不得使用“这/该+两种/两类/两项/两套”等依赖上下文指代，必须从摘要点名具体方法/数据集/机制/对象；validator 增加 regex `(?:这|该)(?:两|二)(?:种|类|项|套|篇)` HARD fail；其余 v4.1 规则不变（quote N20-80/raw≤100、entity masking LCS、7-key schema、single question、both-required、anti-leakage）。
> - Attempt N=40；固定 40 全跑；Hy4.1 独立语义审计全部 valid（new prompt v4.2 semantic rubric LEAK-DEF-v1）；clean 定义同前；target 24 clean：若 clean≥24 取固定顺序前24冻结为 bank；若 <24 如实报告 actual N，不补样；clean<20 仅 feasibility。bank 冻结前不做检索/decomp；decomp 另名 P2R-7。
> 请短答：1) 该方案是否成立？2) relation sample 240 vs 直接判394？3) v4.2 的 generic 指代硬规则是否合理（会不会误伤）？4) doc cap≤2→cap≤3 fallback 是否可接受？5) 停止线/不能说的话。

---

## 顾问答复

1) **方向成立，但须先补清三处，否则不能直接冻结为预注册。**  
可接受点：新 bank、不复用 P2R-6 的22、pair 与旧 pilot/36/40 隔离、doc 与 final24 48 docs 全不交、固定 seed、40全跑不补样、冻结前不检索。  
必须先解决：① “relation-yes 仍不足则 Stop”与“attempt 不足则 cap≤3 fallback”互相冲突，需明示先后和唯一分支；② “unjudged 自动不重叠”不能作为保证，须做 pair-ID/old-run 显式差集审计，并报告 doc/quote 级交叠；③ 扩审顺序、cap 可行性判定、从全部已判 relation-yes 还是首批 yes 抽样，都要写死。

2) **优先直接判394。** 只有394对，直接全判可消除自适应扩审、完整抽样框和产量不确定；240+扩审虽可接受，但必须预先固定剩余154的随机顺序、扩审停止点，并最终从全部已判 yes 中按固定 seed 抽，不能只从首批240的 yes 抽。240 若保留，只能把它当固定筛选阶段，不能事后称代表全394。

3) **合理但偏粗，会误伤也会漏检。** 作为保守 HARD 可接受，但应只检查生成问题/最终文本，不检查原文摘要；同一句已点名 A、B 后再说“这两种”仍可能被误杀。另 regex 漏“上述/前述两种、二者、两者、这些、前者/后者”。更稳妥：regex 作 HARD 或强 flag 均可，但须配语义规则；不能声称已消除全部 generic 指代。

4) **cap≤3 可条件接受，不能与“Stop”并存含糊。** 若预注册选择 cap3 fallback，应在判完既定 relation-yes 后、cap2 无法形成40时，用同 seed 对整个40重抽（不是先取 cap2 再补位），记录 max doc use，并做批内 exact/near-duplicate quote 检查；bank 冻结后标注 cap≤3。若 cap2 不可行按前述规则应 Stop，则不得再启用 cap3。cap3 只属预先声明的降级可行性分支，不能事后混说成主方案。

5) **停止线/禁语：**  
- 判完规定范围仍不能按唯一规则形成40 attempts：Stop；不得手工挑 pair、放宽 cap、再次扩审或补样。  
- 固定40跑完才计 actual N；valid≠clean，Hy4.1 通过≠clean。invalid/unusable 不得删后再补。  
- clean≥24：按固定顺序冻结前24；20–23：只报低于目标的 actual N；<20：只作 feasibility，不称 bank 成功。  
- 不能把 P2R-6 的22当24，不能称“已补足”“target met”“24-clean bank”，除非实际 clean≥24。  
- 冻结前不得做检索/decomp 或报告 P2R-7 结论；不得事后改 seed、relation prompt、模型版本、regex、validator、cap、clean 门槛。  
- 不能称394全为 relation-yes、240 的比例等于全池真值（未全判时）、doc reuse 已消除、generic 指代已消除、或与旧实验“完全独立”，除非 ID/doc/quote 审计支持。
