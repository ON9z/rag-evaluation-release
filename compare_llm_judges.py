# -*- coding: utf-8 -*-
import json, pathlib, collections
OUT=pathlib.Path(__file__).resolve().parent
hy={r['jid']:r for r in json.loads((OUT/'answer_judge_wb_results.json').read_text(encoding='utf-8'))}
mm={r['jid']:r for r in json.loads((OUT/'answer_judge_minimax_results.json').read_text(encoding='utf-8'))}
jids=sorted(set(hy)&set(mm))
def qwk(a,b,K=4):
    n=len(a); mat=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): mat[int(x)][int(y)]+=1
    w=[[((i-j)**2)/((K-1)**2) for j in range(K)] for i in range(K)]
    num=sum(w[i][j]*mat[i][j] for i in range(K) for j in range(K)); den=0
    hi=[sum(mat[i]) for i in range(K)]; hj=[sum(mat[i][j] for i in range(K)) for j in range(K)]
    for i in range(K):
        for j in range(K): den+=w[i][j]*hi[i]*hj[j]/n
    return 1-num/den if den else 1.0
def agree(field,vals=None):
    pairs=[(hy[j][field],mm[j][field]) for j in jids]
    n=len(pairs); eq=sum(a==b for a,b in pairs)
    return eq,n,round(eq/n*100,1)
out={}
for field in ['correctness','faithfulness','citation','abstain_correct']:
    eq,n,rate=agree(field); out[field]={'exact_agree':eq,'n':n,'pct':rate}
    a=[hy[j][field] for j in jids]; b=[mm[j][field] for j in jids]
    if field=='correctness':
        out[field]['qwk']=round(qwk(a,b,4),3)
        out[field]['within1']=sum(abs(int(x)-int(y))<=1 for x,y in zip(a,b))
    if field=='citation': out[field]['qwk']=round(qwk(a,b,3),3)
    if field=='faithfulness': out[field]['qwk']=round(qwk(a,b,3),3)
out['disagreements']=[{'jid':j,'arm':hy[j]['arm'],'query':hy[j]['query_id'],
  'hy4_corr':hy[j]['correctness'],'mm_corr':mm[j]['correctness'],
  'hy4_faith':hy[j]['faithfulness'],'mm_faith':mm[j]['faithfulness'],
  'hy4_cit':hy[j]['citation'],'mm_cit':mm[j]['citation'],
  'hy4_abst':hy[j]['abstain_correct'],'mm_abst':mm[j]['abstain_correct']}
  for j in jids if any(hy[j][f]!=mm[j][f] for f in ['correctness','faithfulness','citation','abstain_correct'])]
(OUT/'judge_agreement.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
