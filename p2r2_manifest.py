# -*- coding: utf-8 -*-
"""Record P2R-2 frozen artifact hashes."""
import hashlib, pathlib, json, glob
files = ['p2r2_prereg.md', 'p2r2_candidate_pool.json', 'p2r2_relation_sample.json',
         'p2r2_relation_sample_expand.json', 'p2r2_relation_results_all.json',
         'p2r2_pilot_pairs24.json', 'p2r2_pilot_pairs24_meta.json',
         'p2r2_author_prompts_meta.json', 'p2r2_relation_prompts_meta.json',
         'p2r2_author_prompt_1.md', 'p2r2_author_prompt_2.md', 'p2r2_author_prompt_3.md',
         'p2r2_author_reply_1.md', 'p2r2_author_reply_2.md', 'p2r2_author_reply_3.md',
         'p2r2_pilot_validation.json', 'p2r2_semantic_prompts_meta.json',
         'p2r2_semantic_audit_results.json', 'p2r2_semantic_ds_results.json', 'p2r2_pilot_report.md',
         'eval_p2r2_semantic_gate.py', 'validate_p2r2_pilot.py', 'build_p2r2_author_prompts.py',
         'build_p2r2_semantic_audit.py', 'wb_send_prompt.py', 'p2r2_build_pool.py',
         'p2r2_build_relation_prompts.py', 'p2r2_build_relation_expand.py', 'select_p2r2_pilot.py']
out = {}
for f in files:
    p = pathlib.Path(f)
    if not p.exists():
        # allow author prompts in subdir
        p2 = pathlib.Path('p2r2_author_prompts') / f
        if p2.exists():
            p = p2
    if p.exists():
        out[f] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}
# add semantic prompt batches and replies if present
for pat in ['p2r2_semantic_prompts/*.md', 'p2r2_semantic_reply_*.md', 'p2r2_semantic_ds_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        out[str(p).replace('\\', '/')] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}
json.dump(out, open('p2r2_manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('manifest entries', len(out))
for k, v in out.items():
    if k in ('p2r2_prereg.md', 'p2r2_pilot_pairs24.json', 'p2r2_author_prompts_meta.json'):
        print(k, v['sha256'][:16])
