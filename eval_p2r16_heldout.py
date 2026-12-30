# -*- coding: utf-8 -*-
"""P2R-16 held-out 8-query checkpoint (ext corpus; Python 3.11; no definitions.N)."""
import os
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import json,pathlib,sqlite3,time,sys,hashlib,unicodedata,math,re
from collections import Counter
import numpy as np, torch, jieba
from sentence_transformers import SentenceTransformer, CrossEncoder
OUT=pathlib.Path('.').resolve(); DEV='cuda'
GOLD='p2r16_gold_units.json'; QEN='p2r16_queries_en.json'; DB='rag_p2_arxiv_ext_bge_b.db'
SNAP=r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
MODEL_DIR=pathlib.Path('models/bge-reranker-base').resolve()
PROTECTED=['p2r10_pilot_validation.json','p2r10_semantic_audit_results.json','p2r10_bank.json','p2r16_gold_units.json','p2r16_queries_en.json','p2r16_translation_prompt.md','p2r16_translation_reply.md','p2r16_audit_prompt.md','p2r16_audit_reply.md','rag_p2_arxiv_ext_bge_b.db','definitions_v3.py','models/bge-reranker-base/model.safetensors']
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
prot_before={f:sha(f) for f in PROTECTED}
assert sha(MODEL_DIR/'config.json')=='289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708'
assert sha(MODEL_DIR/'model.safetensors')=='ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd'
assert sha(MODEL_DIR/'tokenizer.json')=='9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e'
gold=json.load(open(GOLD,encoding='utf-8')); qen={r['id']:r['text_en'] for r in json.load(open(QEN,encoding='utf-8'))}
pids=gold['pids']; assert len(pids)==8 and set(qen)==set(pids)
con=sqlite3.connect(DB); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc_id':r[1],'heading':r[2] or '','text':r[3]} for r in rows}; assert len(chunks)==1241
texts=[c['heading']+'\n'+c['text'] for c in chunks.values()]
mini=SentenceTransformer(SNAP,device=DEV,local_files_only=True); mini.max_seq_length=256; mini.tokenizer.model_max_length=256
assert mini.max_seq_length==256 and mini.tokenizer.model_max_length==256
tok_lens=[len(mini.tokenizer.encode(t,add_special_tokens=True,truncation=False)) for t in texts]
assert max(tok_lens)<=256
emb=mini.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=False).astype(np.float32)
STOP=set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def tokenize(s):
    s=(s or '').lower(); toks=[]
    for t in jieba.lcut(s):
        t=t.strip()
        if not t or t in STOP: continue
        if re.fullmatch(r'[0-9a-z_./%]+',t): toks.append(t)
        elif len(t)>=2: toks.append(t)
    return toks or [s]
class BM25:
    def __init__(self,texts,k1=1.5,b=0.75):
        self.docs=[tokenize(t) for t in texts]; self.k1,self.b=k1,b; self.N=len(self.docs); self.df=Counter(); self.tfs=[]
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
    qv=mini.encode([q],normalize_embeddings=True,show_progress_bar=False)[0].astype(np.float32); sims=emb@qv
    return sorted(range(len(sims)),key=lambda c:(-float(sims[c]),c))[:topn]
per={}
for p in pids:
    den=dense_order(qen[p],100); bm=bm25.top(qen[p],100); base=rrf([den[:100],bm[:100]],60,100)
    assert len(base)==100 and len(set(base))==100 and all(0<=c<=1240 for c in base)
    per[p]={'query_en':qen[p],'dense_en_top100':den,'bm25_top100':bm,'BASE':base}
ce=CrossEncoder(str(MODEL_DIR),device='cuda',local_files_only=True); assert int(ce.tokenizer.model_max_length)==512
def ptok(q,t): return len(ce.tokenizer(q,t,truncation=False,add_special_tokens=True)['input_ids'])
lens=[]; uniq={}
for p in pids:
    for c in per[p]['BASE']:
        if c not in uniq: uniq[c]=len(ce.tokenizer(qen[p],chunks[c]['text'],truncation=False,add_special_tokens=True)['input_ids'])
        lens.append(ptok(qen[p],chunks[c]['text']))
