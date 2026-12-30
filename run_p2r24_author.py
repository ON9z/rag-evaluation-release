# -*- coding: utf-8 -*-
import json,re,subprocess,sys,pathlib
bat=json.load(open('p2r24_author_batches.json',encoding='utf-8'))['batches']; log=[]
def parse_reply(path,exp):
    p=pathlib.Path(path)
    if not p.exists(): return None,'missing'
    t=p.read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    if not ms or not re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I): return None,'footer'
    blocks=re.findall(r'```(?:json)?\s*(\[.*?\])\s*```',t,flags=re.S)+re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S)
    arr=None
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and all(isinstance(x,dict) and set(x)=={'pid','usable','query','answer','quote1','quote2','note'} for x in v): arr=v; break
        except Exception: pass
    if not arr: return None,'parse'
    if [x['pid'] for x in arr]!=exp: return None,f'pid_mismatch:{len(arr)}'
    return arr,'ok'
answers={}
for bi,b in enumerate(bat,1):
    prompt=f'p2r24_author_prompts/p2r24_author_{bi}.md'; rec={'batch':bi,'expected':b,'attempts':[]}; ok=False
    for att in (1,2):
        out=f'p2r24_author_reply_{bi}.md' if att==1 else f'p2r24_author_reply_{bi}_retry1.md'
        cmd=[sys.executable,'-X','utf8','wb_send_prompt.py','--prompt-file',prompt,'--out',out,'--model','hy4flash','--max-wait','300','--must-contain',b[0]]
        r=subprocess.run(cmd,capture_output=True,text=True)
        arr,why=parse_reply(out,b)
        rec['attempts'].append({'attempt':att,'rc':r.returncode,'valid':arr is not None,'why':why,'out':out,'stderr_tail':(r.stderr or '')[-200:]})
        print('author batch',bi,'attempt',att,'valid',arr is not None,why,'rc',r.returncode,flush=True)
        if arr is not None:
            ok=True
            if att==2: pathlib.Path(out).replace(f'p2r24_author_reply_{bi}.md')
            for x in arr: answers[x['pid']]=x
            break
    log.append(rec); json.dump(log,open('p2r24_author_run_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
    if not ok:
        print('STOP author batch',bi,flush=True); sys.exit(1)
assert len(answers)==16
json.dump({'n':16,'answers':answers},open('p2r24_author_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('AUTHOR_DONE',flush=True)
