# -*- coding: utf-8 -*-
import json,hashlib,pathlib,sqlite3
from collections import Counter
bank_list=json.load(open('p2r10_bank.json',encoding='utf-8')); bank={q['pid']:q for q in bank_list}; pids=[q['pid'] for q in bank_list]
ctx=json.load(open('p2r18_contexts.json',encoding='utf-8'))['contexts']
gb=json.load(open('p2r18_gen_batches.json',encoding='utf-8'))['batches']
checks={}
for p in pids:
    c=ctx[p]; assert 8<=c['n_chunks']<=11 and 3000<=c['n_chars']<=6000 and len(c['ids'])==len(set(c['ids']))
checks['docs_context_ok']=True
docs={p:{bank[p]['A_doc'],bank[p]['B_doc']} for p in pids}
assert sorted(sum(gb,[]))==sorted(pids) and all(len(b)<=6 for b in gb)
for b in gb:
    for i in range(len(b)):
        for j in range(i+1,len(b)):
            assert not (docs[b[i]]&docs[b[j]]) and not (set(ctx[b[i]]['ids'])&set(ctx[b[j]]['ids']))
checks['gen_batches_ok']=True
banned=['材料','passages','passage','检索','系统提示','未提供']
for bi,b in enumerate(gb,1):
    fn=pathlib.Path(f'p2r18_gen_prompts/p2r18_gen_{bi}.md'); txt=fn.read_text(encoding='utf-8')
    assert all(w not in txt.split('待回答条目：',1)[0] for w in banned)
    arr=json.loads(txt.split('待回答条目：',1)[1]); assert [x['pid'] for x in arr]==b and all(set(x)=={'pid','question','ref'} for x in arr)
    for p in b: assert bank[p]['answer'] not in txt
    for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
checks['gen_prompts_ok']=True
jb=json.load(open('p2r18_judge_batches.json',encoding='utf-8'))['batches']; pairs=[]; jids=[]
for b in jb:
    assert len(b)==12 and len({x['pid'] for x in b})==12 and len({x['jid'] for x in b})==12
    c=Counter(x['arm'] for x in b); assert c['ORACLE2']==6 and c['ORACLE_DOCS']==6
    for x in b: pairs.append((x['pid'],x['arm'])); jids.append(x['jid'])
assert len(set(pairs))==48 and len(set(jids))==48 and sorted({x['pid'] for b in jb for x in b})==sorted(pids)
checks['judge_design_ok']=True
assert not list(pathlib.Path('.').glob('p2r18_gen_reply_*.md')) and not list(pathlib.Path('.').glob('p2r18_judge_reply_*.md'))
checks['no_existing_replies']=True
prot=['p2r10_bank.json','p2r11_gold_units.json','p2r17c_answers.json','p2r17c_judge_results.json','p2r17c_results.json','rag_p2_arxiv_ext_bge_b.db','p2r18_prereg.md']
checks['protected_hashes']={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':checks,'pass':True},open('p2r18_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('preflight ok')
