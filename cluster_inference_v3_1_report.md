# Cluster-aware 统计审计 v3.1（2026-12-24；multi39）

## 触发
- A 阶段 v3 定义规范把 paired exact McNemar/query bootstrap 当作主要推断，但顾问 `advisor_reply_rag_b_replication.md` 指出文档复用破坏独立性；`advisor_reply_rag_cluster_inference.md` 要求 v3.1 统计条款与重算/加 tag（不覆盖历史）。

## Doc reuse / 依赖结构（`cluster_aware_v3_1_results.json`）
- multi39：39 queries、**52 unique docs**、26 docs 复用（max reuse=2）、26 docs 单用；端点 A unique=34、B unique=33、跨端重叠=15（同一物理文档出现在两种端点角色）。
- 作者依赖：全部 `advisor_authored=true`，batch/author model 元数据未记录 → `author_batch_dependence_unidentifiable`；不能声称 author/batch-cluster robust。
- discordant 独立簇：C vs baseline 5 个 discordant queries→5 个独立 doc/fact 簇（10 docs）；primary vs baseline 6 queries→6 簇（12 docs）；C vs primary 1 query→1 簇（R03 两 docs）。**均 <10 个有效独立不一致簇**。

## 三个对比的 cluster-aware 结果（point diff；全部 posthoc/descriptive）
| 对比 | diff | b/c | exact McNemar（描述） | query bootstrap（未聚类，仅展示） | pigeonhole doc-cluster（敏感性） | node single-weight（敏感性） | LODO 范围 |
|---|---:|---|---:|---|---|---|---|
| C vs baseline | +12.82pp | +5/-0 | 0.0625 | [2.56, 23.08] | **[0.00, 34.69]** | [0.00, 33.33] | 10.53–13.51pp（不变号） |
| primary vs baseline | +10.26pp | +5/-1 | 0.2188 | [0.00, 23.08] | **[−8.57, 34.00]** | [−8.57, 32.26] | 7.89–13.51pp（不变号） |
| C vs primary | +2.56pp | +1/-0 | 1.0000 | [0.00, 7.69] | **[0.00, 15.15]** | [0.00, 15.38] | 0–2.7pp（仅 R03；删除 R03 涉及的 doc 差异变0） |

- 注：`frac_positive` 是重采样中差值>0 的比例，不是 P(效应>0)；C vs primary .407 主要因只有 R03 且 59% draw 权重为0。
- 权重方法：pigeonhole 对端点 A/B 文档集合分别有放回抽样，权重 W_A(a_i)W_B(b_i)，加权比率估计；node single-weight 对同一物理文档在两端用同一个重采样权重；两者均 5000 次、seed=20261224、无零权重 draws。

## 结论（按顾问允许强度）
- C vs baseline：+5/-0（33/39=84.62% vs 28/39=71.79%），方向为正但**不确定**；doc-cluster CI 含 0，exact p=.0625（双侧最小离散 p），独立不一致簇 5<10；**不能称显著、不能称趋势/接近显著、不能称稳健有效**；query bootstrap CI 仅未聚类展示。
- primary vs baseline：+5/-1，p=.2188，doc-cluster CI [−8.57,34.00]，同样只是描述性/不确定；**撤回此前的“探索性趋势”表述**。
- C vs primary：仅 R03 单例 +1/-0，p=1.0，doc-cluster CI [0,15.15]，只能写“与 score-aware merge 在 R03 上避免 primary 回退的机制假设一致的**单例线索**”，不能证明群体机制成立，也不能称 C 优于 primary。
- 下一步：冻结 v3.1 统计条款（已写入 `definitions_spec.md` §8 / `metric_registry.md` §5）；B 依然因独立 author/盲语义审计/模型锁 P0 不启动；D 外部 gate 不可绕过。

## 文件
- `cluster_inference_v3_1.py`、`cluster_aware_v3_1_results.json`
- 顾问：`advisor_reply_rag_cluster_inference.md`
- 历史结果文件保持原样；新字段/标签在 v3.1 sidecar，不覆盖旧值。

## 设计文档已查 · 记忆库已查
- 设计文档已查：`definitions_spec.md:90-98`（v3.1 统计推断条款 §8：S1 exact McNemar 独立性前提、S3 pigeonhole/node bootstrap、S4 doc reuse/LODO/独立簇<10 禁止确认性推断）；`metric_registry.md:49-52`（v3.1 硬性标签与 multi39 实测）；`run_eval.py:85-142`（doc_first/metric 输出字段）；本报告结论为统计口径更正与降级标签，不是实现 bug 断言。
- 记忆库已查：`C:/Users/<USER>\.claude\projects\C--Users-<USER>\memory\finagent-acceptance-noninferiority-caliber.md:78`（配对 McNemar 需 b 大 c 小；b=5,c=1 时 p=0.109）；`work-style-definitions-first-operational.md`（先操作化定义再测）；grep `McNemar|cluster bootstrap|pigeonhole` 命中的其他文件均为旧项目指标记录。据此本报告将 exact McNemar/query bootstrap 仅标描述性，cluster-aware 结论仅在独立性满足时使用。
