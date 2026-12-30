# Worker/统计审计（运行前；由本会话子代理返回，2026-12-29）
审计（只读；复算 D1 exact 115/114/119、QWK .9545/.9455/.9911；H1 106/108/107、.8553/.8974/.8909，与 P2R-22 同）。
1) 分母：臂 n=8（2/1/0 和=8；mean=(2n2+n1)/8）；配对 n=8（升同降=8；Δ=ΣΔ/8）；40=8pid×5臂仅 judge 层 exact/adj/QWK，8 簇非独立，禁当 40 独立或跨臂 pooled；与 P2R-21 只并列不 pool（24 vs 8）。禁语：accuracy、验证/确认/复现/泛化/独立 held-out、可靠/稳定/显著、因果/提升/优于、oracle 上界、必要/充分、p/CI/bootstrap。
2) QWK：近天花板 p_e→1，κ 不稳/悖论/可 undefined（逐臂 8 全同分即 NA）；非 primary，并列 3×3/边际/exact/adj/direction/线性+无权 κ；跨臂差(≈0.6–1.9)抬高 pooled QWK→逐臂 exact 为主；1 flip=2.5pp，不据 QWK 排 run 或设阈值。
3) 2×2：仅 BASE/RERANK/FUSE（n=8）；NO_CONTEXT N/A；ORACLE2 cov=1 构造 8/8→cov0 结构空，且 2 vs 5 chunk 不等量。P2R-16 all@5=1/0：3/5、5/3、4/4，单格≤5；空格=0 不可称必要/充分（P2R-21 已双向违例）；cov 仅“任一 acceptable”；HQ34（唯一 bank 重合、F2 唯一 worse）在 coverage 差异格，须标+敏感性。
4) Prereg：写死 10×4 可行表（4 异 pid+4 异臂/批、每 pid 遍历 5 臂、每臂 8、种子/批序，全 run 同 JID 映射）；复制 P2R-21 D1/H1 prompt sha；披露 DeepSeek 自评、D1×3 仅评判重复非生成重复、H1×1 无稳定性、非盲。Stop：hash/JID/parse/页脚/批平衡/context 截断/rubric 漂移/ORACLE-first（HQ35-A 备 1027、HQ40-A 备 786）/重试 1 败/缺格/未披露自评/写成验证结论→停、不补不析部分。敏感性：剔 NO_CONTEXT、ORACLE2、仅 5-chunk、HQ34、仅 3 新 topic、ORACLE 换 acceptable、逐 pid LOO。confirmatory_supported=0。
