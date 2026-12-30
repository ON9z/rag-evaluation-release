# -*- coding: utf-8 -*-
import hashlib, pathlib, json, glob
files = ['p2r3_prereg.md', 'p2r3_pairs36.json', 'p2r3_pairs36_meta.json', 'p2r3_author_prompts_meta.json',
         'p2r3_author_reply_1.md', 'p2r3_author_reply_2.md', 'p2r3_author_reply_3.md',
         'p2r3_author_reply_4.md', 'p2r3_author_reply_5.md', 'p2r3_pilot_validation.json',
         'p2r3_semantic_prompts_meta.json', 'p2r3_semantic_audit_results.json', 'p2r3_final24.json',
         'p2r3_pilot_report.md', 'p2r3_build_pairs.py', 'build_p2r3_author_prompts.py',
         'validate_p2r3_pilot.py', 'build_p2r3_semantic_audit.py', 'eval_p2r3_semantic_gate.py',
         'wb_send_prompt.py', 'advisor_reply_p2r3.md', 'worker_p2r3_audit.md', 'worker_authorability_prefilter.md', 'p2r3_pilot_report.md']
out = {}
for f in files:
    p = pathlib.Path(f)
    if not p.exists():
        for alt in [pathlib.Path('p2r3_author_prompts') / f, pathlib.Path('p2r3_semantic_prompts') / f]:
            if alt.exists(): p = alt; break
    if p.exists():
        out[f] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}
for pat in ['p2r3_author_prompts/*.md', 'p2r3_semantic_prompts/*.md', 'p2r3_semantic_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        out[str(p).replace('\\', '/')] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}
json.dump(out, open('p2r3_manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('manifest entries', len(out))
