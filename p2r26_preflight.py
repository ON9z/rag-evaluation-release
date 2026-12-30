import json,hashlib,pathlib
files=['p2r22_results.json','p2r23c_results.json','p2r25_results.json']; h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in files}
r22=json.load(open('p2r22_results.json',encoding='utf-8'))['item_scores']; r23=json.load(open('p2r23c_results.json',encoding='utf-8'))['item_scores']; r25=json.load(open('p2r25_results.json',encoding='utf-8'))['item_scores']
assert len(r22)==120 and len(r23)==40 and len(r25)==50
for x in r22: assert all(x[k] in (0,1,2) for k in ['D1_r1','D1_r2','D1_r3','D1_r1','H1_r1','H1_r2','H1_r3'])
for x in r23: assert all(x[k] in (0,1,2) for k in ['D1a','D1b','D1c','H1a','H1b'])
for x in r25: assert all(x[k] in (0,1,2) for k in ['D1a','D1b','D1c','H1a','H1b'])
def alldiff(rows,keys):
    out=[x for x in rows if len({x[k] for k in keys})==3]
    return len(out),[(x['pid'],x['arm']) for x in out]
print('diff DS1',alldiff(r22,['D1_r1','D1_r2','D1_r3']),'DS2',alldiff(r22,['H1_r1','H1_r2','H1_r3']),'DS3',alldiff(r23,['D1a','D1b','D1c']),'DS5',alldiff(r25,['D1a','D1b','D1c']))
assert alldiff(r22,['D1_r1','D1_r2','D1_r3'])[0]==0 and alldiff(r22,['H1_r1','H1_r2','H1_r3'])[0]==1 and alldiff(r23,['D1a','D1b','D1c'])[0]==0 and alldiff(r25,['D1a','D1b','D1c'])[0]==0
json.dump({'checks':{'sources_ok':True,'alldiff_expected_ok':True,'protected_hashes':h},'pass':True},open('p2r26_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('preflight ok')
