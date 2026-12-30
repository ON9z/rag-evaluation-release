# -*- coding: utf-8 -*-
import json,re,unicodedata
pairs={x['pair_id']:x for x in json.load(open('p2r36_selected9.json',encoding='utf-8'))}
ans=json.load(open('p2r36_author_answers.json',encoding='utf-8'))['answers']
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
def lcs_len(a,b):
    # longest common substring
    m=0; dp=[0]*(len(b)+1)
    for i in range(1,len(a)+1):
        cur=[0]*(len(b)+1)
        ai=a[i-1]
        for j in range(1,len(b)+1):
            if ai==b[j-1]: cur[j]=dp[j-1]+1; m=max(m,cur[j])
        dp=cur
    return m
labels=['文本1','文本2','文本一','文本二','上述','该摘要','本文','文中','第一篇','第二篇','P2R36C','摘要']
res={}
for pid,p in pairs.items():
    x=ans[pid]; rec={'pid':pid,'usable':x['usable'],'checks':{}}
    if not x['usable']:
        rec['status']='excluded_unusable'; rec['note']=x['note']; res[pid]=rec; continue
    q=x['query']; a=x['answer']; q1=x['quote1']; q2=x['quote2']; reasons=[]
    for key,txt in [('quote1',q1),('quote2',q2)]:
        raw=len(txt); nw=len(N(txt))
        ok=20<=nw<=80 and raw<=100
        rec['checks'][key+'_len']={'raw':raw,'nonwhite':nw,'ok':ok}
        if not ok: reasons.append(key+'_len')
    inA=N(q1) in N(p['A_text']); inB=N(q2) in N(p['B_text'])
    rec['checks']['quote1_in_A']=inA; rec['checks']['quote2_in_B']=inB
    if not inA: reasons.append('quote1_not_in_A')
    if not inB: reasons.append('quote2_not_in_B')
    # quotes must not come only from title (must be in abstract body)
    absA=N(p['A_text'][len(p['A_title']):]); absB=N(p['B_text'][len(p['B_title']):])
    inAbsA=N(q1) in absA; inAbsB=N(q2) in absB
    rec['checks']['quote1_in_abstract']=inAbsA; rec['checks']['quote2_in_abstract']=inAbsB
    if not inAbsA: reasons.append('quote1_title_only')
    if not inAbsB: reasons.append('quote2_title_only')
    qmarks=q.count('？')+q.count('?')
    endq=q.rstrip().endswith(('？','?'))
    oneq=(qmarks==1 and endq)
    badchars=[c for c in ['。','！','!','；',';','\n'] if c in q]
    qlen=len(q); qlen_ok=qlen<=120
    rec['checks']['query']={'qmarks':qmarks,'endq':endq,'oneq':oneq,'badchars':badchars,'len':qlen,'len_ok':qlen_ok}
    if not oneq: reasons.append('query_marks')
    if badchars: reasons.append('query_punct')
    if not qlen_ok: reasons.append('query_len')
    lab=[l for l in labels if l in q]
    rec['checks']['query_labels']=lab
    if lab: reasons.append('query_label')
    alab=[l for l in labels if l in a]
    rec['checks']['answer_labels']=alab
    if alab: reasons.append('answer_label')
    if not a.strip(): reasons.append('answer_empty')
    l1=lcs_len(N(q),N(q1)); l2=lcs_len(N(q),N(q2))
    rec['checks']['lcs_q_q1']=l1; rec['checks']['lcs_q_q2']=l2
    if l1>15 or l2>15: reasons.append('query_quote_lcs')
    rec['reasons']=reasons; rec['status']='pass' if not reasons else 'excluded_deterministic'
    res[pid]=rec
passp=[p for p in pairs if res[p]['status']=='pass']
summary={s:sum(1 for v in res.values() if v['status']==s) for s in ['pass','excluded_unusable','excluded_deterministic']}
out={'summary':summary,'pass_pids':passp,'items':res}
json.dump(out,open('p2r36_deterministic_gate.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('summary',summary,'pass',passp)
for p in pairs:
    r=res[p]
    if r['status']!='pass': print('EXCL',p,r['status'],r.get('note',''),r.get('reasons'))
