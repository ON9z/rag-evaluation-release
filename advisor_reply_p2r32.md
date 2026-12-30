# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。拟P2R-32跨研究定义充要条件审计（无新调用）：汇总六检索bank（P2R-13 n24、P2R-16 n8、P2R-24 n10、P2R-27 n12、P2R-28 n13、P2R-31 n9；冻结BASE/RERANK/FUSE all@5/10；不pool）与答案层三数据集（P2R-21 n120、P2R-23C n40、P2R-25 n50；D1/H1 run1 context-aware score2与P2R-24/27/16/28/31 all@5覆盖？仅对同bank可映射者）；检验定义蕴含与反例：all@5⇒docrep@5（应恒真）、all@5⇒candidate_all@100、any@5=0⇒all@5=0；all@5 vs LLM judge score2必要/充分反例（cov0&score2、cov1&score<2）；docrep 被 title-only chunk 满足的比例及剔 title-only 后变化；六bank FUSE/BASE/RERANK 方向计数（描述、不推断）。输出：survives/fails 清单、选择/后见风险、下一步建议；无p/CI/bootstrap；不称确认/验证/泛化/复现。问：口径/反例计数/重叠/禁语缺什么？

---

## 顾问答复

需补四类缺口：

1. **口径**：明确@k分母与去重单位（query/chunk/run）；all@5、docrep@5、candidate_all@100、any@5的判定；cov0/cov1与score<2阈值、judge/run版本；title-only chunk判定（仅标题命中还是仅标题可满足）；“同bank可映射”规则；FUSE/BASE/RERANK方向计数以何为单位、比较是否同query配对。

2. **反例计数**：对每条蕴含列支持/反例数及分母；反例需列cov0&score2、cov1&score<2的逐库/逐数据集计数；不可映射、空分母、缺失score单列；重复query、多chunk并列处理规则；剔title-only前后需同分母对照。

3. **重叠**：逐条列六bank（合计n=76）与三答案层（n=210）的ID交集、同query跨库重复、P2R-24/27/16/28/31与score2/all@5交集；说明是否去重及排除顺序。

4. **禁语**：除确认/验证/泛化/复现外，避免“证明、确立、因果、显著、稳健外推”；报告只写描述性survives/fails、选择/后见风险与下一步。另需声明无p/CI/bootstrap及不pool。
