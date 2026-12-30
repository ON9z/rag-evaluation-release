# Worker/专家设计审计（运行前；由本会话子代理返回，2026-12-30）
1) 能/不能
- 能：冻结BASE top100，三bank(10/12/13q)上描述性配对body vs H：score/秩、top5/10、all@5/10、micro/any/docrep/cand_all、逐q转移、FUSE_H=RRF60(BASE,RERANK_H)；看输入改动是否改变排序（及是否与P2R-28 RERANK下滑同向）。
- 不能：验证/泛化/accuracy/显著/因果；不分离标题语义与重复/加长/模板；不越BASE召回上限（cand_all 9/10、11/12、13/13；C009/B 1007、C007/A 290,291缺）；三bank不可并池或当独立样本（24/27同旧库、428 chunk重叠；28新库索引空间不同）。
2) 陷阱+修正
- token：旧闸只量body；实测body max 181/194/241、H max 206/216/253、H>512=0、Δ中位21/21/23 max39；仍双臂重测token/截断侧并记，>512 STOP。
- title-only：text==heading旧253/1241、新141/760；BASE对84/1000、130/1200、97/1300；P2R28 RERANK top10 17/130(12/13q)即此类；金标全非(0/20,0/28,0/30)；另text以heading开头256/151。须分层，禁称语义增益。
- 模板/冻结：实测`<s>q</s></s>d</s>`+Sigmoid；H仅拼heading+'\n'+body(空heading省\n)；query_en逐条对raw；锁hash(289a/ced9/9eb6)、tf5.15/st6.0/torch2.6+cu124、py3.11、fp32/cuda/b32/max512；同ce同序；双臂shuffled复测≤1e-4且top5同；BASE取raw并断言100唯一、范围<len(chunks)(28=760勿抄1240)；输出另存不改raw。
- 配对/RRF：候选对按q聚类非独立（unique633/700/557）；逐q 2×2转移、逐候选Δscore/Δrank/top-k进出；报sigmoid饱和/ties(body 2/1/5)与按id tie-break；FUSE_H同rrf([BASE,RERANK_H],60,100)并报tie组；主指标写死all@5/10，余描述，不调k、无p/CI/bootstrap。
3) prereg Stop/报告/禁语
- Stop：hash/BASE/query不符；token>512；重复不稳；候选缺失/输出不全；并到即停，不改口径/不加臂。
- 报告：三bank分列n/loss/cand_all及五臂BASE/RERANK/RERANK_H/FUSE/FUSE_H；转移/翻转/token/title-only分层；标post-hoc、blind=false、confirmatory=0。
- 禁语：验证、泛化、accuracy/准确率、显著、证明、提升/改善/优于、有效/可靠/稳定/上线、因果、held-out、独立。
4) 必禁断言
- H提升/修复；P2R-28掉队=漏heading；标题语义有效；FUSE_H更优/可上线；显著/可靠/可泛化；新库=独立验证；候选对=样本量。
