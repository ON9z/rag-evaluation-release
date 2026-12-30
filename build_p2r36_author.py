# -*- coding: utf-8 -*-
import json,pathlib,random,hashlib
pairs=json.load(open('p2r36_selected9.json',encoding='utf-8'))
raw=pathlib.Path('p2r10_author_prompts/p2r10_author_prompt_1.md').read_text(encoding='utf-8')
HEAD=raw.split('\n===== HQ01 =====',1)[0].replace('"pid":"HQ01"','"pid":"P2R36C001"').replace('HQxx','P2R36Cxxx').replace('HQ01','P2R36C001')
B=4; rng=random.Random(20261266); order=list(pairs); rng.shuffle(order); batches=[order[i:i+B] for i in range(0,len(order),B)]
json.dump({'seed':20261266,'batches':[[x['pair_id'] for x in b] for b in batches]},open('p2r36_author_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
d=pathlib.Path('p2r36_author_prompts'); d.mkdir(exist_ok=True); meta={'prompts':{}}
for bi,b in enumerate(batches,1):
    txt=HEAD
    for x in b: txt+=f"\n===== {x['pair_id']} =====\n[文本1]\n{x['A_text']}\n[文本2]\n{x['B_text']}\n"
    fn=d/f'p2r36_author_{bi}.md'; fn.write_text(txt,encoding='utf-8')
    meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8')),'pids':[x['pair_id'] for x in b]}
json.dump(meta,open('p2r36_author_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('batches',[(k,v['pids']) for k,v in meta['prompts'].items()])
