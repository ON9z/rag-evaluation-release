# -*- coding: utf-8 -*-
"""Deterministic relation-judge expansion (only if initial 240 relation-yes <96)."""
import json, pathlib, random, hashlib
OUT = pathlib.Path('.')
D = OUT / 'p2r2_relation_prompts'; D.mkdir(exist_ok=True)
pool = json.load(open('p2r2_candidate_pool.json', encoding='utf-8'))
docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
first = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))
first_ids = {x['pair_id'] for x in first['pairs']}
rest = [x for x in pool['pairs'] if x['pair_id'] not in first_ids]
rng = random.Random(20261229)
sample = rng.sample(rest, min(240, len(rest)))
items = []
for x in sample:
    a, b = docs[x['A_doc']], docs[x['B_doc']]
    items.append({**x, 'A_title': a['title'], 'A_text': a['text'], 'B_title': b['title'], 'B_text': b['text']})
json.dump({'meta': {'seed': 20261229, 'n': len(items), 'source_pool_sha256': pool['meta']['pool_sha256']}, 'pairs': items},
          open('p2r2_relation_sample_expand.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
HEAD = open('p2r2_relation_prompts/p2r2_relation_prompt_1.md', encoding='utf-8').read().split('下面是被审 pair：', 1)[0] + '下面是被审 pair：\n'
# verify head identical to original meta hash
head_sha = hashlib.sha256(HEAD.encode('utf-8')).hexdigest()
print('expanded_sample', len(items), 'head_sha', head_sha[:16])
B = 15
n0 = 16
for bi in range(0, len(items), B):
    part = items[bi:bi + B]
    rows = []
    for x in part:
        rows.append(f"===== {x['pair_id']} =====\n[TITLE1] {x['A_title']}\n[TEXT1]\n{x['A_text']}\n\n[TITLE2] {x['B_title']}\n[TEXT2]\n{x['B_text']}\n")
    p = D / f'p2r2_relation_prompt_{n0 + bi // B + 1}.md'
    p.write_text(HEAD + '\n'.join(rows), encoding='utf-8')
print('expand batches written', (len(items) + B - 1) // B)
