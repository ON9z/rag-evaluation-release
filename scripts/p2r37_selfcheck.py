# -*- coding: utf-8 -*-
import json,hashlib,pathlib,sqlite3,unicodedata
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
r=json.load(open('p2r37_results.json',encoding='utf-8'))
assert r['meta']['n']==9 and r['meta']['controls']['full_top5_top10_match_frozen_rows'] and r['meta']['controls']['minilm_token_max']==230 and r['meta']['controls']['token_gt512']==0
for a in ['BASE','BASE_nf','RERANK','RERANK_nf','FUSE','FUSE_nf']:
    assert sum(r['rows'][a][p]['all5'] for p in r['rows'][a])==r['arm_summaries'][a]['all5']
    assert sum(r['rows'][a][p]['all10'] for p in r['rows'][a])==r['arm_summaries'][a]['all10']
    if a.endswith('_nf'): assert r['arm_summaries'][a]['title_top5']==0
assert [r['arm_summaries'][a]['all5'] for a in ['BASE','BASE_nf','RERANK','RERANK_nf','FUSE','FUSE_nf']]==[5,6,5,4,5,6]
assert r['contrasts']['BASE_to_BASE_nf|all5']['improved_pids']==['P2R31C013']
assert r['contrasts']['RERANK_to_RERANK_nf|all5']['worse_pids']==['P2R31C005']
# title top10 nf = 0 check from DB
con=sqlite3.connect('rag_p2r31_corpus_bge.db'); rows=con.execute('select id,heading,text from chunks order by id').fetchall(); con.close()
ch={x[0]-1:(x[1] or '',x[2]) for x in rows}; title={cid for cid,(h,t) in ch.items() if N(t)==N(h)}
for a in ['BASE_nf','RERANK_nf','FUSE_nf']:
    for p in r['rows'][a]:
        assert not (set(r['rows'][a][p]['top10_ids'])&title),a
mp=json.load(open('p2r37_manifest_pre.json',encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,bad
rc=json.load(open('p2r37_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'bank':'P2R31','n':9,'all5':{'BASE':5,'BASE_nf':6,'RERANK':5,'RERANK_nf':4,'FUSE':5,'FUSE_nf':6},'all10':{'BASE':7,'BASE_nf':7,'RERANK':9,'RERANK_nf':9,'FUSE':8,'FUSE_nf':8},'contrasts_all5':{'BASE':[1,8,0],'RERANK':[0,8,1],'FUSE':[1,8,0]},'title_top10_nf_zero':True,'controls_ok':True,'manifest_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r37_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
