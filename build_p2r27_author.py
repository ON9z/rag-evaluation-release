# -*- coding: utf-8 -*-
import json,pathlib,random,hashlib
pairs=json.load(open('p2r27_pairs20.json',encoding='utf-8'))
raw=pathlib.Path('p2r10_author_prompts/p2r10_author_prompt_1.md').read_text(encoding='utf-8')
HEAD=raw.split('\n===== HQ01 =====',1)[0]
assert '多文档问答出题人' in HEAD and 'quote1' in HEAD
HEAD=HEAD.replace('"pid":"HQ01"','"pid":"P2R27C001"').replace('HQxx','P2R27Cxxx').replace('HQ01','P2R27C001')
rng=random.Random(20261258); order=list(pairs); rng.shuffle(order)
B=4; batches=[order[i:i+B] for i in range(0,len(order),B)]
assert len(batches)==5 and all(len(b)==4 for b in batches)
json.dump({'seed':20261258,'batch_size':B,'batches':[[x['pair_id'] for x in b] for b in batches]},open('p2r27_author_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
d=pathlib.Path('p2r27_author_prompts'); d.mkdir(exist_ok=True)
meta={'prompts':{},'head_sha256':hashlib.sha256(HEAD.encode('utf-8')).hexdigest()}
for bi,b in enumerate(batches,1):
    txt=HEAD
    for x in b:
        txt+=f"\n===== {x['pair_id']} =====\n[文本1]\n{x['A_text']}\n[文本2]\n{x['B_text']}\n"
    fn=d/f'p2r27_author_{bi}.md'; fn.write_text(txt,encoding='utf-8')
    meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8')),'pids':[x['pair_id'] for x in b]}
json.dump(meta,open('p2r27_author_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('prompts',[(k,v['bytes'],v['pids']) for k,v in meta['prompts'].items()])
