# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3,unicodedata,hashlib,random,collections
from definitions_v3 import N
OUT=pathlib.Path('.')
src={x['pid']:x for x in json.loads((OUT/'sealed_sources_b.json').read_text(encoding='utf-8'))}
con=sqlite3.connect('rag_expanded_bge_v2.db'); chunks=con.execute('select id,doc_id,text from chunks').fetchall(); con.close()
chunks=[(i-1,d,t,N(t)) for i,d,t in chunks]
def parse_file(fn):
    s=(OUT/fn).read_text(encoding='utf-8'); tail=s.rsplit('## 顾问答复',1)[-1]
    best=None
    for m in re.finditer(r'\[\s*\{.*?\}\s*\]',tail,flags=re.S):
        try:
            v=json.loads(m.group(0))
            if isinstance(v,list) and v and any(isinstance(x,dict) and 'pid' in x for x in v): best=v
        except Exception: pass
    if best is None:
        m=re.search(r'\[\s*\{.*\}\s*\]',tail,flags=re.S)
        if m:
            try: best=json.loads(m.group(0))
            except Exception as e: print('parse err',fn,e)
    return best or []
def lcs(a,b):
    a=N(a); b=N(b); m=0
    for i in range(len(a)):
        for j in range(i+m+1,len(a)+1):
            if a[i:j] in b: m=j-i
            else: break
    return m
allitems={}
for i in range(1,11):
    fn=f'sealed_b_author_reply_{i}.md'
    if not (OUT/fn).exists(): continue
    arr=parse_file(fn); print(fn,'items',len(arr))
    for x in arr:
        pid=x.get('pid') or x.get('id')
        if pid in src and pid not in allitems: allitems[pid]=x
print('parsed unique',len(allitems))
valid=[]; invalid=[]
for pid,pair in src.items():
    x=allitems.get(pid)
    if not x: invalid.append((pid,'missing')); continue
    if not x.get('usable',True): invalid.append((pid,'unusable')); continue
    q=str(x.get('query','')).strip(); ans=str(x.get('answer','')).strip(); q1=str(x.get('quote1','')).strip(); q2=str(x.get('quote2','')).strip()
    t1=N(pair['A']['text']); t2=N(pair['B']['text']); n1=N(q1); n2=N(q2)
    ok=True; reason=[]
    if not q: ok=False; reason.append('empty_query')
    if not q1 or n1 not in t1: ok=False; reason.append('quote1_mismatch')
    if not q2 or n2 not in t2: ok=False; reason.append('quote2_mismatch')
    if not (20<=len(n1)<=120): ok=False; reason.append(f'len1={len(n1)}')
    if not (20<=len(n2)<=120): ok=False; reason.append(f'len2={len(n2)}')
    if re.search(r'H\d{2,3}|Q\d{2,3}|(?:^|[\s，。；：、])[AB](?:[\s，。；：、]|$)|第一段|第二段|材料|源文本',q): ok=False; reason.append('label')
    nq=N(q)
    if n1 and n1 in nq: ok=False; reason.append('q_contains_quote1')
    if n2 and n2 in nq: ok=False; reason.append('q_contains_quote2')
    l1=lcs(q,pair['A']['text']); l2=lcs(q,pair['B']['text'])
    if max(l1,l2)>30: ok=False; reason.append(f'lcs={max(l1,l2)}')
    if pair['A']['doc_id']==pair['B']['doc_id']: ok=False; reason.append('same_doc')
    # acceptable chunks in each unit doc + outside
    if ok:
        acc1=sorted(cid for cid,d,t,nt in chunks if d==pair['A']['doc_id'] and n1 in nt)
        acc2=sorted(cid for cid,d,t,nt in chunks if d==pair['B']['doc_id'] and n2 in nt)
        out1=sum(1 for cid,d,t,nt in chunks if d!=pair['A']['doc_id'] and n1 in nt)
        out2=sum(1 for cid,d,t,nt in chunks if d!=pair['B']['doc_id'] and n2 in nt)
        if not acc1 or not acc2: ok=False; reason.append('empty_acceptable')
    if ok:
        valid.append({'pid':pid,'query':q,'gold_answer':ans,'gold_doc':pair['A']['doc_id'],'gold_docs':[pair['A']['doc_id'],pair['B']['doc_id']],
            'required_quotes':[{'label':'A','doc_id':pair['A']['doc_id'],'quote':q1,'acceptable_chunks':acc1},{'label':'B','doc_id':pair['B']['doc_id'],'quote':q2,'acceptable_chunks':acc2}],
            'query_type':'multi_evidence','author':'service_level_deepseek_v4_flash','prompt_version':'sealed_b_author_prompt_template_v2',
            'human_certified':False,'human_blind':False,'max_lcs':max(l1,l2),'outside_occurrences':[out1,out2]})
    else: invalid.append((pid,','.join(reason)))
print('valid',len(valid),'invalid',len(invalid)); print('invalid sample',invalid[:10])
# deterministic random select 120
rng=random.Random(20261224); sel=valid[:]; rng.shuffle(sel); sel=sel[:120]; sel.sort(key=lambda x:x['pid'])
if len(sel)<120: print('WARNING fewer than 120 valid; still writing',len(sel))
(OUT/'sealed_b_queries.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in sel)+'\n',encoding='utf-8')
(OUT/'sealed_b_author_validation.json').write_text(json.dumps({'n_author_parsed':len(allitems),'n_valid':len(valid),'n_invalid':len(invalid),'invalid':invalid,'selected_n':len(sel),'selected_pids':[x['pid'] for x in sel],'queries_sha256':hashlib.sha256((OUT/'sealed_b_queries.jsonl').read_bytes()).hexdigest()},ensure_ascii=False,indent=2),encoding='utf-8')
print('selected',len(sel))
