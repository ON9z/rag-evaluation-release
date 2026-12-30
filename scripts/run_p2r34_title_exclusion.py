# -*- coding: utf-8 -*-
import os,json,pathlib,sqlite3,hashlib,math,re,random,sys,unicodedata,time
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
from collections import Counter
import numpy as np, torch, jieba
from sentence_transformers import SentenceTransformer, CrossEncoder
SNAP=r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
MODEL_DIR=pathlib.Path('models/bge-reranker-base').resolve()
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
assert sha(MODEL_DIR/'config.json')=='289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708'
assert sha(MODEL_DIR/'model.safetensors')=='ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd'
assert sha(MODEL_DIR/'tokenizer.json')=='9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e'
BANKS={
 'P2R13':{'raw':'p2r13_rerank_raw.json','gold':'p2r11_gold_units.json','db':'rag_p2_arxiv_ext_bge_b.db','r13':True},
 'P2R16':{'raw':'p2r16_retrieval_raw.json','gold':'p2r16_gold_units.json','db':'rag_p2_arxiv_ext_bge_b.db','r13':False},
 'P2R24':{'raw':'p2r24_retrieval_raw.json','gold':'p2r24_gold_units.json','db':'rag_p2_arxiv_ext_bge_b.db','r13':False},
 'P2R27':{'raw':'p2r27_retrieval_raw.json','gold':'p2r27_gold_units.json','db':'rag_p2_arxiv_ext_bge_b.db','r13':False},
 'P2R28':{'raw':'p2r28_retrieval_raw.json','gold':'p2r28_gold_units.json','db':'rag_p2r28_corpus_bge.db','r13':False},
}
mini=SentenceTransformer(SNAP,device='cuda',local_files_only=True); mini.max_seq_length=256; mini.tokenizer.model_max_length=256
ce=CrossEncoder(str(MODEL_DIR),device='cuda',local_files_only=True); assert int(ce.tokenizer.model_max_length)==512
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
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
def score_pairs(qs,ds):
    s=ce.predict(list(zip(qs,ds)),batch_size=32,max_length=512,show_progress_bar=False); s=[float(x) for x in s]; assert all(math.isfinite(x) for x in s); return s
def order(cands,s): return [int(c) for c,_ in sorted(zip(cands,s),key=lambda x:(-x[1],x[0]))]
# Load DB data cache
DBC={}
for db in ['rag_p2_arxiv_ext_bge_b.db','rag_p2r28_corpus_bge.db']:
    con=sqlite3.connect(db); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
    ch={r[0]-1:{'doc':r[1],'heading':r[2] or '','text':r[3]} for r in rows}
    title={cid for cid,c in ch.items() if N(c['text'])==N(c['heading'])}; body=[cid for cid in sorted(ch) if cid not in title]
    texts=[c['heading']+'\n'+c['text'] for c in ch.values()]; assert max(len(mini.tokenizer.encode(t,add_special_tokens=True,truncation=False)) for t in texts)<=256
    emb=mini.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=False).astype(np.float32)
    bm_full=BM25(texts); bm_body=BM25([ch[c]['heading']+'\n'+ch[c]['text'] for c in body])
    DBC[db]={'ch':ch,'title':title,'body':body,'emb':emb,'bm_full':bm_full,'bm_body':bm_body,'n':len(ch),'n_title':len(title),'n_body':len(body),'body_pos':{c:i for i,c in enumerate(body)}}
