# -*- coding: utf-8 -*-
import json,pathlib,hashlib,sqlite3,random
bank=json.load(open('p2r10_bank.json',encoding='utf-8')); bmap={q['pid']:q for q in bank}; pids=[q['pid'] for q in bank]
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); ch_doc={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}; con.close()
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
# per-arm conflict greedy batches
def conflicts(a,p,q):
    ca=set(ctx[p][a]['ids']); cq=set(ctx[q][a]['ids'])
    da={ch_doc[c] for c in ca}; dq={ch_doc[c] for c in cq}
    return bool(ca&cq) or bool(da&dq)
gen_batches={}
for a in ARMS:
    batches=[]
    for p in pids:
        placed=False
        for b in batches:
            if len(b)<6 and all(not conflicts(a,p,q) for q in b):
                b.append(p); placed=True; break
        if not placed: batches.append([p])
    assert sorted(sum(batches,[]))==sorted(pids) and all(len(b)<=6 for b in batches)
    # verify no conflicts within batch
    for b in batches:
        for i in range(len(b)):
            for j in range(i+1,len(b)):
                assert not conflicts(a,b[i],b[j]),(a,b[i],b[j])
    gen_batches[a]=batches
    print(a,'batches',[len(b) for b in batches],batches)
json.dump({'arms':ARMS,'batches':gen_batches},open('p2r17c_gen_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
# prompts
d=pathlib.Path('p2r17c_gen_prompts'); d.mkdir(exist_ok=True)
head_ref="""你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
head_none="""你是中文问答助手。请回答下面每个条目的 question。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 依据你已有的知识自然作答，不要编造不存在的名称/数字/事实；若不确定，用自然表述说明不确定；不要提及作答依据或编号。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
banned=['材料','passages','passage','检索','系统提示','未提供']
for h in [head_ref,head_none]:
    for w in banned: assert w not in h,(w,h)
for a in ARMS:
    head=head_none if a=='NO_CONTEXT' else head_ref
    for bi,b in enumerate(gen_batches[a],1):
        items=[]
        for p in b:
            it={'pid':p,'question':bmap[p]['query']}
            if a!='NO_CONTEXT': it['ref']=[t for t in ctx[p][a]['passages']]
            items.append(it)
        fn=d/f'p2r17c_gen_{a}_{bi}.md'
        fn.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
        txt=fn.read_text(encoding='utf-8')
        for p in b: assert bmap[p]['answer'] not in txt,('answer leak',a,p)
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
        # header scan: header is before first '[\n' / '[' after text
        hdr=txt.split('待回答条目：',1)[1]
        # check instruction prefix (before JSON array)
        assert all(w not in txt[:txt.index('待回答条目：')] for w in banned)
# judge design precomputed
G1=pids[:12]; G2=pids[12:]
jbatches=[]; items=[]
for gi,G in enumerate([G1,G2]):
    for k in range(5):
        batch=[]
        for j,p in enumerate(G):
            arm=ARMS[(j+k)%5]; jid=f'J{(gi*5+k)*12+j+1:03d}'
            batch.append({'jid':jid,'pid':p,'arm':arm})
        jbatches.append(batch)
# verify design
for b in jbatches:
    assert len(b)==12 and len({x['pid'] for x in b})==12 and len({x['jid'] for x in b})==12
    from collections import Counter
    c=Counter(x['arm'] for x in b); assert all(2<=c[a]<=3 for a in ARMS), c
pairs=[(x['pid'],x['arm']) for b in jbatches for x in b]; assert len(pairs)==120 and len(set(pairs))==120
assert sorted({x['pid'] for b in jbatches for x in b})==sorted(pids)
json.dump({'arms':ARMS,'batches':jbatches},open('p2r17c_judge_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('judge batches design ok; 120 pairs unique')
