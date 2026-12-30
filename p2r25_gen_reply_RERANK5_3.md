# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"P2R24C003","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "P2R24C014",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "ref": [
>    "XShare: Collaborative in-Batch Expert Sharing for Faster MoE Inference\nMixture-of-Experts (MoE) architectures are increasingly used to efficiently scale large language models. However, in production inference, request batching and speculative decoding significantly amplify expert activation, eroding these efficiency benefits. We address this issue by modeling batch-aware expert selection as a modular optimization problem and designing efficient greedy algorithms for different deployment settings. The proposed method, namely XShare, requires no retraining and dynami",
>    "EMO: Frustratingly Easy Progressive Training of Extendable MoE\nin part because current MoE training allocates too many experts from the beginning, even though early-stage data may not fully utilize such capacity. Motivated by this, we propose EMO, a simple progressive training framework that treats MoE capacity as expandable memory and grows the expert pool over the course of training. EMO explicitly models sparsity in scaling law to derive stage-wise compute-optimal token budgets for progressive expansion. Empirical results show that EMO matches the perfo",
>    "Automatic Expert Discovery in LLM Upcycling via Sparse Interpolated Mixture-of-Experts\nWe present Sparse Interpolated Mixture-of-Experts (SIMoE) instruction-tuning, an end-to-end algorithm designed to fine-tune a dense pre-trained Large Language Model (LLM) into a MoE-style model that possesses capabilities in multiple specialized domains. During instruction-tuning, SIMoE automatically identifies multiple specialized experts under a specified sparsity constraint, with each expert representing a structurally sparse subset of the seed LLM's parameters that correspond to domain-speci",
>    "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\na \"Coherence Barrier\"; when expert representations exhibit high mutual coherence, greedy routing strategies theoretically fail to recover the optimal expert subset. Importantly, we formally verify that imposing geometric orthogonality in the expert feature space is sufficient to narrow the divide between the NP-hard global optimum and polynomial-time greedy approximation. Our comparative analyses confirm orthogonality regularization as the optimal engineering relaxation for large-scale models.",
>    "AME-TS: Anchored Mixture-of-Experts for Time Series Forecasting\nTime series forecasting models are increasingly scaled through large Transformer backbones, yet most existing approaches process all series through a shared dense computation path despite substantial heterogeneity in temporal structure. Mixture-of-Experts (MoE) offers a natural alternative by enabling conditional computation, but standard MoE routing leaves expert specialization weakly identified and often unstable during downstream adaptation. We propose AME-TS, a structure-guided sparse time s"
>   ]
>  }
> ]

---

## 顾问答复

[{"pid":"P2R24C014","answer":"我无法确认 SymphonySMoE 的专家社交图在 MoE 专家关系建模上的侧重点；可确认的是，专家特征空间正交正则化侧重于通过几何正交性缓解专家表示高互相关导致的“Coherence Barrier”，缩小 NP-hard 全局最优与多项式时间贪心近似之间的差距。因此无法完整比较两者的关键差异。"}]
