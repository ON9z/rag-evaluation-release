# -*- coding: utf-8 -*-
import json,pathlib
t=pathlib.Path('p2r19_report.md').read_text(encoding='utf-8')
req=['second_judge_family_reliability_diagnostic','confirmatory_supported=0','exploratory_only','arm-label blind','n=48'] if False else ['second_judge_family_reliability_diagnostic','confirmatory_supported=0','exploratory_only','arm-label blind','48 items']
labels={k:(k in t) for k in req}
banned=['answer accuracy','提升','更好','优于','显著','因果','泛化','独立验证','确认性','部署','同号=支持']
neg=['不得','不能','不称','不是','禁止','非','仅','不可','未','只']
def scan(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan(t); assert scan('显著 提升 answer accuracy 因果')
out={'required_labels':labels,'all_required':all(labels.values()),'affirmative_hits':hits,'scan_pass':all(labels.values()) and not hits,'injection_hits':scan('显著 提升 answer accuracy 因果')}
json.dump(out,open('p2r19_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
