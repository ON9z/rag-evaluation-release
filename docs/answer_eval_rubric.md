# Answer eval rubric / gold answer design（P2 草案；尚未执行）

依据 `advisor_reply_rag_next.md`：在独立盲测与人类 κ 不可执行时，下一项低风险工作是先冻结 answer rubric/gold answer 设计；**没有固定 generator 时停在 rubric 设计，不得用 LLM 自动打分当 ground truth**。

## 1. 准入前必须先补的标签（当前缺失）

当前 `queries_annotated.jsonl` 只有 `gold_keywords`（keyword occurrence）与 `acceptable_chunks`（keyword-anchored），**没有**：
- 语义 gold answer / 必需事实列表；
- 必需的 evidence span（字符偏移 `(doc_id, start, end)` + role + supports_answer）;
- unanswerable / refusal 负查询；
- 多证据 query 的 `any` / `all` / `recall@k` 标注。

→ 在这些标签建立前，本 rubric 只能作为设计稿；`answer_correctness`、`faithfulness`、`citation`、`refusal` 均标 **not measured**。

## 2. 小规模样本设计

- 目标：20–30 条 query 子集；分层至少包含可答单证据、可答多证据（≥2 个必需事实/文档）、不可答（题面信息不足或语料无答案）。
- 来源：可从 `queries.jsonl` / `queries_new22.jsonl` / `queries_expanded22.jsonl` 选，但必须**先冻结 gold answer 与 evidence span，再看任何检索/生成输出**；冻结后写 hash。
- 当前缺口：现有 query 全部是作者看文档写的可答 query，且无 multi-evidence/unanswerable 标签；因此 **P2 目前不可启动评测，只能起草 rubric**。
- 禁止：用生成 query 的同一个 keyword 作为 gold answer/评分标准（循环）；用检索返回的 chunk 自动生成 gold answer（把系统输出当 ground truth）。

## 3. 冻结 rubric 草案（待人工评审）

### 3.1 答案正确性（answer correctness, 0–3）
- 3 = 全部必需事实正确、无矛盾；可接受同义表达/数字格式归一化。
- 2 = 主要事实正确，缺少次要限定或轻微不完整。
- 1 = 部分正确/包含明显错误但方向相关。
- 0 = 错误、答非所问、拒答可答问题。
- 多证据：必须按预注册的 `all`（全部必需事实）为主，单独报 `any`/`recall@k`（命中的必需事实数/总数），不得用关键字 chunk any-hit 替代。

### 3.2 引用正确性（citation correctness, 0–2）
- 2 = 引用 span 能定位且支持对应 claim（允许必要上下文）。
- 1 = 引用存在但只部分支持/span 不精确。
- 0 = 无引用、引用错误文档或引用不支持 claim。
- 引用需 span-level（doc_id + char offsets），不是只给文档名/关键词。

### 3.3 忠实性（faithfulness, 0–2）
- 2 = 每个非 trivial claim 都能从检索上下文推出；
- 1 = 有无法从上下文推出的次要 claim；
- 0 = 主要 claim 是 unsupported/幻觉（即使事实偶然正确也记 0）。

### 3.4 不可答/拒答（refusal）
- 仅对预注册 unanswerable 集评分：正确拒答=1；编造答案=0；对可答问题拒答单独记 false refusal。
- 没有 unanswerable 集时不报 abstention 准确率。

## 4. LLM judge 校准协议（未来）

- 先人工盲评 30–50 条（rubric 四档 + 多证据拆分），随机化样本顺序、隐藏方法/模型身份，避免位置/自我偏好。
- 报告 LLM judge 与人类盲评的一致率与 Cohen κ（至少 answer correctness / citation correctness 两项；目标 ≥0.8；不足则不得用 LLM judge 下结论）。
- LLM judge 固定模型版本、prompt、解码参数与重复次数；记录原始 p/一致率；不能把 LLM 标注叫 human κ 或 synthetic 当 ground truth。
- 若 score 与检索 `gold_doc_keyword_chunk_hit@5` 冲突，先查标签/证据 span，而不是用 generator 掩盖检索问题。

## 5. 当前状态

- [x] rubric 草案（本文件）
- [ ] gold answer + evidence span 人工标注（需人工；当前未做）
- [ ] 负查询/多证据子集（当前未做）
- [ ] generator 固定与回答生成（当前未做）
- [ ] LLM judge-human 校准（当前未做）

## 6. 2026-12-24 修订：上下文不足时的评分基准（来自 WorkBuddy judge 盲评暴露的歧义）

- `correctness` 一律以 `gold_answer` 的必需事实是否被覆盖为准，**不因上下文缺失而放宽**。
- 若 contexts 缺少回答必需的证据，而答案只答了可答子集并 abstain：correctness 必须按缺失必需事实扣分（不能给 3；M04 的情况必须重评为 ≤1 或单列“部分回答”）；`abstain_correct` 仅表示“contexts 是否不足以回答”，不等于 correctness。
- 仅当 contexts 的确包含全部必需证据且回答明确承认缺失并拒答时，才按 abstention rubric 单独处理（可答问题拒答应计 correctness 0）；不能把“contexts 不足所以答不了”当正确回答来抬高 correctness。
- 因此上述 WorkBuddy judge 中 J03（M04 retrieved）的 correctness=3 是 rubric 未写明造成的异常，不能直接当 accuracy 统计；重评时应以修订后的规则为准。

## 7. v3.1 增补：空上下文 / no-retrieval 臂评分规则（2026-12-24）
- 当某条 contexts 为空（no-retrieval / strict-empty 臂）时：`faithfulness` 与 `citation` 记 **N/A（null）**，不得因空引用或无上下文支持扣分；仍按 gold_answer 全量必需事实评 `correctness`（0–3）；`context_sufficiency` 记为 false；`abstain_appropriate` 仅在 answer 明确对缺失信息 abstain/拒答时为 true，否则 false。
- no-retrieval parametric 臂与 strict-empty 臂必须分开：前者允许模型凭自身知识回答，后者沿用 RAG prompt 仅 contexts=[]；N1−oracle 不是纯 context 消融，N2 才是严格 context 空对照；N1/N2 的 citation 机械 invalid 检查单列（必须为 0）。
- 所有 no-retrieval 诊断标 LLM-only exploratory；同 family judge 须注明 self-preference 风险；无 human κ 不报 answer accuracy。

## 8. v3.2 human-perspective operational rubric（2026-12-24 增补）
- 新文件 `answer_eval_rubric_v3_2.md`：按顾问 `advisor_reply_rag_human_weak.md`，把“以人的视角”写成可审计 rubric 干预（事实清单、supported/unsupported/uncertain/not addressed、分项锚点、低长度/语气/自信/来源偏置条款、禁止全局 severity 词），不是 persona 宽容/严格指令；旧 v2 rubric 保留，v3.2 paired 结果见 `gate_d_v3_2_report.md`；`confirmatory_supported=0` 不变。
