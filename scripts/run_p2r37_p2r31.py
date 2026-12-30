# -*- coding: utf-8 -*-
import os,json,sqlite3,math,re,random,unicodedata
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
from collections import Counter
import numpy as np, torch, jieba
from sentence_transformers import SentenceTransformer, CrossEncoder
SNAP=r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
MODEL_DIR='models/bge-reranker-base'
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
gold=json.load(open('p2r31_gold_units.json',encoding='utf-8')); pids=gold['pids']; qen={r['id']:r['text_en'] for r in json.load(open('p2r31_queries_en.json',encoding='utf-8'))}; qinfo={q['pid']:q for q in gold['queries']}
rows31=json.load(open('p2r31_results.json',encoding='utf-8'))['rows']
con=sqlite3.connect('rag_p2r31_corpus_bge.db'); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc':r[1],'heading':r[2] or '','text':r[3]} for r in rows}; assert len(chunks)==744
title={cid for cid,c in chunks.items() if N(c['text'])==N(c['heading'])}; assert len(title)==139
body=[cid for cid in sorted(chunks) if cid not in title]; assert len(body)==605
for p in pids:
    for u in gold['units']:
        if u['pid']==p: assert not (set(u['acceptable'])&title)
texts=[c['heading']+'\n'+c['text'] for c in chunks.values()]
mini=SentenceTransformer(SNAP,device='cuda',local_files_only=True); mini.max_seq_length=256; mini.tokenizer.model_max_length=256
tokmax=max(len(mini.tokenizer.encode(t,add_special_tokens=True,truncation=False)) for t in texts); assert tokmax<=256,tokmax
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
        for i,(tf,doc) in enumerate(zip(self.tfs,self.docs)):
            dl=len(doc); s=0.0
            for w in qt:
                if w not in tf: continue
                f=tf[w]; s+=self.idf.get(w,0.0)*f*(self.k1+1)/(f+self.k1*(1-self.b+self.b*dl/self.avgdl))
            sc.append((s,i))
        sc.sort(key=lambda x:(-x[0],x[1]))
        return [i for _,i in sc[:topn]]
bm_full=BM25(texts); bm_body=BM25([chunks[c]['heading']+'\n'+chunks[c]['text'] for c in body])
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
ce=CrossEncoder(MODEL_DIR,device='cuda',local_files_only=True)
def score_pairs(qs,ds):
    s=ce.predict(list(zip(qs,ds)),batch_size=32,max_length=512,show_progress_bar=False); s=[float(x) for x in s]; assert all(math.isfinite(x) for x in s); return s
def order(cands,s): return [int(c) for c,_ in sorted(zip(cands,s),key=lambda x:(-x[1],x[0]))]
def dense_order(q,topn,body_only=False):
    qv=mini.encode([q],normalize_embeddings=True,show_progress_bar=False)[0].astype(np.float32)
    if body_only:
        sims=emb[body]@qv; oi=sorted(range(len(body)),key=lambda i:(-float(sims[i]),body[i]))[:topn]; return [body[i] for i in oi]
    sims=emb@qv; return sorted(range(len(sims)),key=lambda c:(-float(sims[c]),c))[:topn]
units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(u)
arms={p:{} for p in pids}; tok_max=0; tok_gt512=0; stab_max=0.0; stab_mis=[]; ctrl_mis=[]
for p in pids:
    q=qen[p]; fb=rrf([dense_order(q,100,False),bm_full.top(q,100)],60,100); assert len(fb)==100 and len(set(fb))==100
    sb=score_pairs([q]*100,[chunks[c]['text'] for c in fb]); fr=order(fb,sb); ff=rrf([fb,fr],60,100)
    if fb[:5]!=rows31['BASE'][p]['top5_ids'] or fb[:10]!=rows31['BASE'][p]['top10_ids']: ctrl_mis.append((p,'BASE'))
    if fr[:5]!=rows31['RERANK'][p]['top5_ids'] or fr[:10]!=rows31['RERANK'][p]['top10_ids']: ctrl_mis.append((p,'RERANK'))
    if ff[:5]!=rows31['FUSE'][p]['top5_ids'] or ff[:10]!=rows31['FUSE'][p]['top10_ids']: ctrl_mis.append((p,'FUSE'))
    bnf=rrf([dense_order(q,100,True),[body[i] for i in bm_body.top(q,100)]],60,100); assert len(bnf)==100 and len(set(bnf))==100 and all(c not in title for c in bnf)
    sn=score_pairs([q]*100,[chunks[c]['text'] for c in bnf]); rnf=order(bnf,sn); fnf=rrf([bnf,rnf],60,100)
    sh=list(bnf); random.Random(20261269).shuffle(sh); s2=score_pairs([q]*100,[chunks[c]['text'] for c in sh]); m2=dict(zip(sh,s2)); m1=dict(zip(bnf,sn)); stab_max=max(stab_max,max(abs(m1[c]-m2[c]) for c in bnf))
    if order(sh,s2)[:5]!=rnf[:5]: stab_mis.append(p)
    for c in bnf:
        L=len(ce.tokenizer(q,chunks[c]['text'],truncation=False,add_special_tokens=True)['input_ids']); tok_max=max(tok_max,L); tok_gt512+=int(L>512)
    arms[p]={'BASE':fb,'RERANK':fr,'FUSE':ff,'BASE_nf':bnf,'RERANK_nf':rnf,'FUSE_nf':fnf}
