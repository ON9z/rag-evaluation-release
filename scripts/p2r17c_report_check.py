# -*- coding: utf-8 -*-
import json,pathlib
t=pathlib.Path('p2r17c_report.md').read_text(encoding='utf-8')
req=['answer_layer_exploratory_diagnostic_corrected_v2','confirmatory_supported=0','exploratory_only','n=24','arm-label blind']
labels={k:(k in t) for k in req}
banned=['answer accuracy','RAG 端到端','reranker 有效','FUSE 提升','修复成功','独立验证','泛化','显著','优于','证明','必要','充分','确认性']
neg=['不得','不能','不称','不是','禁止','非','不 pool','不合并','不互相验证','仅','不可','未','只']
def scan(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan(t); bad='significant answer accuracy RAG 端到端 reranker 有效 泛化'
assert scan(bad)
out={'required_labels':labels,'all_required':all(labels.values()),'affirmative_hits':hits,'scan_pass':all(labels.values()) and not hits,'injection_hits':scan(bad)}
json.dump(out,open('p2r17c_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
