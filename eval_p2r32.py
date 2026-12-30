# -*- coding: utf-8 -*-
import json,sqlite3,unicodedata
from collections import Counter,defaultdict
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
# ---------- retrieval banks ----------
r29=json.load(open('p2r29_results.json',encoding='utf-8'))['banks']
r30=json.load(open('p2r30_results.json',encoding='utf-8'))['banks']
r31=json.load(open('p2r31_results.json',encoding='utf-8'))
banks={
 'P2R13':{'rows':r30['P2R13']['rows'],'db':'rag_p2_arxiv_ext_bge_b.db','gold':'p2r11_gold_units.json'},
 'P2R16':{'rows':r30['P2R16']['rows'],'db':'rag_p2_arxiv_ext_bge_b.db','gold':'p2r16_gold_units.json'},
 'P2R24':{'rows':r29['P2R24']['rows'],'db':'rag_p2_arxiv_ext_bge_b.db','gold':'p2r24_gold_units.json'},
 'P2R27':{'rows':r29['P2R27']['rows'],'db':'rag_p2_arxiv_ext_bge_b.db','gold':'p2r27_gold_units.json'},
 'P2R28':{'rows':r29['P2R28']['rows'],'db':'rag_p2r28_corpus_bge.db','gold':'p2r28_gold_units.json'},
 'P2R31':{'rows':r31['rows'],'db':'rag_p2r31_corpus_bge.db','gold':'p2r31_gold_units.json'},
}
out={'meta':{'design_label':'cross_study_definition_necessity_sufficiency_audit','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','no_new_calls':True,'notes':'six retrieval banks (not pooled) and three answer-layer datasets mapped to same banks; exact counts; no p/CI/bootstrap'},'retrieval':{},'answer_layer':{}}
dbcache={}
for bank,cfg in banks.items():
    gold=json.load(open(cfg['gold'],encoding='utf-8')); pids=gold.get('pids') or [q['pid'] for q in gold['queries']]; qmap={q['pid']:q for q in gold['queries']}
    if cfg['db'] not in dbcache:
        con=sqlite3.connect(cfg['db']); rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
        dbcache[cfg['db']]={r[0]-1:{'doc':r[1],'heading':r[2] or '','text':r[3]} for r in rows}
    ch=dbcache[cfg['db']]
    title={cid for cid,c in ch.items() if N(c['text'])==N(c['heading'])}
    bres={'n':len(pids),'arms':{},'implications':{},'violations':[]}
    # arms table
    for arm in ['BASE','RERANK','FUSE']:
        rows=cfg['rows'][arm]; rlist=[rows[p] for p in pids]
        bres['arms'][arm]={'all5':sum(x['all5'] for x in rlist),'all10':sum(x['all10'] for x in rlist),'micro5_pct':round(100*sum(x['cov5'] for x in rlist)/(2*len(pids)),2),'any5':sum(x['any5'] for x in rlist),'docrep5':sum(x['docrep5'] for x in rlist),'cand_all':sum(x['cand_all'] for x in rlist)}
    # title-only docrep
    tstat={}
    for arm in ['BASE','RERANK','FUSE']:
        rows=cfg['rows'][arm]; title5=0; docrep_notitle=0; title_only_rep=0; pids_title_rep=[]
        for p in pids:
            t5=rows[p]['top5_ids']; title5+=sum(1 for c in t5 if c in title)
            docs={qmap[p]['A_doc'],qmap[p]['B_doc']}; dt={ch[c]['doc'] for c in t5 if c not in title}
            notitle=int(docs<=dt); docrep_notitle+=notitle
            if rows[p]['docrep5']==1 and notitle==0: title_only_rep+=1; pids_title_rep.append(p)
        tstat[arm]={'title_only_chunks_top5':title5,'docrep5_frozen':sum(rows[p]['docrep5'] for p in pids),'docrep5_notitle':docrep_notitle,'docrep5_title_only_only':title_only_rep,'pids_title_only_only':pids_title_rep}
    bres['title_docrep']=tstat
    # logical implications over all rows x 3 arms
    impl={'all5_implies_docrep':[0,0],'all5_implies_cand_all':[0,0],'any0_implies_all0':[0,0]}
    viol=[]
    for arm in ['BASE','RERANK','FUSE']:
        for p in pids:
            x=cfg['rows'][arm][p]; tag=f'{bank}|{p}|{arm}'
            # [support, counterexample]
            if x['all5']==1:
                if x['docrep5']==1: impl['all5_implies_docrep'][0]+=1
                else: impl['all5_implies_docrep'][1]+=1; viol.append({'rule':'all5=>docrep','item':tag})
                if x['cand_all']==1: impl['all5_implies_cand_all'][0]+=1
                else: impl['all5_implies_cand_all'][1]+=1; viol.append({'rule':'all5=>cand_all','item':tag})
            if x['any5']==0:
                if x['all5']==0: impl['any0_implies_all0'][0]+=1
                else: impl['any0_implies_all0'][1]+=1; viol.append({'rule':'any0=>all0','item':tag})
    bres['implications']=impl; bres['violations']=viol; out['retrieval'][bank]=bres
# six-bank direction counts
dirs={}
for metric in ['all5','all10']:
    for pair,A,B in [('RERANK_minus_BASE','RERANK','BASE'),('FUSE_minus_BASE','FUSE','BASE'),('FUSE_minus_RERANK','FUSE','RERANK')]:
        vals={b:out['retrieval'][b]['arms'][A][metric]-out['retrieval'][b]['arms'][B][metric] for b in banks}
        c=Counter('improved' if v>0 else ('worse' if v<0 else 'tie') for v in vals.values())
        dirs[f'{metric}|{pair}']={'per_bank':vals,'improved_banks':c['improved'],'tie_banks':c['tie'],'worse_banks':c['worse']}
