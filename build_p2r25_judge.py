# -*- coding: utf-8 -*-
import json,pathlib,random,hashlib
pids=[q['pid'] for q in json.load(open('p2r24_gold_units.json',encoding='utf-8'))['queries']]
pids=sorted(pids); ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
ans=json.load(open('p2r25_answers.json',encoding='utf-8'))['answers']; gold=json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers']
gb=json.load(open('p2r25_gen_batches.json',encoding='utf-8'))['batches']; ctx={}
for arm in ARMS:
    for bi,b in enumerate(gb[arm],1):
        t=pathlib.Path(f'p2r25_gen_prompts/p2r25_gen_{arm}_{bi}.md').read_text(encoding='utf-8'); arr=json.loads(t.split('待回答条目：',1)[1])
        for it in arr: ctx[(arm,it['pid'])]=it.get('ref',[])
G1=pids[:5]; G2=pids[5:]
jb=[]
for G in [G1,G2]:
    for k in range(5):
        b=[{'pid':p,'arm':ARMS[(j+k)%5]} for j,p in enumerate(G)]
        jb.append(b)
for b in jb:
    assert len(b)==5 and len({x['pid'] for x in b})==5 and len({x['arm'] for x in b})==5
pairs=[(x['pid'],x['arm']) for b in jb for x in b]; assert len(pairs)==50 and len(set(pairs))==50
for p in pids: assert {a for pp,a in pairs if pp==p}==set(ARMS)
assert all(sum(1 for x in pairs if x[1]==a)==10 for a in ARMS)
rng=random.Random(20261256); flat=[]
for b in jb: b2=list(b); rng.shuffle(b2); flat.extend(b2)
jids=[f'M{i:03d}' for i in range(1,51)]; rng.shuffle(jids)
for it,jid in zip(flat,jids): it['jid']=jid
jbatches=[flat[i:i+5] for i in range(0,50,5)]
for b in jbatches: assert len(b)==5 and len({x['pid'] for x in b})==5 and len({x['arm'] for x in b})==5 and len({x['jid'] for x in b})==5
json.dump({'seed':20261256,'arms':ARMS,'batches':jbatches},open('p2r25_judge_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump({'seed':20261256,'mapping':[{'jid':x['jid'],'pid':x['pid'],'arm':x['arm'],'batch':i+1} for i,b in enumerate(jbatches) for x in b]},open('p2r25_jid_map.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head=pathlib.Path('p2r21_judge_prompts/p2r21_judge_ctx_new_1.md').read_text(encoding='utf-8').split('待判条目：',1)[0]+'待判条目：\n'
d=pathlib.Path('p2r25_judge_prompts'); d.mkdir(exist_ok=True); meta={'prompts':{}}
for bi,b in enumerate(jbatches,1):
    arr=[]
    for x in b:
        p=x['pid']; ar=x['arm']
        arr.append({'jid':x['jid'],'question':gold[p]['query'],'gold_answer':gold[p]['answer'],'context':ctx[(ar,p)],'candidate_answer':ans[ar][p]['answer']})
    txt=head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n'; fn=d/f'p2r25_judge_{bi}.md'; fn.write_text(txt,encoding='utf-8')
    ht=txt.split('待判条目：',1)[0]
    for bad in ['ORACLE2','BASE5','RERANK5','FUSE5','NO_CONTEXT','P2R-1','hy4.1','deepseek']: assert bad.lower() not in ht.lower(),(bad,bi)
    meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r25_judge_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('prompts',len(meta['prompts']),'bytes',min(v['bytes'] for v in meta['prompts'].values()),max(v['bytes'] for v in meta['prompts'].values()))
