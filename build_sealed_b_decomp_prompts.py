# -*- coding: utf-8 -*-
import json,pathlib,hashlib
OUT=pathlib.Path('.'); D=OUT/'sealed_b_decomp_prompts'; D.mkdir(exist_ok=True)
qs=[json.loads(l) for l in open('sealed_b_queries.jsonl',encoding='utf-8') if l.strip()]
head=(OUT/'sealed_b_decomp_prompt_template.md').read_text(encoding='utf-8')
B=8; files=[]
for bi in range(0,len(qs),B):
    chunk=[{'id':q['pid'],'query':q['query']} for q in qs[bi:bi+B]]
    txt=head+'\n\n'+json.dumps(chunk,ensure_ascii=False,indent=1)
    p=D/f'decomp_prompt_{bi//B+1}.md'; p.write_text(txt,encoding='utf-8'); files.append(p)
manifest={'n_queries':len(qs),'batch_size':B,'n_batches':len(files),'template_sha256':hashlib.sha256(head.encode()).hexdigest(),'prompt_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
(OUT/'sealed_b_decomp_prompt_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('batches',len(files),'queries',len(qs))