ts={'n_pairs':len(lens),'min':min(lens),'med':sorted(lens)[len(lens)//2],'p95':sorted(lens)[int(.95*(len(lens)-1))],'max':max(lens),'n_gt512':sum(1 for x in lens if x>512),'unique_chunks':len(uniq),'unique_chunks_gt512':sum(1 for v in uniq.values() if v>512)}
syn=ptok(qen[pids[0]],' '.join(['evidence']*900)); assert syn>512
print('token',ts,'syn',syn,flush=True)
if ts['n_gt512']>0: raise SystemExit('TRUNCATION>0 STOP')
def score(q,cands): 
    s=ce.predict([(q,chunks[c]['text']) for c in cands],batch_size=32,max_length=512,show_progress_bar=False)
    s=[float(x) for x in s]; assert all(math.isfinite(x) for x in s); return s
def order(cands,s): return [int(c) for c,_ in sorted(zip(cands,s),key=lambda x:(-x[1],x[0]))]
maxdiff=0; top5mis=[]; ties_total=0
for p in pids:
    c=per[p]['BASE']; s1=score(qen[p],c); ord2=sorted(c); s2l=score(qen[p],ord2); mp=dict(zip(ord2,s2l)); s2=[mp[x] for x in c]
    md=max(abs(a-b) for a,b in zip(s1,s2)); maxdiff=max(maxdiff,md); r1=order(c,s1); r2=order(ord2,s2l)
    if r1[:5]!=r2[:5]: top5mis.append(p)
    f=rrf([c,r1],60,100); assert set(f)==set(c) and len(f)==100 and len(set(f))==100
    # RRF tie group check
    rb={x:i for i,x in enumerate(c,1)}; rr={x:i for i,x in enumerate(r1,1)}; sc={x:1/(60+rb[x])+1/(60+rr[x]) for x in c}
    groups={}
    for x,v in sc.items(): groups.setdefault(round(v,15),[]).append(x)
    for v,cs in groups.items():
        if len(cs)>1:
            ties_total+=1
            if [x for x in f if x in set(cs)]!=sorted(cs): raise SystemExit('tie order fail')
    per[p].update({'scores_aligned_to_base':s1,'RERANK':r1,'FUSE':f,'RERANK_top5':r1[:5],'RERANK_top10':r1[:10],'RERANK_top50':r1[:50],
                   'FUSE_top5':f[:5],'FUSE_top10':f[:10],'FUSE_top50':f[:50],'repeat_max_abs_diff':md,'score_range':[min(s1),max(s1)],'ties':len(s1)-len(set(s1))})
    print(p,'maxdiff',md,'top5 R',r1[:5],'F',f[:5],flush=True)
print('maxdiff',maxdiff,'top5mis',top5mis,'ties_groups',ties_total,flush=True)
if maxdiff>1e-4 or top5mis: raise SystemExit('repeat unstable STOP')
# hand fixture & k61
assert rrf([[1,2,3,4],[2,1,4,3]],60,100)==[1,2,3,4]
# k=61 difference is descriptive only; not a Stop criterion
prot_after={f:sha(f) for f in PROTECTED}; assert prot_after==prot_before
out={'meta':{'prereg':'p2r16_prereg.md','design_label':'heldout_query_checkpoint_n8','blind_to_trigger_evidence':False,
 'p2r13_result_visible':True,'p2r15_result_visible':True,'design_origin':'post_hoc_after_p2r15_result','researcher_df':'unaccounted_post_hoc_design_selection','confirmatory_supported':0,
 'gold_sha256':sha(GOLD),'queries_en_sha256':sha(QEN),'ext_db_sha256':sha(DB),'translation_prompt_sha256':sha('p2r16_translation_prompt.md'),'audit_prompt_sha256':sha('p2r16_audit_prompt.md'),
 'model_hashes':{f:sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json','tokenizer_config.json']},
 'minilm_snapshot':'e8f8c211226b894fcb81acc59f3b34ba3efd5f42','minilm_max_seq_length':256,'tokenizer_model_max_length':256,
 'python':sys.version.split()[0],'unicodedata':unicodedata.unidata_version,'device':DEV,'dtype':'float32','batch_size':32,'max_length':512,
 'crossencoder_activation':str(getattr(ce,'default_activation_function',None)),'ext_token_min_med_max':[min(tok_lens),sorted(tok_lens)[620],max(tok_lens)],
 'protected_sha_before':prot_before,'protected_sha_after':prot_after},
 'preflight':{'token_stats':ts,'synthetic_long_pair_tokens':syn,'all_max_abs_score_diff_repeat_shuffled':maxdiff,'top5_mismatch_repeat':top5mis,'rrf_tie_groups':ties_total,'hand_fixture_ok':True},
 'per_query':per}
json.dump(out,open('p2r16_retrieval_raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('wrote p2r16_retrieval_raw.json')
