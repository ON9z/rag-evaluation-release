# -*- coding: utf-8 -*-
import json,sqlite3,pathlib,random,hashlib
gold=json.load(open('p2r24_gold_units.json',encoding='utf-8')); pids=gold['pids']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
ans=json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers']
raw=json.load(open('p2r24_retrieval_raw.json',encoding='utf-8'))['per_query']
units={}
for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=u['acceptable']
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); rows={cid-1:(doc,h or '',t) for cid,doc,h,t in con.execute('select id,doc_id,heading,text from chunks')}; con.close()
def passage(c): return (rows[c][1]+'\n'+rows[c][2] if rows[c][1] else rows[c][2])
rng=random.Random(20261257)
ctx={}
for p in pids:
    ctx[p]={}
    for arm,key in [('BASE5','BASE'),('RERANK5','RERANK'),('FUSE5','FUSE')]:
        ids=list(raw[p][key][:5]); order=list(ids); rng2=random.Random(20261257+int(p.replace('P2R24C',''))); rng2.shuffle(order)
        ctx[p][arm]={'ids':order,'orig_ids':ids,'docs':[rows[c][0] for c in order],'passages':[passage(c) for c in order]}
    ids=[units[p]['A'][0],units[p]['B'][0]]; order=list(ids); rng2=random.Random(20261257+int(p.replace('P2R24C',''))); rng2.shuffle(order)
    ctx[p]['ORACLE2']={'ids':order,'orig_ids':ids,'docs':[rows[c][0] for c in order],'passages':[passage(c) for c in order]}
    ctx[p]['NO_CONTEXT']={'ids':[],'orig_ids':[],'docs':[],'passages':[]}
json.dump({'seed':20261257,'contexts':{p:{a:{k:ctx[p][a][k] for k in ['ids','orig_ids','docs']} for a in ARMS} for p in pids}},open('p2r25_contexts_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# conflict batches cap 5
def conf(arm,a,b):
    A=ctx[a][arm]; B=ctx[b][arm]
    return bool(set(A['ids'])&set(B['ids'])) or bool(set(A['docs'])&set(B['docs']))
gb={}
for arm in ARMS:
    batches=[]
    for p in pids:
        placed=False
        for b in batches:
            if len(b)<5 and all(not conf(arm,p,q) for q in b): b.append(p); placed=True; break
        if not placed: batches.append([p])
    for b in batches:
        for i in range(len(b)):
            for j in range(i+1,len(b)): assert not conf(arm,b[i],b[j])
    gb[arm]=batches
json.dump({'arms':ARMS,'cap':5,'seed':20261257,'batches':gb},open('p2r25_gen_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head_ref="""你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"P2R24C003","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
head_none="""你是中文问答助手。请回答下面每个条目的 question。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 依据你已有的知识自然作答，不要编造不存在的名称/数字/事实；若不确定，用自然表述说明不确定；不要提及作答依据或编号。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"P2R24C003","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
banned=['材料','passages','passage','检索','系统提示','未提供']
for h in [head_ref,head_none]:
    for w in banned: assert w not in h
d=pathlib.Path('p2r25_gen_prompts'); d.mkdir(exist_ok=True); meta={'prompts':{},'contexts':{}}
for arm in ARMS:
    head=head_none if arm=='NO_CONTEXT' else head_ref
    for bi,b in enumerate(gb[arm],1):
        items=[]
        for p in b:
            it={'pid':p,'question':ans[p]['query']}
            if arm!='NO_CONTEXT': it['ref']=ctx[p][arm]['passages']
            items.append(it)
            if arm!='NO_CONTEXT': meta['contexts'][f'{arm}|{p}']={'ids':ctx[p][arm]['ids'],'orig_ids':ctx[p][arm]['orig_ids'],'chunks':len(ctx[p][arm]['passages']),'chars':sum(len(s) for s in ctx[p][arm]['passages'])}
        fn=d/f'p2r25_gen_{arm}_{bi}.md'; txt=head+json.dumps(items,ensure_ascii=False,indent=1)+'\n'; fn.write_text(txt,encoding='utf-8')
        for p in b: assert ans[p]['answer'] not in txt
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
        meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r25_gen_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('batches',{k:[len(x) for x in v] for k,v in gb.items()})
for arm in ['BASE5','RERANK5','FUSE5','ORACLE2']:
    cs=[v['chars'] for k,v in meta['contexts'].items() if k.startswith(arm+'|')]; print(arm,min(cs),max(cs))
