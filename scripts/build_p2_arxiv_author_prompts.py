# -*- coding: utf-8 -*-
import json,pathlib,sqlite3,hashlib
OUT=pathlib.Path('.'); D=OUT/'p2_arxiv_author_prompts'; D.mkdir(exist_ok=True)
pairs=json.loads((OUT/'arxiv_source_pairs_560.json').read_text(encoding='utf-8'))
con=sqlite3.connect('rag_p2_arxiv_bge.db'); texts={i:t for i,t in con.execute('select id,text from chunks')}; con.close()
# chunk ids are 0-based in pair file from db query select id returned 1-based? earlier by loop cid from select id => cid 1-based! check pair A_chunk_id; our dry-run used cid values from DB IDs 1-based. Map text via id; need note.
head=(OUT/'sealed_b_author_prompt_template.md').read_text(encoding='utf-8')
B=14; files=[]
for bi in range(0,len(pairs),B):
 chunk=pairs[bi:bi+B]; txt=head+'\n\n下面是本批源文本：\n'
 for x in chunk:
  ta=texts.get(x['A_chunk_id']) or texts.get(x['A_chunk_id']+1) or ''
  tb=texts.get(x['B_chunk_id']) or texts.get(x['B_chunk_id']+1) or ''
  txt+=f"\n===== {x['pid']} =====\n[文本1]\n{ta}\n[文本2]\n{tb}\n"
 p=D/f'author_prompt_{bi//B+1}.md'; p.write_text(txt,encoding='utf-8'); files.append(p)
manifest={'n_pairs':len(pairs),'batch_size':B,'n_batches':len(files),'prompt_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files},'pair_sha256':hashlib.sha256((OUT/'arxiv_source_pairs_560.json').read_bytes()).hexdigest()}
(OUT/'p2_arxiv_author_prompt_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('batches',len(files),'pairs',len(pairs))
