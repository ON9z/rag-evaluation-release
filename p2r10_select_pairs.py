# -*- coding: utf-8 -*-
import json,re,pathlib,random,hashlib
OUT=pathlib.Path('.')
pool=json.load(open('p2r10_candidate_pool.json',encoding='utf-8'))
pairs=pool['pairs']; by={x['pair_id']:x for x in pairs}
def parse_arr(path):
 s=path.read_text(encoding='utf-8'); s=s.split('## 顾问答复',1)[-1] if '## 顾问答复' in s else s
 blocks=re.findall(r'```(?:json)?\s*(\[.*?\])\s*```',s,flags=re.S)+re.findall(r'\[\s*\{.*?\}\s*\]',s,flags=re.S)
 for b in reversed(blocks):
  try:
   v=json.loads(b)
   if isinstance(v,list) and v and isinstance(v[0],dict) and 'pair_id' in v[0]: return v
  except Exception: pass
 return []
res={}; counts=[]
for i in range(1,27):
 p=OUT/f'p2r10_relation_reply_{i}.md'
 if not p.exists(): counts.append((i,0)); continue
 arr=parse_arr(p); counts.append((i,len(arr)))
 for x in arr:
  pid=str(x.get('pair_id','')).strip()
  if pid in by:
   rel=x.get('related'); rel=rel.strip().lower()=='true' if isinstance(rel,str) else bool(rel)
   res[pid]={'related':rel,'connection':str(x.get('connection','')),'reason':str(x.get('reason',''))}
missing=sorted(set(by)-set(res)); yes=sorted([by[p] for p,v in res.items() if v['related']],key=lambda x:x['pair_id'])
print('counts',counts); print('expected',len(by),'parsed',len(res),'missing',len(missing),'yes',len(yes))
json.dump({'meta':{'expected_n':len(by),'parsed_n':len(res),'missing_n':len(missing),'missing':missing,'yes_n':len(yes),'pool_sha256':pool['meta']['pool_sha256']},'results':res},open('p2r10_relation_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if missing: raise SystemExit('missing relation results')
if len(yes)<40: raise SystemExit(f'ABORT yes<40: {len(yes)}')
SEED=20261239
def sample(cap,N=40):
 rng=random.Random(SEED); order=yes[:]; rng.shuffle(order); used={}; ch=[]
 for x in order:
  if len(ch)>=N: break
  if used.get(x['A_doc'],0)>=cap or used.get(x['B_doc'],0)>=cap: continue
  ch.append(x); used[x['A_doc']]=used.get(x['A_doc'],0)+1; used[x['B_doc']]=used.get(x['B_doc'],0)+1
 return ch,used
ch,used=sample(2); cap=2
if len(ch)<40: ch,used=sample(3); cap=3
if len(ch)<40: raise SystemExit(f'ABORT cap3<40: {len(ch)}')
out=[]
for i,x in enumerate(ch,1):
 out.append({'pid':f'HQ{i:02d}','pair_id':x['pair_id'],'A_doc':x['A_doc'],'B_doc':x['B_doc'],'topic_batches':x['topic_batches'],'cos':x['cos'],'relation_yes_connection':res[x['pair_id']]['connection'],'A_title':x['A_title'],'A_text':x['A_text'],'B_title':x['B_title'],'B_text':x['B_text']})
docs={x['A_doc'] for x in out}|{x['B_doc'] for x in out}
meta={'seed':SEED,'n':len(out),'cap_used':cap,'max_doc_use':max(used.values()),'docs':len(docs),'relation_yes_total':len(yes),'pair_overlap_old':0,'pairs_sha256':hashlib.sha256(json.dumps(out,sort_keys=True,ensure_ascii=False).encode()).hexdigest()}
json.dump(out,open('p2r10_pairs40.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(meta,open('p2r10_pairs40_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('selected',len(out),meta)
