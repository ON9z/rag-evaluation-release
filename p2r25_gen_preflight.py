import json,hashlib,pathlib
gold=json.load(open('p2r24_gold_units.json',encoding='utf-8')); pids=gold['pids']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
gb=json.load(open('p2r25_gen_batches.json',encoding='utf-8'))['batches']; ans=json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers']
meta=json.load(open('p2r25_gen_prompt_meta.json',encoding='utf-8')); ctx=meta['contexts']
for arm in ARMS:
    assert sorted(sum(gb[arm],[]))==sorted(pids)
    for bi,b in enumerate(gb[arm],1):
        t=pathlib.Path(f'p2r25_gen_prompts/p2r25_gen_{arm}_{bi}.md').read_text(encoding='utf-8')
        arr=json.loads(t.split('待回答条目：',1)[1]); assert [x['pid'] for x in arr]==b
        for x in arr:
            assert x['question']==ans[x['pid']]['query'] and ans[x['pid']]['answer'] not in t
            if arm=='NO_CONTEXT': assert set(x)=={'pid','question'}
            else: assert set(x)=={'pid','question','ref'} and len(x['ref'])==(5 if arm!='ORACLE2' else 2)
        h=t.split('待回答条目：',1)[0]
        for w in ['材料','passages','passage','检索','系统提示','未提供']: assert w not in h
# verify contexts match raw top5/acceptable (set equality)
raw=json.load(open('p2r24_retrieval_raw.json',encoding='utf-8'))['per_query']; units={}
for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=u['acceptable']
for p in pids:
    for arm,key in [('BASE5','BASE'),('RERANK5','RERANK'),('FUSE5','FUSE')]:
        assert set(ctx[f'{arm}|{p}']['ids'])==set(raw[p][key][:5]) and ctx[f'{arm}|{p}']['orig_ids']==raw[p][key][:5]
    assert set(ctx[f'ORACLE2|{p}']['ids'])=={units[p]['A'][0],units[p]['B'][0]} and len(ctx[f'ORACLE2|{p}']['ids'])==2
assert not list(pathlib.Path('.').glob('p2r25_gen_reply_*.md'))
prot=['p2r24_gold_units.json','p2r24_author_answers.json','p2r24_retrieval_raw.json','p2r24_results.json','p2r25_prereg.md']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r25_gen_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('gen preflight ok')
