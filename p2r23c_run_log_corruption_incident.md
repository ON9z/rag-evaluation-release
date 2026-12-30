# P2R-23C 运行日志被 P2R-25 runner 覆盖的事故记录（2026-12-30）

- 现象：`run_p2r25_deepseek.py` / `run_p2r25_hy41.py` 由 P2R-23C 脚本替换 `p2r23c_judge` 前缀生成时，未替换日志输出文件名；运行 P2R-25 判分时把 `p2r23c_deepseek_run_log_D1a/D1b/D1c.json` 与 `p2r23c_hy41_run_log.json` 覆盖为 P2R-25 的内容（现改名回 `p2r25_deepseek_run_log_*.json`、`p2r25_hy41_run_log.json`）。
- 影响：P2R-23C 的 4 个 run log 文件原字节不可恢复，`p2r23c_manifest.json` 中对应 sha256 现不匹配；**P2R-23C 的 reply/answers/results/selfcheck/report 等数据与报告未改动**（P2R-23C 结果重新计算的依据是 reply 文件，仍完整）；P2R-25 的 run log 是当前这批文件（P2R-25 的判分）。
- 原因：脚本复制改动未覆盖所有输出路径；runner 自身缺“输出文件名前缀=当前轮次”断言。
- 处置：记录事故、不静默重写旧 manifest；P2R-23C 结论不重算/不改；P2R-25 后续 runner 用独立命名并加前缀断言；P2R-23C 的 4 个 log 可依据其 driver log（`p2r23c_ds_D1a/b/c.log`、`p2r23c_hy41_driver.log`）与 reply 文件复核有效性（这些文件仍在）。
