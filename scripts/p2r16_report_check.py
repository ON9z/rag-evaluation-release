# -*- coding: utf-8 -*-
import json,pathlib
t=pathlib.Path('p2r16_report.md').read_text(encoding='utf-8')
req=['heldout_query_checkpoint_n8','blind_to_trigger_evidence=false','confirmatory_supported=0','exploratory_only','n=8']
labels={k:(k in t) for k in req}
banned=['独立验证','外部验证','held-out 验证成功','泛化','显著','reranker 有效','修复成功','优于','证明','跨 bank 一致','确认性','稳定证据','合并 n','汇总 p']
neg=['不得','不能','不称','不是','禁止','非','不 pool','不合并','不互相验证','仅','不可','未','只']
def scan(t):
    hits=[]
    for ln in t.splitlines():
        if any(m in ln for m in neg): continue
        for b in banned:
            if b in ln: hits.append([b,ln.strip()[:120]])
    return hits
hits=scan(t); bad='significant p<0.01 独立验证 reranker 有效 泛化'
assert scan(bad)
out={'required_labels':labels,'all_required':all(labels.values()),'affirmative_hits':hits,'scan_pass':all(labels.values()) and not hits,'injection_hits':scan(bad)}
json.dump(out,open('p2r16_report_check.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
