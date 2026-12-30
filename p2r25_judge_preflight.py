import json,hashlib,pathlib,re
jb=json.load(open('p2r25_judge_batches.json',encoding='utf-8'))['batches']; jmap={x['jid']:x for x in json.load(open('p2r25_jid_map.json',encoding='utf-8'))['mapping']}
ans=json.load(open('p2r25_answers.json',encoding='utf-8'))['answers']; gold=json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers']
ef=json.load(open('p2r25_exposure_flags.json',encoding='utf-8')); assert ef['n_hits']==0
gb=json.load(open('p2r25_gen_batches.json',encoding='utf-8'))['batches']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']; ctx={}
for arm in ARMS:
    for bi,b in enumerate(gb[arm],1):
        arr=json.loads(pathlib.Path(f'p2r25_gen_prompts/p2r25_gen_{arm}_{bi}.md').read_text(encoding='utf-8').split('待回答条目：',1)[1])
        for it in arr: ctx[(arm,it['pid'])]=it.get('ref',[])
pairs=[]
for b in jb:
    assert len(b)==5 and len({x['pid'] for x in b})==5 and len({x['arm'] for x in b})==5
    for x in b: pairs.append((x['pid'],x['arm']))
assert len(jb)==10 and len(set(pairs))==50 and len(set(jmap))==50
for bi,b in enumerate(jb,1):
    t=pathlib.Path(f'p2r25_judge_prompts/p2r25_judge_{bi}.md').read_text(encoding='utf-8'); arr=json.loads(t.split('待判条目：',1)[1]); assert [x['jid'] for x in arr]==[x['jid'] for x in b]
    for x,bb in zip(arr,b):
        assert list(x.keys())==['jid','question','gold_answer','context','candidate_answer']
        assert x['context']==ctx[(bb['arm'],bb['pid'])] and x['candidate_answer']==ans[bb['arm']][bb['pid']]['answer'] and x['gold_answer']==gold[bb['pid']]['answer'] and x['question']==gold[bb['pid']]['query']
    ht=t.split('待判条目：',1)[0]
    for bad in ['ORACLE2','BASE5','RERANK5','FUSE5','NO_CONTEXT','P2R-1','hy4.1','deepseek']: assert bad.lower() not in ht.lower()
assert not list(pathlib.Path('.').glob('p2r25_judge_reply_*.md'))
prot=['p2r25_answers.json','p2r25_exposure_flags.json','p2r25_gen_batches.json','p2r25_judge_batches.json','p2r25_jid_map.json','p2r24_gold_units.json','p2r24_author_answers.json','p2r24_retrieval_raw.json','p2r25_prereg.md']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r25_judge_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('judge preflight ok')
