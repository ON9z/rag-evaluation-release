# -*- coding: utf-8 -*-
import subprocess,sys,json,pathlib,time,re,hashlib
OUT=pathlib.Path('.')
queries=[
 "site:arxiv.org/abs cs.CL 2025 retrieval augmented generation",
 "site:arxiv.org/abs cs.IR 2025 dense retrieval reranking",
 "site:arxiv.org/abs cs.CL 2025 question answering benchmark",
 "site:arxiv.org/abs cs.CL 2025 large language model evaluation",
 "site:arxiv.org/abs cs.LG 2025 transformer language model training",
 "site:arxiv.org/abs cs.CL 2025 machine translation multilingual",
 "site:arxiv.org/abs cs.CL 2025 summarization text generation",
 "site:arxiv.org/abs cs.CL 2025 reasoning chain of thought",
 "site:arxiv.org/abs cs.IR 2025 recommendation search ranking",
 "site:arxiv.org/abs cs.CL 2025 prompt engineering alignment",
 "site:arxiv.org/abs cs.LG 2025 knowledge graph representation",
 "site:arxiv.org/abs cs.CL 2025 conversational agents dialogue",
 "site:arxiv.org/abs cs.CL 2025 code generation program synthesis",
 "site:arxiv.org/abs cs.LG 2025 reinforcement learning optimization",
 "site:arxiv.org/abs cs.CL 2025 multimodal vision language",
 "site:arxiv.org/abs q-fin 2025 financial text analysis",
 "site:arxiv.org/abs cs.IR 2025 information retrieval evaluation",
 "site:arxiv.org/abs cs.CL 2025 text embedding representation",
]
allres={}
for i,q in enumerate(queries,1):
 out=OUT/f'ds_arxiv_batch_{i}.json'
 if not out.exists():
  cmd=[sys.executable,'-X','utf8',r'C:/Users/<USER>\finagent\scripts\_ds_search.py','--query',q,'--count','20','--content','--json','--out',str(out)]
  r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
  print(i,'rc',r.returncode,len(out.read_bytes()) if out.exists() else 0,flush=True)
 try:
  d=json.loads(out.read_text(encoding='utf-8'))
  for x in d.get('results',[]):
   url=x.get('url',''); summ=x.get('summary','')
   if 'arxiv.org/abs/' in url and summ:
    pid=url.rstrip('/').split('/')[-1]
    allres[pid]={'pid':pid,'url':url,'title':x.get('title',''),'text':summ,'date':x.get('date')}
 except Exception as e: print('parse err',i,e)
 print('total unique',len(allres),flush=True)
pathlib.Path('arxiv_public_corpus_raw.json').write_text(json.dumps(list(allres.values()),ensure_ascii=False,indent=2),encoding='utf-8')
print('saved',len(allres))
