# -*- coding: utf-8 -*-
import json,pathlib,hashlib
OUT=pathlib.Path('.'); D=OUT/'sealed_b_author_prompts'; D.mkdir(exist_ok=True)
src=json.loads((OUT/'sealed_sources_b.json').read_text(encoding='utf-8'))
head=(OUT/'sealed_b_author_prompt_template.md').read_text(encoding='utf-8')
B=14; files=[]
for bi in range(0,len(src),B):
    chunk=src[bi:bi+B]; txt=head+'\n\n下面是本批源文本：\n'
    for x in chunk:
        txt+=f"\n===== {x['pid']} =====\n[文本1]\n{x['A']['text']}\n[文本2]\n{x['B']['text']}\n"
    p=D/f'author_prompt_{bi//B+1}.md'; p.write_text(txt,encoding='utf-8'); files.append(p)
manifest={'n_sources':len(src),'batch_size':B,'n_batches':len(files),'template_sha256':hashlib.sha256(head.encode()).hexdigest(),'prompt_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
(OUT/'sealed_b_author_prompt_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('batches',len(files),'sources',len(src))
