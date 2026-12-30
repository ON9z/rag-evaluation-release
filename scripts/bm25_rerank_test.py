# -*- coding: utf-8 -*-
import os, pathlib, sqlite3, json, time, re
import numpy as np
from sentence_transformers import CrossEncoder, SentenceTransformer
import importlib.util
OUT=pathlib.Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('re',OUT/'run_eval.py'); re_mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(re_mod)
DB=OUT/'rag_500_bge.db'; QUERIES=OUT/os.environ.get('RAG_QUERIES','queries.jsonl'); PREFIX=os.environ.get('RAG_OUT_PREFIX','bm25_rerank')
con=sqlite3.connect(DB); rows=con.execute('select id,doc_id,text,embedding from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc_id':r[1],'text':r[2]} for r in rows}
texts=[c['text'] for c in chunks.values()]
embs=np.stack([np.frombuffer(r[3],dtype=np.float32) for r in rows]); embs/=np.maximum(np.linalg.norm(embs,axis=1,keepdims=True),1e-9)
bm=re_mod.BM25(texts)
bi=SentenceTransformer(str(OUT/'models'/'bge-small-zh-v1.5'),device='cpu'); bi.max_seq_length=512
qs=[json.loads(l) for l in QUERIES.read_text(encoding='utf-8').splitlines() if l.strip()]
qv=bi.encode(['为这个句子生成表示以用于检索相关文章：'+q['query'] for q in qs],normalize_embeddings=True)
ce=CrossEncoder(str(OUT/'models'/'mmarco-reranker'),device='cpu')
def run(kind):
    res=[]
    for i,q in enumerate(qs):
        t=time.perf_counter()
        if kind=='bm25':
            cands=bm.top(q['query'],50)
            ids=[x[0] for x in cands]
        else:
            sims=embs@qv[i]; ids=[int(x) for x in np.argsort(-sims)[:50]]
        scores=ce.predict([(q['query'],chunks[j]['text']) for j in ids],batch_size=32,show_progress_bar=False)
        ranked=sorted(zip(ids,[float(x) for x in scores]),key=lambda x:-x[1])
        res.append((ranked,(time.perf_counter()-t)*1000))
    return res
for kind in ['bm25','dense']:
    r=run(kind); m,_=re_mod.eval_method(kind, r, chunks, qs)
    # add chunk_hit
    hits=[]; mrr=[]; e5=[]
    for (ids,_),q in zip(r,qs):
        ids2=[x[0] for x in ids][:5]; kw=re_mod.norm(q['gold_keyword']) if hasattr(re_mod,'norm') else q['gold_keyword'].lower()
        hits.append(1 if any(chunks[j]['doc_id']==q['gold_doc'] and q['gold_keyword'].lower() in chunks[j]['text'].lower() for j in ids2) else 0)
    print(kind, {k:m[k] for k in ['doc_hit@1','doc_hit@5','doc_hit@10','mrr@10','evidence_hit@1','evidence_hit@5','latency_ms']}, 'chunk5', round(100*sum(hits)/len(hits),2))
