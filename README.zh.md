# RAG 评测：检索覆盖不等于答案正确

[English](README.md) | 中文 | [日本語](README.ja.md)

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#许可)
[![Verify](https://github.com/ON9z/rag-evaluation-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/rag-evaluation-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.5-blue)
![Status](https://img.shields.io/badge/status-exploratory-orange)

生命周期： 研究发布 v0.2.5（2027-01-01；日期口径 UTC+8）。已冻结，仅接受勘误。作者： Jiadong Lin（林嘉栋），独立研究者；勘误请走 GitHub issues。

> 它想回答的问题。 检索增强生成（RAG）系统先从文档库里取回若干片段，再交给语言模型回答问题。很多 RAG 评测会报告“该检索到的证据检索到了多少”，比如 top-k 片段里有没有包含必需的证据单元（回答所需的引文或关键词），然后把这个分数当成答案质量的代理指标。这项研究检验的正是这种解读是否成立：当覆盖完整时，LLM 评审（judge）会不会给答案打“合格”？当覆盖不完整时，评审会不会扣分？

这份数据给出的短答案： 覆盖完整会让评审给出合格分的可能性更高，但覆盖既不是合格分的必要条件，也不是充分条件。只看“文档有没有被检索到”的指标，甚至能被一个纯标题片段（title-only chunk，只含文档标题、不含正文）单独满足。而且评审自己的打分也会随评审模型家族、评分量表（rubric）、是否看见生成时的上下文、以及同一 prompt 重跑一次而改变。

这个仓库是一次小型探索性 RAG 评测的公开版本：包含精确的指标定义、P2R-2 至 P2R-38 各轮冻结结果、被中止与出错的运行记录，以及一个包完整性检查脚本。

适合谁：想核对检索覆盖类指标能信到几分的人，以及做小型 LLM 评审评测的人。仓库体积约 85 MB（解压后 3,177 个文件）。

![RAG 评测计数总览](assets/overview.svg)

## 先看结论

- **测了什么。** 228 行检索记录（6 个文档库共 76 道题 × 3 种检索方案）和 126 行 LLM 评审记录（头条 2×2 的子集：42 道题 × 3 种方案；评审为 H1，即 Hy4.1 flash）；本发布还包含其他用于变异性检查的评审运行。三种检索方案是：BASE（稠密 MiniLM 与 BM25 的倒数排名融合）、RERANK（用 BGE cross-encoder 对 BASE 候选重排）、FUSE（对 BASE 排序与 RERANK 排序再做一次倒数排名融合）。报告轮次里的文档库是 77–255 篇 arXiv 风格文档的快照（经过审计的六库组合使用的是 150–255 篇文档的快照）。
- **发现了什么。**
  - 覆盖与评审标签有关联，但不是确定关系（H1，126 行）：完全覆盖的 47 行里，44 行得 2 分、3 行低于 2 分（44/47）；未完全覆盖的 79 行里，31 行得 2 分、48 行低于 2 分（31/79）。人工构造的 oracle 上下文（`ORACLE2`）也有 6/42 行低于 2 分。
  - `doc_represented@5` 可以被一个纯标题片段（title-only chunk）单独满足：BASE 2/76、RERANK 5/76、FUSE 3/76。
  - 评审分数会随评审模型家族、是否看见上下文、评分量表和重复运行而变；同一 prompt 重测一次就改了 17/48 条。
  - 三条关于覆盖指标的“隐含关系”是由定义直接成立的（属于实现检查，不能当作检索器好坏的证据）：`all_required_units@5 ⇒ doc_represented@5`（前提成立 80 行 / 反例 0）、`all_required_units@5 ⇒ candidate_all@100`（80/0）、`any_unit@5 = 0 ⇒ all_required_units@5 = 0`（27/0）。
- **它不能说明什么。** 不能说明任何检索器或 RAG 系统“已被验证有效”；不能用覆盖代替答案正确性；这里的任何计数都不是确认性的。所有结果都是探索性的，全程 `confirmatory_supported = 0`。

## 为什么重要

一次 RAG 评测通常会给出两类数字：检索指标（top-k 片段里有没有金标文档或必需的证据单元）和生成指标（答案是否被判定为合格）。这两类数字常被并排报告，读者也就容易把前者的分数当成对后者的支持。这项研究只问一个更窄的问题：检索指标的定义到底蕴含什么、不蕴含什么？被拿来对照的答案侧标签本身又有多稳定？这项研究规模小、按轮次递进，每个库只有 8–24 道题，好几个库还复用文档和事实，因此结果适合做定义层面的账目核对、适合定位失败模式，但不足以对检索器或生成器下确认性结论。

## 关键发现

### 1. 三条关系由定义直接成立（6 个库 × 3 种检索方案 = 228 行）

| 关系 | 前提成立行数 | 反例 | 性质 |
|---|---:|---:|---|
| `all_required_units@5` ⇒ `doc_represented@5` | 80 | 0 | 实现检查 |
| `all_required_units@5` ⇒ `candidate_all@100` | 80 | 0 | 实现检查 |
| `any_unit@5 = 0` ⇒ `all_required_units@5 = 0` | 27 | 0 | 实现检查 |

这些关系来自指标定义本身，不是“检索器好”的证据。来源：`results/p2r32_results.json` → `retrieval.*.implications`；`docs/p2r32_report.md`。

### 2. 覆盖与 judge 标签有关联，但既不必要也不充分（H1，126 行）

| | judge 得 2 分 | judge 低于 2 分 | 行合计 |
|---|---:|---:|---:|
| 全部必需单元被覆盖（`all_required_units@5 = 1`） | 44 | 3 | 47 |
| 未完全覆盖（`all_required_units@5 = 0`） | 31 | 48 | 79 |

- **一致性：** 126 行中 92 行与覆盖判断一致（44 行得 2 且有覆盖；48 行低于 2 且未覆盖），34 行不一致（3 + 31）。概览图脚注重复了这些计数。
- **充分性反例：** 完全覆盖的 47 行里有 3 行低于 2 分（全部是 `HQ36`，P2R-23C 里每种方案各一行）。
- **必要性反例：** 未完全覆盖的 79 行里仍有 31 行得 2 分。
- **Oracle 检查：** `ORACLE2` 是人工构造、覆盖了两个必需单元的上下文；H1 下 36/42 行得 2 分，6/42 行低于 2 分。
- 换第二个 judge（D1）看同样的 126 行：47/0 对 37/42（完全覆盖 47 行全得 2 分、0 行低于 2 分；未完全覆盖 37 行得 2 分、42 行低于 2 分；从同一文件 `judges.D1` 复算）。

### 3. `doc_represented@5` 可以被纯标题片段单独满足

| 检索方案 | “仅靠纯标题片段即满足 `doc_represented@5`”的行数 |
|---|---:|
| BASE | 2/76 |
| RERANK | 5/76 |
| FUSE | 3/76 |

纯标题片段（title-only chunk）指归一化文本恰好等于文档标题的片段；在 255 篇文档的旧语料里，255 篇中有 253 篇存在这样的片段。把纯标题片段从索引中移除（仅正文索引，body-only indexing，P2R-37）后，六个库的 `all@5` 方向并不一致：BASE 5 升 / 1 平 / 0 降，RERANK 3 升 / 2 平 / 1 降，FUSE 3 升 / 2 平 / 1 降。因此仅正文索引只是一个“语料构造修复候选”，不是已确立的修复。

### 4. 评审分数会随评审模型、量表和重复而变

- **评审模型家族：** 同一批 120 条上，H1 与 D1 逐条完全一致 109/120（QWK 0.875，P2R-21）。在 P2R-18B 的 48 条上，DeepSeek 与 Hy4.1 完全一致 34/48（QWK 0.4079，P2R-19）。
- **是否看见上下文：** 把生成时的 passages 也给评审看，分数会移动（P2R-20：两个上下文感知的 rubric 变体给出 48/48 完全相同的分数；但在更早的 rubric 下加入上下文是 18 升 / 30 同 / 0 降，均值 +0.6875）。
- **同一 prompt 重测：** 重测一次改动了 17/48 条（P2R-20：完全一致 31/48，QWK 0.4088）。P2R-22 同一条件下重复三次，D1 一致 114–119/120，H1 一致 106–108/120。
- **没有人工校准：** 评审是 LLM，没有人工锚点，也没有人工 κ；若干轮次里生成器、参考答案和其中一个评审属于同一模型家族。

来源：`results/p2r19_results.json`、`results/p2r20_results.json`、`results/p2r21_results.json`、`results/p2r22_results.json`、`results/p2r33_results.json`；报告见 `docs/p2r19_report.md` … `p2r22_report.md`、`p2r33_report.md`。

## 研究怎么做

```mermaid
flowchart LR
    Q[问题 + 2 个必需证据单元] --> B[BASE: 稠密 MiniLM + BM25 的 RRF]
    B --> X[RERANK: BGE cross-encoder]
    B --> F[FUSE: BASE + RERANK 的 RRF]
    X --> F
    B --> M[覆盖指标 @5 / @100]
    X --> M
    F --> M
    M --> G[生成器: DeepSeek v4 flash]
    G --> J[LLM 评审: 0 / 1 / 2 量表]
    J --> T[对比覆盖与 2 分]
```

1. 文档与题库。 六个冻结题库（每个 8–24 道题；答案层 2×2 用的是其中三个库的 42 道题）。每道题带两个必需的证据单元，分别来自两篇文档。报告区间之外还有一些更早的探索性快照（例如 55、330、480 篇文档）；经过审计的六库组合用的是 255 篇和 150 篇快照。
2. 证据单元。 一个单元是一个锚点（必需引文或金标关键词）加上一个只允许单篇文档的集合。匹配使用 v3 归一化器：NFKC → casefold → 去掉全部 Unicode 空白。定义在 `definitions_spec.md`、`definitions_v3.py`、`metric_registry.md`。
3. 检索方案（候选深度 B = 100）。 稠密候选来自 `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`（最大序列长度 256，余弦取 top-100）；BM25 对“标题 + 正文”做 jieba 分词（k1 = 1.5，b = 0.75，取 top-100）。
   - **BASE** = 稠密与 BM25 两个 top-100 列表的倒数排名融合（RRF，k = 60）。
   - **RERANK** = 用 `BAAI/bge-reranker-base` cross-encoder（最大长度 512）给 BASE 候选打分并重排。
   - **FUSE** = 对 BASE 排序与 RERANK 排序再做一次 RRF（k = 60）。
   冻结的六库表格报告的就是这三种方案；仅稠密和仅 BM25 的列表只是中间输入。
   - **代际说明。** `definitions_spec.md` §2 的 `dense_B` 用 BGE-small-zh-v1.5，属早期 `rag_expanded_bge_v2.db` 一线；本报告轮次（P2R）改用 `paraphrase-multilingual-MiniLM-L12-v2`（最大序列长度 256），在检索时对 chunk 文本现场重编码（`scripts/eval_p2r28_retrieval.py:24-28`；查询–片段相似度计算见 `:57`）。构建脚本存进语料 SQLite 的 BGE embedding 不用于这些轮次。
4. 指标。 `all_required_units@k`：两个必需单元都出现在 top-k 片段里。`any_unit@k`：至少出现一个。`doc_represented@k`：两篇金标文档都出现在 top-k 里（任意片段）。`candidate_all@B`：两个单元都在深度 B 的候选池里。
5. 答案层。 答案由 DeepSeek v4 flash 生成，用一份量表打分（`score` 取值 0/1/2，另有 both_sides、difference_correct、hallucinated_or_unsupported、refusal_or_empty、missing_key_points、reason 六个字段）；评审回复共 8 个 JSON 键（含 `jid`）。`score 2` 表示评审在量表下判定答案合格——它不是答案准确率或事实正确性。评审模型包括 Hy4.1 flash（H 系列）、DeepSeek v4 flash（D 系列，与生成器同族），以及一个本地 Qwen2.5-3B-Instruct 单数字探针（P2R-33）。
6. 轮次。 结果以 P2R-2 … P2R-38 编号（另有一次 pilot 和若干 pre-P2R 产物）；仓库没有给出 P2R 这个缩写的全称。被中止的运行和协议失败保留为记录（P2R-17、17B、18、23、23B、35、36）；P2R-38 是结项审计，把 96 个汇总字段与源文件重新核对（0 处不一致——这是转写一致性检查，不是复现）。

## 仓库导览

文件按类型分目录，关键定义留在根目录。

| 路径 | 放了什么 | 适合谁先看 |
|---|---|---|
| `definitions_spec.md`、`definitions_v3.py`、`metric_registry.md` | 操作定义、v3 归一化器、指标注册表 | 想看精确公式的人 |
| `results/`（顶层 715 个条目 = 709 个文件 + 6 个子目录；共 762 个文件） | 冻结的 JSON/JSONL 结果、各轮 manifest/preflight/self-check；`p2r32_results.json` 存 228 行与 126 行的表；`p2r38_claims_audit.json` 把 96 个汇总数字链到源字段 | 想从源文件复算上面数字的人 |
| `docs/`（1,392 个文件，多为 Markdown） | 各轮报告、预注册、停止报告、审计、顾问提问/答复，以及冻结的主张台账 `claims_ledger_v3_1.md` 和结项报告 `p2r38_closure_report.md`。21 个外部提示/回复日志（`docs/ext_answerability_*` 与三份 sealed-b 作者日志）在 Release 附件 `rag-eval-ext-logs.zip` 中 | 想看叙述、边界和被撤回内容的人 |
| `scripts/`（449 个文件） | 提示词构造、校验器、检索/重排评测脚本、judge 运行器、manifest/preflight/self-check 脚本 | 想看某一轮怎么跑出来的人 |
| `prompts/`（560 个文件、62 个目录） | 各轮的 author、audit、judge、翻译提示词集 | 想看原始提示词的人 |
| `verify.py`、`MANIFEST.json` | 只用标准库的包完整性检查、逐文件 SHA-256 清单 | 想一条命令做自检的人 |

推荐阅读顺序：`definitions_spec.md` → `docs/p2r32_report.md` → `docs/p2r38_closure_report.md` → `docs/claims_ledger_v3_1.md`。

## 快速开始

包检查只靠本仓库就能跑（Python 3.10+，只用标准库；CI 用 3.12）：

```bash
python -X utf8 verify.py
```

预期输出（实测）：

```json
{
  "ok": true,
  "package": "rag",
  "files": 3177,
  "bytes": 83887015,
  "errors": [],
  "error_count": 0
}
```

它检查什么：逐文件对照 `MANIFEST.json`（SHA-256）、禁止的路径片段与文件类型、凭据与 PII 文本模式。它不做什么：不重算检索指标，也不重算 judge 分数。检查通过只表示这个包完整，不表示这项研究被独立复现过。2027-01-01 审计机实测 3,177 个文件约 26 秒（耗时随机器变化）。辅助脚本 `scripts/check_overview_svg.py` 从冻结结果重算概览图数字，并在 CI 中运行。

想直接从冻结的源文件复算第一张表：

```bash
python -X utf8 -c "import json; d=json.load(open('results/p2r32_results.json', encoding='utf-8')); imp=d['retrieval']; print({r: sum(v['implications'][r][0] for v in imp.values()) for r in ['all5_implies_docrep','all5_implies_cand_all','any0_implies_all0']})"
# {'all5_implies_docrep': 80, 'all5_implies_cand_all': 80, 'any0_implies_all0': 27}
```

## 你能复现什么、不能复现什么

| 可以 | 不可以 |
|---|---|
| 阅读精确的定义与指标注册表 | 只靠这个仓库重跑检索、重排、生成或 judge |
| 从 `results/p2r32_results.json` 复算 228 行和 126 行的表 | 重建语料：SQLite/embedding 库（22 个文件，约 407 MB）已排除 |
| 阅读每一条停止记录和主张台账 | 加载模型权重（约 1.7 GB）或调用 judge API——已排除 |
| 运行 `verify.py` 确认包完整性 | 把 `verify.py` 通过当作科学结论的复现 |

语料需要按原始 arXiv 来源的条款自行重建。构建脚本已随仓放在 `scripts/`：`scripts/build_arxiv_public_corpus.py` 读取随仓发布的原始摘要 `results/arxiv_public_corpus_raw.json`（运行时把它放在当前目录并命名为 `arxiv_public_corpus_raw.json`），按 500 字符 / 100 重叠 / 最少 10 字符切块（跳过纯标题块）并编码写入 SQLite 库；更早的语料由 `scripts/build_corpus.py`、`scripts/build_chunkmatched.py`、`scripts/build_p2_fresh_corpus.py` 构建（部分需要本地源码检出中的文件）。这些脚本都需要自行提供 sentence-transformers 权重（约 1.7 GB，未随仓），建议用 GPU；被排除的 22 个数据库合计约 407 MB。

## 范围与局限

- **仅探索性。** 各轮是连续的，库很小且不独立，后面的选择受过前面结果影响。结果是描述性计数；主张台账记录状态为 `frozen_no_confirmatory`，结项报告记录 `confirmatory_supported = 0`。
- **不是 benchmark，不是排行榜，也不是经过验证的 RAG 方法。** 那三条结构关系属于实现检查。
- **三个不同的量。** 单元覆盖（`all_required_units@k`）、文档出现（`doc_represented@k`）、评审定义的合格（`score 2`）应分开报告。
- **评审没有人工校准。** 没有人工锚点，没有人工 κ；盲化只针对方案标签。
- **仅正文索引（body-only indexing）是候选修复，不是已确立的修复。** 它在不同库之间让 `all@5` 有升有降。
- **停止的运行也是记录的一部分。** P2R-35 与 P2R-36 没有产出结果，保留为停止记录。

## 术语表

| 术语 | 含义 |
|---|---|
| BASE / RERANK / FUSE | 三种被报告出来的检索方案：RRF(稠密, BM25)；对 BASE 候选做 cross-encoder 重排；RRF(BASE, RERANK) |
| RRF | 倒数排名融合：`score(c) = Σ 1 / (60 + rank(c))`，对要融合的多个排名求和 |
| QWK | 二次加权 kappa，两个评审之间的一致性描述统计（没有人工锚点） |
| `all_required_units@k` | 两个必需证据单元都被 top-k 片段覆盖 |
| `any_unit@5` | 至少有一个必需单元在 top 5 |
| `doc_represented@5` | 两篇金标文档都出现在 top 5（任意片段） |
| `candidate_all@100` | 两个必需单元都在深度 100 候选池内 |
| 纯标题片段（title-only chunk） | 归一化文本等于归一化文档标题的片段 |
| `score 2` | LLM 评审量表里“在量表下合格”的标签，不是准确率 |
| H1 / D1 | 答案层使用的评审设置（Hy4.1 flash / DeepSeek v4 flash）；标签照冻结结果文件原样记录 |
| `ORACLE2` | 人工构造、含两个必需单元可接受片段的上下文（2 个片段；不是等预算上界） |
| P2R | 轮次编号前缀（P2R-2 … P2R-38）；仓库未展开缩写 |
| BM25 | 词面关键词排序（按词项匹配）；BASE 融合的两个排名之一 |
| Cross-encoder（交叉编码器） | 把查询–片段作为一个对联合打分并重排候选的模型（RERANK 方案）；比双塔编码慢 |
| 稠密双塔编码器（dense bi-encoder） | 分别把查询和片段编码成向量、按相似度检索（BASE 的稠密一侧） |
| MiniLM | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`，报告轮次 P2R 检索脚本在查询时使用的稠密编码器（最大序列长度 256），也是 `scripts/build_corpus.py` 的默认模型；权重与嵌入库不随仓 |

## 常见问题

<details>
<summary><b>这是一个 RAG benchmark 或排行榜吗？</b></summary>

不是。这是一项探索性测量研究。题库很小（8–24 题）且是连续的，没有确认性结果，仓库也不给检索器排名。
</details>

<details>
<summary><b>80/0、80/0、27/0 既然是恒等式，为什么还当结果列出来？</b></summary>

它们是实现检查。论文把它们写出来，正是为了把“由定义直接得到的东西”和“经验观察”分开。
</details>

<details>
<summary><b>“score 2”是什么意思？</b></summary>

LLM 评审量表（score 0/1/2 加六个字段）给出的标签，表示答案在给定量表下合格。它不是答案准确率，而且 judge 没有人工校准。
</details>

<details>
<summary><b>什么是纯标题片段（title-only chunk），为什么重要？</b></summary>

归一化文本等于文档标题的片段。它会让 `doc_represented@5` 判定“文档出现了”，却没有携带任何正文证据；在 255 篇文档的快照里，255 篇中有 253 篇存在这种片段。BASE 2/76、RERANK 5/76、FUSE 3/76 行是仅靠纯标题片段满足的。
</details>

<details>
<summary><b>我能重跑检索或 judge 吗？</b></summary>

只靠本仓库不行。语料（22 个库，约 407 MB）、模型权重（约 1.7 GB）、截图、日志、judge API 凭据都已排除。开箱即用的只有 `verify.py`。
</details>

<details>
<summary><b>为什么 judge 的数字每次跑都不一样？</b></summary>

同一 prompt 重测在 P2R-20 改了 17/48 条；P2R-22 三次重复中 H1 改了 12–14/120、D1 改了 1–6/120。评审模型家族、是否看见上下文、量表措辞也都会让分数移动（见「关键发现」第 4 节）。
</details>

<details>
<summary><b>答案层 2×2 里有多少道题？</b></summary>

42 道题（24 + 8 + 10）× 3 种方案 = 126 行。这 42 道题不是 42 个独立事实；文档和事实在库之间被复用。
</details>

<details>
<summary><b>`verify.py` 通过能证明什么？</b></summary>

只能证明文件与 `MANIFEST.json` 一致、没有禁止的文件类型或路径、没有命中凭据/PII 模式。它不重算检索指标，也不重算 judge 分数。
</details>

## 引用

```bibtex
@software{lin_rag_evaluation_2026,
  author  = {Lin, Jiadong},
  title   = {RAG Evaluation Release: Retrieval Coverage Is Not Answer Correctness},
  year    = {2026},
  version = {0.2.5},
  url     = {https://github.com/ON9z/rag-evaluation-release},
  note    = {Exploratory research release; confirmatory_supported = 0}
}
```

论文标题为 *Retrieval Coverage Is Not Answer Correctness: Counterexamples from a Small RAG Evaluation*（作者 Jiadong Lin，林嘉栋）。arXiv 投稿待定（需要 endorser），目前没有 arXiv 编号。机器可读的引用元数据在 `CITATION.cff`。

## 许可

代码采用 MIT License（`LICENSE`）；文档采用 CC BY 4.0（`LICENSE-CC-BY-4.0`）。适用范围、排除项与免责声明见 `LICENSING.md`。GitHub 会把根目录 `LICENSE` 识别为 MIT。

## 相关发布

这四个仓库是同一个研究计划的独立发布；数字不能跨仓库合并。

| 仓库 | 是什么 | 方向 |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | 中国金融市场的纸面交易研究原型 + 28 条主张台账 | LLM 智能体与评测治理 |
| RAG 评测（本仓库） | 检索覆盖不等于答案正确：一次小型 RAG 评测 | LLM 评测与测量 |
| [Factor Falsification](https://github.com/ON9z/factor-falsification-release) | 42 个预设 A 股因子单元的十道闸门验证：0 个存活 | 因子研究 |
| [PandaAI Mining](https://github.com/ON9z/pandaai-mining-release) | PandaAI 因子挖掘探索：五因子池，不声称 alpha | 因子研究 |

`-release` 后缀表示本研究计划的脱敏、带版本的公开发布。Factor Falsification 的更早快照（2026-09-05）已归档于[遗留快照仓库](https://github.com/ON9z/factor-falsification-legacy)，已被 `-release` 仓库取代。同一作者的其他工作：[agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) —— 长程 AI Agent 协作的失效模式与工程准则（活跃维护）。
