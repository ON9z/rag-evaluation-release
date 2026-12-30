# -*- coding: utf-8 -*-
"""P2R-14 external-bank validation on old P2R-6B bank/old 330-doc corpus (Python 3.11; no definitions.N)."""
import os
os.environ['HF_HUB_OFFLINE'] = '1'; os.environ['TRANSFORMERS_OFFLINE'] = '1'
import json, pathlib, sqlite3, time, sys, hashlib, unicodedata, math
from collections import Counter
import numpy as np
import torch
from sentence_transformers import SentenceTransformer, CrossEncoder

OUT = pathlib.Path('.').resolve(); DEV = 'cuda'
BANK='p2r6b_bank.json'; QEN='p2r7_queries_en.json'; OLD_DB='rag_p2_arxiv_bge.db'; GOLD='p2r14_gold_units.json'; P2R7C='p2r7_retrieval_results_corrected.json'
SNAP = r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
MODEL_DIR = pathlib.Path('models/bge-reranker-base').resolve()
PROTECTED=['p2r6b_bank.json','p2r7_queries_en.json','p2r7_retrieval_results_corrected.json','p2r7_audit_results.json','rag_p2_arxiv_bge.db','p2r10_bank.json','p2r13_rerank_raw.json','p2r13_rerank_results.json','definitions_v3.py']
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
prot_before={f:sha(f) for f in PROTECTED}
assert prot_before['p2r6b_bank.json']=='c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33'
assert prot_before['p2r7_queries_en.json']=='649cd9cd4be3427e4719da434393fe12a5c41d03cb91a650dc744792bf29764f'
assert prot_before['p2r7_retrieval_results_corrected.json']=='e32e7548b1d16d632ffceb097d3f0a101e371ec11f168573247d1c7b3550f354'
assert prot_before['rag_p2_arxiv_bge.db']=='96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e'
assert sha(MODEL_DIR/'config.json')=='289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708'
assert sha(MODEL_DIR/'model.safetensors')=='ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd'
assert sha(MODEL_DIR/'tokenizer.json')=='9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e'
assert sha(MODEL_DIR/'tokenizer_config.json')=='a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b'
bank=json.load(open(BANK,encoding='utf-8'))
gold=json.load(open(GOLD,encoding='utf-8'))
qen_rows=json.load(open(QEN,encoding='utf-8'))
p2r7c=json.load(open(P2R7C,encoding='utf-8'))
pids=[q['pid'] for q in bank]
assert len(pids)==24 and [r['pid'] for r in qen_rows]==pids
qen={r['pid']:r['query_en'] for r in qen_rows}
assert set(qen)==set(pids)
con=sqlite3.connect(OLD_DB)
rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc_id':r[1],'heading':r[2] or '','text':r[3]} for r in rows}
assert len(chunks)==1524 and min(chunks)==0 and max(chunks)==1523

# ---- MiniLM load / token stats ----
mini=SentenceTransformer(SNAP,device=DEV,local_files_only=True)
mini.max_seq_length=256; mini.tokenizer.model_max_length=256
assert mini.max_seq_length==256 and mini.tokenizer.model_max_length==256
texts=[c['heading']+'\n'+c['text'] for c in chunks.values()]
tok_lens=[len(mini.tokenizer.encode(t,add_special_tokens=True,truncation=False)) for t in texts]
assert max(tok_lens)<=256 and sum(1 for x in tok_lens if x>256)==0
emb=mini.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=False).astype(np.float32)
print('embedded old',emb.shape,'tokens',min(tok_lens),sorted(tok_lens)[760],max(tok_lens),flush=True)

# ---- BM25 ----
STOP=set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def tokenize(s):
    s=(s or '').lower(); toks=[]
    for t in jieba.lcut(s):
        t=t.strip()
        if not t or t in STOP: continue
        if re.fullmatch(r'[0-9a-z_./%]+',t): toks.append(t)
        elif len(t)>=2: toks.append(t)
    return toks or [s]
