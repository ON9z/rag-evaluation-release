# -*- coding: utf-8 -*-
import os
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import json,pathlib,sqlite3,hashlib,math,random,sys,unicodedata
import numpy as np, torch
from sentence_transformers import CrossEncoder
MODEL_DIR=pathlib.Path('models/bge-reranker-base').resolve()
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
DB='rag_p2_arxiv_ext_bge_b.db'
con=sqlite3.connect(DB); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks={r[0]-1:{'doc':r[1],'heading':r[2] or '','text':r[3]} for r in rows}; assert len(chunks)==1241
title={cid for cid,c in chunks.items() if N(c['text'])==N(c['heading'])}
ce=CrossEncoder(str(MODEL_DIR),device='cuda',local_files_only=True); assert int(ce.tokenizer.model_max_length)==512
def score_pairs(qs,ds):
    s=ce.predict(list(zip(qs,ds)),batch_size=32,max_length=512,show_progress_bar=False); s=[float(x) for x in s]; assert all(math.isfinite(x) for x in s); return s
def order(cands,s): return [int(c) for c,_ in sorted(zip(cands,s),key=lambda x:(-x[1],x[0]))]
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
BANKS={
 'P2R13':{'raw':'p2r13_rerank_raw.json','gold':'p2r11_gold_units.json','fuse_frozen':False},
 'P2R16':{'raw':'p2r16_retrieval_raw.json','gold':'p2r16_gold_units.json','fuse_frozen':True},
}
out={'meta':{'design_label':'reranker_input_format_ablation_extension_n32','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','model_hashes':{f:sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json']},'python':sys.version.split()[0],'torch':torch.__version__,'device':'cuda','dtype':'float32','batch_size':32,'max_length':512,'activation':str(getattr(ce,'default_activation_function',None)),'notes':'extension to P2R-13(n=24) and P2R-16(n=8): body-only vs heading+body reranker input on frozen BASE top100; P2R-13 FUSE rebuilt RRF60(BASE,RERANK); no p/CI/bootstrap'},'banks':{}}
for bank,cfg in BANKS.items():
    raw=json.load(open(cfg['raw'],encoding='utf-8'))['per_query']; gold=json.load(open(cfg['gold'],encoding='utf-8')); pids=gold.get('pids') or [q['pid'] for q in gold['queries']]
    qmap={q['pid']:q for q in json.load(open('p2r11_gold_units.json' if bank=='P2R13' else 'p2r16_gold_units.json',encoding='utf-8'))['queries']}
    units={p:[] for p in pids}
    for u in gold['units']: units[u['pid']].append(u)
    def uc(u,ids): return int(bool(set(ids)&set(u['acceptable'])))
    def ev(ids,p):
        t5=ids[:5]; t10=ids[:10]; c5=[uc(u,t5) for u in units[p]]; c10=[uc(u,t10) for u in units[p]]; c100=[uc(u,ids) for u in units[p]]
        d5={chunks[c]['doc'] for c in t5}; docs={qmap[p]['A_doc'],qmap[p]['B_doc']}
        return {'all5':int(all(c5)),'all10':int(all(c10)),'cov5':sum(c5),'cov10':sum(c10),'micro5_pct':round(100*sum(c5)/len(units[p]),2),'any5':int(any(c5)),'docrep5':int(docs<=d5),'cand_all':int(all(c100)),'top5_ids':t5,'top10_ids':t10,'title_top5':sum(1 for c in t5 if c in title),'title_top10':sum(1 for c in t10 if c in title)}
    arms={p:{} for p in pids}; tok={'body_max':0,'h_max':0,'body_gt512':0,'h_gt512':0,'body_lens':[],'h_lens':[]}
    maxdiff_body=0.0; maxdiff_h=0.0; maxdiff_frozen=0.0; top5mis_body=[]; top5mis_h=[]; rrf_mis=[]
    cs={'dscore_pos':0,'dscore_neg':0,'dscore_zero':0,'drank_pos':0,'drank_neg':0,'drank_zero':0,'dscore':[],'drank':[],'top5_in_H':0,'top5_out_H':0,'top10_in_H':0,'top10_out_H':0}
    rng=random.Random(20261261)
    for p in pids:
        r=raw[p]; q=r['query_en']
        if bank=='P2R13': base=list(r['base_top100']); fr=list(r['rerank_top100']); fscores=r['scores_aligned_to_base']; ffuse=None
        else: base=list(r['BASE']); fr=list(r['RERANK']); fscores=r['scores_aligned_to_base']; ffuse=list(r['FUSE'])
        assert len(base)==100 and len(set(base))==100 and all(c in chunks for c in base)
        assert len(fr)==100 and len(set(fr))==100 and len(fscores)==100
        body_texts=[chunks[c]['text'] for c in base]; h_texts=[(chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text']) for c in base]
        for t,kind in [(x,'body') for x in body_texts]+[(x,'h') for x in h_texts]:
            ids=ce.tokenizer(q,t,truncation=False,add_special_tokens=True)['input_ids']; tok[kind+'_lens'].append(len(ids))
        b1=score_pairs([q]*100,body_texts); h1=score_pairs([q]*100,h_texts)
        # positive control vs frozen aligned scores
        maxdiff_frozen=max(maxdiff_frozen,max(abs(a-b) for a,b in zip(b1,fscores)))
        rb=order(base,b1); rh=order(base,h1)
        assert rb==fr,(bank,p,'body order != frozen rerank')
        # shuffled stability
        sh=list(base); rng.shuffle(sh)
        b2=score_pairs([q]*100,[chunks[c]['text'] for c in sh]); mp2=dict(zip(sh,b2)); mb=dict(zip(base,b1)); maxdiff_body=max(maxdiff_body,max(abs(mb[c]-mp2[c]) for c in base))
        if order(base,b1)[:5]!=order(sh,b2)[:5]: top5mis_body.append(p)
        h2=score_pairs([q]*100,[(chunks[c]['heading']+'\n'+chunks[c]['text'] if chunks[c]['heading'] else chunks[c]['text']) for c in sh]); mph2=dict(zip(sh,h2)); mh=dict(zip(base,h1)); maxdiff_h=max(maxdiff_h,max(abs(mh[c]-mph2[c]) for c in base))
        if order(base,h1)[:5]!=order(sh,h2)[:5]: top5mis_h.append(p)
        fh=rrf([base,rh],60,100); assert len(fh)==100 and len(set(fh))==100
        if cfg['fuse_frozen']:
            f=rrf([base,fr],60,100)
            if f!=ffuse: rrf_mis.append(p)
            fuse=ffuse
        else: fuse=rrf([base,fr],60,100)
        sb=dict(zip(base,b1)); shh=dict(zip(base,h1)); rbr={c:i+1 for i,c in enumerate(rb)}; rhr={c:i+1 for i,c in enumerate(rh)}
        for c in base:
            ds=shh[c]-sb[c]; dr=rhr[c]-rbr[c]; cs['dscore'].append(ds); cs['drank'].append(dr)
            cs['dscore_pos' if ds>1e-12 else ('dscore_neg' if ds<-1e-12 else 'dscore_zero')]+=1
            cs['drank_pos' if dr>0 else ('drank_neg' if dr<0 else 'drank_zero')]+=1
        t5b=set(rb[:5]); t5h=set(rh[:5]); t10b=set(rb[:10]); t10h=set(rh[:10])
        cs['top5_in_H']+=len(t5h-t5b); cs['top5_out_H']+=len(t5b-t5h); cs['top10_in_H']+=len(t10h-t10b); cs['top10_out_H']+=len(t10b-t10h)
        arms[p]={'BASE':base,'RERANK':fr,'RERANK_H':rh,'FUSE':fuse,'FUSE_H':fh}
    tok['body_max']=max(tok['body_lens']); tok['h_max']=max(tok['h_lens']); tok['body_gt512']=sum(1 for x in tok['body_lens'] if x>512); tok['h_gt512']=sum(1 for x in tok['h_lens'] if x>512)
    assert tok['body_gt512']==0 and tok['h_gt512']==0
    if bank=='P2R13': assert not rrf_mis,'P2R16 not applicable'
    rowsout={a:{p:ev(arms[p][a],p) for p in pids} for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
    def summ(a):
        r=[rowsout[a][p] for p in pids]; n=len(pids)
        return {'n':n,'units':2*n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro5_pct':round(100*sum(x['cov5'] for x in r)/(2*n),2),'any5':sum(x['any5'] for x in r),'docrep5':sum(x['docrep5'] for x in r),'cand_all':sum(x['cand_all'] for x in r),'title_top5':sum(x['title_top5'] for x in r),'title_top10':sum(x['title_top10'] for x in r)}
    summ_out={a:summ(a) for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
    def trans(A,B):
        imp=[p for p in pids if rowsout[B][p]['all5']>rowsout[A][p]['all5']]; wor=[p for p in pids if rowsout[B][p]['all5']<rowsout[A][p]['all5']]; same=[p for p in pids if rowsout[B][p]['all5']==rowsout[A][p]['all5']]
        return {'n':len(pids),'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'same_pids':same,'worse_pids':wor}
    contrasts={f'{A}_to_{B}':trans(A,B) for A,B in [('BASE','RERANK'),('BASE','RERANK_H'),('RERANK','RERANK_H'),('BASE','FUSE'),('BASE','FUSE_H'),('RERANK_H','FUSE_H'),('RERANK','FUSE')]}
    filt_rows={a:{p:ev([c for c in arms[p][a] if c not in title],p) for p in pids} for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']}
    filt_sum={a:{'all5':sum(filt_rows[a][p]['all5'] for p in pids),'all10':sum(filt_rows[a][p]['all10'] for p in pids)} for a in filt_rows}
    ds=np.array(cs['dscore']); dr=np.array(cs['drank'])
    csumm={'n_pairs':len(ds),'dscore':{'min':float(ds.min()),'median':float(np.median(ds)),'p95':float(np.percentile(ds,95)),'max':float(ds.max()),'pos':cs['dscore_pos'],'neg':cs['dscore_neg'],'zero':cs['dscore_zero']},'drank':{'min':int(dr.min()),'median':float(np.median(dr)),'p95':float(np.percentile(dr,95)),'max':int(dr.max()),'pos':cs['drank_pos'],'neg':cs['drank_neg'],'zero':cs['drank_zero']},'top5_in_H':cs['top5_in_H'],'top5_out_H':cs['top5_out_H'],'top10_in_H':cs['top10_in_H'],'top10_out_H':cs['top10_out_H']}
    out['banks'][bank]={'n_pids':len(pids),'n_chunks':len(chunks),'title_only_chunks':len(title),'arm_summaries':summ_out,'contrasts':contrasts,'rows':rowsout,'filtered_title':filt_sum,'candidate_stats':csumm,'token':{'body_max':tok['body_max'],'h_max':tok['h_max'],'body_gt512':tok['body_gt512'],'h_gt512':tok['h_gt512']},'stability':{'maxdiff_body':maxdiff_body,'maxdiff_h':maxdiff_h,'maxdiff_frozen_scores':maxdiff_frozen,'top5mis_body':top5mis_body,'top5mis_h':top5mis_h,'rrf_mismatch_pids':rrf_mis},'fuse_rebuilt':not cfg['fuse_frozen']}
    print(bank,'n',len(pids),'SUMM',{a:(summ_out[a]['all5'],summ_out[a]['all10'],summ_out[a]['micro5_pct'],summ_out[a]['docrep5']) for a in summ_out})
    print(' CONTRASTS',{k:(v['improved_n'],v['same_n'],v['worse_n'],v['improved_pids'],v['worse_pids']) for k,v in contrasts.items()})
    print(' cand',csumm['dscore'],csumm['drank'],'top5',csumm['top5_in_H'],csumm['top5_out_H'],'top10',csumm['top10_in_H'],csumm['top10_out_H'])
    print(' filtered',filt_sum,'tok',out['banks'][bank]['token'],'stab',out['banks'][bank]['stability'],'rrf_mis',rrf_mis)
json.dump(out,open('p2r30_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('wrote p2r30_results.json')
