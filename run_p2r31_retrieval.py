# -*- coding: utf-8 -*-
import os
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import json,pathlib,sqlite3,hashlib,math,re,random,sys,unicodedata
from collections import Counter
import numpy as np, torch, jieba
from sentence_transformers import SentenceTransformer, CrossEncoder
OUT=pathlib.Path('.').resolve(); DEV='cuda'
DB='rag_p2r31_corpus_bge.db'; GOLD='p2r31_gold_units.json'; QEN='p2r31_queries_en.json'
SNAP=r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
MODEL_DIR=pathlib.Path('models/bge-reranker-base').resolve()
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
assert sha(MODEL_DIR/'config.json')=='289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708'
assert sha(MODEL_DIR/'model.safetensors')=='ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd'
assert sha(MODEL_DIR/'tokenizer.json')=='9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e'
gold=json.load(open(GOLD,encoding='utf-8')); pids=gold['pids']; qen={r['id']:r['text_en'] for r in json.load(open(QEN,encoding='utf-8'))}; assert set(qen)==set(pids)
qinfo={q['pid']:q for q in gold['queries']}
con=sqlite3.connect(DB); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc':r[1],'heading':r[2] or '','text':r[3]} for r in rows}; assert len(chunks)==744
title={cid for cid,c in chunks.items() if N(c['text'])==N(c['heading'])}
texts=[c['heading']+'\n'+c['text'] for c in chunks.values()]
mini=SentenceTransformer(SNAP,device=DEV,local_files_only=True); mini.max_seq_length=256; mini.tokenizer.model_max_length=256
tok_lens=[len(mini.tokenizer.encode(t,add_special_tokens=True,truncation=False)) for t in texts]; assert max(tok_lens)<=256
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
    def top(self,q,topn):
        qt=tokenize(q); sc=[]
        for i,(tf,dl) in enumerate(zip(self.tfs,self.docs)):
            dl=len(dl); s=0.0
            for w in qt:
                if w not in tf: continue
                f=tf[w]; s+=self.idf.get(w,0.0)*f*(self.k1+1)/(f+self.k1*(1-self.b+self.b*dl/self.avgdl))
            sc.append((s,i))
        sc.sort(key=lambda x:(-x[0],x[1]))
        return [i for _,i in sc[:topn]]
bm25=BM25(texts)
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
ce=CrossEncoder(str(MODEL_DIR),device='cuda',local_files_only=True); assert int(ce.tokenizer.model_max_length)==512
def dense_order(q,topn):
    qv=mini.encode([q],normalize_embeddings=True,show_progress_bar=False)[0].astype(np.float32); sims=emb@qv
    return sorted(range(len(sims)),key=lambda c:(-float(sims[c]),c))[:topn]
def score_pairs(qs,ds):
    s=ce.predict(list(zip(qs,ds)),batch_size=32,max_length=512,show_progress_bar=False); s=[float(x) for x in s]; assert all(math.isfinite(x) for x in s); return s
def order(cands,s): return [int(c) for c,_ in sorted(zip(cands,s),key=lambda x:(-x[1],x[0]))]
# positive control on P2R-28 first query
_r28=json.load(open('p2r28_retrieval_raw.json',encoding='utf-8'))['per_query']; _p28=json.load(open('p2r28_gold_units.json',encoding='utf-8'))['pids'][0]
_con=sqlite3.connect('rag_p2r28_corpus_bge.db'); _r=_con.execute('select id,heading,text from chunks order by id').fetchall(); _con.close(); _ch={r[0]-1:{'heading':r[1] or '','text':r[2]} for r in _r}
_q28=_r28[_p28]['query_en']; _c=list(_r28[_p28]['BASE']); _sb=score_pairs([_q28]*100,[_ch[c]['text'] for c in _c]); _ob=order(_c,_sb)
assert _ob[:5]==_r28[_p28]['RERANK'][:5],('P2R28 positive control failed',_ob[:5],_r28[_p28]['RERANK'][:5])
# units
units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(u)
def ev(ids,p):
    t5=ids[:5]; t10=ids[:10]; c5=[int(bool(set(t5)&set(u['acceptable']))) for u in units[p]]; c10=[int(bool(set(t10)&set(u['acceptable']))) for u in units[p]]; c100=[int(bool(set(ids)&set(u['acceptable']))) for u in units[p]]
    d5={chunks[c]['doc'] for c in t5}; docs={qinfo[p]['A_doc'],qinfo[p]['B_doc']}
    return {'all5':int(all(c5)),'all10':int(all(c10)),'cov5':sum(c5),'cov10':sum(c10),'micro5_pct':round(100*sum(c5)/len(units[p]),2),'any5':int(any(c5)),'docrep5':int(docs<=d5),'cand_all':int(all(c100)),'top5_ids':t5,'top10_ids':t10,'title_top5':sum(1 for c in t5 if c in title),'title_top10':sum(1 for c in t10 if c in title)}
