# -*- coding: utf-8 -*-
import subprocess,sys,json,pathlib,time
OUT=pathlib.Path('.')
qs=json.load(open('p2r9_queries.json',encoding='utf-8'))
start=int(sys.argv[1]); end=int(sys.argv[2])
for i in range(start,end+1):
 q=qs[i-1]; out=OUT/f'p2r9_batch_{i}.json'
 if out.exists() and out.stat().st_size>100:
  print(i,'exists',flush=True); continue
 cmd=[sys.executable,'-X','utf8',r'C:/Users/<USER>\finagent\scripts\_ds_search.py','--query',q,'--count','20','--content','--json','--out',str(out)]
 try:
  r=subprocess.run(cmd,capture_output=True,text=True,timeout=180)
  print(i,'rc',r.returncode,'size',out.stat().st_size if out.exists() else 0,flush=True)
 except Exception as e: print(i,'ERR',e,flush=True)