out['six_bank_directions']=dirs
# ---------- answer layer ----------
r21=json.load(open('p2r21_results.json',encoding='utf-8'))['item_scores']; r23=json.load(open('p2r23c_results.json',encoding='utf-8'))['item_scores']; r25=json.load(open('p2r25_results.json',encoding='utf-8'))['item_scores']
ctx17=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']; r16=json.load(open('p2r16_results.json',encoding='utf-8'))['rows']; r24=json.load(open('p2r24_results.json',encoding='utf-8'))['rows']
def cov21(p,arm):
    if arm=='NO_CONTEXT': return None
    return ctx17[p][arm]['coverage_all5']
def cov16(p,arm):
    if arm=='NO_CONTEXT': return None
    if arm=='ORACLE2': return 1
    return r16[{'BASE5':'BASE','RERANK5':'RERANK','FUSE5':'FUSE'}[arm]][p]['all5']
def cov24(p,arm):
    if arm=='NO_CONTEXT': return None
    if arm=='ORACLE2': return 1
    return r24[{'BASE5':'BASE','RERANK5':'RERANK','FUSE5':'FUSE'}[arm]][p]['all5']
ADS={
 'P2R21_to_P2R13_bank24':{'items':r21,'judge':{'H1':'H1','D1':'D1'},'cov':cov21,'arms':['BASE5','RERANK5','FUSE5','ORACLE2','NO_CONTEXT']},
 'P2R23C_to_P2R16':{'items':r23,'judge':{'H1':'H1a','D1':'D1a'},'cov':cov16,'arms':['BASE5','RERANK5','FUSE5','ORACLE2','NO_CONTEXT']},
 'P2R25_to_P2R24':{'items':r25,'judge':{'H1':'H1a','D1':'D1a'},'cov':cov24,'arms':['BASE5','RERANK5','FUSE5','ORACLE2','NO_CONTEXT']},
}
for dsname,cfg in ADS.items():
    items=cfg['items']; dres={'n_items':len(items),'judges':{}}
    for jname,jfield in cfg['judge'].items():
        jr={}
        for arm in cfg['arms']:
            sub=[x for x in items if x['arm']==arm]
            if arm=='NO_CONTEXT':
                sc=Counter(x[jfield] for x in sub); jr[arm]={'n':len(sub),'coverage':'NA','score_counts':{str(s):sc[s] for s in (0,1,2)},'score2_n':sc[2]}
                continue
            c1s2=c1f=c0s2=c0f=0; ex_c1f=[]; ex_c0s2=[]
            for x in sub:
                c=cfg['cov'](x['pid'],arm); s=x[jfield]
                assert c in (0,1)
                if c==1 and s==2: c1s2+=1
                elif c==1 and s<2: c1f+=1; ex_c1f.append(x['pid'])
                elif c==0 and s==2: c0s2+=1; ex_c0s2.append(x['pid'])
                else: c0f+=1
            jr[arm]={'n':len(sub),'cov1_score2':c1s2,'cov1_score_lt2':c1f,'cov0_score2':c0s2,'cov0_score_lt2':c0f,'counterexample_cov1_score_lt2':ex_c1f,'counterexample_cov0_score2':ex_c0s2,'cov1_implies_score2':'no_counterexample' if c1f==0 else 'has_counterexample','cov0_implies_lt2':'no_counterexample' if c0s2==0 else 'has_counterexample'}
        # combined context arms (exclude NO_CONTEXT & ORACLE2)
        comb={'cov1_score2':0,'cov1_score_lt2':0,'cov0_score2':0,'cov0_score_lt2':0,'cov1_lt2_pids':[],'cov0_s2_pids':[]}
        for arm in ['BASE5','RERANK5','FUSE5']:
            a=jr[arm]; comb['cov1_score2']+=a['cov1_score2']; comb['cov1_score_lt2']+=a['cov1_score_lt2']; comb['cov0_score2']+=a['cov0_score2']; comb['cov0_score_lt2']+=a['cov0_score_lt2']; comb['cov1_lt2_pids']+=a['counterexample_cov1_score_lt2']; comb['cov0_s2_pids']+=a['counterexample_cov0_score2']
        jr['BASE_RERANK_FUSE_combined']=comb
        dres['judges'][jname]=jr
    out['answer_layer'][dsname]=dres
json.dump(out,open('p2r32_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('=== BANKS')
for b in banks:
    r=out['retrieval'][b]; print(b,'n',r['n'],{a:(r['arms'][a]['all5'],r['arms'][a]['all10']) for a in ['BASE','RERANK','FUSE']},'impl',r['implications'],'viol',len(r['violations']))
    print('   title docrep',{a:(r['title_docrep'][a]['title_only_chunks_top5'],r['title_docrep'][a]['docrep5_frozen'],r['title_docrep'][a]['docrep5_notitle'],r['title_docrep'][a]['docrep5_title_only_only']) for a in ['BASE','RERANK','FUSE']})
print('=== SIX BANK DIRS')
for k,v in dirs.items(): print(k,v)
print('=== ANSWER LAYER')
for ds,d in out['answer_layer'].items():
    print(ds)
    for j,jr in d['judges'].items():
        print(' ',j)
        for arm in ['BASE5','RERANK5','FUSE5','BASE_RERANK_FUSE_combined','ORACLE2','NO_CONTEXT']:
            a=jr[arm]; print('   ',arm,{k:a[k] for k in a if k not in ('counterexample_cov1_score_lt2','counterexample_cov0_score2','cov1_lt2_pids','cov0_s2_pids')},'c1f_pids',a.get('counterexample_cov1_score_lt2'),'c0s2_pids',a.get('counterexample_cov0_score2'))
