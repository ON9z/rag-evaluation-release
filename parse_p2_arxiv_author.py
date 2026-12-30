# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3,hashlib,random
from definitions_v3 import N
OUT=pathlib.Path('.')
pairs=json.loads((OUT/'arxiv_source_pairs_560.json').read_text(encoding='utf-8'))
con=sqlite3.connect('rag_p2_arxiv_bge.db'); rows=con.execute('select id,doc_id,text from chunks').fetchall(); con.close()
texts={i:t for i,d,t in rows}  # DB 1-based id as pair source ids
chunks=[(i-1,d,t,N(t)) for i,d,t in rows]
def parse_file(p):
 s=p.read_text(encoding='utf-8'); best=None
 for m in re.finditer(r'\[\s*\{.*?\}\s*\]',s,flags=re.S):
  try:
   v=json.loads(m.group(0))
   if isinstance(v,list) and v and any(isinstance(x,dict) and ('quote1' in x or 'pid' in x) for x in v): best=v
  except Exception: pass
 if best is None:
  m=re.search(r'\[\s*\{.*\}\s*\]',s,flags=re.S)
  if m:
   try: best=json.loads(m.group(0))
   except Exception as e: print('parse err',p.name,str(e)[:80])
 return best or []
def lcs(a,b):
 a=N(a); b=N(b); m=0
 for i in range(len(a)):
  for j in range(i+m+1,len(a)+1):
   if a[i:j] in b: m=j-i
   else: break
 return m
valid=[]; invalid=[]; seen=set()
for bi in range(0,40):
 p=OUT/f'p2_arxiv_author_reply_{bi+1}.md'
 if not p.exists(): invalid.append((f'batch{bi+1}','missing_file')); continue
 arr=parse_file(p); batch_pairs=pairs[bi*14:(bi+1)*14]
 used_idx=set()
 for x in arr:
  q=str(x.get('query','')).strip(); ans=str(x.get('answer','')).strip(); q1=str(x.get('quote1','')).strip(); q2=str(x.get('quote2','')).strip()
  if not x.get('usable',True): invalid.append((x.get('pid'),'unusable')); continue
  n1=N(q1); n2=N(q2)
  # map by quotes within batch first, then all
  cand=[]
  for k,pair in enumerate(batch_pairs):
   if k in used_idx: continue
   t1=N(texts.get(pair['A_chunk_id'],'')); t2=N(texts.get(pair['B_chunk_id'],''))
   if n1 and n1 in t1 and n2 and n2 in t2: cand.append((k,pair))
  if not cand:
   for k,pair in enumerate(pairs):
    if pair['pid'] in seen: continue
    t1=N(texts.get(pair['A_chunk_id'],'')); t2=N(texts.get(pair['B_chunk_id'],''))
    if n1 and n1 in t1 and n2 and n2 in t2: cand.append((-1,pair)); break
  if not cand: invalid.append((x.get('pid'),'no_source_pair_match')); continue
  k,pair=cand[0]; used_idx.add(k)
  ok=True; reason=[]
  if not q: ok=False; reason.append('empty_query')
  if not (20<=len(n1)<=120): ok=False; reason.append(f'len1={len(n1)}')
  if not (20<=len(n2)<=120): ok=False; reason.append(f'len2={len(n2)}')
  if re.search(r'AR\d{3}|B\d{3}|H\d{2,3}|Q\d{2,3}|(?:^|[\s，。；：、])[AB](?:[\s，。；：、]|$)|第一段|第二段|材料|源文本',q): ok=False; reason.append('label')
  nq=N(q)
  if n1 and n1 in nq: ok=False; reason.append('q_contains_quote1')
  if n2 and n2 in nq: ok=False; reason.append('q_contains_quote2')
  l1=lcs(q,texts.get(pair['A_chunk_id'],'')); l2=lcs(q,texts.get(pair['B_chunk_id'],''))
  if max(l1,l2)>30: ok=False; reason.append(f'lcs={max(l1,l2)}')
  if pair['A_doc']==pair['B_doc']: ok=False; reason.append('same_doc')
  if ok:
   acc1=sorted(cid for cid,d,t,nt in chunks if d==pair['A_doc'] and n1 in nt)
   acc2=sorted(cid for cid,d,t,nt in chunks if d==pair['B_doc'] and n2 in nt)
   if not acc1 or not acc2: ok=False; reason.append('empty_acceptable')
  if ok and pair['pid'] not in seen:
   seen.add(pair['pid'])
   valid.append({'id':pair['pid'],'query':q,'gold_answer':ans,'gold_doc':pair['A_doc'],'gold_docs':[pair['A_doc'],pair['B_doc']],
    'required_quotes':[{'label':'A','doc_id':pair['A_doc'],'quote':q1,'acceptable_chunks':acc1},{'label':'B','doc_id':pair['B_doc'],'quote':q2,'acceptable_chunks':acc2}],
    'query_type':'multi_evidence','author':'deepseek_v4_flash_service_level','prompt_version':'sealed_b_author_prompt_template_v2','human_certified':False,'max_lcs':max(l1,l2),'model_pid':x.get('pid')})
  else: invalid.append((x.get('pid'),','.join(reason) or 'dup'))
print('valid',len(valid),'invalid',len(invalid),'invalid_rate',round(len(invalid)/560*100,2)); print('invalid sample',invalid[:15])
rng=random.Random(20261225); sel=valid[:]; rng.shuffle(sel); sel=sel[:480]; sel.sort(key=lambda x:x['id'])
(OUT/'p2_arxiv_queries.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in sel)+'\n',encoding='utf-8')
(OUT/'p2_arxiv_author_validation.json').write_text(json.dumps({'n_pairs':560,'n_valid':len(valid),'n_invalid':len(invalid),'invalid':invalid,'selected_n':len(sel),'selected_ids':[x['id'] for x in sel],'queries_sha256':hashlib.sha256((OUT/'p2_arxiv_queries.jsonl').read_bytes()).hexdigest()},ensure_ascii=False,indent=2),encoding='utf-8')
print('selected',len(sel),'hash',hashlib.sha256((OUT/'p2_arxiv_queries.jsonl').read_bytes()).hexdigest()[:12])
