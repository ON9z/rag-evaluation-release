# -*- coding: utf-8 -*-
"""P2R-9B Phase A': parse 20 corrected-topic batches (count30, cap20/topic, category filter, dedup old+p2r9) -> ext docs/chunks/DB."""
import json, pathlib, re, sqlite3, hashlib, time, collections
import numpy as np
from sentence_transformers import SentenceTransformer
OUT = pathlib.Path('.')
old_docs = json.load(open('arxiv_public_docs.json', encoding='utf-8'))
prev_ext = json.load(open('p2r9_ext_docs.json', encoding='utf-8'))
old_ids = {d['doc_id'] for d in old_docs} | {d['doc_id'] for d in prev_ext}
old_titles = {re.sub(r'[^a-z0-9]+', '', d['title'].lower()) for d in old_docs + prev_ext}
ALLOWED = {'cs.CL', 'cs.LG', 'cs.CV', 'cs.IR', 'cs.SD'}
seen_ids = set(); seen_titles = set(); docs = []; dup = collections.Counter(); skip = collections.Counter(); topics = collections.defaultdict(list)
def canon_id(url):
    m = re.search(r'arxiv\.org/abs/(\d{4}\.\d{4,5})', url or '')
    return ('arxiv:' + m.group(1)) if m else None
def categories(summ):
    m = re.search(r'Subjects:\s*\|?\s*(.*?)(?:\n|$)', summ)
    if not m: return []
    return re.findall(r'\(([a-z]+\.[A-Za-z]+)\)', m.group(1))
for bi in range(1, 21):
    d = json.load(open(OUT / f'p2r9b_batch_{bi}.json', encoding='utf-8'))
    for rank, x in enumerate(d.get('results', []), 1):
        url = x.get('url', '')
        if 'arxiv.org/abs/' not in url: skip['non_abs'] += 1; continue
        did = canon_id(url)
        if not did: skip['no_id'] += 1; continue
        if not (did.startswith('arxiv:25') or did.startswith('arxiv:26')): skip['not_2025_26'] += 1; continue
        if did in old_ids: dup['old_id'] += 1; continue
        if did in seen_ids: dup['within_id'] += 1; continue
        summ = x.get('summary', '') or ''
        cats = categories(summ)
        if not (set(cats) & ALLOWED):
            skip['category'] += 1; continue
        m = re.search(r'Abstract:(.*?)(?:\n(?:Subjects|Comments|Cite as|Submission history|Journal reference|DOI|Cite this article|ACM|Copyright)|$)', summ, flags=re.S)
        abstract = (m.group(1) if m else summ).strip()
        if len(abstract) < 200: skip['short_abstract'] += 1; continue
        title = (x.get('title') or '').strip()
        if not title: skip['no_title'] += 1; continue
        tnorm = re.sub(r'[^a-z0-9]+', '', title.lower())
        if tnorm in old_titles: dup['old_title'] += 1; continue
        if tnorm in seen_titles: dup['within_title'] += 1; continue
        seen_ids.add(did); seen_titles.add(tnorm)
        topics[bi].append({'doc_id': did, 'title': title, 'text': title + '\n\n' + abstract,
                           'url': url, 'topic_batch': bi, 'search_rank': rank,
                           'categories': cats, 'sha256': hashlib.sha256((title + abstract).encode()).hexdigest(),
                           'size': len(title + abstract), 'date': x.get('date')})
# deterministic cap20 per topic by sha256(doc_id + salt)
SALT = 'p2r9b-20261226'
for bi in range(1, 21):
    arr = topics.get(bi, [])
    arr.sort(key=lambda d: hashlib.sha256((d['doc_id'] + SALT).encode()).hexdigest())
    if len(arr) > 20: dup['cap_over20'] += len(arr) - 20; arr = arr[:20]
    docs += arr
print('docs kept', len(docs), 'dup', dict(dup), 'skip', dict(skip))
print('per_topic', {b: sum(1 for d in docs if d['topic_batch'] == b) for b in range(1, 21)})
seen_h = set(); ded = []
for d in docs:
    if d['sha256'] in seen_h: dup['hash'] += 1; continue
    seen_h.add(d['sha256']); ded.append(d)
docs = ded
MAX = 500; MIN = 10; OV = 100
def split_sections(text):
    text = text.replace('\r\n', '\n'); parts = re.split(r'(?m)^(?=#{1,4} )', text); return [p.strip() for p in parts if p.strip()]
def chunk_section(sec):
    if len(sec) <= MAX: return [sec]
    paras = [x.strip() for x in re.split(r'\n\s*\n', sec) if x.strip()]; chunks = []; cur = ''
    for para in paras:
        if len(para) > MAX:
            if cur: chunks.append(cur); cur = ''
            for i in range(0, len(para), max(1, MAX - OV)): chunks.append(para[i:i + MAX])
            continue
        if cur and len(cur) + len(para) + 2 > MAX:
            chunks.append(cur); tail = cur[-OV:] if OV > 0 else ''; cur = (tail + '\n\n' + para) if tail else para
        else: cur = para if not cur else cur + '\n\n' + para
    if cur: chunks.append(cur)
    return chunks
def heading_only(ch): return all((not ln.strip()) or ln.lstrip().startswith('#') for ln in ch.splitlines())
rows = []; skipped_chunks = 0
for d in docs:
    for sec in split_sections(d['text']):
        heading = sec.splitlines()[0][:120]
        for ch in chunk_section(sec):
            ch = ch.strip()
            if len(ch) >= MIN and not heading_only(ch): rows.append((d['doc_id'], heading, ch))
            elif len(ch) >= MIN: skipped_chunks += 1
print('chunks', len(rows), 'skipped_heading_only', skipped_chunks)
t0 = time.time(); model = SentenceTransformer(str(OUT / 'models' / 'bge-small-zh-v1.5'), device='cuda'); model.max_seq_length = 512
texts = [f'{h}\n{ch}' for _, h, ch in rows]
emb = model.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
db = OUT / 'rag_p2_arxiv_ext_bge_b.db'
if db.exists(): db.unlink()
conn = sqlite3.connect(db); conn.execute('PRAGMA journal_mode=WAL'); conn.execute('CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)')
for i, ((doc, heading, ch), vec) in enumerate(zip(rows, emb), 1):
    conn.execute('INSERT INTO chunks (id,doc_id,heading,text,embedding) VALUES (?,?,?,?,?)', (i, doc, heading, ch, vec.astype(np.float32).tobytes()))
conn.commit(); conn.close()
meta = {'phase': 'P2R-9B-A', 'topics': 20, 'count_requested': 30, 'cap_per_topic': 20, 'docs': len(docs), 'chunks': len(rows),
        'dim': int(emb.shape[1]), 'max_chars': MAX, 'min_chars': MIN, 'overlap_chars': OV,
        'skipped_heading_only': skipped_chunks, 'dup': dict(dup), 'skip': dict(skip),
        'per_topic': {str(b): sum(1 for d in docs if d['topic_batch'] == b) for b in range(1, 21)},
        'docs_sha256': hashlib.sha256(json.dumps(docs, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
        'db_sha256': hashlib.sha256(db.read_bytes()).hexdigest(), 'created_at': time.strftime('%Y-%m-%dT%H:%M:%S'),
        'license_note': 'arXiv API ToU descriptive metadata title+abstract CC0; no full text downloaded'}
(OUT / 'p2r9b_ext_docs.json').write_text(json.dumps(docs, ensure_ascii=False, indent=1), encoding='utf-8')
(OUT / 'corpus_stats_p2_arxiv_ext_b.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(meta, ensure_ascii=False, indent=1)[:1500])
