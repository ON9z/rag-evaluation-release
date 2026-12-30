# -*- coding: utf-8 -*-
import json, re, pathlib, sqlite3
ROOT=pathlib.Path(r'C:/Users/<USER>'); OUT=pathlib.Path(__file__).resolve().parent
sel=[x.strip() for x in (OUT/'distractor_docs_154.txt').read_text(encoding='utf-8').splitlines() if x.strip()]
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
cur={r[0] for r in con.execute('select distinct doc_id from chunks')}; con.close()
cur_top={d[len('finagent/docs/'):] for d in cur if d.startswith('finagent/docs/') and '/' not in d[len('finagent/docs/'):]}
quotes=[json.loads(l)['quote'] for l in (OUT/'evidence_units.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
strip=lambda s: re.sub(r'\s+','',s); qs=[strip(q) for q in quotes]
bad_overlap=[n for n in sel if n in cur_top]
bad_quote=[]; bad_size=[]; sizes=[]; chars=[]
for n in sel:
 p=ROOT/'finagent/docs'/n; t=p.read_text(encoding='utf-8',errors='ignore')
 if p.stat().st_size>50000: bad_size.append(n)
 if any(q and q in strip(t) for q in qs): bad_quote.append(n)
 sizes.append(p.stat().st_size); chars.append(len(t))
res={'n_selected':len(sel),'overlap_current_top_level':len(bad_overlap),'quote_containing':len(bad_quote),'over_50KB':len(bad_size),
     'min_bytes':min(sizes),'max_bytes':max(sizes),'total_chars':sum(chars)}
(OUT/'distractor_selection_validation.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(res,ensure_ascii=False,indent=2))
