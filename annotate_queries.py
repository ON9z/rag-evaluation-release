# -*- coding: utf-8 -*-
"""Build annotated queries: character spans in source doc + acceptable chunk ids.

Chunk ids in this file are 0-based, matching `run_eval.py` (`top5_ids`) because
run_eval stores DB rows under key `id - 1`; the SQLite primary key is 1-based.

Acceptable chunks are DB-specific and recomputed for every (query set, corpus DB)
context. They are keyword-anchored: chunks of gold_doc whose text contains
gold_keyword. This is a keyword-anchored proxy for evidence span coverage, NOT
a semantic entailment judgment.
"""
import json, pathlib, sqlite3, collections

ROOT = pathlib.Path(r'C:/Users/<USER>')
OUT = pathlib.Path(__file__).resolve().parent

def docpath(doc_id):
    if doc_id.startswith('finagent/'):
        return ROOT / doc_id
    if doc_id.startswith('factor-falsification/'):
        return ROOT / doc_id
    if doc_id.startswith('futures_thesis/'):
        return pathlib.Path(r'D:\Documents\Downloads\thesis_results_20261030') / doc_id.split('/', 1)[1]
    return ROOT / doc_id

def find_spans(text, kw):
    low = text.lower(); k = kw.lower(); starts = []; pos = 0
    while True:
        i = low.find(k, pos)
        if i < 0:
            break
        starts.append(i); pos = i + 1
    return [{'start': s, 'end': s + len(kw), 'text': text[s:s + len(kw)]} for s in starts]

# (corpus_tag, set_tag, query_file, db_file)
CONTEXTS = [
    ('old55', 'orig28', 'queries.jsonl', 'rag_500_bge.db'),
    ('old55', 'paraphrase28', 'queries_paraphrase.jsonl', 'rag_500_bge.db'),
    ('old55', 'new22', 'queries_new22.jsonl', 'rag_500_bge.db'),
    ('old77', 'expanded22', 'queries_expanded22.jsonl', 'rag_expanded_bge.db'),
    ('old77', 'orig28', 'queries.jsonl', 'rag_expanded_bge.db'),
    ('v2_55', 'orig28', 'queries.jsonl', 'rag_500_bge_v2.db'),
    ('v2_55', 'paraphrase28', 'queries_paraphrase.jsonl', 'rag_500_bge_v2.db'),
    ('v2_55', 'new22', 'queries_new22.jsonl', 'rag_500_bge_v2.db'),
    ('v2_77', 'expanded22', 'queries_expanded22.jsonl', 'rag_expanded_bge_v2.db'),
    ('v2_77', 'orig28', 'queries.jsonl', 'rag_expanded_bge_v2.db'),
    ('c300_55', 'orig28', 'queries.jsonl', 'rag_300_bge_v2.db'),
    ('c800_55', 'orig28', 'queries.jsonl', 'rag_800_bge_v2.db'),
    ('ov0_55', 'orig28', 'queries.jsonl', 'rag_500_ov0_bge_v2.db'),
    ('ov0_55', 'paraphrase28', 'queries_paraphrase.jsonl', 'rag_500_ov0_bge_v2.db'),
]

