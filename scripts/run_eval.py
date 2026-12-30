# -*- coding: utf-8 -*-
"""Small RAG retrieval evaluation: dense vs BM25 vs hybrid(RRF) vs hybrid+rerank."""
from __future__ import annotations

import json
import math
import os
import pathlib
import re
import sqlite3
import time
from collections import Counter

import jieba
import numpy as np
from sentence_transformers import CrossEncoder, SentenceTransformer

try:
    from definitions_v3 import DEFINITION_VERSION, metric_id
except Exception:
    DEFINITION_VERSION, metric_id = 'rag-def-v3-20261224', lambda n,k=None,B=None: n

OUT = pathlib.Path(__file__).resolve().parent
DB = OUT / os.environ.get("RAG_DB", "rag.db")
OUT_PREFIX = os.environ.get("RAG_OUT_PREFIX", "results")
QUERIES = OUT / os.environ.get("RAG_QUERIES", "queries.jsonl")
MODEL_NAME = os.environ.get("RAG_EMB_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
QUERY_PREFIX = os.environ.get("RAG_QUERY_PREFIX", "")
RERANK_DIR = pathlib.Path(os.environ.get("RAG_RERANK_DIR", str(OUT / "models" / "mmarco-reranker")))
TOP_CAND = int(os.environ.get("RAG_TOP_CAND", "50"))
DEVICE = os.environ.get("RAG_DEVICE", "cpu")
TOP_K = 10
RRF_K = 60

STOP = set("的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它".split())


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower()).strip()


def tokenize(s: str) -> list[str]:
    s = (s or "").lower()
    toks = []
    for t in jieba.lcut(s):
        t = t.strip()
        if not t or t in STOP:
            continue
        if re.fullmatch(r"[0-9a-z_./%]+", t):
            toks.append(t)
        elif len(t) >= 2:
            toks.append(t)
    return toks or [s]


class BM25:
    def __init__(self, texts: list[str], k1: float = 1.5, b: float = 0.75):
        self.docs = [tokenize(t) for t in texts]
        self.k1, self.b = k1, b
        self.N = len(self.docs)
        self.df = Counter()
        self.tfs = []
        for toks in self.docs:
            c = Counter(toks)
            self.tfs.append(c)
            for w in c:
                self.df[w] += 1
        self.avgdl = sum(len(t) for t in self.docs) / max(self.N, 1)
        self.idf = {w: math.log(1 + (self.N - n + 0.5) / (n + 0.5)) for w, n in self.df.items()}

    def top(self, query: str, k: int = TOP_CAND) -> list[tuple[int, float]]:
        qt = tokenize(query)
        scores = []
        for i, tf in enumerate(self.tfs):
            dl = len(self.docs[i])
            s = 0.0
            for w in qt:
                f = tf.get(w, 0)
                if not f:
                    continue
                denom = f + self.k1 * (1 - self.b + self.b * dl / max(self.avgdl, 1e-9))
                s += self.idf.get(w, 0.0) * (f * (self.k1 + 1)) / denom
            if s > 0:
                scores.append((i, s))
        scores.sort(key=lambda x: -x[1])
        return scores[:k]


def rr(doc_list: list[tuple[int, float]], top_k: int = TOP_K) -> list[int]:
    return [i for i, _ in doc_list[:top_k]]


