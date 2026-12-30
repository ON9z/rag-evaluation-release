# -*- coding: utf-8 -*-
import json,pathlib,random,sqlite3
OUT=pathlib.Path('.')
sample=json.loads((OUT/'fresh_answerability_audit_sample.json').read_text(encoding='utf-8'))
allq={q['id']:q for q in sample['all']}
res=json.loads((OUT/'results_fresh_for_old_queries.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']
det={x['id']:x for x in res}
con=sqlite3.connect('rag_p2_fresh_bge.db'); texts={i-1:t for i,t in con.execute('select id,text from chunks')}; con.close()
items=[]
for qid in sample['sample']:
    q=allq[qid]; d=det[qid]; cids=d['top50_ids'][:10]
    items.append({'id':qid,'query':q['query'],'gold_answer':q['gold_answer'],'contexts':[{'chunk_id':c,'text':texts[c]} for c in cids]})
rng=random.Random(20261224); rng.shuffle(items)
for i,x in enumerate(items,1): x['jid']=f'FA{i:02d}'
pathlib.Path('fresh_answerability_judge_mapping.json').write_text(json.dumps({x['jid']:x['id'] for x in items},ensure_ascii=False,indent=2),encoding='utf-8')
head=("你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份 fresh corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 fresh contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。\n"
"定义：\n"
"- full：contexts 支持旧 gold_answer 的全部关键 answer units/结论（实体、数值、条件，语义等价可以；必须能复现旧答的关键事实）。\n"
"- partial：contexts 支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答。\n"
"- not：contexts 无支持、矛盾、或仅术语/主题重合。\n"
"必须引用支持判断的 chunk_id；如果 full/partial 但找不到明确支持 chunk，改 not。\n"
"只输出一个 ```json 代码块，数组含本批对象：{\"jid\":\"FA01\",\"verdict\":\"full|partial|not\",\"cited_chunk_ids\":[整数],\"reason\":\"<=50字\"}。不要输出其他内容。\n\n")
for bi in range(0,len(items),8):
    part=items[bi:bi+8]
    (OUT/f'fresh_answerability_prompt_{bi//8+1}.md').write_text(head+json.dumps([{k:v for k,v in x.items() if k!='id'} for x in part],ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('items',len(items),'batches',(len(items)+7)//8)
