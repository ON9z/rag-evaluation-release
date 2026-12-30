# -*- coding: utf-8 -*-
"""Check embedding/reranker token lengths and truncation for chunk DBS."""
import sqlite3, sys, pathlib, json
from transformers import AutoTokenizer
ROOT=pathlib.Path(__file__).resolve().parent
def stats(db, tokdir):
    c=sqlite3.connect(ROOT/db)
    texts=[r[0] for r in c.execute('select text from chunks')]
    c.close()
    tok=AutoTokenizer.from_pretrained(str(ROOT/tokdir), local_files_only=True)
    lens=sorted(len(tok(t, truncation=False, add_special_tokens=True)['input_ids']) for t in texts)
    n=len(lens)
    return {'n':n,'max':lens[-1],'p50':lens[n//2],'p90':lens[int(.9*n)],'over_512':sum(x>512 for x in lens),'over_504':sum(x>504 for x in lens)}
if __name__=='__main__':
    out={}
    for db in ['rag_300_bge_v2.db','rag_500_bge_v2.db','rag_500_ov0_bge_v2.db','rag_800_bge_v2.db']:
        p=ROOT/db
        if not p.exists(): continue
        out[db]={'bge_small':stats(db,'models/bge-small-zh-v1.5'),'mmarco_reranker':stats(db,'models/mmarco-reranker')}
    print(json.dumps(out,ensure_ascii=False,indent=2))
    (ROOT/'chunk_token_check.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
