# P2R-33 预注册：本地 Qwen2.5-3B-Instruct 第三家族粗判探针（post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r33.md`、`worker_p2r33_design_audit.md`、`worker_p2r33_stats_audit.md`。**本 prereg + preflight/manifest_pre 先行。** 不改冻结数据。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 模型与数据
- 模型：本地缓存 `Qwen2.5-3B-Instruct` snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`（config `eed00b17…`、index `bc8aaa0c…`、tokenizer `c0382117…`、weights `67347b23…`/`a40d941d…`）；**fp16**（探针实际加载 6.17 GB 并生成；不量化、不改精度；若 OOM → Stop）；device cuda、batch=1、`do_sample=False`（贪心）、max_new_tokens=4；离线（HF_HUB_OFFLINE/TRANSFORMERS_OFFLINE）。
- 210 项，三数据集分开（不 pool）：P2R-21（120 项=24 pid×5 臂，judge prompts `p2r21_judge_ctx_new_*.md`）、P2R-23C（40 项=8 pid×5，`p2r23c_judge_*.md`）、P2R-25（50 项=10 pid×5，`p2r25_judge_*.md`）；每项取 `jid,question,gold_answer,context,candidate_answer` 原样，顺序不变；jid 映射用 `p2r17c_jid_map.json`/`p2r23c_jid_map.json`/`p2r25_jid_map.json`。
- **Prompt 冻结**（无 JSON 示例 / 无“score”:2 锚）：system=`你是严格的中文问答判分员。只输出一个数字（0、1 或 2），不要输出任何其他文字、标点或解释。`；user=`评分标准：2=同时覆盖比较两侧核心结论与关键差异/关系，与gold等价；允许context支持且不矛盾的额外细节；无编造/矛盾。1=只覆盖一侧、遗漏关键差异或重要限定，或少量无依据附加说法但方向未错；无实质矛盾。0=方向错误、与gold或context矛盾、编造context与gold均不支持的事实/名称、无关、拒答或空白。\n问题：{question}\n参考gold：{gold_answer}\n生成时context：{context JSON}\n候选答案：{candidate_answer}\n只输出一个数字：`；用 Qwen chat template（add_generation_prompt=True）。context 为 [] 表示未提供；不再截断。记录每项 token 数 distribution 与 max（assert < 32768，溢出 → Stop）。
- 解析：raw 输出 `strip()` 后整匹配 `^[012]$` 才有效，否则 NA；保存 raw 与 finish reason；不抽散文中数字；NA 不插补。**可解析率** 每数据集及总均须 ≥90%，否则 Stop。单次生成，无重测（噪声未测）。

## 1. 分析（exact counts；无 p/CI/bootstrap）
- **Primary**：Qwen 与 DeepSeek D1 run1 / Hy4.1 H1 run1 的逐项一致（仅双方有效完整对；报告分母）：exact/adjacent(|diff|≤1)/direction(2 vs <2)/direction_ge1(≥1 vs 0)、3×3 矩阵、marginals、QWK 二次/线性/无权（den=0 记 NA）；按数据集分开（P2R-21 D1/H1 H1/D1；P2R-23C D1a/H1a；P2R-25 D1a/H1a）。
- **Secondary**：Qwen 下各臂 score2（及 0/1/2 计数，NA 单列）、mean（非 NA）；同 pid 配对臂间转移（该数据集 6 对：NO→BASE、BASE→RERANK、BASE→FUSE、RERANK→FUSE、BASE→ORACLE2、FUSE→ORACLE2；分母=完整非 NA 同 pid 对，报 n/排除）与 score2 diff；与 P2R-21/23C/25 原 D1/H1 臂结果并列（不 pool）。
- 不报 p/CI/bootstrap；不跨数据集并池；不把 210 项当独立；Qwen 单数字输出与 D1/H1 8 字段结构不同（格式混淆披露）。

## 2. Stop / 措辞
- Stop：模型/权重/tokenizer hash 不符；OOM/NaN；token 溢出；可解析率分集或总 <90%；缺 raw；顺序/jid 映射错；任何数据修改。
- 不能写：验证/证明/确认/替代 human/共识/一致性高/泛化/稳健/显著/无偏/填补缺口/accuracy/准确率/家族效应/因果/复现/可靠/一致；改称“描述性跨家族粗判探针”；Qwen 3B 弱、单次、仅 score；`confirmatory_supported=0`。
