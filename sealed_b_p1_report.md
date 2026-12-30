# P1 新 item 预注册检索测试：C score merge vs RR vs baseline（2026-12-24，探索性）

> 状态：**探索性/条件性**。同 author 服务级（DeepSeek author family；非独立 author）；分解 Hy4.1 flash（用户指定 WorkBuddy 模型）；检索层 only（无 answer judge/human）；`confirmatory_supported=0` 不变。预注册 `sealed_b_p1_prereg.md`；资产 hash `sealed_b_p1_assets_hashes.json`（检索/分析前冻结；主分析未看 retrieval 结果前写定）。

## 1. 数据与冻结
- 源：`sealed_sources_b.json`（seed 20261226；140 fresh pairs，60 docs，doc cap7；排除旧 annotated acceptable/quotes/旧 heldout 源；未用于旧 query）。
- Author：DeepSeek API deepseek-v4-flash（同 multi39 author family，服务级非独立）；模板 `sealed_b_author_prompt_template.md` hash `0752b1...`；10批×14；验证后 **120/140 valid**（20 invalid 列于 `sealed_b_author_validation.json`：unusable/quote mismatch/label/len 等）；seed 20261224 固定选 120；`sealed_b_queries.jsonl` hash `a55236...`。
- Decomp：WorkBuddy **Hy4.1 flash**（8/8+重试标签核验；batch10 retry 成功）；`sealed_b_decomp_prompt_template.md` hash `65732e...`；120/120、missing0/invalid0；k 分布 **{1:18, 2:102}**；子查询 222。
- 检索：同一 `rag_expanded_bge_v2.db`；BGE-small-zh-v1.5 + instruction；BM25(jieba,k1=1.5,b=0.75)；RRF k=60；BGE-reranker-base；GPU cuda（四臂同一脚本/设备；`run_eval.py` 新增 RAG_DEVICE 环境变量，历史默认 CPU 不变）；B=50→top5。A0 baseline `results_sealed_b_baseline.json`；子查询 `results_sealed_b_subq.json`。
- 臂：A0 baseline；A2 decomp+RR（冻结规则，k=1 fallback baseline）；A3 decomp+score_minmax_forced_top1（对子查询 top5 重算同 BGE reranker 核序：**1020 pairs，0 order mismatch**；按预注册 z 归一+forced top1 贪心）；未跑 A1 B=100/rewrite（按顾问半工作量，P1 范围）。
- 语义审计：固定 seed 抽 24 条（`sealed_b_semantic_audit_sample.json`）用 Hy4.1 flash（非 author family）审 both-required/自然/泄漏；因 UI 超时仅获得 **15/24** 审计（missing 9 列于 `sealed_b_semantic_audit_results.json`）：natural 15/15、leakage 0/15、**both_required true 14/15、false 1（B029：两方面均在 text2，text1 仅背景）**；未按审计剔除/调参（pre-registered N 固定），保留为 limitation。

## 2. 结果（n=120；v3 canonical `all_required_units@5;B=50`）
| arm | all@5 | unit recall micro/macro | distinct_acceptable | doc_represented |
|---|---:|---:|---:|---:|
| A0 baseline | 85/120 = **70.83%** | 84.58% | 70.83% | 78.33% |
| A2 decomp+RR | 100/120 = **83.33%** | 90.83% | 83.33% | 88.33% |
| **A3 decomp+C score_minmax** | 103/120 = **85.83%** | 92.08% | 85.83% | 89.17% |
| union top50 oracle（诊断） | 90.83% | — | — | — |
| union top5 oracle（诊断） | **85.83%** | — | — | — |

- A3 达到本集 **union top5 oracle 85.83%**（merge loss 0）；A2 83.33%（merge loss 3/120? 2.5pp）；A0 70.83%。

## 3. 预注册对比
| 对比 | diff pp | b/c | exact McNemar（描述性） | query bootstrap CI（未聚类，仅展示） | pigeonhole doc-cluster CI（敏感性） | node single-weight CI | LODO 范围 |
|---|---:|---|---:|---|---|---|---|
| **A3 vs A2（唯一 primary）** | **+2.50** | **3/0** | 0.2500 | [0.00, 5.83] | **[0.00, 8.33]** | [0.00, 8.33] | 1.75–2.65pp（不变号） |
| A3 vs A0（secondary） | +15.00 | 19/1 | 4.0e-5（描述性） | [8.33, 22.50] | **[4.90, 27.91]** | [5.04, 26.79] | 13.16–15.93pp |
| A2 vs A0（secondary） | +12.50 | 17/2 | 0.000729（描述性） | [5.83, 19.17] | **[3.01, 24.55]** | [3.12, 23.21] | 11.30–14.04pp |

- 数据依赖：55 unique docs、43 docs 复用（max reuse **7**）、12 单用；query/dyadic 共享 doc 强，主推断只用 doc-cluster 敏感性；exact McNemar 仅 `descriptive_unclustered`；不称显著/趋势/确认。
- **Primary 结论**：A3 相对 A2 方向为正（+2.5pp，3/0，LODO 不变号），但 exact p=.25、doc-cluster CI 含 0、独立不一致簇 3<10 → **不能称显著/趋势/确认**；只可写“探索性方向为正、不确定”。A3 在该集达到 union top5 oracle 上限，说明 A2→A3 差额全来自 merge 规则（同子查询/预算），但 C 规则在 multi39 是 post-hoc 定义，仍需独立复验。
- Secondary：A3/A2 vs A0 差额大且 doc-cluster CI 不含 0，但这是“多查询分解+merge vs 单 query baseline”复合对比（A2/A3 k=1 18 条 fallback baseline；k=2 102 条多查），不能归因为 C 单独效应或纯检索增益；p 仅描述。
- 语义审计限制：15/24 中 1 条 both_required false（B029）；full sample 未完成；未做剔除，可能略微高估/改变多证据定义；不能称 human-certified multi-evidence benchmark。
- 作者/模型限制：DeepSeek author 同旧 family 服务级；Hy4.1 flash 分解非独立验证；无 human κ；无 answer accuracy；不外推跨 corpus/生产/人类。

## 4. 产物
- 预注册/哈希：`sealed_b_p1_prereg.md`、`sealed_b_p1_assets_hashes.json`、`sealed_b_author_prompt_manifest.json`、`sealed_b_decomp_prompt_manifest.json`
- 数据：`sealed_b_queries.jsonl`、`sealed_b_subq_queries.jsonl`、`sealed_b_decomp_validation.json`、`sealed_b_author_validation.json`
- 结果：`results_sealed_b_baseline.json`、`results_sealed_b_subq.json`、`eval_sealed_b_p1.py`、`sealed_b_p1_results.json`
- 审计：`sealed_b_semantic_audit_results.json`（15/24）
- 脚本：`build_sealed_b_author_prompts.py`、`parse_sealed_b_author.py`、`build_sealed_b_decomp_prompts.py`、`parse_sealed_b_decomp.py`、`build_sealed_b_semantic_audit.py`
