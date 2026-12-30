# -*- coding: utf-8 -*-
import os
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import json,pathlib,sqlite3,hashlib,math,random,sys
import numpy as np, torch
from sentence_transformers import CrossEncoder
MODEL_DIR=pathlib.Path('models/bge-reranker-base').resolve()
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
BANKS={
 'P2R24':{'db':'rag_p2_arxiv_ext_bge_b.db','raw':'p2r24_retrieval_raw.json','gold':'p2r24_gold_units.json'},
 'P2R27':{'db':'rag_p2_arxiv_ext_bge_b.db','raw':'p2r27_retrieval_raw.json','gold':'p2r27_gold_units.json'},
 'P2R28':{'db':'rag_p2r28_corpus_bge.db','raw':'p2r28_retrieval_raw.json','gold':'p2r28_gold_units.json'},
}
ce=CrossEncoder(str(MODEL_DIR),device='cuda',local_files_only=True); assert int(ce.tokenizer.model_max_length)==512
def score_pairs(qs,ds):
    s=ce.predict(list(zip(qs,ds)),batch_size=32,max_length=512,show_progress_bar=False)
    s=[float(x) for x in s]; assert all(math.isfinite(x) for x in s); return s
def order(cands,s): return [int(c) for c,_ in sorted(zip(cands,s),key=lambda x:(-x[1],x[0]))]
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
def N(s): return ''.join(ch for ch in __import__('unicodedata').normalize('NFKC',str(s)).casefold() if not ch.isspace())
out={'meta':{'design_label':'reranker_input_format_paired_ablation','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','model_hashes':{f:sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json']},'python':sys.version.split()[0],'torch':torch.__version__,'device':'cuda','dtype':'float32','batch_size':32,'max_length':512,'activation':str(getattr(ce,'default_activation_function',None)),'notes':'body-only vs heading+body reranker input on frozen top100 BASE candidates; three banks separate; no p/CI/bootstrap'},'banks':{}}
for bank,cfg in BANKS.items():
    raw=json.load(open(cfg['raw'],encoding='utf-8'))['per_query']; gold=json.load(open(cfg['gold'],encoding='utf-8')); pids=gold['pids']
    con=sqlite3.connect(cfg['db']); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
    chunks={r[0]-1:{'doc':r[1],'heading':r[2] or '','text':r[3]} for r in rows}
    title={cid for cid,c in chunks.items() if N(c['text'])==N(c['heading'])}
    units={p:[] for p in pids}
    for u in gold['units']: units[u['pid']].append(u)
    def unit_cov(u,ids): return int(bool(set(ids)&set(u['acceptable'])))
    def ev(ids,p):
        t5=ids[:5]; t10=ids[:10]; c5=[unit_cov(u,t5) for u in units[p]]; c10=[unit_cov(u,t10) for u in units[p]]; c100=[unit_cov(u,ids) for u in units[p]]
        d5={chunks[c]['doc'] for c in t5}; docs={ [q for q in gold['queries'] if q['pid']==p][0]['A_doc'], [q for q in gold['queries'] if q['pid']==p][0]['B_doc']}
        return {'all5':int(all(c5)),'all10':int(all(c10)),'cov5':sum(c5),'cov10':sum(c10),'micro5_pct':round(100*sum(c5)/len(units[p]),2),'any5':int(any(c5)),'docrep5':int(docs<=d5),'cand_all':int(all(c100)),'top5_ids':t5,'top10_ids':t10,'title_top5':sum(1 for c in t5 if c in title),'title_top10':sum(1 for c in t10 if c in title)}
    arms={p:{} for p in pids}
    tok={'body_max':0,'h_max':0,'body_gt512':0,'h_gt512':0,'body_lens':[],'h_lens':[]}
    maxdiff_body=0.0; maxdiff_h=0.0; top5mis_body=[]; top5mis_h=[]
    cand_stats={'dscore_pos':0,'dscore_neg':0,'dscore_zero':0,'drank_pos':0,'drank_neg':0,'drank_zero':0,'dscore':[],'drank':[],'top5_in_H':0,'top5_out_H':0,'top10_in_H':0,'top10_out_H':0,'ties_body':0,'ties_h':0}
    rng=random.Random(20261260)
    for p in pids:
        cands=list(raw[p]['BASE']); assert len(cands)==100 and len(set(cands))==100 and all(c in chunks for c in cands)
        q=raw[p]['query_en']
        body_texts=[chunks[c]['text'] for c in cands]
        h_texts=[(chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text']) for c in cands]
        for t in body_texts+[q+' '+x for x in body_texts]:
            pass
        # token lengths (query+doc, no truncation)
        for t in body_texts+h_texts:
            ids=ce.tokenizer(q,t,truncation=False,add_special_tokens=True)['input_ids']; tok['body_lens' if t in body_texts else 'h_lens'].append(len(ids))
        # shuffle stability
        sh=list(cands); rng.shuffle(sh)
        b2=score_pairs([q]*len(sh),[chunks[c]['text'] for c in sh]); mp2=dict(zip(sh,b2)); b1=score_pairs([q]*len(sh),body_texts); mp1=dict(zip(cands,b1))
        maxdiff_body=max(maxdiff_body,max(abs(mp1[c]-mp2[c]) for c in cands))
        if order(cands,b1)[:5]!=order(sh,b2)[:5]: top5mis_body.append(p)
        h2=score_pairs([q]*len(sh),[(chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text']) for c in sh]); mph2=dict(zip(sh,h2)); h1=score_pairs([q]*len(sh),h_texts); mph1=dict(zip(cands,h1))
        maxdiff_h=max(maxdiff_h,max(abs(mph1[c]-mph2[c]) for c in cands))
        if order(cands,h1)[:5]!=order(sh,h2)[:5]: top5mis_h.append(p)
        rb=order(cands,b1); rh=order(cands,h1)
        assert rb[:5]==raw[p]['RERANK'][:5],(bank,p,rb[:5],raw[p]['RERANK'][:5])
        fh=rrf([cands,rh],60,100); assert len(fh)==100 and len(set(fh))==100
        # candidate stats
        rb_rank={c:i+1 for i,c in enumerate(rb)}; rh_rank={c:i+1 for i,c in enumerate(rh)}
        for c in cands:
            ds=h1[cands.index(c)]-b1[cands.index(c)] if False else None
        sb={c:s for c,s in zip(cands,b1)}; shh={c:s for c,s in zip(cands,h1)}
        for c in cands:
            ds=shh[c]-sb[c]; dr=rh_rank[c]-rb_rank[c]
            cand_stats['dscore'].append(ds); cand_stats['drank'].append(dr)
            cand_stats['dscore_pos' if ds>1e-12 else ('dscore_neg' if ds<-1e-12 else 'dscore_zero')]+=1
            cand_stats['drank_pos' if dr>0 else ('drank_neg' if dr<0 else 'drank_zero')]+=1
        t5b=set(rb[:5]); t5h=set(rh[:5]); t10b=set(rb[:10]); t10h=set(rh[:10])
        cand_stats['top5_in_H']+=len(t5h-t5b); cand_stats['top5_out_H']+=len(t5b-t5h); cand_stats['top10_in_H']+=len(t10h-t10b); cand_stats['top10_out_H']+=len(t10b-t10h)
        cand_stats['ties_body']+=len(b1)-len(set(round(x,12) for x in b1)); cand_stats['ties_h']+=len(h1)-len(set(round(x,12) for x in h1))
        arms[p]={'BASE':raw[p]['BASE'],'RERANK':raw[p]['RERANK'],'RERANK_H':rh,'FUSE':raw[p]['FUSE'],'FUSE_H':fh}
    tok['body_max']=max(tok['body_lens']); tok['h_max']=max(tok['h_lens']); tok['body_gt512']=sum(1 for x in tok['body_lens'] if x>512); tok['h_gt512']=sum(1 for x in tok['h_lens'] if x>512)
    assert tok['body_gt512']==0 and tok['h_gt512']==0,(bank,tok['body_max'],tok['h_max'])
    rowsout={a:{p:ev(arms[p][a],p) for p in pids} for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
    def summ(a,ps):
        r=[rowsout[a][p] for p in ps]; n=len(ps)
        return {'n':n,'units':2*n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro5_pct':round(100*sum(x['cov5'] for x in r)/(2*n),2),'any5':sum(x['any5'] for x in r),'docrep5':sum(x['docrep5'] for x in r),'cand_all':sum(x['cand_all'] for x in r),'title_top5':sum(x['title_top5'] for x in r),'title_top10':sum(x['title_top10'] for x in r)}
    summ_out={a:summ(a,pids) for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
    def trans(A,B):
        imp=[p for p in pids if rowsout[B][p]['all5']>rowsout[A][p]['all5']]; wor=[p for p in pids if rowsout[B][p]['all5']<rowsout[A][p]['all5']]; same=[p for p in pids if rowsout[B][p]['all5']==rowsout[A][p]['all5']]
        return {'n':len(pids),'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'same_pids':same,'worse_pids':wor}
    contrasts={f'{A}_to_{B}':trans(A,B) for A,B in [('BASE','RERANK'),('BASE','RERANK_H'),('RERANK','RERANK_H'),('BASE','FUSE'),('BASE','FUSE_H'),('RERANK_H','FUSE_H'),('RERANK','FUSE')]}
    # filtered title-only metrics
    def filt(ids): return [c for c in ids if c not in title]
    filt_rows={a:{p:ev(filt(arms[p][a]),p) for p in pids} for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
    filt_sum={a:{'all5':sum(filt_rows[a][p]['all5'] for p in pids),'all10':sum(filt_rows[a][p]['all10'] for p in pids)} for a in filt_rows}
    import numpy as np
    ds=np.array(cand_stats['dscore']); dr=np.array(cand_stats['drank'])
    csumm={'n_pairs':len(ds),'dscore':{'min':float(ds.min()),'median':float(np.median(ds)),'p95':float(np.percentile(ds,95)),'max':float(ds.max()),'pos':cand_stats['dscore_pos'],'neg':cand_stats['dscore_neg'],'zero':cand_stats['dscore_zero']},'drank':{'min':int(dr.min()),'median':float(np.median(dr)),'p95':float(np.percentile(dr,95)),'max':int(dr.max()),'pos':cand_stats['drank_pos'],'neg':cand_stats['drank_neg'],'zero':cand_stats['drank_zero']},'top5_in_H':cand_stats['top5_in_H'],'top5_out_H':cand_stats['top5_out_H'],'top10_in_H':cand_stats['top10_in_H'],'top10_out_H':cand_stats['top10_out_H'],'ties_body_rounded12':cand_stats['ties_body'],'ties_h_rounded12':cand_stats['ties_h']}
    out['banks'][bank]={'n_pids':len(pids),'n_chunks':len(chunks),'title_only_chunks':len(title),'arm_summaries':summ_out,'contrasts':contrasts,'rows':rowsout,'filtered_title':filt_sum,'candidate_stats':csumm,'token':{'body_max':tok['body_max'],'h_max':tok['h_max'],'body_gt512':tok['body_gt512'],'h_gt512':tok['h_gt512']},'stability':{'maxdiff_body':maxdiff_body,'maxdiff_h':maxdiff_h,'top5mis_body':top5mis_body,'top5mis_h':top5mis_h}}
    print(bank,'n',len(pids),'chunks',len(chunks),'title',len(title))
    print(' SUMM',{a:(summ_out[a]['all5'],summ_out[a]['all10'],summ_out[a]['micro5_pct'],summ_out[a]['docrep5'],summ_out[a]['title_top5'],summ_out[a]['title_top10']) for a in summ_out})
    print(' CONTRASTS',{k:(v['improved_n'],v['same_n'],v['worse_n'],v['improved_pids'],v['worse_pids']) for k,v in contrasts.items()})
    print(' cand',csumm['dscore'],csumm['drank'],'top5 in/out',csumm['top5_in_H'],csumm['top5_out_H'],'top10',csumm['top10_in_H'],csumm['top10_out_H'])
    print(' filtered',filt_sum,'tok',out['banks'][bank]['token'],'stab',out['banks'][bank]['stability'])
json.dump(out,open('p2r29_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('wrote p2r29_results.json')