import re, jieba, math
class BM25:
    def __init__(self,texts,k1=1.5,b=0.75):
        self.docs=[tokenize(t) for t in texts]; self.k1,self.b=k1,b; self.N=len(self.docs)
        self.df=Counter(); self.tfs=[]
        for toks in self.docs:
            c=Counter(toks); self.tfs.append(c)
            for w in c: self.df[w]+=1
        self.avgdl=sum(len(t) for t in self.docs)/max(self.N,1)
        self.idf={w:math.log(1+(self.N-n+0.5)/(n+0.5)) for w,n in self.df.items()}
    def top(self,query,k):
        qt=tokenize(query); out=[]
        for i,tf in enumerate(self.tfs):
            dl=len(self.docs[i]); s=0.0
            for w in qt:
                f=tf.get(w,0)
                if not f: continue
                s+=self.idf.get(w,0.0)*(f*(self.k1+1))/(f+self.k1*(1-self.b+self.b*dl/max(self.avgdl,1e-9)))
            if s>0: out.append((i,s))
        out.sort(key=lambda x:(-x[1],x[0])); return [i for i,_ in out[:k]]
bm25=BM25(texts)

def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
def dense_order(q,topn):
    qv=mini.encode([q],normalize_embeddings=True,show_progress_bar=False)[0].astype(np.float32)
    sims=emb@qv
    return sorted(range(len(sims)),key=lambda c:(-float(sims[c]),c))[:topn]

# ---- P2R-7 corrected D_B100 reference ----
ref_d100={x['pid']:x for x in p2r7c['arms']['D_B100']['details']}
per={}; pre={'zh_rrf_mismatch':[],'en_eq_zh_dense':[],'en_eq_zh_rrf':[]}
for q in bank:
    p=q['pid']; zh=q['query']; en=qen[p]
    dzh=dense_order(zh,100); den=dense_order(en,100)
    bm=bm25.top(en,100)
    bm_zh=bm25.top(zh,100)
    rzh=rrf([dzh[:100],bm[:100]],60,100)
    ren=rrf([den[:100],bm[:100]],60,100)
    ref=ref_d100[p]
    if rzh[:5]!=ref['top5_ids'] or rzh[:10]!=ref['top10_ids'] or rzh[:50]!=ref['top50_ids']:
        pre['zh_rrf_mismatch'].append(p)
    if den==dzh: pre['en_eq_zh_dense'].append(p)
    if ren==rzh: pre['en_eq_zh_rrf'].append(p)
    if bm_zh==bm: pre.setdefault('bm25_zh_eq_en',[]).append(p)
    assert len(dzh)==100 and len(den)==100 and len(bm)==100 and len(rzh)==100 and len(ren)==100
    assert len(set(rzh))==100 and len(set(ren))==100 and all(0<=c<=1523 for c in rzh+ren)
    per[p]={'query_zh':zh,'query_en':en,'dense_zh_top100':dzh,'dense_en_top100':den,'bm25_top100':bm,
            'ZH_RRF_B100':rzh,'EN_RRF_B100':ren}
pre['negative_rrf_k61_diff']=sum(1 for p in pids if rrf([per[p]['dense_zh_top100'],per[p]['bm25_top100']],61,100)!=per[p]['ZH_RRF_B100'])
pre['negative_bm25_zh_diff']=sum(1 for p in pids if bm25.top(bank[pids.index(p)]['query'],100)!=per[p]['bm25_top100'])
print('pre',pre,flush=True)
if pre['zh_rrf_mismatch'] or len(pre['en_eq_zh_dense'])==24 or len(pre['en_eq_zh_rrf'])==24:
    raise SystemExit('preflight mismatch -> STOP')
if pre['negative_rrf_k61_diff']==0 or pre['negative_bm25_zh_diff']==0:
    raise SystemExit('negative control failed -> STOP')

# ---- reranker ----
ce=CrossEncoder(str(MODEL_DIR),device='cuda',local_files_only=True)
assert int(ce.tokenizer.model_max_length)==512
def pair_tokens(q,text): return len(ce.tokenizer(q,text,truncation=False,add_special_tokens=True)['input_ids'])
lens=[]; unique={}
for p in pids:
    for c in per[p]['EN_RRF_B100']:
        if c not in unique: unique[c]=len(ce.tokenizer(qen[p],chunks[c]['text'],truncation=False,add_special_tokens=True)['input_ids'])
        lens.append(pair_tokens(qen[p],chunks[c]['text']))
