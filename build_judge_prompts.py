# -*- coding: utf-8 -*-
import json, sqlite3, pathlib, random
OUT=pathlib.Path(__file__).resolve().parent
res=json.loads((OUT/'answer_pilot_results.json').read_text(encoding='utf-8'))
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
items=[]; mapping={}
for arm,key in [('oracle','oracle'),('retrieved','retrieved_bge_top5')]:
    for x in res[key]['details']:
        items.append({'arm':arm,'query_id':x['id'],'answer':x['answer'],'cited_chunk_ids':x['cited_chunk_ids'],'abstain':x['abstain'],'contexts':[{'chunk_id':cid,'text':texts[cid]} for cid in x['context_ids']],'gold_answer':ann[x['id']]['gold_answer'],'required_quotes':[u['quote'] for u in ann[x['id']]['required_quotes']],'query':ann[x['id']]['query']})
rng=random.Random(20261224); rng.shuffle(items)
for i,it in enumerate(items,1):
    jid=f'J{i:02d}'; mapping[jid]={'arm':it['arm'],'query_id':it['query_id']}
    it['jid']=jid
for batch,part in [('a',items[:8]),('b',items[8:])]:
    head=("你是独立 RAG 评审员。请按下面 rubric 盲评 8 条回答，不要猜测回答来自哪个系统；只依据给出的 query、上下文 contexts、gold_answer、required_quotes。\n"
          "rubric：\n"
          "- correctness: 3=回答覆盖 gold_answer 的全部必需事实且无矛盾；2=主要事实正确但缺次要限定；1=部分正确/含明显错误；0=错误/答非所问/对可答题拒答。\n"
          "- faithfulness: 2=答案中所有非平凡 claim 都能从 contexts 推出；1=有次要 unsupported claim；0=主要 claim 不受 contexts 支持。\n"
          "- citation: 2=所引 chunks 支持对应答案且引用存在于 contexts；1=部分支持/引用不精确；0=引用缺失/错误/不支持；如果回答 abstain=true 且 contexts 确实不足，则 citation 记 2（若 contexts 足够却拒答则 correctness 记 0）。\n"
          "- abstain_correct: contexts 是否确实不足以回答该问题（true/false）；如果 contexts 足够而回答拒答，abstain_correct=false。\n"
          "只输出一个 ```json 代码块，数组 8 个对象：{\"jid\":\"J..\",\"correctness\":0-3,\"faithfulness\":0-2,\"citation\":0-2,\"abstain_correct\":true/false,\"notes\":\"<=60字\"}。不要输出其他内容。\n\n")
    p=OUT/f'answer_judge_prompt_{batch}.md'
    p.write_text(head+json.dumps(part,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print(batch,'chars',len(p.read_text(encoding='utf-8')),'items',[x['jid'] for x in part])
(OUT/'answer_judge_mapping.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf-8')
