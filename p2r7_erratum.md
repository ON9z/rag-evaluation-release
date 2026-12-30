# P2R-7 订正（E1；2026-12-26）— A2 secondary metrics 列表拼接 bug

- 来源：Worker12 `worker_p2r8_design.md`；本订正已用 frozen `p2r7_retrieval_results.json` 的 `slot_audit`（top5/top10/top50）与 `p2r6b_bank.json` 独立复算（不重跑检索、不改 primary）。
- 问题：`eval_p2r7_decomp.py` 在组装 `A2` 列表时使用 `t5 + t10[5:] + t50[10:]`；当 `t5 != t10[:5]`（HP03/HP07/HP10/HP25 等）时丢 `t10[4]` 并重复 `t5[4]`，污染 `all@10`、`candidate_all@50`、`candidate_unit_recall@50`、`doc_coverage@B` 的 secondary 数值；`D_dup` 只检查内部 t5/t10，未发现拼接 bug。
- **Primary `all@5` 不受影响**：A2 12/24 vs D_B100 11/24（3 gain/2 loss/19 tie），结论仍为描述性 +1/24；P2R-7 不是 confirmatory。
- 独立复算（A2_decomp，orig；exact 24）：
  - `all_required_units@5` = **12/24**（不变）
  - `all_required_units@10` = **20/24**（原报 17/24）
  - `candidate_all_units@50` = **24/24**（原报 21/24）
  - `candidate_unit_recall_micro@50` = **100.0%**（原报 93.75%）
  - `doc_coverage@B` = **24/24**（原报 23/24）
  - `doc_represented@5` = 21/24、`any_unit@5` = 22/24（不变）
- `D_B50`/`D_B100` 数值不变（11/24、all@10 18/24、candidate@50 23/24、recall 97.92%、doc_rep 17–18/24）。
- A2_swap：原报 all@10 19/24 同样受影响；Worker12 重建为 20/24，但原 `details.top10_ids` 已被拼接损坏、无法用已存 JSON 独立复算；`swap candidate@50` 不可复算。因此 swap 数值仅标为“Worker12 重建/待复算”，不作主结论；swap all@5 14/24 不变（top5 未受损）。
- 处置：`p2r7_report.md` 已更新为订正值并注明 E1；`p2r7_retrieval_results_corrected.json` 作 sidecar；原 `p2r7_retrieval_results.json` 保留供审计；不把 secondary 订正当作新发现/不改变 primary/不宣称显著；后续引用 P2R-7 secondary 必须用本订正值。
