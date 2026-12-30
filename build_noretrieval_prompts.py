# -*- coding: utf-8 -*-
import json,pathlib,random
OUT=pathlib.Path('.')
ann={json.loads(l)['id']:json.loads(l) for l in open('queries_multi39_annotated.jsonl',encoding='utf-8') if l.strip()}
qids=[f'M{i:02d}' for i in range(1,9)]+[f'Q{i:02d}' for i in range(1,9)]
rng=random.Random(20261224); order=qids[:]; rng.shuffle(order)
anon={qid:f'NR{i+1:02d}' for i,qid in enumerate(order)}
pathlib.Path('answer_nr_mapping.json').write_text(json.dumps({'seed':20261224,'anon_to_qid':{v:k for k,v in anon.items()},'qid_to_anon':anon},ensure_ascii=False,indent=2),encoding='utf-8')
blocks=[{'id':anon[q],'query':ann[q]['query']} for q in order]
head1=("你是回答生成器。下面每个问题**没有提供任何上下文或文档**。\n"
"规则：1) 可以依据你自身的知识回答；2) 如果不确定或不知道，设 abstain=true 并简短说明；"
"3) 不要编造引用；cited_chunk_ids 必须是空数组 []；4) 输出**仅一个 ```json 代码块**，数组含 8 个对象，每对象字段："
"`id`,`answer`(简体中文, <=120字),`cited_chunk_ids`(空数组),`abstain`(bool)。\n"
"不要输出 JSON 外的其他文字。\n\n题目：\n")
head2=("你是 RAG 回答生成器。下面每个问题给出若干检索到的上下文 chunk（chunk_id + text）。\n"
"规则：1) 只能依据所给上下文回答，不得使用外部知识；2) 若上下文不足以回答问题，设 abstain=true 并简短说明；"
"3) 不要假设缺失信息；4) 输出**仅一个 ```json 代码块**，数组含 8 个对象，每对象字段："
"`id`,`answer`(简体中文, <=120字),`cited_chunk_ids`(整数数组, 只能来自该题 contexts),`abstain`(bool)。\n"
"不要输出 JSON 外的解释。\n\n题目与上下文：\n")
blocks2=[{'id':anon[q],'query':ann[q]['query'],'contexts':[]} for q in order]
for part,sl in [('a',blocks[:8]),('b',blocks[8:])]:
    (OUT/f'answer_prompt_nr_parametric_{part}.md').write_text(head1+json.dumps(sl,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    (OUT/f'answer_prompt_nr_strict_{part}.md').write_text(head2+json.dumps([b for b in blocks2 if b['id'] in {x['id'] for x in sl}],ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('anon map',anon)
