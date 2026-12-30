# -*- coding: utf-8 -*-
import json, sqlite3, pathlib
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
d=json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))
details={x['id']:x for x in d['hybrid_rerank']['details']}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
ids=[f'M{i:02d}' for i in range(1,9)]
def build(arm):
    blocks=[]
    for qid in ids:
        a=ann[qid]
        if arm=='oracle':
            cids=[]
            for u in a['required_quotes']: cids.append(u['source_chunk_id_0based'])
        else:
            cids=list(details[qid]['top5_ids'])
        ctx=[{'chunk_id':cid,'text':texts[cid]} for cid in cids if cid in texts]
        blocks.append({'id':qid,'query':a['query'],'contexts':ctx})
    head=("你是 RAG 回答生成器。下面每个问题给出若干检索到的上下文 chunk（chunk_id + text）。\n"
          "规则：1) 只能依据所给上下文回答，不得使用外部知识；2) 若上下文不足以回答问题，设 abstain=true 并简短说明；"
          "3) 不要假设缺失信息；4) 输出**仅一个 ```json 代码块**，数组含 8 个对象，每对象字段："
          "`id`,`answer`(简体中文, <=120字),`cited_chunk_ids`(整数数组, 只能来自该题 contexts),`abstain`(bool)。\n"
          "不要输出 JSON 外的解释。\n\n题目与上下文：\n")
    p=OUT/f'answer_prompt_{arm}.md'
    p.write_text(head+json.dumps(blocks,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print(arm,'chars',len(p.read_text(encoding='utf-8')),'contexts counts',[(b['id'],len(b['contexts'])) for b in blocks])
build('oracle'); build('retrieved')
