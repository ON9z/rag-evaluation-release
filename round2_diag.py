# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, re, sys, importlib.util
import numpy as np
OUT=pathlib.Path(__file__).resolve().parent
DB=OUT/'rag_500_bge.db'
# load run_eval helpers
spec=importlib.util.spec_from_file_location('re', OUT/'run_eval.py'); re_mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(re_mod)
from sentence_transformers import SentenceTransformer
norm=lambda s: re.sub(r'\s+',' ',s.lower()).strip()
con=sqlite3.connect(DB)
rows=con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
con.close()
chunks={r[0]-1:{'doc_id':r[1],'heading':r[2],'text':r[3]} for r in rows}
embs=np.stack([np.frombuffer(r[4],dtype=np.float32) for r in rows]); embs/=np.maximum(np.linalg.norm(embs,axis=1,keepdims=True),1e-9)
bm=re_mod.BM25([c['text'] for c in chunks.values()])
bi=SentenceTransformer(str(OUT/'models'/'bge-small-zh-v1.5'),device='cpu'); bi.max_seq_length=512
qs=[json.loads(l) for l in (OUT/'queries.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
qvecs=bi.encode(['为这个句子生成表示以用于检索相关文章：'+q['query'] for q in qs],normalize_embeddings=True)
report=[]
for qi,q in enumerate(qs):
    kw=norm(q['gold_keyword'])
    gold_ids=[i for i,c in chunks.items() if c['doc_id']==q['gold_doc'] and kw in norm(c['text'])]
    # all chunks containing keyword
    all_kw=[i for i,c in chunks.items() if kw in norm(c['text'])]
    sims=embs@qvecs[qi]; dense=[int(i) for i in np.argsort(-sims)[:50]]
    bmtop=[i for i,_ in bm.top(q['query'],50)]
    score={}
    for rank,i in enumerate(dense,1): score[i]=score.get(i,0)+1/(60+rank)
    for rank,i in enumerate(bmtop,1): score[i]=score.get(i,0)+1/(60+rank)
    hy=[i for i,_ in sorted(score.items(), key=lambda x:(-x[1],x[0]))[:50]]
    def rank_in(lst,i): return (lst.index(i)+1) if i in lst else None
    # best gold chunk rank in each list
    def best_rank(lst):
        rs=[rank_in(lst,i) for i in gold_ids if rank_in(lst,i)]
        return min(rs) if rs else None
    rec={'id':q['id'],'query':q['query'],'kw':q['gold_keyword'],'gold_chunks':gold_ids,'n_kw_chunks':len(all_kw),
         'gold_chunk_rank_dense':best_rank(dense),'gold_chunk_rank_bm25':best_rank(bmtop),'gold_chunk_rank_hybrid':best_rank(hy),
         'gold_in_top50_hybrid':bool(best_rank(hy)),'dense_in50':bool(best_rank(dense)),'bm25_in50':bool(best_rank(bmtop))}
    if q['id'] in ('q02','q16','q28'):
        rec['gold_chunk_detail']=[{'id':i,'heading':chunks[i]['heading'],'chars':len(chunks[i]['text']),'text':chunks[i]['text'][:500]} for i in gold_ids]
    report.append(rec)
print('gold chunk recall@50 by hybrid:', sum(r['gold_in_top50_hybrid'] for r in report), '/', len(report))
for r in report:
    if r['id'] in ('q02','q16','q28') or not r['gold_in_top50_hybrid']:
        print(json.dumps(r,ensure_ascii=False))
(OUT/'round2_candidate_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