arms={p:{} for p in pids}; tok={'body_max':0,'h_max':0,'body_gt512':0,'h_gt512':0,'body_lens':[],'h_lens':[]}; maxdiff_body=0.0; maxdiff_h=0.0; top5mis_body=[]; top5mis_h=[]
cs={'dscore_pos':0,'dscore_neg':0,'dscore_zero':0,'drank_pos':0,'drank_neg':0,'drank_zero':0,'dscore':[],'drank':[],'top5_in_H':0,'top5_out_H':0,'top10_in_H':0,'top10_out_H':0}
rng=random.Random(20261263)
for p in pids:
    q=qen[p]; den=dense_order(q,100); bm=bm25.top(q,100); base=rrf([den,bm],60,100); assert len(base)==100 and len(set(base))==100
    body_texts=[chunks[c]['text'] for c in base]; h_texts=[(chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text']) for c in base]
    for t,kind in [(x,'body') for x in body_texts]+[(x,'h') for x in h_texts]: tok[kind+'_lens'].append(len(ce.tokenizer(q,t,truncation=False,add_special_tokens=True)['input_ids']))
    b1=score_pairs([q]*100,body_texts); h1=score_pairs([q]*100,h_texts)
    sh=list(base); rng.shuffle(sh); b2=score_pairs([q]*100,[chunks[c]['text'] for c in sh]); mp2=dict(zip(sh,b2)); mb=dict(zip(base,b1)); maxdiff_body=max(maxdiff_body,max(abs(mb[c]-mp2[c]) for c in base))
    if order(base,b1)[:5]!=order(sh,b2)[:5]: top5mis_body.append(p)
    h2=score_pairs([q]*100,[(chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text']) for c in sh]); mph2=dict(zip(sh,h2)); mh=dict(zip(base,h1)); maxdiff_h=max(maxdiff_h,max(abs(mh[c]-mph2[c]) for c in base))
    if order(base,h1)[:5]!=order(sh,h2)[:5]: top5mis_h.append(p)
    rb=order(base,b1); rh=order(base,h1); fuse=rrf([base,rb],60,100); fh=rrf([base,rh],60,100)
    sb=dict(zip(base,b1)); shh=dict(zip(base,h1)); rbr={c:i+1 for i,c in enumerate(rb)}; rhr={c:i+1 for i,c in enumerate(rh)}
    for c in base:
        ds=shh[c]-sb[c]; dr=rhr[c]-rbr[c]; cs['dscore'].append(ds); cs['drank'].append(dr)
        cs['dscore_pos' if ds>1e-12 else ('dscore_neg' if ds<-1e-12 else 'dscore_zero')]+=1
        cs['drank_pos' if dr>0 else ('drank_neg' if dr<0 else 'drank_zero')]+=1
    t5b=set(rb[:5]); t5h=set(rh[:5]); t10b=set(rb[:10]); t10h=set(rh[:10])
    cs['top5_in_H']+=len(t5h-t5b); cs['top5_out_H']+=len(t5b-t5h); cs['top10_in_H']+=len(t10h-t10b); cs['top10_out_H']+=len(t10b-t10h)
    arms[p]={'BASE':base,'RERANK':rb,'RERANK_H':rh,'FUSE':fuse,'FUSE_H':fh}
tok['body_max']=max(tok['body_lens']); tok['h_max']=max(tok['h_lens']); tok['body_gt512']=sum(1 for x in tok['body_lens'] if x>512); tok['h_gt512']=sum(1 for x in tok['h_lens'] if x>512)
assert tok['body_gt512']==0 and tok['h_gt512']==0
rowsout={a:{p:ev(arms[p][a],p) for p in pids} for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
def summ(a):
    r=[rowsout[a][p] for p in pids]; n=len(pids)
    return {'n':n,'units':2*n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro5_pct':round(100*sum(x['cov5'] for x in r)/(2*n),2),'any5':sum(x['any5'] for x in r),'docrep5':sum(x['docrep5'] for x in r),'cand_all':sum(x['cand_all'] for x in r),'title_top5':sum(x['title_top5'] for x in r),'title_top10':sum(x['title_top10'] for x in r)}
summ_out={a:summ(a) for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
def trans(A,B,k):
    imp=[p for p in pids if rowsout[B][p][k]>rowsout[A][p][k]]; wor=[p for p in pids if rowsout[B][p][k]<rowsout[A][p][k]]; same=[p for p in pids if rowsout[B][p][k]==rowsout[A][p][k]]
    return {'metric':k,'n':len(pids),'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'same_pids':same,'worse_pids':wor}
contrasts_all5={f'{A}_to_{B}':trans(A,B,'all5') for A,B in [('BASE','RERANK'),('BASE','RERANK_H'),('RERANK','RERANK_H'),('BASE','FUSE'),('BASE','FUSE_H'),('RERANK_H','FUSE_H'),('RERANK','FUSE')]}
contrasts_all10={f'{A}_to_{B}':trans(A,B,'all10') for A,B in [('BASE','RERANK'),('BASE','RERANK_H'),('RERANK','RERANK_H'),('BASE','FUSE'),('BASE','FUSE_H'),('RERANK_H','FUSE_H'),('RERANK','FUSE')]}
filt={a:{'all5':sum(ev([c for c in arms[p][a] if c not in title],p)['all5'] for p in pids),'all10':sum(ev([c for c in arms[p][a] if c not in title],p)['all10'] for p in pids)} for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
ds=np.array(cs['dscore']); dr=np.array(cs['drank'])
csumm={'n_pairs':len(ds),'dscore':{'min':float(ds.min()),'median':float(np.median(ds)),'p95':float(np.percentile(ds,95)),'max':float(ds.max()),'pos':cs['dscore_pos'],'neg':cs['dscore_neg'],'zero':cs['dscore_zero']},'drank':{'min':int(dr.min()),'median':float(np.median(dr)),'p95':float(np.percentile(dr,95)),'max':int(dr.max()),'pos':cs['drank_pos'],'neg':cs['drank_neg'],'zero':cs['drank_zero']},'top5_in_H':cs['top5_in_H'],'top5_out_H':cs['top5_out_H'],'top10_in_H':cs['top10_in_H'],'top10_out_H':cs['top10_out_H']}
out={'meta':{'design_label':'new_snapshot_heading_reranker_prospective_check','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','n':len(pids),'pids':pids,'model_hashes':{f:sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json']},'python':sys.version.split()[0],'torch':torch.__version__,'device':'cuda','dtype':'float32','batch_size':32,'max_length':512,'notes':'new snapshot; primary all@10 RERANK_H vs RERANK; secondary all@5; positive control P2R-28 first query top5 passed; no p/CI/bootstrap'},'pos_control_p2r28_first':True,'arm_summaries':summ_out,'rows':rowsout,'contrasts_all5':contrasts_all5,'contrasts_all10':contrasts_all10,'filtered_title':filt,'candidate_stats':csumm,'token':{'body_max':tok['body_max'],'h_max':tok['h_max'],'body_gt512':tok['body_gt512'],'h_gt512':tok['h_gt512']},'stability':{'maxdiff_body':maxdiff_body,'maxdiff_h':maxdiff_h,'top5mis_body':top5mis_body,'top5mis_h':top5mis_h},'title_only_chunks':len(title),'n_chunks':len(chunks)}
json.dump(out,open('p2r31_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('SUMM',{a:(summ_out[a]['all5'],summ_out[a]['all10'],summ_out[a]['micro5_pct'],summ_out[a]['any5'],summ_out[a]['docrep5'],summ_out[a]['title_top5'],summ_out[a]['title_top10']) for a in summ_out})
print('PRIMARY all10 RERANK->H',contrasts_all10['RERANK_to_RERANK_H'])
print('SECOND all5 RERANK->H',contrasts_all5['RERANK_to_RERANK_H'])
print('all5 others',{k:(v['improved_n'],v['same_n'],v['worse_n'],v['improved_pids'],v['worse_pids']) for k,v in contrasts_all5.items()})
print('all10 others',{k:(v['improved_n'],v['same_n'],v['worse_n'],v['improved_pids'],v['worse_pids']) for k,v in contrasts_all10.items()})
print('cand',csumm,'tok',out['token'],'stab',out['stability'],'filt',filt,'title',len(title))
