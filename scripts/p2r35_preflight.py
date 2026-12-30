import json,hashlib,pathlib
files=['p2r35_prereg.md','p2r35_fetch_meta.json','p2r35_corpus_docs.json','p2r35_pairs20.json','p2r35_author_preflight.json']
out={f:{'sha256':hashlib.sha256(open(f,'rb').read()).hexdigest(),'bytes':pathlib.Path(f).stat().st_size} for f in files}
for pat in ['p2r35_raw/*.xml','p2r35_author_prompts/*.md','p2r35_author_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r35_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out))