assert not ctrl_mis,('full top5/10 does not match frozen rows',ctrl_mis)
assert tok_gt512==0 and stab_max<=1e-4 and not stab_mis,(tok_max,stab_max,stab_mis)
def ev(ids,p):
    t5=ids[:5]; t10=ids[:10]; c5=[int(bool(set(t5)&set(u['acceptable']))) for u in units[p]]; c10=[int(bool(set(t10)&set(u['acceptable']))) for u in units[p]]; c100=[int(bool(set(ids)&set(u['acceptable']))) for u in units[p]]
    d5={chunks[c]['doc'] for c in t5}; docs={qinfo[p]['A_doc'],qinfo[p]['B_doc']}
    return {'all5':int(all(c5)),'all10':int(all(c10)),'cov5':sum(c5),'cov10':sum(c10),'micro5_pct':round(100*sum(c5)/len(units[p]),2),'any5':int(any(c5)),'docrep5':int(docs<=d5),'cand_all':int(all(c100)),'top5_ids':t5,'top10_ids':t10,'title_top5':sum(1 for c in t5 if c in title)}
rowsout={a:{p:ev(arms[p][a],p) for p in pids} for a in arms[pids[0]]}
def summ(a):
    r=[rowsout[a][p] for p in pids]; n=len(pids)
    return {'n':n,'units':2*n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro5_pct':round(100*sum(x['cov5'] for x in r)/(2*n),2),'any5':sum(x['any5'] for x in r),'docrep5':sum(x['docrep5'] for x in r),'cand_all':sum(x['cand_all'] for x in r),'title_top5':sum(x['title_top5'] for x in r)}
summ_out={a:summ(a) for a in rowsout}
def trans(A,B,k):
    imp=[p for p in pids if rowsout[B][p][k]>rowsout[A][p][k]]; wor=[p for p in pids if rowsout[B][p][k]<rowsout[A][p][k]]; same=[p for p in pids if rowsout[B][p][k]==rowsout[A][p][k]]
    return {'metric':k,'n':len(pids),'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'same_pids':same,'worse_pids':wor}
contrasts={}
for A,B in [('BASE','BASE_nf'),('RERANK','RERANK_nf'),('FUSE','FUSE_nf')]:
    for k in ['all5','all10']: contrasts[f'{A}_to_{B}|{k}']=trans(A,B,k)
out={'meta':{'design_label':'bodyonly_index_extension_p2r31','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','n':len(pids),'pids':pids,'n_chunks':len(chunks),'title_only_chunks':len(title),'body_chunks':len(body),'controls':{'full_top5_top10_match_frozen_rows':True,'limited_control_note':'only top5/top10 IDs; no full-100 raw/scores; not equivalence/reproduction','minilm_token_max':tokmax,'reranker_token_max':tok_max,'token_gt512':tok_gt512,'stability_maxdiff':stab_max,'stability_top5_mismatch':stab_mis},'no_p_ci_bootstrap':True,'notes':'P2R-31 new snapshot bank; full vs body-only index; post-hoc; no pool'},'arm_summaries':summ_out,'rows':rowsout,'contrasts':contrasts}
json.dump(out,open('p2r37_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('SUMM',{a:(summ_out[a]['all5'],summ_out[a]['all10'],summ_out[a]['micro5_pct'],summ_out[a]['docrep5'],summ_out[a]['title_top5']) for a in summ_out})
print('CONTRASTS',{k:(v['improved_n'],v['same_n'],v['worse_n'],v['improved_pids'],v['worse_pids']) for k,v in contrasts.items()})
print('META',out['meta'])
