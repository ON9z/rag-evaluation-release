# -*- coding: utf-8 -*-
import json, sqlite3, hashlib, unicodedata
from collections import Counter, defaultdict
from definitions_v3 import N
pids=['HQ32','HQ33','HQ34','HQ35','HQ36','HQ38','HQ39','HQ40']
val={x['pid']:x for x in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
aud=json.load(open('p2r10_semantic_audit_results.json',encoding='utf-8'))
clean=set(aud['gate']['clean_ids']); bank={x['pid']:x for x in json.load(open('p2r10_bank.json',encoding='utf-8'))}
assert all(p in val and p in clean and p not in bank for p in pids)
ext=json.load(open('p2r9b_ext_docs.json',encoding='utf-8')); topic={d['doc_id']:d['topic_batch'] for d in ext}
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc_id':r[1],'heading':r[2] or '','text':r[3]} for r in rows}
units=[]; bankdocs={d for x in bank.values() for d in (x['A_doc'],x['B_doc'])}
for p in pids:
    q=val[p]; assert q['A_doc']!=q['B_doc']
    for lab,quote,doc,key in [('A',q['quote1'],q['A_doc'],'acc1'),('B',q['quote2'],q['B_doc'],'acc2')]:
        acc=sorted(c for c,x in chunks.items() if x['doc_id']==doc and N(quote) in N(x['text']))
        stored=sorted(int(x) for x in q[key]); assert acc==stored and acc,(p,lab,acc,stored)
        acc1=sorted(c+1 for c,x in chunks.items() if x['doc_id']==doc and N(quote) in N(x['text']))
        assert acc1!=stored
        units.append({'pid':p,'label':lab,'doc_id':doc,'quote':quote,'acceptable':acc,'n_acceptable':len(acc),
                      'topic_batch':topic[doc],'bank_doc_overlap':doc in bankdocs})
assert len(units)==16
docs=Counter(d for p in pids for d in (val[p]['A_doc'],val[p]['B_doc']))
acc_counter=Counter(c for u in units for c in u['acceptable'])
assert len(docs)==16 and all(v==1 for v in docs.values()) and all(v==1 for v in acc_counter.values())
out={'definition_version':'rag-def-v3-20261224','unicode_version':unicodedata.unidata_version,
     'source':'p2r10_pilot_validation.json valid clean32 minus p2r10_bank.json','pids':pids,
     'gold_verify':'16/16 sets equal; 0 empty; 1-based negative 0/16','n_queries':8,'n_units':16,
     'unique_docs':16,'shared_docs':{},'shared_acceptable_chunks':{},
     'multi_acceptable_units':[u['pid']+'-'+u['label'] for u in units if u['n_acceptable']>1],
     'bank_doc_overlap':sorted(d for d in docs if d in bankdocs),
     'topics':dict(sorted(Counter(topic[val[p]['A_doc']] for p in pids).items())),
     'units':units,'queries':[{'pid':p,'query':val[p]['query'],'A_doc':val[p]['A_doc'],'B_doc':val[p]['B_doc'],'acc1':val[p]['acc1'],'acc2':val[p]['acc2']} for p in pids]}
json.dump(out,open('p2r16_gold_units.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({k:out[k] for k in ['pids','n_queries','n_units','unique_docs','multi_acceptable_units','bank_doc_overlap','topics']},ensure_ascii=False,indent=2))
