# -*- coding: utf-8 -*-
import json
a=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']; b=json.load(open('p2r18_contexts.json',encoding='utf-8'))['contexts']
K={
 'HQ04|ORACLE_DOCS':['multimodal','cross-modal','forget'],
 'HQ06|ORACLE_DOCS':['RLCP','Regenerative Logic-Core','logic','reasoning','decoupl'],
 'HQ12|ORACLE_DOCS':['frozen','orthogonality','retrieval keys','test-time task labels','retrain'],
 'HQ19|ORACLE2':['internet','web','scale','knowledge'],
 'HQ16|ORACLE_DOCS':['negative','reference','contrast','polar','opposite','representation'],
 'HQ20|ORACLE_DOCS':['curvature','open-book','open book','general reasoning','retain'],
 'HQ18|ORACLE_DOCS':['dynamic','correction','highly','variation','error'],
 'HQ26|ORACLE2':['video search','long video','temporal grounding','video understanding','temporal','VidLM'],
 'HQ26|ORACLE_DOCS':['video search','long video','temporal grounding','video understanding','temporal','VidLM'],
 'HQ24|ORACLE_DOCS':['QLoRA','Quantized Low-Rank Adaptation','quantiz'],
 'HQ25|ORACLE2':['threshold','selection pressure','success','pressure'],
 'HQ22|ORACLE2':['model averaging','transfer learning','related tasks','averaging','merg'],
}
out={}
for k,kws in K.items():
    p,arm=k.split('|'); text='\n'.join(a[p]['ORACLE2']['passages'] if arm=='ORACLE2' else b[p]['passages'])
    hits={w:text.lower().count(w.lower()) for w in kws if w.lower() in text.lower()}
    out[k]={'keywords':kws,'hits':hits,'any_hit':bool(hits)}
print(json.dumps(out,ensure_ascii=False,indent=1))
json.dump({'note':'post-hoc exploratory keyword check; not causal; keywords chosen after reading DeepSeek reasons and contexts','items':out,'any_hit_n':sum(v['any_hit'] for v in out.values()),'n':len(out)},open('p2r20_context_keyword_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
