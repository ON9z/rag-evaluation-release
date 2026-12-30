# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3,collections
from definitions_v3 import N
OUT=pathlib.Path('.')
pairs={p['pid']:p for p in json.loads((OUT/'p2r_pilot_pairs24.json').read_text(encoding='utf-8'))}
con=sqlite3.connect('rag_p2_arxiv_bge.db'); rows=con.execute('select id,doc_id,text from chunks').fetchall(); con.close()
chunks=[(i-1,d,t,N(t)) for i,d,t in rows]
def parse(fn):
 s=OUT/fn and (OUT/fn).read_text(encoding='utf-8'); best=None
 for m in re.finditer(r'\[\s*\{.*?\}\s*\]',s,flags=re.S):
  try:
   v=json.loads(m.group(0))
   if isinstance(v,list) and v and 'pid' in v[0]: best=v
  except Exception: pass
 if best is None:
  m=re.search(r'\[\s*\{.*\}\s*\]',s,flags=re.S)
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
items={}
for i in [1,2,3]:
 arr=parse(f'p2r_pilot_reply_{i}.md'); print(i,len(arr))
 for x in arr:
  pid=x.get('pid') or x.get('id'); items[pid]=x
valid=[]; invalid=[]
for pid,p in pairs.items():
 x=items.get(pid)
 if not x: invalid.append((pid,'missing')); continue
 q=str(x.get('query','')).strip(); ans=str(x.get('answer','')).strip(); q1=str(x.get('quote1','')).strip(); q2=str(x.get('quote2','')).strip()
 if not x.get('usable',True): invalid.append((pid,'unusable:'+str(x.get('note',''))[:60])); continue
 t1=p['A_text']; t2=p['B_text']; n1=N(q1); n2=N(q2); oka=p['A_doc']; okb=p['B_doc']
 ok=True; reason=[]
 if not q: ok=False; reason.append('empty_q')
 if not n1 or n1 not in N(t1): ok=False; reason.append('quote1_mismatch')
 if not n2 or n2 not in N(t2): ok=False; reason.append('quote2_mismatch')
 if not 20<=len(n1)<=120: ok=False; reason.append(f'len1={len(n1)}')
 if not 20<=len(n2)<=120: ok=False; reason.append(f'len2={len(n2)}')
 if re.search(r'PP\d{2}|AR\d{3}|B\d{3}|(?:^|[\s，。；：、])[AB](?:[\s，。；：、]|$)|第一段|第二段|材料|摘要|论文|原文',q): ok=False; reason.append('label')
 nq=N(q)
 if n1 and n1 in nq: ok=False; reason.append('q_contains_q1')
 if n2 and n2 in nq: ok=False; reason.append('q_contains_q2')
 if max(lcs(q,t1),lcs(q,t2))>30: ok=False; reason.append('lcs>30')
 if oka==okb: ok=False; reason.append('same_doc')
 nqmarks=q.count('？')+q.count('?')
 if nqmarks>1: ok=False; reason.append(f'question_marks={nqmarks}')
 if re.search(r'另外|此外|同时|以及.*\?|并且.*\?',q): reason.append('connector_check')
 if ok:
  acc1=sorted(cid for cid,d,t,nt in chunks if d==oka and n1 in nt)
  acc2=sorted(cid for cid,d,t,nt in chunks if d==okb and n2 in nt)
  if not acc1 or not acc2: ok=False; reason.append('quote_not_in_any_chunk')
 if ok: valid.append({**x,'pid':pid,'A_doc':oka,'B_doc':okb,'quote1':q1,'quote2':q2,'acc1':acc1,'acc2':acc2})
 else: invalid.append((pid,','.join(reason)))
print('valid',len(valid),'invalid',len(invalid),'invalid_rate',round(len(invalid)/24*100,1)); print('invalid',invalid)
for x in valid: print(x['pid'],x['query'],'| qmarks',x['query'].count('？')+x['query'].count('?'),'|',x['quote1'][:40],'||',x['quote2'][:40])
json.dump({'valid_n':len(valid),'invalid_n':len(invalid),'valid':valid,'invalid':invalid},open('p2r_pilot_validation.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
