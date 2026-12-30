# -*- coding: utf-8 -*-
import json,pathlib,sqlite3,re,collections,statistics
import numpy as np
from transformers import AutoTokenizer
OUT=pathlib.Path('.')
con=sqlite3.connect('rag_p2_fresh_bge.db'); rows=con.execute('select id,doc_id,heading,text,embedding from chunks').fetchall(); con.close()
docs=collections.defaultdict(list)
for i,d,h,t,b in rows: docs[d].append((i,h,t))
nchunks=len(rows)
# token lengths BGE tokenizer
tok=AutoTokenizer.from_pretrained(str(OUT/'models'/'bge-small-zh-v1.5'))
lens=[]; heading_only=0; table_ratio=[]; code_ratio=[]
for i,d,h,t,b in rows:
    lens.append(len(tok.encode(t,add_special_tokens=True)))
    if all((not ln.strip()) or ln.lstrip().startswith('#') for ln in t.splitlines()): heading_only+=1
    table_ratio.append(sum(1 for ln in t.splitlines() if ln.count('|')>=2)/max(1,len(t.splitlines())))
    code_ratio.append(t.count('```')/max(1,len(t.splitlines())))
def pct(a,p): return sorted(a)[int(p*(len(a)-1))]
per_doc=collections.Counter({d:len(v) for d,v in docs.items()})
# embedding cosine max cross old DB and within fresh docs
old=sqlite3.connect('rag_expanded_bge_v2.db'); old_rows=old.execute('select doc_id,embedding from chunks').fetchall(); old.close()
old_mat=np.stack([np.frombuffer(b,dtype=np.float32) for _,b in old_rows]); old_mat/=np.maximum(np.linalg.norm(old_mat,axis=1,keepdims=True),1e-9)
fresh_mat=np.stack([np.frombuffer(b,dtype=np.float32) for _,_,_,_,b in rows]); fresh_mat/=np.maximum(np.linalg.norm(fresh_mat,axis=1,keepdims=True),1e-9)
sims=fresh_mat@old_mat.T
maxcross=sims.max(axis=1); ncross_hi=int((maxcross>0.95).sum()); ncross_90=int((maxcross>0.90).sum())
# within-fresh doc max cross-doc similarity
docc=np.zeros(len(rows),dtype=object)
for j,(i,d,h,t,b) in enumerate(rows): docc[j]=d
# sample top high pairs? compute for docs via max cross using matmul chunks within fresh; 4294^2=18M okay
sf=fresh_mat@fresh_mat.T; np.fill_diagonal(sf,-1)
# mask same-doc pairs to find cross-doc near duplicates
maxcrossdoc=[]
for j in range(len(rows)):
    mask=np.array([docc[k]!=docc[j] for k in range(len(rows))])
    maxcrossdoc.append(float(sf[j][mask].max()) if mask.any() else 0.0)
nwithin_hi=int(sum(1 for x in maxcrossdoc if x>0.95)); nwithin_90=int(sum(1 for x in maxcrossdoc if x>0.90))
# doc families by normalized heading/title
fam=collections.Counter()
for d,v in docs.items():
    first=v[0][1] or ''
    f=re.sub(r'\d{4}-\d{2}-\d{2}|\d{8}|\d+','',first).strip()[:40]
    fam[f]+=1
out={'n_docs':len(docs),'n_chunks':nchunks,'chunks_per_doc':{'min':min(per_doc.values()),'p25':pct(list(per_doc.values()),.25),'median':statistics.median(per_doc.values()),'p75':pct(list(per_doc.values()),.75),'max':max(per_doc.values())},
     'token_len':{'min':min(lens),'p25':pct(lens,.25),'median':statistics.median(lens),'p75':pct(lens,.75),'max':max(lens),'gt512':sum(1 for x in lens if x>512)},
     'heading_only_chunks_in_db':heading_only,'table_line_ratio_mean':round(statistics.mean(table_ratio),3),'code_line_ratio_mean':round(statistics.mean(code_ratio),3),
     'embedding_cross_old_db':{'max_cosine_overall':round(float(maxcross.max()),4),'chunks_gt0.95':ncross_hi,'chunks_gt0.90':ncross_90},
     'embedding_within_fresh_cross_doc':{'max_cosine_overall':round(max(maxcrossdoc),4),'chunks_gt0.95':nwithin_hi,'chunks_gt0.90':nwithin_90},
     'doc_family_heading_prefix_top':fam.most_common(10),'n_unique_heading_prefixes':len(fam)}
open('p2_fresh_corpus_audit.json','w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps(out,ensure_ascii=False,indent=2))
