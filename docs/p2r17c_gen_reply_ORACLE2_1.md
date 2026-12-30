# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ01",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "ref": [
>    "DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models\namic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability through real-time hallucination detection and efficient error correction. DSVD integrates two key components: (1) parallel self-verification architecture for continuous quality assessment, (2) dynamic rollback mechanism for targeted error recovery. Extensive experiments across five benchmarks demonstrate DSVD's effectiveness, achieving significant improvement in truthfulness (Quesetion-Answering) an",
>    "HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering\nom one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-state information, allowing probabilistic, distributional, and semantic evidence to inform an answer-level risk score. It is trained with LLM-as-a-Judge labels as scalable weak supervision and evaluated with independent human and multi-judge assessments. Experiments on SQuAD, TriviaQA, and Natural Questions show that HaluNet improves answer-level risk ranking across in-domain and out-of-domain settin"
>   ]
>  },
>  {
>   "pid": "HQ02",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "ref": [
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nntly reduce token usage and sample passes while maintaining the original performance. Specifically, we propose two complementary methods that can be integrated into a unified EconRL pipeline for amplified benefits: (1) a dynamic Chain-of-Thought (CoT) switching mechanism designed to mitigate unnecessary token consumption, and (2) Diverse parallel-scaled reinforcement learning (RL) with trainable prefixes to enhance pass rates under constrained sampling passes. Experiments on miniF2F and ProofNet"
>   ]
>  },
>  {
>   "pid": "HQ03",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "ref": [
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nNNs with biomolecular systems of more than a few hundred residues has been limited in the context of analyzing dynamics by both difficulties in capturing the details of long-range interactions with message passing and the memory and runtime requirements associated with large graphs. Here, we show how local information can be aggregated to reduce memory and runtime requirements without sacrificing atomic detail. We demonstrate that this approach opens the door to analyzing simulations of protein-"
>   ]
>  },
>  {
>   "pid": "HQ04",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "ref": [
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nfor efficient unlearning in LLMs based on reconstructing full-model gradient directions from low-rank LoRA adapter updates. Rather than performing backpropagation through the full model, we compute gradients with respect to LoRA parameters using multiple paraphrased prompts and train a gradient decoder to approximate the corresponding full-model gradients. To ensure applicability to larger or black-box models, the decoder is trained on a proxy model and transferred to target models. We provide",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at"
>   ]
>  },
>  {
>   "pid": "HQ06",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "ref": [
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nsociated with mislabeled harmful content, prior work proposed Gradient Routing (Cloud et al., 2024) -- a technique that localizes target knowledge into a dedicated subset of model parameters so they can later be removed. We explore an improved variant of Gradient Routing, which we call Selective GradienT Masking (SGTM), with particular focus on evaluating its robustness to label noise. SGTM zero-masks selected gradients such that target domain examples only update their dedicated parameters. We",
>    "Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core\nism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerative Logic-Core Protocol (RLCP), a dual-stream training framework that renders specific factual dependencies linearly undecodable via deep-layer gradient reversal. Applying RLCP to Qwen2.5-0.5B, we observe a distinct phase transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%)"
>   ]
>  },
>  {
>   "pid": "HQ07",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "ref": [
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui",
>    "Sparse-View 3D Gaussian Splatting in the Wild\narse unconstrained image collections, but also shows high-quality 3D rendering results. To do this, we introduce reference-guided view refinement with a diffusion model using a transient mask and a reference image to enhance the 3D representation and mitigate artifacts in rendered views. Furthermore, we address sparse regions in the Gaussian field via pseudo-view generation along with a sparsity-aware Gaussian replication strategy to amplify Gaussians in the sparse regions. Extensive experiments"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ01","answer":"DSVD 侧重解码阶段的实时检测与纠错：采用并行自验证架构持续评估质量，并用动态回滚机制进行定向错误恢复。HaluNet 侧重从单次生成中的内部信号（token 似然、预测熵、隐藏状态）联合学习答案级幻觉风险分数，属于风险建模与排序，而不是解码时的回滚纠错。"},
  {"pid":"HQ02","answer":"Seed-Prover 设计三种测试时推理策略以兼顾深度与广度推理，并基于 Lean 反馈、已证明引理和自总结迭代精化引理式整体证明。EconProver 侧重更经济的测试时扩展，用动态 CoT 切换减少不必要 token 消耗，并用带可训练前缀的多样化并行缩放强化学习在受限采样次数下提高通过率。"},
  {"pid":"HQ03","answer":"GeoGraph 将粗粒度分子动力学模拟特征化为残基级和序列级图描述符，训练代理模型直接从序列预测残基-残基接触图拓扑的系综平均统计量。Hierarchical geometric deep learning 则通过聚合局部信息降低大图的内存与运行开销且不牺牲原子细节，以可扩展地分析蛋白质等生物分子动力学。"},
  {"pid":"HQ04","answer":"R2F 从低秩 LoRA 适配器更新中重建全模型梯度方向：用多个改写提示计算 LoRA 参数梯度，训练梯度解码器近似全模型梯度，并可从代理模型迁移到目标模型。VKCR 是跨模态关联编辑：将编辑定位到紧凑的关联条件参数子空间，在指定视觉情境下抑制目标关联，同时保留允许情境中的同一知识。"},
  {"pid":"HQ06","answer":"SGTM 对选定梯度做零掩码，使目标领域样本只更新其专用参数，从而把目标知识定位到专用参数子集后移除。RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，以解耦逻辑与事实并实现再生式遗忘。"},
  {"pid":"HQ07","answer":"AttentionGS 旨在消除对高质量初始点云的依赖，从随机初始化出发用结构注意力重建：早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并用不透明度加权梯度引导。Sparse-View 3D Gaussian Splatting in the Wild 则针对稀疏、无约束图像集合，使用带瞬态掩码和参考图像的扩散参考引导视图细化，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。"}
]
