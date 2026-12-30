# -*- coding: utf-8 -*-
import json,re,pathlib,sys
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))
jmap={x['jid']:x for x in json.load(open('p2r17c_jid_map.json',encoding='utf-8'))['mapping']}
def extract(txt):
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',txt,flags=re.S)
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and isinstance(v[0],dict) and 'jid' in v[0] and 'score' in v[0]: return v
        except Exception: pass
    return None
allrec={}
for bi,b in enumerate(jb['batches'],1):
    t=pathlib.Path(f'p2r17c_judge_reply_{bi}.md').read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I),(bi,ms[-1:] if ms else None)
    arr=extract(t)
    if not arr: print('PARSE FAIL batch',bi); sys.exit(2)
    exp=[x['jid'] for x in b]
    got=[x.get('jid') for x in arr]
    if got!=exp: print('JID MISMATCH batch',bi,'missing',sorted(set(exp)-set(got)),'extra',sorted(set(got)-set(exp))); sys.exit(2)
    for x in arr:
        assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'}, (bi,x)
        assert x['score'] in (0,1,2) and isinstance(x['score'],int)
        for k in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']: assert isinstance(x[k],bool)
        assert isinstance(x['missing_key_points'],list)
        jid=x['jid']; assert jid not in allrec
        allrec[jid]={**x,'batch':bi,'arm':jmap[jid]['arm'],'pid':jmap[jid]['pid']}
assert len(allrec)==120
json.dump({'judge_model':'Hy4.1 flash','n':120,'records':allrec},open('p2r17c_judge_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('parsed all 10 batches 120 unique jids OK')
