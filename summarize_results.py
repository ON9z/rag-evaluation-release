# -*- coding: utf-8 -*-
import json, sqlite3, pathlib, re, random
import numpy as np
OUT=pathlib.Path(__file__).resolve().parent
DBMAP={
 'baseline_minilm128_1000': ('rag.db','results.json'),
 'minilm512_1000': ('rag_1000_emb512.db','results_1000_emb512.json'),
 'minilm512_500': ('rag_500_emb512.db','results_500_emb512.json'),
 'bge_small_500': ('rag_500_bge.db','results_500_bge.json'),
}
qs={q['id']:q for q in (json.loads(l) for l in (OUT/'queries_v2.jsonl').read_text(encoding='utf-8').splitlines() if l.strip())}
norm=lambda s: re.sub(r'\s+',' ',s.lower()).strip()
def boot(vals, n=2000, seed=1):
    rng=np.random.default_rng(seed); a=np.asarray(vals,dtype=float); idx=rng.integers(0,len(a),size=(n,len(a)))
    means=a[idx].mean(axis=1)
    return round(float(a.mean())*100,2), round(float(np.percentile(means,2.5))*100,2), round(float(np.percentile(means,97.5))*100,2)
for label,(db,resf) in DBMAP.items():
    if not (OUT/resf).exists(): print('missing',resf); continue
    con=sqlite3.connect(OUT/db)
    chunks={r[0]-1:(r[1],r[2]) for r in con.execute('select id,doc_id,text from chunks')}
    con.close()
    res=json.loads((OUT/resf).read_text(encoding='utf-8'))
    print('\n###',label)
    for name in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if name not in res: continue
        details=res[name]['details']
        doc5=[]; ev5=[]; ch5=[]; mrr=[]
        for d in details:
            q=qs[d['id']]; gold=q['gold_doc']; kw=norm(q['gold_keyword'])
            doc5.append(1.0 if d['first_gold_rank'] and d['first_gold_rank']<=5 else 0.0)
            ev5.append(1.0 if d['evidence_hit@5'] else 0.0)
            ids=d.get('top5_ids',[])
            ch5.append(1.0 if any(chunks[i][0]==gold and kw in norm(chunks[i][1]) for i in ids) else 0.0)
            mrr.append(1.0/d['first_gold_rank'] if d['first_gold_rank'] else 0.0)
        print(name, 'doc5',boot(doc5),'ev5',boot(ev5),'chunk5',boot(ch5),'mrr',round(sum(mrr)/len(mrr),3))
