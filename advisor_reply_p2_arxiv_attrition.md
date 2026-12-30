# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2 arXiv 预注册已锁；作者 DeepSeek API 560 pairs 全部完成并严格校验：**valid 470、invalid 90（unusable77,label5,no_match4,len2,len1,lcs1）=16.07%**；预注册宣布 invalid≤80 可接受（560→480），**>80 停止，不静默降 n<480/不称 powered**。当前 valid470<480；pair list 已锁不可补/改；独立语义 judge Hy4.1 flash 65/65 对旧答案全 Not（异家族 screening 通过）。Power with n=470, ICC .2 m=2*470/330=2.85 DE1.37 neff343 approx power .86（需模拟）；n360 .738。请问：
> 1) 是否必须按预注册因 invalid90>80 / valid470<480 停止 P2 confirmatory（No-Go under protocol）？还是可以继续用470做 exploratory/非confirmatory？能否称 powered? 
> 2) 不可补样/改阈值/改 pair；下一步最小合规：写 attrition No-Go/可行报告并停止？还是用470继续做 exploratory P2（C_top10 vs RR_top10，标注 underpowered/非确认）作为方法信号？
> 3) 是否有任何定义错误（n=480 target vs valid470, invalid denominator, 15%门槛, power sim）需记录？短答。

---

## 顾问答复

1) **是，P2 confirmatory 必须 No-Go。** invalid=90>80，且 valid=470<480，直接触发已锁预注册的停止规则；pair list 已锁不可补/改，不能把 470 静默替代 480。**不能用 470 称 powered。** 470 只能作为 **post-No-Go exploratory / method signal**，明确标注非确认、underpowered、attrition-limited；不得作为 P2 主结果或注册检验。独立语义 judge 65/65 全 Not 只是 screening pass，不能抵消 attrition No-Go。

2) **最小合规：先写 attrition/No-Go 报告并停止 P2 confirmatory。** 报告须含：560 总 pairs、valid470、invalid90 及六类分解、锁定停止规则、分母与判定、pair list 不可补/不可改、judge screening 结果、power 仅作敏感性。若继续做 C_top10 vs RR_top10，只能放 **exploratory appendix**：预先标注非确认、underpowered、不能作推断性主结论；可报描述性效应和 CI，但明确条件性/敏感性。更干净的做法是 P2 停止，不把 470 写成 P2 结果。

3) 需记录的定义问题：  
- **n=480 是 valid 最低目标**，不是总样本；总计划 560，valid470 差 10。  
- **invalid 分母应为全部锁定/尝试 pairs=560**：90/560=16.07%；不是 90/470=19.15%。  
- **≤80 是绝对数门槛**，等价 80/560=14.29%，不是 15%；15%×560=84，会与“≤80”冲突。  
- **power .86 需正式模拟确认**；DE≈1.37、neff≈343 只是近似，不能替代 power simulation；n=470 的 .86 只能称条件性/事后敏感性，**不能称 protocol-powered**；n360=.738 同样只作敏感性记录。
