# Worker/统计审计（运行前；由本会话子代理返回，2026-12-30）
口径：@k按query、不pool；all5=两unit入top5；docrep5=两金标doc均现top5；cand_all=100候选全覆；any5=任一；score2=judge2；cov1=该臂all5；run1=D1a/H1a（21=D1/H1），ORACLE2不计；title-only=N(text)=N(heading)；P2R13 FUSE非冻结(P2R30重建)。
反例：三蕴含0/380（含_H），结构恒真（AND⇒OR、top5⊂100、unit→doc，六bank均已核unit→doc），仅码检。252格（top5三臂×2run）：cov0&score2=68（score2 68/159；17/42pid）→all5非必要；cov1&<2=3（cov1 3/94；1pid HQ36、23C H1a）→非充分但弱；含ORACLE2则16/178、总336格。分母须列格/pid；run1须预写，否则并列median。docrep纯title-only满足：BASE/RERANK/FUSE 2/55、5/72、3/71（共10/198）；仅删不回填→53/67/68；脚本过滤为回填、无docrep；title-only∩acceptable=0。
重叠：仅21↔13、23C↔16、25↔24可映射；27/28/31无score2→NA；六bank pid零交、仅13∩16共享1金标doc；旧库4bank top5交0–5；42pid嵌套；六bank系29/30/31后选，31主指标all10且0/9/0。
方向：bank级all5 FUSE−BASE +3/0:3/−0、RERANK−BASE +4/1/1、FUSE−RERANK +2/1/3（all10依次+4/1/1,+4/1/1,+3/1/2）；query配对76(all5)+14/56/6、+16/53/7、+4/67/5。
Stop：蕴含≥1违例、映射不精确/缺分记0、分母0、不能逐pid复算、docrep口径不可得、方向未定单位/并池、见p/CI/bootstrap、FUSE未标重建即停。
禁语：确认/验证/泛化/复现/证明/确立/因果/显著/稳健/有效/提升/修复/一致/accuracy/独立/held-out/必要/充分（仅可写本样本反例）。
