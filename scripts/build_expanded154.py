# -*- coding: utf-8 -*-
"""Build 154-doc corpus: existing 77 docs in original order + 77 sampled distractors appended."""
import os, json, pathlib, sqlite3, build_corpus as bc
ROOT=pathlib.Path(r'C:/Users/<USER>'); OUT=pathlib.Path(__file__).resolve().parent
def docpath(doc_id):
    if doc_id.startswith('finagent/'): return ROOT/doc_id
    if doc_id.startswith('factor-falsification/'): return ROOT/doc_id
    if doc_id.startswith('futures_thesis/'):
        return pathlib.Path(r'D:\Documents\Downloads\thesis_results_20261030')/doc_id.split('/',1)[1]
    return ROOT/doc_id
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
existing=[r[0] for r in con.execute('select doc_id from chunks group by doc_id order by min(id)')]
con.close()
new_names=[x.strip() for x in (OUT/'distractor_docs_154.txt').read_text(encoding='utf-8').splitlines() if x.strip()]
docs=[(d,docpath(d)) for d in existing]
docs += [('finagent/docs/'+n, ROOT/'finagent'/'docs'/n) for n in new_names]
assert len(docs)==154 and all(p.exists() for _,p in docs), (len(docs),[d for d,p in docs if not p.exists()][:5])
bc.listed_docs=lambda: docs
bc.build()
print('built docs',len(docs))
