# -*- coding: utf-8 -*-
import json,pathlib
OUT=pathlib.Path('.'); D=OUT/'p2r_pilot_prompts'; D.mkdir(exist_ok=True)
pairs=json.loads((OUT/'p2r_pilot_pairs24.json').read_text(encoding='utf-8'))
head=('你是出题人。下面每条给出两篇**同一研究主题**的相关论文摘要全文（文本1、文本2）。请为每条写**一个自然、自包含的简体中文问题**，必须同时依赖两篇摘要中的具体事实才能完整回答。\n\n'
'严格规则：\n'
'1) 只依据给出的两篇摘要，不引入外部知识。\n'
'2) 问题必须是**一个单一的自然问句**：只能有一个问号、问一件事；禁止写成两个独立问题用“并/另外/此外/以及/同时/and”等机械并列，禁止两个子问拼在一起，禁止逐条罗列两篇各自的问题。\n'
'3) 问题要真正同时需要两篇摘要的事实（比较、综合、条件关联或共同推断）；若某条两篇主题仍无法自然联合，设 usable=false 并在 note 说明，不要硬造。\n'
'4) 问题不得出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/论文/摘要/原文等指代。\n'
'5) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写、补标点或跨多句拼凑；必须来自摘要主要事实。\n'
'6) 问题不要整段包含 quote；用自然语言重述，必要数字/实体可保留；与任一原文连续重合尽量不超过 15 字符。\n'
'7) 只输出一个 ```json 代码块，数组含本批对象：{"pid":"PP01","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}。不要输出任何解释、审阅或代码块外文字。\n\n'
'下面是本批源文本：\n')
B=8; files=[]
for bi in range(0,len(pairs),B):
 chunk=pairs[bi:bi+B]; first=chunk[0]['pid']
 txt=head.replace('{"pid":"PP01"','{"pid":"%s"'%first)
 for x in chunk:
  txt+=f"\n===== {x['pid']} =====\n[文本1]\n{x['A_text']}\n[文本2]\n{x['B_text']}\n"
 p=D/f'p2r_pilot_prompt_{bi//B+1}.md'; p.write_text(txt,encoding='utf-8'); files.append(p)
print('batches',len(files))
