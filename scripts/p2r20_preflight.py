# -*- coding: utf-8 -*-
import json,hashlib,pathlib,re
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
pairs=[]; jids=[]
for b in jb:
    assert len(b)==6 and len({x['pid'] for x in b})==6 and len({x['jid'] for x in b})==6
    c=Counter(x['arm'] for x in b); assert c['ORACLE2']==3 and c['ORACLE_DOCS']==3
    for x in b: pairs.append((x['pid'],x['arm'])); jids.append(x['jid'])
assert len(set(pairs))==48 and len(set(jids))==48 and len(jmap)==48
ctx2=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']; ctxd=json.load(open('p2r18_contexts.json',encoding='utf-8'))['contexts']
bank=json.load(open('p2r10_bank.json',encoding='utf-8')); bmap={q['pid']:q for q in bank}
ans2=json.load(open('p2r17c_answers.json',encoding='utf-8'))['ORACLE2']; ansd=json.load(open('p2r18_answers_docs.json',encoding='utf-8'))
for cond in ['ctx_old','ctx_new']:
    for bi,b in enumerate(jb,1):
        t=pathlib.Path(f'p2r20_judge_prompts/p2r20_judge_{cond}_{bi}.md').read_text(encoding='utf-8')
        arr=json.loads(t.split('待判条目：',1)[1])
        assert [x['jid'] for x in arr]==[x['jid'] for x in b]
        for x,bb in zip(arr,b):
            assert list(x.keys())==['jid','question','gold_answer','context','candidate_answer']
            p=bb['pid']; exp=ctxd[p]['passages'] if bb['arm']=='ORACLE_DOCS' else ctx2[p]['ORACLE2']['passages']
            assert x['context']==exp and x['gold_answer']==bmap[p]['answer'] and x['question']==bmap[p]['query']
            ca=ansd[p]['answer'] if bb['arm']=='ORACLE_DOCS' else ans2[p]['answer']; assert x['candidate_answer']==ca
            assert ca not in '\n'.join(x['context'])
        head=t.split('待判条目：',1)[0]
        for bad in ['ORACLE_DOCS','ORACLE2','P2R-1','hy4.1','deepseek']:
            assert bad.lower() not in head.lower()
for bi in range(1,9):
    assert pathlib.Path(f'p2r19_judge_prompts/p2r19_judge_{bi}.md').exists()
assert not list(pathlib.Path('.').glob('p2r20_judge_reply_*.md'))
prot=['p2r17c_answers.json','p2r18_answers_docs.json','p2r10_bank.json','p2r11_gold_units.json','p2r18b_judge_batches.json','p2r18b_jid_map.json','p2r18b_results.json','p2r19_results.json','p2r17_contexts.json','p2r18_contexts.json','p2r20_prereg.md']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
for bi in range(1,9): h[f'p2r19_judge_prompts/p2r19_judge_{bi}.md']=hashlib.sha256(open(f'p2r19_judge_prompts/p2r19_judge_{bi}.md','rb').read()).hexdigest()
json.dump({'checks':{'batch_design_ok':True,'prompts_context_match':True,'no_arm_labels':True,'protected_hashes':h},'pass':True},open('p2r20_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('preflight ok; protected',len(h))
