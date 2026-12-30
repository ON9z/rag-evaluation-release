# -*- coding: utf-8 -*-
import json,hashlib,sqlite3,pathlib
from collections import Counter,defaultdict
bank=json.load(open('p2r10_bank.json',encoding='utf-8')); pids=[q['pid'] for q in bank]
gold=json.load(open('p2r11_gold_units.json',encoding='utf-8'))
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); ch_doc={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}; con.close()
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
checks={}
# 1 contexts/coverage
for arm,exp_n,exp_cov in [('NO_CONTEXT',0,None),('BASE5',5,6),('RERANK5',5,11),('FUSE5',5,10),('ORACLE2',2,24)]:
    covs=[]
    for p in pids:
        ids=ctx[p][arm]['ids']; assert len(ids)==exp_n and len(set(ids))==exp_n
        if arm!='NO_CONTEXT':
            t=set(ids[:5]); covs.append(int(all(bool(t&set(u['acceptable'])) for u in [u for u in gold['units'] if u['pid']==p])))
        if arm=='ORACLE2':
            assert set(ids)==set(u['acceptable'][0] for u in gold['units'] if u['pid']==p)
    if exp_cov is not None: assert sum(covs)==exp_cov,(arm,sum(covs))
checks['contexts_coverage']=True
# 2 gen batches actual conflict
gb=json.load(open('p2r17c_gen_batches.json',encoding='utf-8'))
for arm,batches in gb['batches'].items():
    flat=sum(batches,[]); assert sorted(flat)==sorted(pids) and all(len(b)<=6 for b in batches)
    for b in batches:
        assert len(set(b))==len(b)
        for i in range(len(b)):
            for j in range(i+1,len(b)):
                ci=set(ctx[b[i]][arm]['ids']); cj=set(ctx[b[j]][arm]['ids'])
                di={ch_doc[c] for c in ci}; dj={ch_doc[c] for c in cj}
                assert not (ci&cj) and not (di&dj),(arm,b[i],b[j])
checks['gen_batches_actual_conflict_free']=True
# 3 prompts scan
banned=['材料','passages','passage','检索','系统提示','未提供']
bmap={q['pid']:q for q in bank}
for arm,batches in gb['batches'].items():
    for bi,b in enumerate(batches,1):
        fn=pathlib.Path(f'p2r17c_gen_prompts/p2r17c_gen_{arm}_{bi}.md'); txt=fn.read_text(encoding='utf-8')
        prefix=txt.split('待回答条目：',1)[0]; assert all(w not in prefix for w in banned),(arm,bi)
        # items keys/gold answer leak
        arr=json.loads(txt.split('待回答条目：',1)[1])
        assert [x['pid'] for x in arr]==b
        for it in arr:
            assert set(it)==({'pid','question'} if arm=='NO_CONTEXT' else {'pid','question','ref'})
        for p in b: assert bmap[p]['answer'] not in txt
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
checks['gen_prompts_ok']=True
# 4 judge design
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']; pairs=[]; jids=[]
for b in jb['batches']:
    assert len(b)==12 and len({x['pid'] for x in b})==12 and len({x['jid'] for x in b})==12
    c=Counter(x['arm'] for x in b); assert all(2<=c[a]<=3 for a in ARMS)
    for x in b: pairs.append((x['pid'],x['arm'])); jids.append(x['jid'])
assert len(pairs)==120 and len(set(pairs))==120 and len(set(jids))==120 and sorted({x['pid'] for b in jb['batches'] for x in b})==sorted(pids)
checks['judge_design_ok']=True
# 5 outputs must not already exist: prevent rerun after generation
out_files=[f for f in pathlib.Path('.').glob('p2r17c_gen_reply_*.md')]+[f for f in pathlib.Path('.').glob('p2r17c_judge_reply_*.md')]
assert not out_files, out_files
checks['no_existing_replies']=True
# 6 protected hashes
PROT=['p2r10_bank.json','p2r11_gold_units.json','p2r13_rerank_raw.json','p2r17_contexts.json','rag_p2_arxiv_ext_bge_b.db','p2r17c_prereg.md']
hashes={f:sha(f) for f in PROT}
checks['protected_hashes']=hashes
out={'checks':checks,'pass':True}
json.dump(out,open('p2r17c_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(checks,ensure_ascii=False,indent=2)[:1200])