def eval_method(name: str, results: list[tuple[list[int], float]], chunks, queries):
    metrics = {"name": name, "n": len(queries), "candidate_depth": TOP_CAND,
               "metric_definition_version": DEFINITION_VERSION,
               "doc_first_occ_metric_id": f"doc_first_occ_docrank@k;B={TOP_CAND}",
               "keyword_metric_id": metric_id("keyword_in_topk", 5, TOP_CAND),
               "doc_first_occ_docrank@1": 0, "doc_first_occ_docrank@5": 0,
               "doc_first_occ_docrank@10": 0, "doc_first_occ_docrank_mrr@10": 0.0,
               "doc_first_occ_hit@1": 0, "doc_first_occ_hit@5": 0,
               "doc_first_occ_hit@10": 0, "doc_first_occ_mrr@10": 0.0,
               "keyword_in_topk@1": 0, "keyword_in_topk@5": 0, "latency_ms": 0.0,
               "doc_hit_definition": f"gold_doc rank among distinct docs ordered by first occurrence in full candidate list L_B (B={TOP_CAND} chunks); legacy alias doc_first_occ_hit; NOT earliest-occurrence chunk in top-k"}
    details = []
    for (ids, dt), q in zip(results, queries):
        if ids and isinstance(ids[0], tuple):
            ids = [x[0] for x in ids]
        gold = q["gold_doc"]
        kw = norm(q["gold_keyword"])
        docs, seen = [], set()
        for cid in ids:
            d = chunks[cid]["doc_id"]
            if d not in seen:
                seen.add(d)
                docs.append(d)
        rank = next((i + 1 for i, d in enumerate(docs[:10]) if d == gold), 0)
        if rank:
            metrics["doc_first_occ_mrr@10"] += 1.0 / rank
            metrics["doc_first_occ_docrank_mrr@10"] += 1.0 / rank
            if rank == 1:
                metrics["doc_first_occ_hit@1"] += 1
                metrics["doc_first_occ_docrank@1"] += 1
            if rank <= 5:
                metrics["doc_first_occ_hit@5"] += 1
                metrics["doc_first_occ_docrank@5"] += 1
            if rank <= 10:
                metrics["doc_first_occ_hit@10"] += 1
                metrics["doc_first_occ_docrank@10"] += 1
        texts = [norm(chunks[cid]["text"]) for cid in ids[:5]]
        if ids and kw in norm(chunks[ids[0]]["text"]):
            metrics["keyword_in_topk@1"] += 1
        if any(kw in t for t in texts):
            metrics["keyword_in_topk@5"] += 1
        metrics["latency_ms"] += dt
        details.append({"id": q["id"], "gold_doc": gold, "doc_first_occ_rank": rank,
                        "keyword_in_top5": any(kw in t for t in texts),
                        "top5_ids": ids[:5], "top50_ids": ids[:TOP_CAND],
                        "top5_docs": docs[:5], "top1_chunk": chunks[ids[0]]["doc_id"] if ids else None})
    for k in ["doc_first_occ_hit@1", "doc_first_occ_hit@5", "doc_first_occ_hit@10", "doc_first_occ_docrank@1", "doc_first_occ_docrank@5", "doc_first_occ_docrank@10", "keyword_in_topk@1", "keyword_in_topk@5"]:
        metrics[k] = round(metrics[k] / len(queries) * 100, 2)
    metrics["doc_first_occ_mrr@10"] = round(metrics["doc_first_occ_mrr@10"] / len(queries), 4)
    metrics["doc_first_occ_docrank_mrr@10"] = round(metrics["doc_first_occ_docrank_mrr@10"] / len(queries), 4)
    metrics["latency_ms"] = round(metrics["latency_ms"] / len(queries), 1)
    return metrics, details


