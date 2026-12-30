# -*- coding: utf-8 -*-
import json,pathlib,random,hashlib
from collections import Counter
pids=['HQ32','HQ33','HQ34','HQ35','HQ36','HQ38','HQ39','HQ40']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
val={q['pid']:q for q in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
ans=json.load(open('p2r23c_answers.json',encoding='utf-8'))['answers']
gb=json.load(open('p2r23_gen_batches.json',encoding='utf-8'))['batches']
# contexts from actual generation prompts
ctx={}
for arm in ARMS:
    for bi,b in enumerate(gb[arm],1):
        t=pathlib.Path(f'p2r23c_gen_prompts/p2r23c_gen_{arm}_{bi}.md').read_text(encoding='utf-8')
        arr=json.loads(t.split('待回答条目：',1)[1])
        for it in arr: ctx[(arm,it['pid'])]=it.get('ref',[])
# judge batches design
G1=pids[:4]; G2=pids[4:]; jb=[]
for gi,G in enumerate([G1,G2]):
    for k in range(5):
        b=[]
        for j,p in enumerate(G):
            arm=ARMS[(j+k)%5]; b.append({'pid':p,'arm':arm})
        jb.append(b)
# verify design
for b in jb:
    assert len(b)==4 and len({x['pid'] for x in b})==4 and len({x['arm'] for x in b})==4
pairs=[(x['pid'],x['arm']) for b in jb for x in b]; assert len(pairs)==40 and len(set(pairs))==40
for p in pids: assert {arm for pp,arm in pairs if pp==p}==set(ARMS)
assert all(sum(1 for x in pairs if x[1]==a)==8 for a in ARMS)
# randomize order within batch and jid assignment
rng=random.Random(20261254); flat=[]
for b in jb: b2=list(b); rng.shuffle(b2); flat.extend(b2)
jids=[f'L{i:03d}' for i in range(1,41)]; rng.shuffle(jids)
for it,jid in zip(flat,jids): it['jid']=jid
jbatches=[flat[i:i+4] for i in range(0,40,4)]
for b in jbatches:
    assert len(b)==4 and len({x['pid'] for x in b})==4 and len({x['arm'] for x in b})==4 and len({x['jid'] for x in b})==4
allj=[x['jid'] for b in jbatches for x in b]; assert sorted(allj)==[f'L{i:03d}' for i in range(1,41)]
json.dump({'seed':20261254,'arms':ARMS,'batches':jbatches},open('p2r23c_judge_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump({'seed':20261254,'mapping':[{'jid':x['jid'],'pid':x['pid'],'arm':x['arm'],'batch':i+1} for i,b in enumerate(jbatches) for x in b]},open('p2r23c_jid_map.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head=pathlib.Path('p2r21_judge_prompts/p2r21_judge_ctx_new_1.md').read_text(encoding='utf-8').split('待判条目：',1)[0]+'待判条目：\n'
d=pathlib.Path('p2r23c_judge_prompts'); d.mkdir(exist_ok=True)
meta={'prompts':{}}
for bi,b in enumerate(jbatches,1):
    arr=[]
    for x in b:
        p=x['pid']; arm=x['arm']; c=ctx[(arm,p)]
        arr.append({'jid':x['jid'],'question':val[p]['query'],'gold_answer':val[p]['answer'],'context':c,'candidate_answer':ans[arm][p]['answer']})
    txt=head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n'; fn=d/f'p2r23c_judge_{bi}.md'; fn.write_text(txt,encoding='utf-8')
    ht=txt.split('待判条目：',1)[0]
    for bad in ['ORACLE2','BASE5','RERANK5','FUSE5','NO_CONTEXT','P2R-1','hy4.1','deepseek']: assert bad.lower() not in ht.lower(),(bad,bi)
    meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r23c_judge_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('judge prompts',len(meta['prompts']),'bytes',min(v['bytes'] for v in meta['prompts'].values()),max(v['bytes'] for v in meta['prompts'].values()))
