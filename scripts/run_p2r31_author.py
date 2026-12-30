# -*- coding: utf-8 -*-
import json,re,subprocess,sys,pathlib
ADV=r'C:/Users/<USER>\finagent\scripts\_ask_advisor.py'; bat=json.load(open('p2r31_author_batches.json',encoding='utf-8'))['batches']
def parse_reply(path,exp):
    p=pathlib.Path(path)
    if not p.exists(): return None,'missing'
    t=p.read_text(encoding='utf-8')
    if 'model=deepseek-v4-flash' not in t.split('\n',1)[0]: return None,'model_header'
    bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and all(isinstance(x,dict) and set(x)=={'pid','usable','query','answer','quote1','quote2','note'} for x in v): arr=v; break
        except Exception: pass
    if not arr: return None,'parse'
    if [x['pid'] for x in arr]!=exp: return None,f'pid_mismatch:{len(arr)}'
    return arr,'ok'
log=[]; answers={}
for bi,b in enumerate(bat,1):
    prompt=f'p2r31_author_prompts/p2r31_author_{bi}.md'; rec={'batch':bi,'expected':b,'attempts':[]}; ok=False
    for att in (1,2):
        out=f'p2r31_author_reply_{bi}.md' if att==1 else f'p2r31_author_reply_{bi}_retry1.md'
        r=subprocess.run([sys.executable,'-X','utf8',ADV,'--domain','other','--prompt-file',prompt,'--out',out,'--max-tokens','32000'],capture_output=True,text=True)
        arr,why=parse_reply(out,b)
        rec['attempts'].append({'attempt':att,'rc':r.returncode,'valid':arr is not None,'why':why,'out':out,'stderr_tail':(r.stderr or '')[-300:]})
        print('author',bi,'attempt',att,'valid',arr is not None,why,'rc',r.returncode,flush=True)
        if arr is not None:
            ok=True
            if att==2: pathlib.Path(out).replace(f'p2r31_author_reply_{bi}.md')
            for x in arr: answers[x['pid']]=x
            break
    log.append(rec); json.dump(log,open('p2r31_author_run_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
    if not ok: print('STOP author',bi,flush=True); sys.exit(1)
assert len(answers)==20
json.dump({'n':20,'answers':answers},open('p2r31_author_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('AUTHOR_DONE',flush=True)
