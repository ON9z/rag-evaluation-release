# -*- coding: utf-8 -*-
import json,pathlib,random,sqlite3
OUT=pathlib.Path('.')
sample=json.loads((OUT/'fresh_answerability_audit_sample.json').read_text(encoding='utf-8')); allq={q['id']:q for q in sample['all']}
res=json.loads((OUT/'results_arxiv_for_old_queries.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']; det={x['id']:x for x in res}
con=sqlite3.connect('rag_p2_arxiv_bge.db'); texts={i-1:t for i,t in con.execute('select id,text from chunks')}; con.close()
items=[]
for qid in sample['sample']:
 q=allq[qid]; cids=det[qid]['top50_ids'][:10]; items.append({'id':qid,'query':q['query'],'gold_answer':q['gold_answer'],'contexts':[{'chunk_id':c,'text':texts[c]} for c in cids]})
rng=random.Random(20261224); rng.shuffle(items)
for i,x in enumerate(items,1): x['jid']=f'AA{i:02d}'
pathlib.Path('arxiv_answerability_judge_mapping.json').write_text(json.dumps({x['jid']:x['id'] for x in items},ensure_ascii=False,indent=2),encoding='utf-8')
head=("你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。\n"
"定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。\n"
"只输出一个 ```json 代码块，数组对象：{\"jid\":\"AA01\",\"verdict\":\"full|partial|not\",\"cited_chunk_ids\":[整数],\"reason\":\"<=50字\"}。不要输出其他内容。\n\n")
for bi in range(0,len(items),8):
 part=items[bi:bi+8]
 (OUT/f'arxiv_answerability_prompt_{bi//8+1}.md').write_text(head+json.dumps([{k:v for k,v in x.items() if k!='id'} for x in part],ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('items',len(items),'batches',(len(items)+7)//8)
