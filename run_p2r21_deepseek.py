# -*- coding: utf-8 -*-
import json,re,subprocess,sys,pathlib
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
ADV=r'C:/Users/<USER>\finagent\scripts\_ask_advisor.py'
def valid(path,exp):
    p=pathlib.Path(path)
    if not p.exists(): return False,'missing'
    t=p.read_text(encoding='utf-8')
    if 'model=deepseek-v4-flash' not in t.split('\n',1)[0]: return False,'model_header'
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and all(isinstance(x,dict) and 'jid' in x and 'score' in x for x in v): arr=v; break
        except Exception: pass
    if not arr: return False,'parse'
    if [x.get('jid') for x in arr]!=exp: return False,f'jid_mismatch:{len(arr)}'
    req={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'}
    for x in arr:
        if set(x)!=req or x['score'] not in (0,1,2): return False,'schema'
    return True,'ok'
log=[]
for cond in ['D0','D2','D1']:
    for bi,b in enumerate(jb,1):
        exp=[x['jid'] for x in b]
        if cond=='D0': prompt=f'p2r17c_judge_prompts/p2r17c_judge_prompt_{bi}.md'
        elif cond=='D2': prompt=f'p2r21_judge_prompts/p2r21_judge_ctx_old_{bi}.md'
        else: prompt=f'p2r21_judge_prompts/p2r21_judge_ctx_new_{bi}.md'
        rec={'cond':cond,'batch':bi,'expected_first':exp[0],'attempts':[]}; ok=False
        for att in (1,2):
            out=f'p2r21_judge_reply_{cond}_{bi}.md' if att==1 else f'p2r21_judge_reply_{cond}_{bi}_retry1.md'
            cmd=[sys.executable,'-X','utf8',ADV,'--domain','other','--prompt-file',prompt,'--out',out,'--max-tokens','32000']
            r=subprocess.run(cmd,capture_output=True,text=True)
            v,why=valid(out,exp)
            rec['attempts'].append({'attempt':att,'rc':r.returncode,'valid':v,'why':why,'out':out,'stderr_tail':(r.stderr or '')[-200:]})
            print(cond,'batch',bi,'attempt',att,'valid',v,why,'rc',r.returncode,flush=True)
            if v:
                ok=True
                if att==2: pathlib.Path(out).replace(f'p2r21_judge_reply_{cond}_{bi}.md')
                break
        log.append(rec); json.dump(log,open('p2r21_deepseek_run_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
        if not ok:
            print('STOP',cond,bi,'failed twice',flush=True); sys.exit(1)
print('ALL_DEEPSEEK_DONE',flush=True)