def main():
    conn = sqlite3.connect(DB)
    rows = conn.execute("SELECT id, doc_id, heading, text, embedding FROM chunks ORDER BY id").fetchall()
    conn.close()
    chunks = {}
    embeddings = []
    for cid, doc_id, heading, text, blob in rows:
        chunks[cid - 1] = {"doc_id": doc_id, "heading": heading, "text": text}
        embeddings.append(np.frombuffer(blob, dtype=np.float32))
    emb_mat = np.stack(embeddings).astype(np.float32)
    emb_mat /= np.maximum(np.linalg.norm(emb_mat, axis=1, keepdims=True), 1e-9)
    queries = [json.loads(l) for l in QUERIES.read_text(encoding="utf-8").splitlines() if l.strip()]
    print(f"chunks={len(chunks)} queries={len(queries)} dim={emb_mat.shape[1]}")

    # sanity: gold docs exist
    docs = {c["doc_id"] for c in chunks.values()}
    if os.environ.get("RAG_SKIP_GOLD_CHECK") != "1":
        for q in queries:
            assert q["gold_doc"] in docs, (q["id"], q["gold_doc"])

    t0 = time.time()
    bi = SentenceTransformer(MODEL_NAME, device=DEVICE)
    bi.max_seq_length = 512
    print("loaded bi-encoder %.1fs" % (time.time() - t0))
    qvecs = bi.encode([QUERY_PREFIX + q["query"] for q in queries], batch_size=32,
                      normalize_embeddings=True, show_progress_bar=False)
    qvecs = np.asarray(qvecs, dtype=np.float32)

    t0 = time.time()
    bm25 = BM25([c["text"] for c in chunks.values()])
    print("built bm25 %.1fs" % (time.time() - t0))

    # retrieval runs
    dense_results, bm_results = [], []
    for qi, q in enumerate(queries):
        t = time.perf_counter()
        sims = emb_mat @ qvecs[qi]
        top = np.argsort(-sims)[:TOP_CAND]
        dense_results.append(([(int(i), float(sims[i])) for i in top], (time.perf_counter() - t) * 1000))
        t = time.perf_counter()
        bm_results.append((bm25.top(q["query"], TOP_CAND), (time.perf_counter() - t) * 1000))

    # hybrid RRF
    hybrid_results = []
    for (d, dt1), (b, dt2) in zip(dense_results, bm_results):
        score = {}
        for rank, (idx, _) in enumerate(d, 1):
            score[idx] = score.get(idx, 0.0) + 1.0 / (RRF_K + rank)
        for rank, (idx, _) in enumerate(b, 1):
            score[idx] = score.get(idx, 0.0) + 1.0 / (RRF_K + rank)
        ranked = sorted(score.items(), key=lambda x: (-x[1], x[0]))[:TOP_CAND]
        hybrid_results.append((ranked, dt1 + dt2))

    # rerank hybrid candidates with cross-encoder (top 50)
    t0 = time.time()
    ce = CrossEncoder(str(RERANK_DIR), device=DEVICE)
    print("loaded reranker %.1fs" % (time.time() - t0))
    rerank_results = []
    for qi, (cands, dt) in enumerate(hybrid_results):
        t = time.perf_counter()
        ids = [i for i, _ in cands]
        pairs = [(queries[qi]["query"], chunks[i]["text"]) for i in ids]
        scores = ce.predict(pairs, batch_size=32, show_progress_bar=False)
        ranked = sorted(zip(ids, [float(x) for x in scores]), key=lambda x: -x[1])
        rerank_results.append((ranked, dt + (time.perf_counter() - t) * 1000))

    out = {}
    for name, res in [("dense", dense_results), ("bm25", bm_results),
                      ("hybrid_rrf", hybrid_results), ("hybrid_rerank", rerank_results)]:
        metrics, details = eval_method(name, [(ids, dt) for ids, dt in res], chunks, queries)
        out[name] = {"metrics": metrics, "details": details}
        print(json.dumps(metrics, ensure_ascii=False))

    (OUT / f"{OUT_PREFIX}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    # markdown summary
    lines = ["# RAG small experiment results", "",
             "| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name in ["dense", "bm25", "hybrid_rrf", "hybrid_rerank"]:
        m = out[name]["metrics"]
        lines.append(f"| {name} | {m['doc_first_occ_hit@1']}% | {m['doc_first_occ_hit@5']}% | {m['doc_first_occ_hit@10']}% | {m['doc_first_occ_mrr@10']} | {m['keyword_in_topk@1']}% | {m['keyword_in_topk@5']}% | {m['latency_ms']} |")
    (OUT / f"{OUT_PREFIX}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote results.md/json")


if __name__ == "__main__":
    main()
