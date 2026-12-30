# -*- coding: utf-8 -*-
import json, sqlite3, pathlib, random
OUT=pathlib.Path(__file__).resolve().parent
res=json.loads((OUT/'answer_q_pilot_results.json').read_text(encoding='utf-8'))
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
items=[]; mapd={}
raw=[]
for arm,key in [('oracle','oracle'),('retrieved','retrieved_bge_top5')]:
    for x in res[key]['details']:
        raw.append({'arm':arm,'query_id':x['id'],'answer':x['answer'],'cited_chunk_ids':x['cited_chunk_ids'],'abstain':x['abstain'],'contexts':[{'chunk_id':cid,'text':texts[cid]} for cid in x['context_ids']],'gold_answer':ann[x['id']]['gold_answer'],'required_quotes':[u['quote'] for u in ann[x['id']]['required_quotes']],'query':ann[x['id']]['query']})
rng=random.Random(20261224); rng.shuffle(raw)
for i,it in enumerate(raw,1):
    jid=f'K{i:02d}'; mapd[jid]={'arm':it['arm'],'query_id':it['query_id']}; it['jid']=jid; items.append(it)
head=("你是独立 RAG 评审员，用**严谨的人类评分视角**逐项核对 8 条回答；不要看/猜回答来自哪个系统。只依据给出的 query、contexts、gold_answer、required_quotes，不要用外部知识补事实。\n"
"【人类评分约定（务必先读）】\n"
"- 不要因为回答语言流畅、篇幅长、语气自信而给高分；也不要因为它比参考答案短就扣分；只按事实是否覆盖与是否被上下文支持。\n"
"- 先做事实清单：把 gold_answer 拆成必需事实；逐项核对 answer 是否覆盖（同义表达算覆盖，数字/名称/关系必须准确）。\n"
"- correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、只缺次要限定；1=部分正确/至少一条必需事实正确，但缺少一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答。部分拒答只答一半按缺失的必需事实扣分，不能给3。\n"
"- context_sufficiency: true=contexts 中已包含回答全部必需事实所需证据；false=至少一条必需事实的证据不在 contexts 中。\n"
"- abstain_appropriate: true 当且仅当 (contexts 不足且 answer 明确对缺失部分 abstain/拒答) 或 (contexts 足够且 answer 未拒答)；contexts 不足但 answer 仍编造/作答则为 false；contexts 足够却拒答为 false。\n"
"- faithfulness(0-2)：2=答案所有非平凡 claim 都能从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造。若 answer 恰当地 abstain 且没有编造，记 2。\n"
"- citation(0-2)：2=所引 chunk_ids 都存在且支持对应 claim（恰当 abstain 时可引用说明缺失的上下文，记2）；1=部分支持/引用不精确或个别引用不支持；0=引用缺失、虚构或与上下文矛盾。\n"
"只输出一个 ```json 代码块，数组 8 个对象：{\"jid\":\"K..\",\"correctness\":0-3,\"faithfulness\":0-2,\"citation\":0-2,\"context_sufficiency\":true/false,\"abstain_appropriate\":true/false,\"notes\":\"<=60字\"}。不要输出其他内容。\n\n")
for batch,part in [('a',items[:8]),('b',items[8:])]:
    p=OUT/f'answer_judge_q_v2_{batch}.md'; p.write_text(head+json.dumps(part,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print(batch,len(p.read_text(encoding='utf-8')),[x['jid'] for x in part])
(OUT/'answer_judge_q_mapping.json').write_text(json.dumps(mapd,ensure_ascii=False,indent=2),encoding='utf-8')
