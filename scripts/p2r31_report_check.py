# -*- coding: utf-8 -*-
import json,pathlib
t=pathlib.Path('p2r31_report.md').read_text(encoding='utf-8')
req=['new_snapshot_heading_reranker_prospective_check','confirmatory_supported=0','exploratory_only','RERANK_H','all@10','all@5','0 / same 9 / worse 0']
labels={k:(k in t) for k in req}
banned=['answer accuracy','提升','更好','优于','显著','因果','泛化','独立验证','确认性','部署','证明','改善','更准','更公平','修复','可靠','稳定','有效','复现','最优','外部验证']
neg=['不得','不能','不称','不是','禁止','非','仅','不可','未','只','无','不作','不要','不写','不把','不合并','不推广','不随','并非','不在此','不能当','不可区分','不因','未出现','不据','不称稳定','不 pool','不称复现','不称验证','不称独立','不称外部','并未','不能归','不能外推','前瞻≠确认']
def scan(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan(t); inj=scan('显著 提升 answer accuracy 因果 改善 修复 证明 可靠 稳定 有效 复现 最优')
out={'required_labels':labels,'all_required':all(labels.values()),'affirmative_hits':hits,'injection_hits':inj,'scan_pass':all(labels.values()) and not hits and len(inj)>=4}
json.dump(out,open('p2r31_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
