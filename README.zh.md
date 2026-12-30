# RAG 评测仓库：检索覆盖不等于答案正确

[English](README.md) | **中文** | [日本語](README.ja.md)

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-exploratory-orange)

检索分数常被当成答案质量的替身。这个仓库保存了一套小型 RAG 评测，用来看这种读法在哪些情况下成立、在哪些情况下会误导。

语料是冻结的文档快照，每个快照 77–255 篇 arXiv 风格文档（具体快照列在结果 manifest 和报告里）。证据按单元标注；检索方案是 chunk 级的 dense MiniLM、BM25、RRF 和 BGE cross-encoder 重排；答案层用一个没有人工校准的 LLM judge。所有结果都是探索性的，台账里记着 `confirmatory_supported = 0`。

## 数字说明了什么
- 228 行检索结果里，三条关系由定义直接成立：`all_required_units@5 ⇒ doc_represented@5` 支持 80 行、反例 0；`all_required_units@5 ⇒ candidate_all@100` 是 80/0；`any_unit@5 = 0 ⇒ all_required_units@5 = 0` 是 27/0。这是对实现的检查，不能用来证明检索器好。
- 126 行 H1 judge 数据的 2×2 是：完全覆盖的 44 条得 2 分、3 条低于 2 分；未完全覆盖的 31 条得 2 分、48 条低于 2 分（44/47 对 31/79）。覆盖与 judge 打分有关联，但对它既不充分也不必要。人工构造的 oracle 上下文也有 6/42 条低于 2 分。
- `doc_represented@5` 可以被 title-only chunk 单独满足：BASE 2/76、RERANK 5/76、FUSE 3/76。从索引里去掉 title-only chunk 后，不同 bank 的 `all@5` 有升有降。
- judge 分数会随 judge 家族、是否看见上下文、rubric 和重复运行而变；同 prompt 重测一次就改了 17/48 条。

文件按类型整理：Markdown 笔记在 `docs/`，JSON/JSONL 结果在 `results/`，Python/shell 脚本在 `scripts/`，prompt 集在 `prompts/`；关键定义文件留在根目录。

## 仓库里有什么
- 定义与检查：`definitions_v3.py`、`definitions_spec.md`、指标注册表、审计与重算脚本。
- 冻结结果：P2R-2 到 P2R-38 的 JSON/Markdown、自检和 manifest。
- 包检查：`python -X utf8 verify.py`（Python 3.10+，只用标准库）检查 manifest 哈希、禁止的文件类型/路径、凭据与 PII 模式，并打印 JSON 结果（`ok: true`、文件数、字节数、errors）。它不重算检索指标或 judge 分数；绿色徽章只表示这个包完整，不代表科学结论已被独立复现。

没有放进来：arXiv 语料 SQLite/embedding 库（22 个文件，约 407 MB）、模型权重（约 1.7 GB）、截图、日志。语料需要按上游条款从原始来源重建。代码 MIT，文档 CC BY 4.0。

## 能复用和不能复用的部分
可以看定义、结果文件和失败案例，也可以跑包检查。仅靠这个仓库不能重跑检索或 judge：语料、模型权重和 judge API 都不在里面。这是探索性测量研究，不是排行榜，也不是经过验证的 RAG 方法。检索覆盖、文档出现、judge 定义的“答得还行”是三件事。

相关仓库：[FinAgent](https://github.com/ON9z/finagent-paper-release) · [factor-falsification](https://github.com/ON9z/factor-falsification-release) · [PandaAI](https://github.com/ON9z/pandaai-mining-release)。论文：arXiv 投稿待定（需要 endorser/推荐人）。
