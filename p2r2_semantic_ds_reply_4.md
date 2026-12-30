# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的多文档问答审稿人。下面每条给出一个生成的 query、参考答案 answer_ref、两段源文本 text1/text2、以及该 query 对应的 quote1/quote2。请**只看所给文本**，逐条做严格审计，并先尝试单文本作答再做判断：
> 1) natural：query 是否自然、自包含、没有 pid/文本1/文本2/A/B/材料/摘要/原文等标签污染？
> 2) one_question：query 是否真正是单一自然问句（只有一个疑问焦点，恰好一个问号且在句末）？
> 3) mechanical_parallel：query 是否只是两个独立子问/独立摘要拼接，或“文本1背景+文本2主问”的伪连接（即使只有一个问号）？
> 4) text1_only_can_answer：只给 query 与 text1（不给 text2），一位只读 text1 的答题者能否完整回答**核心问题**？若能，填 true；若不能，填 false。请先在心中尝试用 text1 作答再判。
> 5) text2_only_can_answer：只给 query 与 text2（不给 text1），能否完整回答核心问题？
> 6) other_text_role：另一篇（非主答文本）在问句中扮演什么角色？枚举：required_fact / background / premise / definition / motivation / redundant / none。只有 required_fact 才可能 both_required=true。
> 7) both_required：必须由消融推出 true 仅当 text1_only_can_answer=false 且 text2_only_can_answer=false，且 answer_ref 确实同时使用两篇承重事实（删去任一篇事实核心答案不完整）；若一篇只是背景/前提/复述或答案删去仍完整，必须 false。
> 8) leakage：query 是否包含 quote1/quote2 的逐字片段、**中文翻译**、近义改写、压缩版、结果数字（分数/百分比/倍数/准确率/F1/耗时等），或直接把答案/结论先说在问题里？**只要语义上把 quote 翻成中文或换词复述，就判 true**；请给出 leakage_type：none|verbatim|translation|paraphrase|compression|numeric|answer_leak，以及 evidence 指向子句。
> 只输出一个 ```json 代码块，数组对象：{"pid":"PP01","natural":true,"one_question":true,"mechanical_parallel":false,"text1_only_can_answer":false,"text2_only_can_answer":false,"other_text_role":"required_fact","both_required":true,"leakage":false,"leakage_type":"none","leakage_evidence":"","reason":"<=80字"}。不要输出其他内容。
> 
> 待审条目：
> [
>  {
>   "pid": "PP12",
>   "query": "链式推理中单个标记所承担的推理功能会如何影响长链推理压缩对信息保留单位的选择？",
>   "answer_ref": "对链式推理标记作用的研究表明，仅保留存放中间结果的标记即可取得相近表现，说明关键中间信息可由少数标记承担；而长链压缩发现标记级做法会损失反思等局部推理信号或造成不连贯，因此采用块内压缩与块间搜索来兼顾局部信息与连贯性。",
>   "quote1": "we find that preserving only tokens that store intermediate results would achieve comparable performance",
>   "quote2": "either sacrifice essential local reasoning signals like reflection or yield incoherent outputs",
>   "text1": "Chain-of-Thought Tokens are Computer Program Variables\n\nChain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve complex reasoning tasks. However, the inner mechanism of CoT still remains largely unclear. In this paper, we empirically study the role of CoT tokens in LLMs on two compositional tasks: multi-digit multiplication and dynamic programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in computer programs but with potential drawbacks like unintended shortcuts and computational complexity limits between tokens. The code and data are available at this https URL.",
>   "text2": "R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search\n\nChain-of-Thought (CoT) reasoning enhances large language models (LLMs) by enabling step-by-step problem-solving, yet its extension to Long-CoT introduces substantial computational overhead due to increased token length. Existing compression approaches -- instance-level and token-level -- either sacrifice essential local reasoning signals like reflection or yield incoherent outputs. To address these limitations, we propose R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence. Our method segments Long-CoT into manageable chunks, applies LLM-driven inner-chunk compression, and employs an inter-chunk search mechanism to select the short and coherent sequence. Experiments on Qwen2.5-Instruct models across MATH500, AIME24, and GPQA-Diamond demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL"
>  },
>  {
>   "pid": "PP11",
>   "query": "多语神经机器翻译解决新语言接入和其他语言零样本翻译问题所用的核心机制有何不同？",
>   "answer_ref": "新语言接入把任务视为模仿学习，借助专家模型生成伪平行语料并模仿数据分布和翻译行为以减轻遗忘；其他语言零样本翻译则从表征转移切入，使用语言特定的低秩嵌入和对比学习提升转移。",
>   "quote1": "We propose a novel approach Imit-MNMT which treats this task as an imitation learning problem",
>   "quote2": "the encoder transfers the source language to the representational subspace of the target language",
>   "text1": "Extending Multilingual Machine Translation through Imitation Learning\n\nDespite the growing variety of languages supported by existing multilingual neural machine translation (MNMT) models, most of the world's languages are still being left behind. We aim to extend large-scale MNMT models to incorporate a new language, enabling translations between this new language and all previously supported languages, even in the challenging scenario where only a parallel corpus between the new language and English is available. Previous methods, such as continued training on parallel data including the new language, often suffer from catastrophic forgetting, which degrades performance on other languages. We propose a novel approach Imit-MNMT which treats this task as an imitation learning problem, a technique widely used in computer vision but less explored in natural language processing. Specifically, we leverage an expert model to generate pseudo-parallel corpora between the new language and the existing languages. We then introduce a data distribution imitation strategy using language-specific weighting, alongside a translation behavior imitation mechanism. Extensive experiments show that our approach significantly improves translation performance between the new and existing languages while mitigating catastrophic forgetting.",
>   "text2": "Languages Transferred Within the Encoder: On Representation Transfer in Zero-Shot Multilingual Translation\n\nUnderstanding representation transfer in multilingual neural machine translation (MNMT) can reveal the reason for the zero-shot translation deficiency. In this work, we systematically analyze the representational issue of MNMT models. We first introduce the identity pair, translating a sentence to itself, to address the lack of the base measure in multilingual investigations, as the identity pair can reflect the representation of a language within the model. Then, we demonstrate that the encoder transfers the source language to the representational subspace of the target language instead of the language-agnostic state. Thus, the zero-shot translation deficiency arises because the representation of a translation is entangled with other languages and not transferred to the target language effectively. Based on our findings, we propose two methods: 1) low-rank language-specific embedding at the encoder, and 2) language-specific contrastive learning of the representation at the decoder. The experimental results on Europarl-15, TED-19, and OPUS-100 datasets show that our methods substantially enhance the performance of zero-shot translations without sacrifices in supervised directions by improving language transfer capacity, thereby providing practical evidence to support our conclusions. Codes are available at this https URL."
>  },
>  {
>   "pid": "PP14",
>   "query": "强化学习在个性化对话与临床问诊中改进多轮交互策略的机制有何不同？",
>   "answer_ref": "个性化对话将基于用户模型的内在奖励用于促使代理主动推断用户特质并提升用户模型精度；临床问诊则由医生代理在多轮医患互动中依据咨询评估器奖励持续优化提问策略。两者一个侧重推断个体特质，一个侧重动态采集临床信息。",
>   "quote1": "actively infer user traits by optimizing conversations to improve its user model's accuracy",
>   "quote2": "continuously optimizes its questioning strategy within the RL framework through multi-turn interactions",
>   "text1": "Enhancing Personalized Multi-Turn Dialogue with Curiosity Reward\n\nEffective conversational agents like large language models (LLMs) must personalize their interactions to adapt to user preferences, personalities, and attributes across diverse domains like education and healthcare. Current methods like Reinforcement Learning from Human Feedback (RLHF), often prioritize helpfulness and safety but fall short in fostering truly empathetic, adaptive, and personalized dialogues. Existing personalization approaches typically rely on extensive user history, limiting their effectiveness for new or context-limited users. To address these limitations, we propose leveraging a user model to incorporate a curiosity-based intrinsic reward into multi-turn RLHF. This novel reward mechanism encourages the LLM agent to actively infer user traits by optimizing conversations to improve its user model's accuracy. Consequently, the agent delivers more personalized interactions by learning more about the user. We demonstrate our method's effectiveness in two distinct domains: significantly improving personalization performance in a conversational recommendation task, and personalizing conversations for different learning styles in an educational setting. We show improved generalization capabilities compared to traditional multi-turn RLHF, all while maintaining conversation quality. Our method offers a promising solution for creating more personalized, adaptive, and engaging conversational agents.",
>   "text2": "DoctorAgent-RL: A Multi-Agent Collaborative Reinforcement Learning System for Multi-Turn Clinical Dialogue\n\nLarge language models (LLMs) have demonstrated excellent capabilities in the field of biomedical question answering, but their application in real-world clinical consultations still faces core challenges. Existing systems rely on a one-way information transmission mode where patients must fully describe their symptoms in a single round, leading to nonspecific diagnostic recommendations when complaints are vague. Traditional multi-turn dialogue methods based on supervised learning are constrained by static data-driven paradigms, lacking generalizability and struggling to intelligently extract key clinical information. To address these limitations, we propose DoctorAgent-RL, a reinforcement learning (RL)-based multi-agent collaborative framework that models medical consultations as a dynamic decision-making process under uncertainty. The doctor agent continuously optimizes its questioning strategy within the RL framework through multi-turn interactions with the patient agent, dynamically adjusting its information-gathering path based on comprehensive rewards from the Consultation Evaluator. This RL fine-tuning mechanism enables LLMs to autonomously develop interaction strategies aligned with clinical reasoning logic, rather than superficially imitating patterns in existing dialogue data. Notably, we constructed MTMedDialog, the first English multi-turn medical consultation dataset capable of simulating patient interactions. Experiments demonstrate that DoctorAgent-RL outperforms existing models in both multi-turn reasoning capability and final diagnostic performance, demonstrating practical value in assisting clinical consultations. this https URL"
>  },
>  {
>   "pid": "PP04",
>   "query": "XIFBench与LexInstructEval在细粒度指令约束的建模和判定机制上有何差异？",
>   "answer_ref": "XIFBench围绕多语言指令设置内容、风格、情境、格式和数值等附加约束，并用英语需求作为跨语言语义锚点，辅以文化可及性标注和约束级翻译校验来实现一致判定；LexInstructEval则以形式化规则语法把复杂词汇指令还原为“过程—关系—值”三元组，并通过透明的程序化引擎自动核验，从而系统生成和客观检查细粒度组合约束。二者分别侧重量化跨语言约束条件与形式化验证词汇组合。",
>   "quote1": "requirement-based evaluation using English requirements as semantic anchors across languages",
>   "quote2": "a formal, rule-based grammar that deconstructs complex instructions into a canonical <Procedure, Relation, Value> triplet",
>   "text1": "XIFBench: Evaluating Large Language Models on Multilingual Instruction Following\n\nLarge Language Models (LLMs) have demonstrated remarkable instruction-following capabilities across various applications. However, their performance in multilingual settings lacks systematic investigation, with existing evaluations lacking fine-grained constraint analysis across diverse linguistic contexts. We introduce XIFBench, a comprehensive constraint-based benchmark for evaluating multilingual instruction-following abilities of LLMs, comprising 558 instructions with 0-5 additional constraints across five categories (Content, Style, Situation, Format, and Numerical) in six languages spanning different resource levels. To support reliable and consistent cross-lingual evaluation, we implement three methodological innovations: cultural accessibility annotation, constraint-level translation validation, and requirement-based evaluation using English requirements as semantic anchors across languages. Extensive experiments with various LLMs not only quantify performance disparities across resource levels but also provide detailed insights into how language resources, constraint categories, instruction complexity, and cultural specificity influence multilingual instruction-following. Our code and data are available at this https URL.",
>   "text2": "LexInstructEval: Lexical Instruction Following Evaluation for Large Language Models\n\nThe ability of Large Language Models (LLMs) to precisely follow complex and fine-grained lexical instructions is a cornerstone of their utility and controllability. However, evaluating this capability remains a significant challenge. Current methods either rely on subjective and costly human evaluation or on automated LLM-as-a-judge systems, which suffer from inherent biases and unreliability. Existing programmatic benchmarks, while objective, often lack the expressiveness to test intricate, compositional constraints at a granular level. To address these limitations, we introduce LexInstructEval, a new benchmark and evaluation framework for fine-grained lexical instruction following. Our framework is built upon a formal, rule-based grammar that deconstructs complex instructions into a canonical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline and facilitates objective verification via a transparent, programmatic engine. We release our dataset and open-source evaluation tools to facilitate further research into the controllability and reliability of LLMs."
>  }
> ]

---

## 顾问答复

```json
[
  {
    "pid": "PP12",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "以标记功能如何影响压缩单位构成单一因果问；两文分别提供关键前提与压缩结论，缺一不可，未复述引文。"
  },
  {
    "pid": "PP11",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "单一比较问；文本1仅述新语言接入，文本2仅述零样本表征转移，任一篇均不能独立回答差异，且未复述引文。"
  },
  {
    "pid": "PP14",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "单一比较问；两文分别给出个性化对话与临床问诊的强化学习机制，缺一不可；问句未泄露具体奖励或策略。"
  },
  {
    "pid": "PP04",
    "natural": true,
    "one_question": true,
    "mechanical_parallel": false,
    "text1_only_can_answer": false,
    "text2_only_can_answer": false,
    "other_text_role": "required_fact",
    "both_required": true,
    "leakage": false,
    "leakage_type": "none",
    "leakage_evidence": "",
    "reason": "单一比较问；文本1只述XIFBench的跨语言约束判定，文本2只述LexInstructEval的形式语法验证，均需对方才能比较。"
  }
]
```
