# -*- coding: utf-8 -*-
import json,pathlib,random
OUT=pathlib.Path('.')
val=json.load(open('p2r_pilot_validation.json',encoding='utf-8')); valid=val['valid']
pairs={p['pid']:p for p in json.load(open('p2r_pilot_pairs24.json',encoding='utf-8'))}
items=[]
for x in valid:
 p=pairs[x['pid']]
 items.append({'pid':x['pid'],'query':x['query'],'quote1':x['quote1'],'quote2':x['quote2'],'text1':p['A_text'],'text2':p['B_text']})
rng=random.Random(20261225); rng.shuffle(items)
head=("你是独立审稿人。下面每条给出：一个生成的问题 query、两段源文本 text1/text2、以及该问题对应的逐字 quote1/quote2。请只依据所给文本判断：\n"
"1) natural：query 是否自然、自包含、没有被编号/文本1/文本2/A/B/材料等标签污染？\n"
"2) one_question：query 是否是一个单一自然问句（只有一个问号/一件事），而不是两个独立问题用“并/另外/此外/同时/以及/and”机械并列，也不是两个子问拼在一起？\n"
"3) both_required：query 是否必须同时使用 text1 和 text2 的具体事实才能完整回答（两段都对答案必需，单靠任一文本无法完整回答）？\n"
"4) leakage：query 是否整段照抄/直接泄漏了 quote1 或 quote2 长片段？\n"
"只输出一个 ```json 代码块，数组对象：{\"pid\":\"PP01\",\"natural\":true/false,\"one_question\":true/false,\"both_required\":\"true|false|uncertain\",\"leakage\":true/false,\"reason\":\"<=50字\"}。不要输出其他内容。\n\n")
for bi in range(0,len(items),4):
 part=items[bi:bi+4]
 (OUT/f'p2r_pilot_semantic_prompt_{bi//4+1}.md').write_text(head+json.dumps(part,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('items',len(items),'batches',(len(items)+3)//4)
