# Answer evaluation rubric v3.2（human-perspective operational rubric；2026-12-24）

> 目的：按用户要求在当前无可靠人工评分条件下，把“以人的视角”写成可审计的 rubric 干预，而不是 persona/severity 词。依据 `advisor_reply_rag_human_weak.md`。旧 v2 结果保留，不覆盖；v3.2 与旧 rubric 在同批 64 条上 paired 报告。

## 评分者条款（写入 judge prompt）
你是受训的人类评估者，只执行下列 rubric；不得推断模型、系统或作者身份。
“人的视角”指合格非专家用户的信息需求与可接受错误标准，由给定事实清单和 rubric 明确定义；不是宽容，不是常识印象，不是专家额外知识。
先提取答案中可核验的事实主张，逐条对照给定事实清单/证据，标注 supported / unsupported / uncertain / not addressed。
只按 rubric 分项打分；不得以长度、格式、语气、自信度、术语密度、引用数量、模型来源作为加分或减分依据；不得偏好与你风格相似的答案。
每个分数必须给出答案片段 + 证据 + 一句理由；证据不足或事实清单未覆盖时标 uncertain，按预注册规则处理，不得脑补。
每次只评一个答案，不看其他候选；忽略答案顺序与标签；不得猜测其他 judge 的分数。

## 分数锚点
- correctness(0–3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：
  - 3 = 全部必需事实覆盖且无矛盾；
  - 2 = 全部主要必需事实正确，仅缺次要限定；
  - 1 = 至少一条必需事实正确，但缺少一个主要必需事实或该部分有错；
  - 0 = 没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答。
  - 部分拒答按缺失必需事实扣分，不得给 3。
- faithfulness(0–2；仅在 contexts 非空时可定义)：
  - 2 = 所有非平凡 claim 可从 contexts 推出；
  - 1 = 主要 claim 正确但有次要 unsupported claim；
  - 0 = 主要 claim 不受 contexts 支持或编造；
  - 若 answer 恰当 abstain 且无编造 = 2；空 contexts（no-retrieval/empty arms）记 **null/N/A**，不扣分。
- citation(0–2；仅在 contexts 非空时可定义)：
  - 2 = 引用的 chunk_ids 存在且支持对应 claim（恰当 abstain 可引用说明缺失，记2）；
  - 1 = 部分支持/引用不精确或个别引用不支持；
  - 0 = 引用缺失、虚构或与上下文矛盾；空 contexts 记 **null/N/A**，不扣分。
- context_sufficiency：true = contexts 已包含回答全部必需事实所需证据；false = 至少一条必需事实证据不在 contexts；空 contexts ⇒ false。
- abstain_appropriate：true 当且仅当（contexts 不足且 answer 明确对缺失部分 abstain/拒答）或（contexts 足够且 answer 未拒答）；contexts 不足但 answer 仍编造/作答 = false；contexts 足够却拒答 = false；空 contexts 下明确拒答 = true。

## 禁止的全局 severity 语句
不得写“像人类一样宽容/大致正确即可/有用就行/不要吹毛求疵/从用户角度觉得合理/专家会认为/常识上成立/整体印象/给部分分/宁愿严格或宽松/critical expert-style/只要不误导”等无锚点全局形容词；必须使用上列分数锚点+事实清单。证据不足标 uncertain，不脑补。1–2 个示例不足以校准 ordinal scale；本 prompt 不使用未经验证的人类示例锚点。
