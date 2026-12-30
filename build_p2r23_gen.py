# -*- coding: utf-8 -*-
import json,sqlite3,pathlib,hashlib
pids=['HQ32','HQ33','HQ34','HQ35','HQ36','HQ38','HQ39','HQ40']
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
val={q['pid']:q for q in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
gold={p:val[p] for p in pids}
g=json.load(open('p2r16_gold_units.json',encoding='utf-8')); units={}
for u in g['units']: units.setdefault(u['pid'],{})[u['label']]=u['acceptable']
r=json.load(open('p2r16_results.json',encoding='utf-8'))['rows']
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); rows={cid-1:(doc,h or '',t) for cid,doc,h,t in con.execute('select id,doc_id,heading,text from chunks')}; con.close()
def passage(c): return (rows[c][1]+'\n'+rows[c][2] if rows[c][1] else rows[c][2])
ctx={}
for p in pids:
    ctx[p]={}
    for arm,src in [('BASE5','BASE'),('RERANK5','RERANK'),('FUSE5','FUSE')]:
        ids=list(r[src][p]['top5_ids']); ctx[p][arm]={'ids':ids,'docs':[rows[c][0] for c in ids],'passages':[passage(c) for c in ids]}
    ids=[units[p]['A'][0],units[p]['B'][0]]; ctx[p]['ORACLE2']={'ids':ids,'docs':[rows[c][0] for c in ids],'passages':[passage(c) for c in ids]}
    ctx[p]['NO_CONTEXT']={'ids':[],'docs':[],'passages':[]}
# conflict batches per arm cap 4
def conf(arm,p,q):
    A=ctx[p][arm]; B=ctx[q][arm]
    return bool(set(A['ids'])&set(B['ids'])) or bool(set(A['docs'])&set(B['docs']))
gen_batches={}
for arm in ARMS:
    batches=[]
    for p in pids:
        placed=False
        for b in batches:
            if len(b)<4 and all(not conf(arm,p,q) for q in b): b.append(p); placed=True; break
        if not placed: batches.append([p])
    for b in batches:
        for i in range(len(b)):
            for j in range(i+1,len(b)): assert not conf(arm,b[i],b[j])
    gen_batches[arm]=batches
    print(arm,[len(b) for b in batches],batches)
json.dump({'arms':ARMS,'cap':4,'batches':gen_batches},open('p2r23_gen_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head_ref="""你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
head_none="""你是中文问答助手。请回答下面每个条目的 question。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 依据你已有的知识自然作答，不要编造不存在的名称/数字/事实；若不确定，用自然表述说明不确定；不要提及作答依据或编号。
3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ32","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
banned=['材料','passages','passage','检索','系统提示','未提供']
for h in [head_ref,head_none]:
    for w in banned: assert w not in h
d=pathlib.Path('p2r23_gen_prompts'); d.mkdir(exist_ok=True)
meta={'context_chars':{},'prompts':{}}
for arm in ARMS:
    head=head_none if arm=='NO_CONTEXT' else head_ref
    for bi,b in enumerate(gen_batches[arm],1):
        items=[]
        for p in b:
            it={'pid':p,'question':gold[p]['query']}
            if arm!='NO_CONTEXT': it['ref']=ctx[p][arm]['passages']
            items.append(it)
        fn=d/f'p2r23_gen_{arm}_{bi}.md'; fn.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
        txt=fn.read_text(encoding='utf-8')
        for p in b:
            assert gold[p]['answer'] not in txt
            if arm!='NO_CONTEXT': meta['context_chars'][f'{arm}|{p}']={'ids':ctx[p][arm]['ids'],'chunks':len(ctx[p][arm]['passages']),'chars':sum(len(s) for s in ctx[p][arm]['passages'])}
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
        meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r23_gen_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# context stats
for arm in ['BASE5','RERANK5','FUSE5','ORACLE2']:
    cs=[v['chars'] for k,v in meta['context_chars'].items() if k.startswith(arm+'|')]; print(arm,'chars',min(cs),max(cs),'n',len(cs))
