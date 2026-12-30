# -*- coding: utf-8 -*-
import json,re,subprocess,sys,pathlib
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
log=[]
def valid(path,exp):
    p=pathlib.Path(path)
    if not p.exists(): return False,'missing'
    t=p.read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    if not ms or not re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I): return False,'footer'
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S)
    arr=None
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0] and 'score' in v[0]: arr=v; break
        except Exception: pass
    if not arr: return False,'parse'
    if [x.get('jid') for x in arr]!=exp: return False,f'jid_mismatch:{len(arr)}'
    return True,'ok'
for bi,b in enumerate(jb,1):
    exp=[x['jid'] for x in b]; prompt=f'p2r18b_judge_prompts/p2r18b_judge_{bi}.md'
    rec={'batch':bi,'expected_first':exp[0],'attempts':[]}
    ok=False
    for att in (1,2):
        out=f'p2r18b_judge_reply_{bi}.md' if att==1 else f'p2r18b_judge_reply_{bi}_retry1.md'
        cmd=[sys.executable,'-X','utf8','wb_send_prompt.py','--prompt-file',prompt,'--out',out,'--model','hy4flash','--max-wait','300','--must-contain',exp[0]]
        r=subprocess.run(cmd,capture_output=True,text=True)
        v,why=valid(out,exp)
        rec['attempts'].append({'attempt':att,'rc':r.returncode,'valid':v,'why':why,'out':out})
        log.append(rec)
        print('batch',bi,'attempt',att,'valid',v,why,flush=True)
        if v:
            ok=True
            # if success on retry, copy retry to canonical out path
            if att==2:
                pathlib.Path(out).replace(f'p2r18b_judge_reply_{bi}.md')
            break
    if not ok:
        print('STOP batch',bi,'failed twice',flush=True); break
json.dump(log,open('p2r18b_judge_run_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
