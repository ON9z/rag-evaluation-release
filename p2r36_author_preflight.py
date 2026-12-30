import json,hashlib,pathlib
pairs={x['pair_id']:x for x in json.load(open('p2r36_selected9.json',encoding='utf-8'))}
bat=json.load(open('p2r36_author_batches.json',encoding='utf-8'))['batches']; allp=sum(bat,[]); assert len(allp)==9 and set(allp)==set(pairs)
for bi,b in enumerate(bat,1):
    t=pathlib.Path(f'p2r36_author_prompts/p2r36_author_{bi}.md').read_text(encoding='utf-8')
    for pid in b: assert f'===== {pid} =====' in t and pairs[pid]['A_text'] in t and pairs[pid]['B_text'] in t
assert not list(pathlib.Path('.').glob('p2r36_author_reply_*.md'))
prot=['p2r36_prereg.md','p2r36_selected9.json','p2r36_candidate_pairs40.json','p2r36_relation_answers.json','p2r36_corpus_docs.json','rag_p2r36_corpus_bge.db']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r36_author_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('author preflight ok')
