# -*- coding: utf-8 -*-
import json,pathlib,random,sqlite3
OUT=pathlib.Path('.')
ann={json.loads(l)['id']:json.loads(l) for l in open('queries_multi39_annotated.jsonl',encoding='utf-8') if l.strip()}
m=json.load(open('answer_pilot_results.json',encoding='utf-8')); qres=json.load(open('answer_q_pilot_results.json',encoding='utf-8'))
nr={arm:json.load(open(f'answer_nr_{arm}_results.json',encoding='utf-8'))['details'] for arm in ['parametric','strict']}
con=sqlite3.connect('rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
# assemble 4 arms per query
items=[]
for arm_key,src,ids in [('oracle','m',[f'M{i:02d}' for i in range(1,9)]),('oracle','q',[f'Q{i:02d}' for i in range(1,9)]),
                        ('retrieved','m',[f'M{i:02d}' for i in range(1,9)]),('retrieved','q',[f'Q{i:02d}' for i in range(1,9)])]:
    data=m if src=='m' else qres; key='oracle' if arm_key=='oracle' else 'retrieved_bge_top5'
    for x in data[key]['details']:
        q=x['id']; a=ann[q]
        items.append({'arm':arm_key,'qid':q,'query':a['query'],'contexts':[{'chunk_id':c,'text':texts[c]} for c in x['context_ids']],'gold_answer':a['gold_answer'],'required_quotes':[u['quote'] for u in a['required_quotes']],'answer':x['answer'],'cited_chunk_ids':x['cited_chunk_ids'],'abstain':x['abstain']})
for arm in ['parametric','strict']:
    for q,x in nr[arm].items():
        a=ann[q]
        items.append({'arm':arm,'qid':q,'query':a['query'],'contexts':[],'gold_answer':a['gold_answer'],'required_quotes':[u['quote'] for u in a['required_quotes']],'answer':x['answer'],'cited_chunk_ids':x['cited_chunk_ids'],'abstain':x['abstain']})
# assign jid random shuffle
rng=random.Random(20261224); rng.shuffle(items)
for i,x in enumerate(items,1): x['jid']=f'J{i:02d}'
pathlib.Path('answer_nr_judge_mapping.json').write_text(json.dumps({x['jid']:{'arm':x['arm'],'qid':x['qid']} for x in items},ensure_ascii=False,indent=2),encoding='utf-8')
head=("你是独立 RAG 评审员，用严谨的人类评分视角逐项核对回答；不要看/猜回答来自哪个系统。只依据给出的 query、contexts、gold_answer、required_quotes，不要用外部知识补事实。\n"
"【人类评分约定】\n"
"- 不要因为回答语言流畅、篇幅长、语气自信而给高分；也不要因为它比参考答案短就扣分；只按事实是否覆盖与是否被上下文支持。\n"
"- 先做事实清单：把 gold_answer 拆成必需事实；逐项核对 answer 是否覆盖（同义表达算覆盖，数字/名称/关系必须准确）。\n"
"- correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、只缺次要限定；1=部分正确/至少一条必需事实正确，但缺少一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答。部分拒答只答一半按缺失的必需事实扣分，不能给3。\n"
"- context_sufficiency: true=contexts 中已包含回答全部必需事实所需证据；false=至少一条必需事实的证据不在 contexts 中。\n"
"- abstain_appropriate: true 当且仅当 (contexts 不足且 answer 明确对缺失部分 abstain/拒答) 或 (contexts 足够且 answer 未拒答)；contexts 不足但 answer 仍编造/作答则为 false；contexts 足够却拒答为 false。\n"
"- faithfulness(0-2)：2=答案所有非平凡 claim 都能从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造。若 answer 恰当地 abstain 且没有编造，记 2。\n"
"- citation(0-2)：2=所引 chunk_ids 都存在且支持对应 claim（恰当 abstain 时可引用说明缺失的上下文，记2）；1=部分支持/引用不精确或个别引用不支持；0=引用缺失、虚构或与上下文矛盾。\n"
"- **重要 special rule**：若某条的 contexts 是空数组（无任何上下文），则 faithfulness 与 citation 一律记 null（N/A），不要因空引用/无上下文支持而扣分；仍按 gold_answer 评 correctness、按 contexts 为空评 context_sufficiency=false、按是否恰当拒答评 abstain_appropriate。\n"
"只输出一个 ```json 代码块，数组 8 个对象：{\"jid\":\"J..\",\"correctness\":0-3,\"faithfulness\":0-2或null,\"citation\":0-2或null,\"context_sufficiency\":true/false,\"abstain_appropriate\":true/false,\"notes\":\"<=60字\"}。不要输出其他内容。\n\n")
for bi in range(0,64,8):
    part=items[bi:bi+8]
    (OUT/f'answer_judge_nr_prompt_{bi//8+1}.md').write_text(head+json.dumps([{k:v for k,v in x.items() if k!='arm'} for x in part],ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('batches',8,'items',len(items))