allout = []; summary = {}
for corpus, tag, qf, db in CONTEXTS:
    dbp = OUT / db
    if not dbp.exists():
        summary[f'{corpus}/{tag}'] = {'status': 'missing_db', 'db': db}
        continue
    qs = [json.loads(l) for l in (OUT / qf).read_text(encoding='utf-8').splitlines() if l.strip()]
    con = sqlite3.connect(dbp)
    chunks = collections.defaultdict(list)
    for cid, doc, text in con.execute('select id,doc_id,text from chunks'):
        chunks[doc].append((cid - 1, text))
    con.close()
    no_span = []; no_chunk = []; split = []; multi = 0
    for q in qs:
        p = docpath(q['gold_doc'])
        text = p.read_text(encoding='utf-8', errors='ignore') if p.exists() else ''
        kw = q['gold_keyword']; lk = kw.lower()
        spans = find_spans(text, kw)
        if not spans:
            no_span.append(q['id'])
        else:
            for s in spans:
                s['doc'] = q['gold_doc']
            if len(spans) > 1:
                multi += 1
        acc = [cid for cid, t in chunks[q['gold_doc']] if lk in t.lower()]
        if not acc:
            no_chunk.append(q['id'])
        if spans and not acc:
            split.append(q['id'])
        r = dict(q)
        r['corpus'] = corpus
        r['set'] = tag
        r['uid'] = f'{corpus}:{tag}:{q["id"]}'
        r['gold_docs'] = [q['gold_doc']]
        r['gold_keywords'] = [{'doc': q['gold_doc'], 'keyword': kw, 'occurrences': spans}]
        r['acceptable_chunks'] = acc
        r['chunk_id_scheme'] = 'zero_based_matching_run_eval'
        r['acceptable_chunks_rule'] = 'chunks in gold_doc containing gold_keyword (substring, case-insensitive)'
        r['lexical_support_presence'] = 'present' if spans else 'absent'
        r['answerability'] = 'not_assessed'
        r['answerability_basis'] = 'not_assessed_keyword_occurrence_rule_only'
        r['notes'] = (r.get('notes') or '') + (' | no_acceptable_chunk in this corpus' if not acc else '')
        allout.append(r)
    summary[f'{corpus}/{tag}'] = {'n': len(qs), 'db': db, 'no_span': no_span,
                                   'no_acceptable_chunk': no_chunk,
                                   'boundary_split': split, 'multi_occurrence': multi}

(OUT / 'queries_annotated.jsonl').write_text(
    '\n'.join(json.dumps(x, ensure_ascii=False) for x in allout) + '\n', encoding='utf-8')
out_summary = {'sets': summary, 'total_rows': len(allout)}
(OUT / 'annotation_report.json').write_text(json.dumps(out_summary, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(out_summary, ensure_ascii=False, indent=2))
# markdown report
lines = ['# 查询标注报告（keyword occurrences + per-corpus acceptable chunks）', '',
         '对象：`queries.jsonl`(28) + `queries_paraphrase.jsonl`(28) + `queries_new22.jsonl`(22) + `queries_expanded22.jsonl`(22)，按 (query set, corpus DB) 上下文分别计算 acceptable chunks。',
         'chunk id 为 **0-based**（与 `run_eval.py` 的 `top5_ids` 同口径；SQLite 主键是 1-based）。', '',
         '| corpus/set | n | db | no_keyword_occurrence | no_acceptable_chunk | boundary_split | multi_occurrence |', '|---|---:|---|---|---|---|---:|']
for k, v in summary.items():
    if v.get('status') == 'missing_db':
        lines.append(f"| {k} | - | {v['db']} | - | - | - | - (missing DB) |")
    else:
        lines.append(f"| {k} | {v['n']} | {v['db']} | {','.join(v['no_span']) or '-'} | {','.join(v['no_acceptable_chunk']) or '-'} | {','.join(v['boundary_split']) or '-'} | {v['multi_occurrence']} |")
lines += ['', '## 定义限制（必须保留）',
          '- `acceptable_chunks` 是 **keyword-anchored**：gold_doc 中包含 gold_keyword 的 chunk；不是语义上足以回答问题的完整证据集，也不是多证据池。',
          '- `gold_keywords` 列出 gold_keyword 在 gold_doc 原文中的全部字符 occurrence（start/end/text）；它只是 keyword occurrence，不是标注的 answer evidence span。`multi_occurrence` 行表示只取一个 occurrence 不够。',
          '- `lexical_support_presence` 只表示关键词是否在原文出现；`answerability=not_assessed`，不是可答性/不可答性人工判断；没有负查询。',
          '- 单作者标注，没有双人独立标注/Cohen κ；不能声称达到 κ≥0.8。',
          '- 这些标签不是盲测：查询作者看过文档，且部分查询词与 gold_keyword 直接相关。']
if any('x21' in v.get('no_acceptable_chunk', []) for v in summary.values() if isinstance(v, dict)):
    lines.append('- 仍有上下文出现 `no_acceptable_chunk`（如 old77 的 x21：旧 DB 的 MIN_CHARS=80 过滤了短节）；该题在该 corpus 上被排除并报告 excluded，不能当检索 miss。')
(OUT / 'annotation_report.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
