# -*- coding: utf-8 -*-
import json,pathlib,random
OUT=pathlib.Path('.'); D=OUT/'sealed_b_semantic_audit'; D.mkdir(exist_ok=True)
qs={x['pid']:x for x in [json.loads(l) for l in open('sealed_b_queries.jsonl',encoding='utf-8') if l.strip()]}
src={x['pid']:x for x in json.loads(open('sealed_sources_b.json',encoding='utf-8').read())}
rng=random.Random(20261224); pids=sorted(qs); rng.shuffle(pids); sample=pids[:24]
head=("你是审稿人。请逐条判断：给出的问题是自然、自包含的问题吗？它是否**同时必需**两段源文本中的具体事实才能完整回答（缺少任一文本的事实就无法完整回答）？问题是否直接泄漏/照抄了源文本长片段？只依据所给问题与两段源文本，不引入外部知识。\n"
"只输出一个 ```json 代码块，数组对象：{\"pid\":\"B001\",\"natural\":true/false,\"both_required\":true/false/\"uncertain\",\"leakage\":true/false,\"reason\":\"<=40字\"}。不要输出其他文字。\n\n")
for bi in range(0,24,8):
    part=[]
    for pid in sample[bi:bi+8]:
        q=qs[pid]; s=src[pid]
        part.append({'pid':pid,'query':q['query'],'text1':s['A']['text'],'text2':s['B']['text']})
    (D/f'semantic_audit_prompt_{bi//8+1}.md').write_text(head+json.dumps(part,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
(OUT/'sealed_b_semantic_audit_sample.json').write_text(json.dumps({'seed':20261224,'sample':sample},ensure_ascii=False,indent=2),encoding='utf-8')
print('sample',len(sample))
