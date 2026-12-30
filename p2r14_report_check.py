# -*- coding: utf-8 -*-
import json, pathlib, hashlib
report=pathlib.Path('p2r14_report.md').read_text(encoding='utf-8')
required=['external_bank_exploratory_validation','confirmatory_supported=0','mcnemar_p=null','blind_to_trigger_evidence=false','exploratory_only']
labels_ok={k:(k in report) for k in required}
banned=['external validation 成功','外部验证成功','独立验证','独立复制','确认性复制','reranker 有效','rerank 提升','显著提升','显著','证明','泛化','纯语言因果','机制成立','与 P2R-10 合并','汇总 p']
neg_markers=['不得','不能','不称','不是','禁止','非','不可','不构成','不 pool','不合并','不互相验证','仅']
def scan_text(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg_markers): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan_text(report)
# injection negative control
bad_text='significant p=0.01 external validation 外部验证成功 reranker 有效'
assert scan_text(bad_text)
out={'required_labels':labels_ok,'all_required_present':all(labels_ok.values()),'affirmative_scan_hits':hits,'scan_pass':all(labels_ok.values()) and len(hits)==0,'injection_scan_hits':scan_text(bad_text)}
json.dump(out,open('p2r14_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
