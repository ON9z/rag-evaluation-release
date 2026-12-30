# -*- coding: utf-8 -*-
import json,re,subprocess,sys,pathlib
gb=json.load(open('p2r25_gen_batches.json',encoding='utf-8'))['batches']
ADV=r'C:/Users/<USER>\finagent\scripts\_ask_advisor.py'
def parse_reply(path,exp):
    p=pathlib.Path(path)
    if not p.exists(): return None,'missing'
    t=p.read_text(encoding='utf-8')
    if 'model=deepseek-v4-flash' not in t.split('\n',1)[0]: return None,'model_header'
    bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and all(isinstance(x,dict) and set(x)=={'pid','answer'} for x in v): arr=v; break
        except Exception: pass
    if not arr: return None,'parse'
    if [x['pid'] for x in arr]!=exp: return None,f'pid_mismatch:{len(arr)}'
    if any(not isinstance(x['answer'],str) or not x['answer'].strip() for x in arr): return None,'empty'
    return arr,'ok'
log=[]; answers={}
for arm in gb:
    for bi,b in enumerate(gb[arm],1):
        prompt=f'p2r25_gen_prompts/p2r25_gen_{arm}_{bi}.md'
        rec={'arm':arm,'batch':bi,'expected':b,'attempts':[]}; ok=False
        for att in (1,2):
            out=f'p2r25_gen_reply_{arm}_{bi}.md' if att==1 else f'p2r25_gen_reply_{arm}_{bi}_retry1.md'
            cmd=[sys.executable,'-X','utf8',ADV,'--domain','other','--prompt-file',prompt,'--out',out,'--max-tokens','32000']
            r=subprocess.run(cmd,capture_output=True,text=True)
            arr,why=parse_reply(out,b)
            rec['attempts'].append({'attempt':att,'rc':r.returncode,'valid':arr is not None,'why':why,'out':out,'stderr_tail':(r.stderr or '')[-500:],'stdout_tail':(r.stdout or '')[-300:]})
            print(arm,bi,'attempt',att,'valid',arr is not None,why,'rc',r.returncode,flush=True)
            if arr is not None:
                ok=True
                if att==2: pathlib.Path(out).replace(f'p2r25_gen_reply_{arm}_{bi}.md')
                for x in arr: answers.setdefault(arm,{})[x['pid']]=x['answer']
                break
        log.append(rec); json.dump(log,open('p2r25_gen_run_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
        if not ok:
            print('STOP',arm,bi,'failed twice',flush=True); sys.exit(1)
allans={'arms':list(gb),'answers':{arm:{p:{'query':None,'answer':answers[arm][p]} for p in sorted(answers[arm])} for arm in answers}}
# fill queries
val={p:{'query':x['query']} for p,x in json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers'].items()}
for arm in allans['answers']:
    for p in allans['answers'][arm]: allans['answers'][arm][p]['query']=val[p]['query']
assert all(len(allans['answers'][a])==10 for a in allans['answers'])
json.dump(allans,open('p2r25_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
# exposure flags
banned=['材料','passages','passage','检索','系统提示','未提供','arm','ORACLE','gold','rubric','score','judge','acceptable','正确答案']
flags={}
for arm in allans['answers']:
    for p,d in allans['answers'][arm].items():
        hit=[w for w in banned if w in d['answer']]
        if hit: flags.setdefault(arm,{})[p]=hit
json.dump({'banned':banned,'flags':flags,'n_hits':sum(len(v) for v in flags.values())},open('p2r25_exposure_flags.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('GEN_DONE flags',sum(len(v) for v in flags.values()),flags,flush=True)
