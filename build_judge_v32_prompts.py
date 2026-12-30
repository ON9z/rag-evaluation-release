# -*- coding: utf-8 -*-
import json,pathlib,sqlite3
OUT=pathlib.Path('.')
ann={json.loads(l)['id']:json.loads(l) for l in open('queries_multi39_annotated.jsonl',encoding='utf-8') if l.strip()}
m=json.load(open('answer_pilot_results.json',encoding='utf-8')); qres=json.load(open('answer_q_pilot_results.json',encoding='utf-8'))
nr={arm:json.load(open(f'answer_nr_{arm}_results.json',encoding='utf-8'))['details'] for arm in ['parametric','strict']}
con=sqlite3.connect('rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
items=[]
for arm_key,src,key in [('oracle','m','oracle'),('retrieved','m','retrieved_bge_top5'),('oracle','q','oracle'),('retrieved','q','retrieved_bge_top5')]:
    data=m if src=='m' else qres
    for x in data[key]['details']:
        q=x['id']; a=ann[q]
        items.append({'arm':arm_key,'qid':q,'query':a['query'],'contexts':[{'chunk_id':c,'text':texts[c]} for c in x['context_ids']],'gold_answer':a['gold_answer'],'required_quotes':[u['quote'] for u in a['required_quotes']],'answer':x['answer'],'cited_chunk_ids':x['cited_chunk_ids'],'abstain':x['abstain']})
for arm in ['parametric','strict']:
    for q,x in nr[arm].items():
        a=ann[q]
        items.append({'arm':arm,'qid':q,'query':a['query'],'contexts':[],'gold_answer':a['gold_answer'],'required_quotes':[u['quote'] for u in a['required_quotes']],'answer':x['answer'],'cited_chunk_ids':x['cited_chunk_ids'],'abstain':x['abstain']})
# use same JID assignment as old answer_nr_judge_mapping (J01-J64) so paired item-level comparison
oldmap=json.loads((OUT/'answer_nr_judge_mapping.json').read_text(encoding='utf-8'))
# map key (arm,qid)->jid
key2jid={(v['arm'],v['qid']):jid for jid,v in oldmap.items()}
for x in items: x['jid']=key2jid[(x['arm'],x['qid'])]
items.sort(key=lambda x:x['jid'])
head=("你是受训的人类评估者，只执行下列 rubric；不得推断模型、系统或作者身份。\n"
"“人的视角”指合格非专家用户的信息需求与可接受错误标准，由给定事实清单和 rubric 明确定义；不是宽容，不是常识印象，不是专家额外知识。\n"
"先提取答案中可核验的事实主张，逐条对照给定事实清单/证据，标注 supported / unsupported / uncertain / not addressed。\n"
"只按 rubric 分项打分；不得以长度、格式、语气、自信度、术语密度、引用数量、模型来源作为加分或减分依据；不得偏好与你风格相似的答案。\n"
"每个分数必须给出答案片段 + 证据 + 一句理由；证据不足或事实清单未覆盖时标 uncertain，按下列规则处理，不得脑补。\n"
"每次只评一个答案，不看其他候选；忽略答案顺序与标签；不得猜测其他 judge 的分数。\n"
"【分数锚点】correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、仅缺次要限定；1=至少一条必需事实正确但缺一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答；部分拒答按缺失必需事实扣分不得给3。faithfulness(0-2)：2=所有非平凡 claim 可从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造；恰当 abstain 且无编造=2；空 contexts 记 null/N/A 不扣分。citation(0-2)：2=所引 chunk_ids 存在且支持 claim（恰当 abstain 可引用说明缺失记2）；1=部分支持/引用不精确或个别不支持；0=引用缺失、虚构或矛盾；空 contexts 记 null/N/A 不扣分。context_sufficiency：true=contexts 含回答全部必需事实证据；false=至少一条必需事实证据不在 contexts；空 contexts=false。abstain_appropriate：true 当且仅当 (contexts 不足且明确对缺失部分 abstain) 或 (contexts 足够且未拒答)；contexts 不足却作答=false；contexts 足够却拒答=false；空 contexts 下明确拒答=true。\n"
"不得使用无锚点全局形容词（宽容/大致正确/有用就行/不要吹毛求疵/整体印象/给部分分/宁愿严格或宽松/critical expert-style 等）；证据不足标 uncertain。\n"
"只输出一个 ```json 代码块，数组 8 个对象：{\"jid\":\"J..\",\"correctness\":0-3,\"faithfulness\":0-2或null,\"citation\":0-2或null,\"context_sufficiency\":true/false,\"abstain_appropriate\":true/false,\"notes\":\"<=60字\"}。不要输出其他内容。\n\n")
for bi in range(0,64,8):
    part=items[bi:bi+8]
    (OUT/f'answer_judge_v32_prompt_{bi//8+1}.md').write_text(head+json.dumps([{k:v for k,v in x.items() if k!='arm'} for x in part],ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('built v3.2 prompts',8,'items',len(items),'first last jid',items[0]['jid'],items[-1]['jid'])
