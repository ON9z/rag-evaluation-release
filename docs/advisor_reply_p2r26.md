# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。已有冻结重复判分：DS1=P2R-22 D1(DeepSeek) 3×120项；DS2=P2R-22 H1(Hy4.1) 3×120；DS3=P2R-23C D1 3×50；DS4=P2R-23C H1 2×50；DS5=P2R-25 D1 3×50；DS6=P2R-25 H1 2×50（items=臂×pid；score 0/1/2）。拟P2R-26重分析（无新调用，post-hoc）：3-run集(DS1,2,3,5)比较规则 run1/run2/run3/median-of-3/majority-of-3（逐项：3值排序取中位；众数=至少2相同，3值必有众数）；指标=聚合vs各run exact/adjacent/direction/QWK(描述)、改变项数、各规则逐臂score2计数及配对臂差符号（BASE→RERANK/FUSE、RERANK→FUSE、BASE→ORACLE2、FUSE→ORACLE2、NO→BASE）；2-run集(DS4,6)只报run1/run2成对与臂计数、不聚合；不挑run、不p/CI/bootstrap、不称accuracy/真值/可靠/确认。问：规则/并列/口径还缺什么？median与majority对3值何时不同？如何报QWK/NA/边际与禁语？该重分析能回答与不能回答什么？

---

## 顾问答复

先纠错：0/1/2三项可全异，“3值必有众数”不成立。

缺项：①规则：众数仅在≥2相同成立；全异(0,1,2)须预先定为NA或明示回退中位，不得默算；中位按排序中项；run编号冻结、不挑run。②口径：item=臂×pid；聚合只取完整三run，NA不补0，报各臂完整N及剔除数；明确指标按臂还是合并、分母、adjacent/direction定义、QWK采用二次权重及参照规则，期望分歧为0或单类时记NA并说明；改变项相对run1。③报告：逐臂逐规则列0/1/2边际计数/百分比、N、score2计数及配对臂差符号；QWK必配混淆矩阵/边际。禁语“accuracy/真值/可靠/确认”，改“描述一致/差异/相对run1”；不报p/CI/bootstrap、不作推断或择优。

median与majority仅在三值恰为0、1、2各一次时不同：median=1，majority无定义；其余三元组相同。

能回答：冻结重复与规则下的描述性分数敏感性、改变项数、边际、score2及臂差符号。不能回答：正确性/准确率/信度、统计显著性、最优规则、因果机制、外推；DS4/6不得并入三run聚合。
