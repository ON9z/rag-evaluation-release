你是 RAG 实验审稿人。请审查一个针对“多证据 top-5 完整性塌陷”的创新方法是否成立，并指出定义/对照/功效/过拟合问题。不要客套。

背景（2026-12-24，77 篇私有文档、multi39 synthetic 并列双源 39 条/78 必需 unit；advisor-authored、非人类盲测）：
- 现状：multi39 top50 候选 `all_required_units@50`：BM25 84.62 / RRF 82.05 / mmarco 82.05 / BGE 82.05 / dense 17.95；但 top5 `all_required_units@5`：BM25 64.10 / RRF 28.21 / mmarco 5.13 / BGE 71.79。mmarco 失败在 top5 排序保留。
- 我做了离线 top-5 选择启发式（不训练、不动 top50 候选；用现有 `top50_ids` 顺序）：
  1) `qcover_0.5`：贪心选 5 个 chunk，分数 = 0.5*(按 rerank rank 归一化 relevance) + 0.5*(新覆盖的 query jieba token 比例)；无阈值调参。
  2) `doc_diverse5`：优先选不同 doc。
  3) `mmr_lam0.7`：用 chunk embedding 余弦做 MMR（λ=0.7）。
  4) `diverse2`：强制 top5 至少出现 2 个不同 doc。
- 结果（multi39）：BGE baseline all@5 71.79；qcover 74.36 (+2.56pp，1 gain/0 loss，CI[0,7.69]，p=1.0)；doc_diverse5 64.10 (−7.69)；mmr 71.79；diverse2 71.79。mmarco baseline 5.13；qcover 25.64 (+20.51pp，8/0，CI[7.69,33.33]，p=.0078)；doc_diverse5 15.38 (+10.26，4/0)；mmr 7.69；diverse2 7.69。multi21 BGE：baseline71.43，qcover76.19(+4.76,1/0,p=1), mmr76.19。
- 查资料：submodular packing 相对 greedy top-k 提高 evidence diversity 约 18%、citation recall 85 vs83；HERO 用 facility location 控 relevance-diversity。当前只是 top-5 选择层启发式，未改 top50 候选，未做端到端生成。
- 我计划：在 single24/paraphrase24 上只做 BGE rerank 并应用同一 qcover_0.5，检查是否伤害单证据任务；不调 alpha；若无伤害再考虑作为 multi-evidence 候选方法；不能称显著/最优。

请回答：
1) qcover_0.5 是合理创新还是 post-hoc 过拟合？在 multi39 上用单一 alpha=.5 且无验证集，如何正确表述/需要哪些预注册或对照？
2) 必须补哪些定义/充要条件（如 relevance 归一化、query token coverage 的语义、coverage 与正确性的关系、同文档重复 chunk、evidence unit 必须 vs query term 覆盖的必要/充分）？
3) 在 single/para 上验证是否足够？是否还需要其他 baseline（BM25 qcover、RRF qcover、oracle top50 coverage 上限）？
4) 优先级与停止条件：值得继续把 qcover 做进检索器/生成器吗，还是 BGE rerank 已足够、停在“诊断”？
