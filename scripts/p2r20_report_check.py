# -*- coding: utf-8 -*-
import json,pathlib
t=pathlib.Path('p2r20_report.md').read_text(encoding='utf-8')
req=['context_aware_judge_rubric_calibration_diagnostic','confirmatory_supported=0','exploratory_only','n=48','48/48','H3_vs_C3','C2_vs_C3']
labels={k:(k in t) for k in req}
banned=['answer accuracy','提升','更好','优于','显著','因果','泛化','独立验证','确认性','部署','证明','改善','更准','更公平','修复']
neg=['不得','不能','不称','不是','禁止','非','仅','不可','未','只','无','不作','不要','不写','不把','不合并','不推广']
def scan(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan(t); inj=scan('显著 提升 answer accuracy 因果 改善 修复 证明')
out={'required_labels':labels,'all_required':all(labels.values()),'affirmative_hits':hits,'injection_hits':inj,'scan_pass':all(labels.values()) and not hits and len(inj)>=4}
json.dump(out,open('p2r20_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
