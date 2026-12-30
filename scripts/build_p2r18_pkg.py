# -*- coding: utf-8 -*-
import json,sqlite3,pathlib,random,hashlib
from collections import defaultdict,Counter
bank=json.load(open('p2r10_bank.json',encoding='utf-8')); bmap={q['pid']:q for q in bank}; pids=[q['pid'] for q in bank]
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
by=defaultdict(list)
for cid,doc,h,t in rows: by[doc].append((cid-1,h or '',t))
docs={q['pid']:{q['A_doc'],q['B_doc']} for q in bank}
ctx={}
for q in bank:
    p=q['pid']; chunks=[]
    for doc in [q['A_doc'],q['B_doc']]:
        chunks.extend(by[doc])
    ids=[c for c,_,_ in chunks]; passages=[(h+'\n'+t if h else t) for _,h,t in chunks]
    assert len(ids)==len(set(ids))
    ctx[p]={'ids':ids,'passages':passages,'doc_ids':[q['A_doc'],q['B_doc']],'n_chunks':len(ids),'n_chars':sum(len(x) for x in passages)}
json.dump({'pids':pids,'contexts':ctx},open('p2r18_contexts.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
# gen batches conflict by actual docs/chunks
def conf(p,q):
    ci=set(ctx[p]['ids']); cj=set(ctx[q]['ids'])
    di=docs[p]; dj=docs[q]
    return bool(ci&cj) or bool(di&dj)
batches=[]
for p in pids:
    placed=False
    for b in batches:
        if len(b)<6 and all(not conf(p,q) for q in b): b.append(p); placed=True; break
    if not placed: batches.append([p])
assert sorted(sum(batches,[]))==sorted(pids) and all(len(b)<=6 for b in batches)
for b in batches:
    for i in range(len(b)):
        for j in range(i+1,len(b)): assert not conf(b[i],b[j])
print('gen batches',[len(b) for b in batches],batches)
json.dump({'batches':batches},open('p2r18_gen_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
# prompts
d=pathlib.Path('p2r18_gen_prompts'); d.mkdir(exist_ok=True)
head="""你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定；不要提及作答依据、说明或编号。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
banned=['材料','passages','passage','检索','系统提示','未提供']
assert all(w not in head for w in banned)
for bi,b in enumerate(batches,1):
    items=[{'pid':p,'question':bmap[p]['query'],'ref':ctx[p]['passages']} for p in b]
    fn=d/f'p2r18_gen_{bi}.md'; fn.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    txt=fn.read_text(encoding='utf-8')
    assert all(set(it)=={'pid','question','ref'} for it in items)
    for p in b: assert bmap[p]['answer'] not in txt
    for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
# judge batches 4 x12, 2 arms, 6 each, unique pids, no same pid per batch
ARMS2=['ORACLE2','ORACLE_DOCS']; G1=pids[:12]; G2=pids[12:]
j_batches=[]
for gi,G in enumerate([G1,G2]):
    for k in range(2):
        b=[{'pid':p,'arm':ARMS2[(j+k)%2]} for j,p in enumerate(G)]
        j_batches.append(b)
# randomize order and jids seed 20261252
rng=random.Random(20261252); items=[]
for b in j_batches: b2=list(b); rng.shuffle(b2); items.extend(b2)
jids=[f'K{i:03d}' for i in range(1,49)]; rng.shuffle(jids)
for it,jid in zip(items,jids): it['jid']=jid
j_batches=[items[i:i+12] for i in range(0,48,12)]
pairs=[]; allj=[]
for b in j_batches:
    assert len(b)==12 and len({x['pid'] for x in b})==12 and len({x['jid'] for x in b})==12
    c=Counter(x['arm'] for x in b); assert c['ORACLE2']==6 and c['ORACLE_DOCS']==6,c
    for x in b: pairs.append((x['pid'],x['arm'])); allj.append(x['jid'])
assert len(set(pairs))==48 and len(set(allj))==48 and sorted({x['pid'] for b in j_batches for x in b})==sorted(pids)
json.dump({'seed':20261252,'arms':ARMS2,'batches':j_batches},open('p2r18_judge_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump({'seed':20261252,'mapping':[{'jid':x['jid'],'arm':x['arm'],'pid':x['pid'],'batch':i+1} for i,b in enumerate(j_batches) for x in b]},open('p2r18_jid_map.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('judge design ok; first batch jids',[x['jid'] for x in j_batches[0]])
