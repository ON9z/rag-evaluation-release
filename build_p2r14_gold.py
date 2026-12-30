# -*- coding: utf-8 -*-
"""P2R-14 old P2R-6B bank gold sidecar (Python 3.14 Unicode 16; old DB body text; no retrieval)."""
import json, sqlite3, hashlib, unicodedata
from collections import Counter, defaultdict
from definitions_v3 import N
BANK='p2r6b_bank.json'; DB='rag_p2_arxiv_bge.db'
bank=json.load(open(BANK,encoding='utf-8'))
assert len(bank)==24
con=sqlite3.connect(DB)
rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
assert len(rows)==1524 and len({r[1] for r in rows})==330
chunks={r[0]-1:{'doc_id':r[1],'heading':r[2] or '','text':r[3]} for r in rows}
assert min(chunks)==0 and max(chunks)==1523
units=[]
for q in bank:
    assert q['A_doc']!=q['B_doc']
    for lab,quote,doc,key in [('A',q['quote1'],q['A_doc'],'acc1'),('B',q['quote2'],q['B_doc'],'acc2')]:
        nq=N(quote)
        acc=sorted(c for c,cx in chunks.items() if cx['doc_id']==doc and nq in N(cx['text']))
        stored=sorted(int(x) for x in q[key])
        assert acc==stored and acc, (q['pid'],lab,acc,stored)
        acc1=sorted(c+1 for c,cx in chunks.items() if cx['doc_id']==doc and nq in N(cx['text']))
        assert acc1!=acc and len(acc1)==len(acc)
        units.append({'pid':q['pid'],'label':lab,'doc_id':doc,'quote':quote,'acceptable':acc,'n_acceptable':len(acc)})
assert len(units)==48
docs=Counter(d for q in bank for d in (q['A_doc'],q['B_doc']))
shared_docs={d:c for d,c in docs.items() if c>1}
acc_counter=Counter(c for u in units for c in u['acceptable'])
shared_chunks={str(c):n for c,n in acc_counter.items() if n>1}
multi_units=[u['pid']+'-'+u['label'] for u in units if u['n_acceptable']>1]
# query components by shared docs
parent={q['pid']:q['pid'] for q in bank}
def find(x):
    while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
    return x
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[ra]=rb
for i,q1 in enumerate(bank):
    for q2 in bank[i+1:]:
        if {q1['A_doc'],q1['B_doc']} & {q2['A_doc'],q2['B_doc']}: union(q1['pid'],q2['pid'])
comps=Counter(find(q['pid']) for q in bank)
ext=json.load(open('p2r9b_ext_docs.json',encoding='utf-8'))
old_ids={q['A_doc'] for q in bank}|{q['B_doc'] for q in bank}
ext_ids={d['doc_id'] for d in ext}
overlap=sorted(old_ids & ext_ids)
# simple quote near-dup: exact normalized quote duplicate + longest common substring >=20
quotes=[(u['pid'],u['label'],N(u['quote'])) for u in units]
def lcs(a,b):
    prev=[0]*(len(b)+1); best=0
    for ca in a:
        cur=[0]*(len(b)+1)
        for j,cb in enumerate(b,1):
            if ca==cb:
                cur[j]=prev[j-1]+1; best=max(best,cur[j])
        prev=cur
    return best
near=[]
for i in range(len(quotes)):
    for j in range(i+1,len(quotes)):
        if quotes[i][0]==quotes[j][0]: continue
        l=lcs(quotes[i][2],quotes[j][2])
        if l>=15: near.append([quotes[i][0]+'-'+quotes[i][1],quotes[j][0]+'-'+quotes[j][1],l])
out={'definition_version':'rag-def-v3-20261224','normalizer_id':getattr(__import__('definitions_v3'),'NORMALIZER_ID',None),
     'unicode_version':unicodedata.unidata_version,'bank_sha256':hashlib.sha256(open(BANK,'rb').read()).hexdigest(),
     'db_sha256':hashlib.sha256(open(DB,'rb').read()).hexdigest(),'n_queries':24,'n_units':48,
     'gold_verify':'48/48 sets equal; 0 empty; 1-based negative 0/48','unique_docs':len(docs),
     'shared_docs':shared_docs,'shared_acceptable_chunks':shared_chunks,'multi_acceptable_units':multi_units,
     'distinct_acceptable_chunks':len(acc_counter),'query_connected_components':len(comps),
     'p2r10_ext_doc_overlap':overlap,'near_dup_quotes_lcs_ge15':near,
     'units':units,'queries':[{'pid':q['pid'],'query':q['query'],'A_doc':q['A_doc'],'B_doc':q['B_doc'],'acc1':q['acc1'],'acc2':q['acc2']} for q in bank]}
json.dump(out,open('p2r14_gold_units.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({k:out[k] for k in ['unique_docs','shared_docs','shared_acceptable_chunks','multi_acceptable_units','distinct_acceptable_chunks','query_connected_components','p2r10_ext_doc_overlap','near_dup_quotes_lcs_ge15']},ensure_ascii=False,indent=2))
