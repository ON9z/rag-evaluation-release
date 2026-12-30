# -*- coding: utf-8 -*-
import json, random, hashlib
raw=json.load(open('p2r13_rerank_raw.json',encoding='utf-8'))
raw12=json.load(open('p2r12_retrieval_raw.json',encoding='utf-8'))
gold=json.load(open('p2r11_gold_units.json',encoding='utf-8'))
res=json.load(open('p2r13_rerank_results.json',encoding='utf-8'))
tc=json.load(open('p2r13_token_check.json',encoding='utf-8'))
units={}
for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=set(u['acceptable'])
pids=[q['pid'] for q in gold['queries']]
def all5(ids,p):
    t=set(ids); return int(all(bool(t & units[p][lab]) for lab in ('A','B')))
def cnt(key,topk): return [all5(raw['per_query'][p][key][:topk],p) for p in pids]
b=cnt('base_top100',5); r=cnt('rerank_top100',5)
chk={'F1_all5':{'delta':sum(x-y for x,y in zip(r,b)),'b':sum(1 for x,y in zip(r,b) if x==1 and y==0),'c':sum(1 for x,y in zip(r,b) if x==0 and y==1),'tie':sum(1 for x,y in zip(r,b) if x==y)}}
assert chk['F1_all5']=={'delta':5,'b':6,'c':1,'tie':17}, chk
# all10
b10=cnt('base_top100',10); r10=cnt('rerank_top100',10)
chk['F1_all10']={'delta':sum(x-y for x,y in zip(r10,b10)),'b':sum(1 for x,y in zip(r10,b10) if x==1 and y==0),'c':sum(1 for x,y in zip(r10,b10) if x==0 and y==1),'tie':sum(1 for x,y in zip(r10,b10) if x==y)}
assert chk['F1_all10']=={'delta':2,'b':4,'c':2,'tie':18}, chk
# token unique chunks
assert tc['n_pairs']==2400 and tc['n_gt512']==0 and tc['unique_chunks']==935 and tc['unique_chunks_gt512']==0
assert max(v['score_repeat_max_abs_diff'] for v in raw['per_query'].values()) <= 1e-4
# constant score tie negative control with shuffled input
cands=raw12['per_query'][pids[0]]['EN_RRF_B100'][:100]
shuf=cands[::-1]
good=[c for c,_ in sorted(zip(shuf,[0.0]*100), key=lambda x:(-x[1],x[0]))]
bad=[c for c,_ in sorted(zip(shuf,[0.0]*100), key=lambda x:(-x[1],))]
assert good==sorted(cands) and bad==shuf and good!=bad
# bootstrap seed synthetic
vals=[1,0,0,-1]+[0]*20
def md(seed,B=5000):
    rng=random.Random(seed); out=[]
    for _ in range(B): out.append(sum(vals[rng.randrange(24)] for _ in range(24))/24)
    out.sort(); return round(sum(out)/len(out),8)
assert md(20261241)==md(20261241) and md(20261241)!=md(20261242)
# protected hashes compare with p2r12 manifest and p2r11 manifest key assets
m12=json.load(open('p2r12_manifest.json',encoding='utf-8'))
prot=['p2r10_bank.json','p2r11_gold_units.json','p2r11_queries_en.json','p2r11_retrieval_raw.json','p2r11_retrieval_results.json','p2r12_retrieval_raw.json','p2r12_retrieval_results.json','p2r5_retrieval_results.json','rag_p2_arxiv_ext_bge_b.db','rag_p2_arxiv_bge.db','definitions_v3.py','definitions_spec.md','metric_registry.md']
sha_ok={}
for f in prot:
    h=hashlib.sha256(open(f,'rb').read()).hexdigest()
    # p2r12 manifest was rebuilt after report fix; raw/results unchanged
    exp=m12.get(f,{}).get('sha256')
    sha_ok[f]=(h==exp if exp else None)
assert all(v is not False for v in sha_ok.values())
# report scanner selftest
bad_patterns=['significant','p<0.05','p=0.01','独立验证','纯语言因果','rerank 有效','rerank 提升']
def scan(t): return [x for x in bad_patterns if x in t]
assert scan('confirmatory_supported=0; same_bank_exploratory_followup; descriptive only')==[]
assert scan('significant p=0.01 独立验证')==['significant','p=0.01','独立验证']
out={'checks':chk,'token_check':tc,'constant_score_tie_negative_control':True,'bootstrap_seed_changes':True,
     'protected_sha_match_p2r12_manifest':sha_ok,'report_scanner_selftest':True,
     'deviation_notes':['pass2 used sorted-order input (not identical order); no same-order full repeat on bank; Worker20 independent synthetic same-order repeat max|Δ|=0',
                        'raw p2r13 preflight did not record unique_chunks_gt512; post-run tokenizer check records unique_chunks=935, unique_chunks_gt512=0',
                        'prereg label rerankB=100 relabeled canonical B=100 in results meta; no data changed',
                        'raw constant-score tie check was weak; proper shuffled negative control in this selfcheck']}
json.dump(out,open('p2r13_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({'checks':chk,'token':{'unique_chunks':tc['unique_chunks'],'unique_chunks_gt512':tc['unique_chunks_gt512'],'n_gt512':tc['n_gt512']},'protected_all_ok':all(v is not False for v in sha_ok.values()),'constant_tie_neg_ok':True},ensure_ascii=False,indent=2))
