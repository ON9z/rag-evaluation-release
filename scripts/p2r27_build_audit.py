# -*- coding: utf-8 -*-
import json,pathlib,hashlib
pairs={x['pair_id']:x for x in json.load(open('p2r27_pairs20.json',encoding='utf-8'))}
ans=json.load(open('p2r27_author_answers.json',encoding='utf-8'))['answers']
gate=json.load(open('p2r27_deterministic_gate.json',encoding='utf-8')); pids=gate['pass_pids']
batches=[pids[i:i+4] for i in range(0,len(pids),4)]
head="""你是独立的中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R27C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。

待审条目：
"""
d=pathlib.Path('p2r27_audit_prompts'); d.mkdir(exist_ok=True); meta={'prompts':{}}
for bi,b in enumerate(batches,1):
    arr=[]
    for p in b:
        x=ans[p]; pr=pairs[p]
        arr.append({'pid':p,'文本1':pr['A_text'],'文本2':pr['B_text'],'query':x['query'],'answer':x['answer'],'quote1':x['quote1'],'quote2':x['quote2']})
    txt=head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n'; fn=d/f'p2r27_audit_{bi}.md'; fn.write_text(txt,encoding='utf-8')
    meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8')),'pids':b}
json.dump(meta,open('p2r27_audit_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('audit prompts',[(k,v['bytes'],v['pids']) for k,v in meta['prompts'].items()])
