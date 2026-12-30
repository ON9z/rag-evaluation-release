# -*- coding: utf-8 -*-
import json, pathlib
report=pathlib.Path('p2r15_report.md').read_text(encoding='utf-8')
required=['post_hoc_two_bank_exploratory_repair','two_bank_reuse=true','blind_to_trigger_evidence=false','confirmatory_supported=0','mcnemar_p=null','exploratory_only']
labels={k:(k in report) for k in required}
banned=['修复成功','reranker 有效','cross-bank','跨 bank 一致','外部验证成功','独立验证','确认性','泛化','显著','提升','优于','证明','纯语言因果','机制成立','合并 p','汇总 p']
neg=['不得','不能','不称','不是','禁止','非','不 pool','不合并','不互相验证','仅','不可','未']
def scan(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan(report)
bad='显著 p<0.05 修复成功 reranker 有效 跨 bank 一致'
assert scan(bad)
out={'required_labels':labels,'all_required_present':all(labels.values()),'affirmative_scan_hits':hits,'scan_pass':all(labels.values()) and not hits,'injection_hits':scan(bad)}
json.dump(out,open('p2r15_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
