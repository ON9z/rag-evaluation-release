import json,hashlib,pathlib
pairs=json.load(open('p2r35_pairs20.json',encoding='utf-8')); pk={x['pair_id']:x for x in pairs}
bat=json.load(open('p2r35_author_batches.json',encoding='utf-8'))['batches']
allp=sum(bat,[]); assert len(allp)==20 and set(allp)==set(pk) and len(bat)==5 and all(len(b)==4 for b in bat)
for bi,b in enumerate(bat,1):
    t=pathlib.Path(f'p2r35_author_prompts/p2r35_author_{bi}.md').read_text(encoding='utf-8')
    for pid in b: assert f'===== {pid} =====' in t and pk[pid]['A_text'] in t and pk[pid]['B_text'] in t
    assert '===== P2R27' not in t and '===== P2R24' not in t
assert not list(pathlib.Path('.').glob('p2r35_author_reply_*.md'))
prot=['p2r35_prereg.md','p2r35_pairs20.json','p2r9b_ext_docs.json','p2r10_pairs40.json','p2r10_bank.json','p2r24_pairs16.json','p2r35_corpus_docs.json','p2r35_corpus_db_meta.json','rag_p2r35_corpus_bge.db','rag_p2_arxiv_ext_bge_b.db']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'pairs_ok':True,'prompts_ok':True,'protected_hashes':h},'pass':True},open('p2r35_author_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('author preflight ok')
