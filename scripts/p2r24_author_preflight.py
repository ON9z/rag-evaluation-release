# -*- coding: utf-8 -*-
import json,hashlib,pathlib
pairs=json.load(open('p2r24_pairs16.json',encoding='utf-8')); pk={x['pair_id']:x for x in pairs}
bat=json.load(open('p2r24_author_batches.json',encoding='utf-8'))['batches']
allp=sum(bat,[]); assert len(allp)==16 and set(allp)==set(pk)
for bi,b in enumerate(bat,1):
    t=pathlib.Path(f'p2r24_author_prompts/p2r24_author_{bi}.md').read_text(encoding='utf-8')
    for pid in b:
        assert f'===== {pid} =====' in t and pk[pid]['A_text'] in t and pk[pid]['B_text'] in t
    assert '===== HQ' not in t
assert not list(pathlib.Path('.').glob('p2r24_author_reply_*.md'))
prot=['p2r24_prereg.md','p2r24_pairs16.json','p2r9b_ext_docs.json','p2r10_pairs40.json','p2r10_bank.json','rag_p2_arxiv_ext_bge_b.db']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'pairs_ok':True,'prompts_ok':True,'protected_hashes':h},'pass':True},open('p2r24_author_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('author preflight ok')