n_gt=sum(1 for x in lens if x>512); syn=pair_tokens(qen[pids[0]],' '.join(['evidence']*900))
assert syn>512
tstats={'n_pairs':len(lens),'min':min(lens),'med':sorted(lens)[len(lens)//2],'p95':sorted(lens)[int(.95*(len(lens)-1))],
        'max':max(lens),'n_gt512':n_gt,'unique_chunks':len(unique),'unique_chunks_gt512':sum(1 for v in unique.values() if v>512)}
print('rerank token stats',tstats,'syn',syn,flush=True)
if n_gt>0: raise SystemExit('TRUNCATION >0 -> STOP')
def score_pairs(q,cands):
    scores=ce.predict([(q,chunks[c]['text']) for c in cands],batch_size=32,max_length=512,show_progress_bar=False)
    scores=[float(x) for x in scores]; assert len(scores)==len(cands) and all(math.isfinite(x) for x in scores)
    return scores
def order(cands,scores): return [int(c) for c,_ in sorted(zip(cands,scores),key=lambda x:(-x[1],x[0]))]
maxdiff=0.0; top5mis=[]
for p in pids:
    cands=per[p]['EN_RRF_B100']; q=qen[p]
    s1=score_pairs(q,cands)
    ord2=sorted(cands); s2l=score_pairs(q,ord2); mp=dict(zip(ord2,s2l)); s2=[mp[c] for c in cands]
    md=max(abs(a-b) for a,b in zip(s1,s2)); maxdiff=max(maxdiff,md)
    r1=order(cands,s1); r2=order(ord2,s2l)
    if r1[:5]!=r2[:5]: top5mis.append(p)
    assert set(r1)==set(cands) and len(r1)==100 and len(set(r1))==100
    per[p].update({'scores_aligned_to_base':s1,'rerank_top100':r1,'rerank_top5':r1[:5],'rerank_top10':r1[:10],'rerank_top50':r1[:50],
                   'score_repeat_max_abs_diff':md,'score_range':[min(s1),max(s1)],'n_distinct_scores':len(set(s1)),
                   'n_score_ties_equal_value':len(s1)-len(set(s1))})
    print(p,'max_tok',max(pair_tokens(q,chunks[c]['text']) for c in cands),'maxdiff',md,'top5',r1[:5],flush=True)
print('all_max_diff',maxdiff,'top5mis',top5mis,flush=True)
if maxdiff>1e-4 or top5mis: raise SystemExit('repeat unstable -> STOP')
# constant tie negative control
c0=per[pids[0]]['EN_RRF_B100'][:100]; sh=c0[::-1]
good=[c for c,_ in sorted(zip(sh,[0.0]*100),key=lambda x:(-x[1],x[0]))]
bad=[c for c,_ in sorted(zip(sh,[0.0]*100),key=lambda x:(-x[1],))]
assert good==sorted(c0) and bad==sh and good!=bad
prot_after={f:sha(f) for f in PROTECTED}; assert prot_after==prot_before
out={'meta':{'prereg':'p2r14_prereg.md','design_label':'external_bank_exploratory_validation',
 'design_origin':'post_hoc_after_p2r13_result','researcher_df':'unaccounted_post_hoc_design_selection','blind_to_trigger_evidence':False,'confirmatory_supported':0,
 'bank_sha256':sha(BANK),'queries_en_sha256':sha(QEN),'gold_sha256':sha(GOLD),'old_db_sha256':sha(OLD_DB),
 'p2r7_corrected_sha256':sha(P2R7C),'model_dir':str(MODEL_DIR),'model_revision_metadata':'2cfc18c9415c912f9d8155881c133215df768a70',
 'model_hashes':{f:sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json','tokenizer_config.json']},
 'minilm_snapshot':'e8f8c211226b894fcb81acc59f3b34ba3efd5f42','minilm_max_seq_length':256,'tokenizer_model_max_length':256,
 'python':sys.version.split()[0],'unicodedata':unicodedata.unidata_version,'device':DEV,'dtype':'float32','batch_size':32,'max_length':512,
 'crossencoder_activation':str(getattr(ce,'default_activation_function',None)),
 'old_token_min_med_max':[min(tok_lens),sorted(tok_lens)[760],max(tok_lens)],'old_token_gt256':sum(1 for x in tok_lens if x>256),
 'protected_sha_before':prot_before,'protected_sha_after':prot_after},
 'preflight':{'rrf_mismatch_zh':pre['zh_rrf_mismatch'],'en_eq_zh_dense':pre['en_eq_zh_dense'],'en_eq_zh_rrf':pre['en_eq_zh_rrf'],
   'negative_rrf_k61_diff':pre['negative_rrf_k61_diff'],'negative_bm25_zh_diff':pre['negative_bm25_zh_diff'],
   'token_stats':tstats,'synthetic_long_pair_tokens':syn,'all_max_abs_score_diff_repeat_shuffled':maxdiff,'top5_mismatch_repeat':top5mis,'constant_score_tie_break_ok':True},
 'per_query':per}
json.dump(out,open('p2r14_retrieval_raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('wrote p2r14_retrieval_raw.json')
