你是 RAG 实验审稿人。P2 arXiv 预注册已锁；作者 DeepSeek API 560 pairs 全部完成并严格校验：**valid 470、invalid 90（unusable77,label5,no_match4,len2,len1,lcs1）=16.07%**；预注册宣布 invalid≤80 可接受（560→480），**>80 停止，不静默降 n<480/不称 powered**。当前 valid470<480；pair list 已锁不可补/改；独立语义 judge Hy4.1 flash 65/65 对旧答案全 Not（异家族 screening 通过）。Power with n=470, ICC .2 m=2*470/330=2.85 DE1.37 neff343 approx power .86（需模拟）；n360 .738。请问：
1) 是否必须按预注册因 invalid90>80 / valid470<480 停止 P2 confirmatory（No-Go under protocol）？还是可以继续用470做 exploratory/非confirmatory？能否称 powered? 
2) 不可补样/改阈值/改 pair；下一步最小合规：写 attrition No-Go/可行报告并停止？还是用470继续做 exploratory P2（C_top10 vs RR_top10，标注 underpowered/非确认）作为方法信号？
3) 是否有任何定义错误（n=480 target vs valid470, invalid denominator, 15%门槛, power sim）需记录？短答。
