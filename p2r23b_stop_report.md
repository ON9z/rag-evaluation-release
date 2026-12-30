# P2R-23B 停止报告：首生成调用技术失败两次（2026-12-29）

- 预注册 `p2r23b_prereg.md`：同 prompt 重试 1 次仍失败 → Stop。
- 执行：首个生成调用（NO_CONTEXT batch1）attempt1 rc=1 且无输出文件；attempt2 同样 rc=1、无输出文件 → 按预注册 **Stop**；未继续后续 9 个生成调用，未启动 judge，无任何 P2R-23B 答案或分数。
- 原因未核：runner 未保存 stderr，失败原因未知（同命令随后手动调用一次成功、写出回复文件；该测试文件不属于研究数据并已删除）。P2R-23B 停止数据无答案文件。
- 修正（P2R-23C 新预注册）：与 P2R-23B 相同设计/ prompt/批次/禁词规则，但 runner 记录 stderr/错误信息；若首调用成功继续 10 个生成调用；任何调用重试 1 次仍失败 → Stop，不补不析；暴露词仍要求 0/8/臂；P2R-23/23B 停止数据不重用。

- 追记（原因已核，2026-12-29）：查看 P2R-23C 首调用的 stderr 后确认，P2R-23B 失败原因是 runner 脚本路径拼接 bug——把目录替换为 `p2r23b_gen_prompts/` 但文件名仍为 `p2r23_gen_{arm}_{bi}.md`，导致 FileNotFoundError（rc=1、无输出）；不是 API/技术故障。P2R-23B 仍按预注册 Stop、无答案；P2R-23C 已修正为 `p2r23c_gen_prompts/p2r23c_gen_{arm}_{bi}.md` 并重新预注册；手动测试文件已删除。
