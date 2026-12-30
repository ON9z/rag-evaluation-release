# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3,random
OUT=pathlib.Path('.')
sample=json.loads((OUT/'fresh_answerability_audit_sample.json').read_text(encoding='utf-8')); allq={q['id']:q for q in sample['all']}
old={x['id']:x for x in json.loads((OUT/'results_arxiv_for_old_queries.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
new={x['id']:x for x in json.loads((OUT/'results_arxiv_for_old_queries_dedup.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
def canon(s):
 m=re.search(r'([0-9]{4}\.[0-9]{4,5})',s); return m.group(1) if m else s
changed=[q for q in sample['sample'] if set(canon(x) for x in old[q]['top5_docs'])!=set(canon(x) for x in new[q]['top5_docs'])]
need=sorted(set(changed+['B088']))
print('need rejudge',len(need),need)
con=sqlite3.connect('rag_p2_arxiv_bge.db'); texts={i-1:t for i,t in con.execute('select id,text from chunks')}; con.close()
items=[]
for qid in need:
 q=allq[qid]; cids=new[qid]['top50_ids'][:10]
 items.append({'id':qid,'query':q['query'],'gold_answer':q['gold_answer'],'contexts':[{'chunk_id':c,'text':texts[c]} for c in cids]})
rng=random.Random(20261225); rng.shuffle(items)
for i,x in enumerate(items,1): x['jid']=f'AP{i:02d}'
pathlib.Path('arxiv_audit_patch_mapping.json').write_text(json.dumps({x['jid']:x['id'] for x in items},ensure_ascii=False,indent=2),encoding='utf-8')
head=("你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts**能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。\n定义：full=contexts支持旧gold_answer全部关键answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分key unit或泛结论但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的chunk_id；若full/partial但找不到明确支持chunk，改not。\n只输出一个 ```json 代码块，数组对象：{\"jid\":\"AP01\",\"verdict\":\"full|partial|not\",\"cited_chunk_ids\":[整数],\"reason\":\"<=50字\"}。不要输出其他内容。\n\n")
for bi in range(0,len(items),8):
 part=items[bi:bi+8]
 (OUT/f'arxiv_audit_patch_prompt_{bi//8+1}.md').write_text(head+json.dumps([{k:v for k,v in x.items() if k!='id'} for x in part],ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('batches',(len(items)+7)//8)
