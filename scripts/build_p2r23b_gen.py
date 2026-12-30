# -*- coding: utf-8 -*-
import json,sqlite3,pathlib,hashlib
pids=['HQ32','HQ33','HQ34','HQ35','HQ36','HQ38','HQ39','HQ40']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
gb=json.load(open('p2r23_gen_batches.json',encoding='utf-8'))['batches']
old=json.load(open('p2r23_gen_prompt_meta.json',encoding='utf-8'))['context_chars']
val={q['pid']:q for q in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
g=json.load(open('p2r16_gold_units.json',encoding='utf-8')); units={}
for u in g['units']: units.setdefault(u['pid'],{})[u['label']]=u['acceptable']
r=json.load(open('p2r16_results.json',encoding='utf-8'))['rows']
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); rows={cid-1:(doc,h or '',t) for cid,doc,h,t in con.execute('select id,doc_id,heading,text from chunks')}; con.close()
def passage(c): return (rows[c][1]+'\n'+rows[c][2] if rows[c][1] else rows[c][2])
def get_ref(arm,p):
    if arm=='NO_CONTEXT': return None
    if arm=='ORACLE2': ids=[units[p]['A'][0],units[p]['B'][0]]
    else: ids=list(r[{'BASE5':'BASE','RERANK5':'RERANK','FUSE5':'FUSE'}[arm]][p]['top5_ids'])
    return [passage(c) for c in ids]
head_ref="""你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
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
    for w in banned: assert w not in h,(w,h)
d=pathlib.Path('p2r23b_gen_prompts'); d.mkdir(exist_ok=True)
meta={'prompts':{}}
for arm in ARMS:
    head=head_none if arm=='NO_CONTEXT' else head_ref
    for bi,b in enumerate(gb[arm],1):
        items=[]
        for p in b:
            it={'pid':p,'question':val[p]['query']}
            if arm!='NO_CONTEXT': it['ref']=get_ref(arm,p)
            items.append(it)
        fn=d/f'p2r23b_gen_{arm}_{bi}.md'; txt=head+json.dumps(items,ensure_ascii=False,indent=1)+'\n'; fn.write_text(txt,encoding='utf-8')
        for p in b:
            assert val[p]['answer'] not in txt
            if arm!='NO_CONTEXT':
                assert old[f'{arm}|{p}']['ids']==([units[p]['A'][0],units[p]['B'][0]] if arm=='ORACLE2' else list(r[{'BASE5':'BASE','RERANK5':'RERANK','FUSE5':'FUSE'}[arm]][p]['top5_ids']))
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']: assert k not in txt
        meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r23b_gen_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('built',len(meta['prompts']))
