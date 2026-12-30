# -*- coding: utf-8 -*-
"""P2R-6B: relation-judge all 394 unjudged candidate pairs whose both docs are outside p2r3_final24 docs."""
import json, pathlib, hashlib
OUT = pathlib.Path('.')
D = OUT / 'p2r6b_relation_prompts'; D.mkdir(exist_ok=True)
pool = json.load(open('p2r2_candidate_pool.json', encoding='utf-8'))['pairs']
rel = json.load(open('p2r2_relation_results_all.json', encoding='utf-8'))['results']
docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
fin = json.load(open('p2r3_final24.json', encoding='utf-8'))
findocs = {x['A_doc'] for x in fin} | {x['B_doc'] for x in fin}
unjudged = [x for x in pool if x['pair_id'] not in rel and x['A_doc'] not in findocs and x['B_doc'] not in findocs]
unjudged.sort(key=lambda x: x['pair_id'])
print('unjudged outside final24', len(unjudged))
HEAD = open('p2r2_relation_prompts/p2r2_relation_prompt_1.md', encoding='utf-8').read().split('下面是被审 pair：', 1)[0] + '下面是被审 pair：\n'
assert hashlib.sha256(HEAD.encode('utf-8')).hexdigest()[:16] == '12ed5e4375bdc4d0'
B = 15
for bi in range(0, len(unjudged), B):
    part = unjudged[bi:bi + B]; rows = []
    for x in part:
        a, b = docs[x['A_doc']], docs[x['B_doc']]
        rows.append(f"===== {x['pair_id']} =====\n[TITLE1] {a['title']}\n[TEXT1]\n{a['text']}\n\n[TITLE2] {b['title']}\n[TEXT2]\n{b['text']}\n")
    (D / f'p2r6b_relation_prompt_{bi // B + 1}.md').write_text(HEAD + '\n'.join(rows), encoding='utf-8')
json.dump({'n_items': len(unjudged), 'batch_size': B, 'n_batches': (len(unjudged) + B - 1) // B,
           'input_ids_sha256': hashlib.sha256('\n'.join(x['pair_id'] for x in unjudged).encode()).hexdigest(),
           'prompt_head_sha256': hashlib.sha256(HEAD.encode()).hexdigest()},
          open('p2r6b_relation_prompts_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('batches', (len(unjudged) + B - 1) // B)