out={'meta':{'design_label':'title_only_chunk_exclusion_retrieval_ablation','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','model_hashes':{f:sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json']},'python':sys.version.split()[0],'torch':torch.__version__,'device':'cuda','dtype':'float32','batch_size':32,'max_length':512,'banks':list(BANKS),'no_p_ci_bootstrap':True,'notes':'rebuild body-only index (title-only chunks removed; BM25 refit; dense/rerank same text conventions); five banks; post-hoc'},'banks':{}}
def dense_order(db,q,topn,body_only=False):
    d=DBC[db]; qv=mini.encode([q],normalize_embeddings=True,show_progress_bar=False)[0].astype(np.float32)
    if body_only:
        idx=d['body']; sims=d['emb'][idx]@qv
        order_idx=sorted(range(len(idx)),key=lambda i:(-float(sims[i]),idx[i]))[:topn]
        return [idx[i] for i in order_idx]
    sims=d['emb']@qv
    return sorted(range(len(sims)),key=lambda c:(-float(sims[c]),c))[:topn]
for bank,cfg in BANKS.items():
    raw=json.load(open(cfg['raw'],encoding='utf-8'))['per_query']; gold=json.load(open(cfg['gold'],encoding='utf-8')); pids=gold.get('pids') or [q['pid'] for q in gold['queries']]; qinfo={q['pid']:q for q in gold['queries']}
    db=cfg['db']; d=DBC[db]; ch=d['ch']; title=d['title']; body=['BASE','RERANK','FUSE','BASE_nf','RERANK_nf','FUSE_nf']
    units={p:[] for p in pids}
    for u in gold['units']: units[u['pid']].append(u)
    for p in pids:
        for u in units[p]: assert not (set(u['acceptable'])&title),(bank,p,u['label'],'acceptable title-only')
    assert d['n_body']>=100
    arms={p:{} for p in pids}; maxdiff_frozen=0.0; id_mismatch=[]; fuse_mismatch=[]; r13_layout=[]; tok_max=0; tok_gt512=0; stab_max=0.0; stab_top5=[]
    for p in pids:
        r=raw[p]; q=r['query_en']
        if cfg['r13']: fb=list(r['base_top100']); fr=list(r['rerank_top100']); fsc=r['scores_aligned_to_base']; ffuse=None
        else: fb=list(r['BASE']); fr=list(r['RERANK']); fsc=r['scores_aligned_to_base']; ffuse=list(r['FUSE'])
        assert len(fb)==100 and len(fr)==100 and len(fsc)==100 and set(fb)==set(fr)
        # full positive control
        bfull=rrf([dense_order(db,q,100,False), d['bm_full'].top(q,100)],60,100)
        if bfull!=fb: id_mismatch.append((p,'BASE'))
        if cfg['r13']:
            # compare dense/bm25 to p2r12 raw components? skipped here; base id check enough
            fbuild=None
        sfull=score_pairs([q]*100,[ch[c]['text'] for c in fb]); ord_full=order(fb,sfull)
        if ord_full!=fr: id_mismatch.append((p,'RERANK_order'))
        maxdiff_frozen=max(maxdiff_frozen,max(abs(a-b) for a,b in zip(sfull,fsc)))
        if not cfg['r13']:
            fbuild=rrf([fb,fr],60,100)
            if fbuild!=ffuse: fuse_mismatch.append(p)
        else:
            fbuild=rrf([fb,fr],60,100)
            rows30=json.load(open('p2r30_results.json',encoding='utf-8'))['banks']['P2R13']['rows']['FUSE'][p]
            if fbuild[:5]!=rows30['top5_ids'] or fbuild[:10]!=rows30['top10_ids']: r13_layout.append(p)
        # body-only index
        bnf=rrf([dense_order(db,q,100,True), [d['body'][i] for i in d['bm_body'].top(q,100)]],60,100)
        assert len(bnf)==100 and len(set(bnf))==100 and all(c in d['body_pos'] for c in bnf)
        sb=score_pairs([q]*100,[ch[c]['text'] for c in bnf]); rnf=order(bnf,sb)
        shuff=list(bnf); random.Random(20261264).shuffle(shuff)
        s2=score_pairs([q]*100,[ch[c]['text'] for c in shuff]); m2=dict(zip(shuff,s2)); m1=dict(zip(bnf,sb))
        stab_max=max(stab_max,max(abs(m1[c]-m2[c]) for c in bnf))
        if order(shuff,s2)[:5]!=rnf[:5]: stab_top5.append(p)
        for c in bnf:
            for t in [ch[c]['text']]:
                L=len(ce.tokenizer(q,t,truncation=False,add_special_tokens=True)['input_ids']); tok_max=max(tok_max,L); tok_gt512+=int(L>512)
        fnf=rrf([bnf,rnf],60,100); assert len(fnf)==100 and len(set(fnf))==100
        arms[p]={'BASE':fb,'RERANK':fr,'FUSE':fbuild,'BASE_nf':bnf,'RERANK_nf':rnf,'FUSE_nf':fnf}
    # stop if controls fail
    assert not id_mismatch,(bank,'id_mismatch',id_mismatch[:5])
    assert maxdiff_frozen<=1e-4,(bank,'score maxdiff',maxdiff_frozen)
    assert not fuse_mismatch,(bank,'fuse_mismatch',fuse_mismatch[:5])
    assert not r13_layout,(bank,'r13 fuse top mismatch',r13_layout[:5])
    assert tok_gt512==0,(bank,'token>512',tok_max)
    assert stab_max<=1e-4 and not stab_top5,(bank,'stability',stab_max,stab_top5[:5])
    def ev(ids,p):
        t5=ids[:5]; t10=ids[:10]; c5=[int(bool(set(t5)&set(u['acceptable']))) for u in units[p]]; c10=[int(bool(set(t10)&set(u['acceptable']))) for u in units[p]]; c100=[int(bool(set(ids)&set(u['acceptable']))) for u in units[p]]
        d5={ch[c]['doc'] for c in t5}; docs={qinfo[p]['A_doc'],qinfo[p]['B_doc']}
        return {'all5':int(all(c5)),'all10':int(all(c10)),'cov5':sum(c5),'cov10':sum(c10),'micro5_pct':round(100*sum(c5)/len(units[p]),2),'any5':int(any(c5)),'docrep5':int(docs<=d5),'cand_all':int(all(c100)),'top5_ids':t5,'top10_ids':t10,'title_top5':sum(1 for c in t5 if c in title)}
    rowsout={a:{p:ev(arms[p][a],p) for p in pids} for a in body}
    def summ(a):
        r=[rowsout[a][p] for p in pids]; n=len(pids)
        return {'n':n,'units':2*n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro5_pct':round(100*sum(x['cov5'] for x in r)/(2*n),2),'any5':sum(x['any5'] for x in r),'docrep5':sum(x['docrep5'] for x in r),'cand_all':sum(x['cand_all'] for x in r),'title_top5':sum(x['title_top5'] for x in r)}
    summ_out={a:summ(a) for a in body}
    def trans(A,B,k):
        imp=[p for p in pids if rowsout[B][p][k]>rowsout[A][p][k]]; wor=[p for p in pids if rowsout[B][p][k]<rowsout[A][p][k]]; same=[p for p in pids if rowsout[B][p][k]==rowsout[A][p][k]]
        return {'metric':k,'n':len(pids),'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'same_pids':same,'worse_pids':wor}
    contrasts={}
    for A,B in [('BASE','BASE_nf'),('RERANK','RERANK_nf'),('FUSE','FUSE_nf')]:
        for k in ['all5','all10']: contrasts[f'{A}_to_{B}|{k}']=trans(A,B,k)
    out['banks'][bank]={'n_pids':len(pids),'db':db,'n_chunks':d['n'],'n_title':d['n_title'],'n_body':d['n_body'],'arm_summaries':summ_out,'rows':rowsout,'contrasts':contrasts,'controls':{'base_id_equal':True,'rerank_order_equal':True,'maxdiff_frozen_scores':maxdiff_frozen,'fuse_equal_or_top':True,'stability_maxdiff':stab_max,'stability_top5_mismatch':stab_top5,'token_max':tok_max,'token_gt512':tok_gt512,'r13_fuse_checked_top5_10':cfg['r13']}}
    print(bank,'n',len(pids),'nbody',d['n_body'],'SUMM',{a:(summ_out[a]['all5'],summ_out[a]['all10'],summ_out[a]['micro5_pct'],summ_out[a]['docrep5']) for a in body})
    print(' CONTRASTS',{k:(v['improved_n'],v['same_n'],v['worse_n'],v['improved_pids'],v['worse_pids']) for k,v in contrasts.items()})
    print(' ctrl',out['banks'][bank]['controls'])
# bank-level counts
dirs={}
for A,B in [('BASE','BASE_nf'),('RERANK','RERANK_nf'),('FUSE','FUSE_nf')]:
    for k in ['all5','all10']:
        vals={b:out['banks'][b]['arm_summaries'][B][k]-out['banks'][b]['arm_summaries'][A][k] for b in BANKS}
        c=Counter('improved' if v>0 else ('worse' if v<0 else 'tie') for v in vals.values())
        dirs[f'{A}->{B}|{k}']={'per_bank':vals,'improved_banks':c['improved'],'tie_banks':c['tie'],'worse_banks':c['worse']}
out['bank_level_directions']=dirs
json.dump(out,open('p2r34_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('DIRS',dirs)
print('wrote p2r34_results.json')
