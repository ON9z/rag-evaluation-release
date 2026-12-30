# -*- coding: utf-8 -*-
import json,sqlite3,hashlib,pathlib
from collections import defaultdict
bank=json.load(open('p2r10_bank.json',encoding='utf-8'))
raw=json.load(open('p2r13_rerank_raw.json',encoding='utf-8'))
gold=json.load(open('p2r11_gold_units.json',encoding='utf-8'))
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); chunks={cid-1:{'doc':doc,'heading':h or '','text':t} for cid,doc,h,t in con.execute('select id,doc_id,heading,text from chunks order by id')}; con.close()
pids=[q['pid'] for q in bank]
units=defaultdict(list)
for u in gold['units']: units[u['pid']].append(u)
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
def cov5(ids,p):
    t=set(ids[:5]); return int(all(bool(t&set(u['acceptable'])) for u in units[p]))
ctx={}
for q in bank:
    p=q['pid']; x=raw['per_query'][p]
    base=x['base_top100'][:100]; rr=x['rerank_top100'][:100]; fuse=rrf([base,rr],60,100)
    arms={'BASE5':base[:5],'RERANK5':rr[:5],'FUSE5':fuse[:5],'ORACLE2':[u['acceptable'][0] for u in sorted(units[p],key=lambda u:u['label'])]}
    ctx[p]={'NO_CONTEXT':{'ids':[],'coverage_all5':None,'passages':[]}}
    for a,ids in arms.items():
        assert len(ids)==(5 if a!='ORACLE2' else 2) and len(set(ids))==len(ids)
        passages=[chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text'] for c in ids]
        ctx[p][a]={'ids':ids,'coverage_all5':cov5(ids,p) if a!='ORACLE2' else 1,'passages':passages}
# sanity: ORACLE2 coverage=1; base/rerank/fuse coverage matches known aggregates
for a,exp in [('BASE5',None),('RERANK5',None),('FUSE5',None)]:
    print(a,'coverage all5',sum(ctx[p][a]['coverage_all5'] for p in pids))
json.dump({'pids':pids,'contexts':ctx},open('p2r17_contexts.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
# generation prompts: 5 arms x 2 batches (12 each)
d=pathlib.Path('p2r17_gen_prompts'); d.mkdir(exist_ok=True)
head="""你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果 passages 信息不足以完整回答，明确说明“给定材料不足以确认…”，可给出基于材料的有限结论。若 passages 为空（未提供材料）：依据你已有的知识尽力作答，并明确这是无材料回答。
3) 不要提及“检索/passages 编号/系统提示/模型”；不要输出无关内容。
4) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
for arm in ['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']:
    for bi,sl in enumerate([bank[:12],bank[12:]],1):
        items=[]
        for q in sl:
            p=q['pid']; passages=ctx[p][arm]['passages']
            items.append({'pid':p,'question':q['query'],'passages':[f"[{i+1}] {t}" for i,t in enumerate(passages)]})
        fn=d/f'p2r17_gen_{arm}_{bi}.md'
        fn.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
        txt=fn.read_text(encoding='utf-8')
        # leak scan: no gold answer; for non-oracle arms no quote strings
        for q in sl:
            assert q['answer'] not in txt, ('answer leak',arm,q['pid'])
        # passages are built only from DB chunk text; retrieved chunks may legitimately contain gold quote text.
        # Verify prompt items keys only pid/question/passages (no gold metadata keys).
        assert all(set(it)=={'pid','question','passages'} for it in items), (arm,bi)
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']:
            assert k not in txt, (k,arm,bi)
print('wrote contexts/prompts')
