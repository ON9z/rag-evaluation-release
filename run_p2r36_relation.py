# -*- coding: utf-8 -*-
import json,re,subprocess,sys,pathlib
ADV=r'C:/Users/<USER>\finagent\scripts\_ask_advisor.py'; meta=json.load(open('p2r36_relation_prompt_meta.json',encoding='utf-8'))['prompts']
def valid(path,exp):
    p=pathlib.Path(path)
    if not p.exists(): return None,'missing'
    t=p.read_text(encoding='utf-8')
    if 'model=deepseek-v4-flash' not in t.split('\n',1)[0]: return None,'model_header'
    bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and all(isinstance(x,dict) and set(x)=={'pair_id','related','connection'} for x in v): arr=v; break
        except Exception: pass
    if not arr: return None,'parse'
    if [x['pair_id'] for x in arr]!=exp: return None,f'pid_mismatch:{len(arr)}'
    return arr,'ok'
log=[]; out={}
for bi,(fn,m) in enumerate(meta.items(),1):
    exp=m['pids']; rec={'batch':bi,'attempts':[]}; ok=False
    for att in (1,2):
        of=f'p2r36_relation_reply_{bi}.md' if att==1 else f'p2r36_relation_reply_{bi}_retry1.md'
        r=subprocess.run([sys.executable,'-X','utf8',ADV,'--domain','other','--prompt-file',f'p2r36_relation_prompts/{fn}','--out',of,'--max-tokens','32000'],capture_output=True,text=True)
        arr,why=valid(of,exp); rec['attempts'].append({'attempt':att,'rc':r.returncode,'valid':arr is not None,'why':why,'out':of})
        print('rel',bi,'attempt',att,'valid',arr is not None,why,flush=True)
        if arr is not None:
            ok=True
            if att==2: pathlib.Path(of).replace(f'p2r36_relation_reply_{bi}.md')
            for x in arr: out[x['pair_id']]=x
            break
    log.append(rec); json.dump(log,open('p2r36_relation_run_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
    if not ok: print('STOP rel',bi,flush=True); sys.exit(1)
json.dump({'n':len(out),'results':out},open('p2r36_relation_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
rels=[x for k,x in out.items() if k.startswith('P2R36P')]
print('REL_DONE n',len(rels),'yes',sum(1 for x in rels if x['related']),'ctrl',out.get('CTRL_POS'),out.get('CTRL_NEG'),flush=True)
