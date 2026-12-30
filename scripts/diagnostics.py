# -*- coding: utf-8 -*-
"""Diagnostics for the small RAG experiment: truncation, prevalence, random baseline, lexical overlap."""
from __future__ import annotations

import json
import math
import pathlib
import re
import sqlite3
from collections import Counter

import jieba
from transformers import AutoTokenizer

OUT = pathlib.Path(__file__).resolve().parent
DB = OUT / "rag.db"
QUERIES = OUT / "queries.jsonl"
RERANK_DIR = OUT / "models" / "mmarco-reranker"
MINILM_DIR = pathlib.Path.home() / ".cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
STOP = set("的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 什么 多少 哪些 分别 怎么 一个 这个 我们 你 他 它".split())


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower()).strip()


def toks(s: str):
    return [t for t in jieba.lcut((s or "").lower()) if t.strip() and t not in STOP and (len(t) >= 2 or re.fullmatch(r"[0-9a-z]", t))]


def main():
    conn = sqlite3.connect(DB)
    rows = conn.execute("SELECT id, doc_id, text FROM chunks ORDER BY id").fetchall()
    conn.close()
    docs = {d for _, d, _ in rows}
    N = len(rows)
    rtxt = [t for _, _, t in rows]
    rnorm = [norm(t) for t in rtxt]

    tok_mini = AutoTokenizer.from_pretrained(str(MINILM_DIR), local_files_only=True)
    import json as _json
    _sb = _json.loads((MINILM_DIR / "sentence_bert_config.json").read_text(encoding="utf-8"))
    mini_max = int(_sb.get("max_seq_length", tok_mini.model_max_length))
    tok_rer = AutoTokenizer.from_pretrained(str(RERANK_DIR), local_files_only=True)
    qs = [json.loads(l) for l in QUERIES.read_text(encoding="utf-8").splitlines() if l.strip()]
    print("chunks", N, "docs", len(docs))
    print("MiniLM max_len", mini_max, "reranker max_len", tok_rer.model_max_length)
    len_mini = [len(tok_mini(t, truncation=False, add_special_tokens=True)["input_ids"]) for t in rtxt]
    len_rer = [len(tok_rer(t, truncation=False, add_special_tokens=True)["input_ids"]) for t in rtxt]
    def stats(a):
        s=sorted(a); n=len(s)
        return {"min": s[0], "median": s[n//2], "p90": s[int(n*.9)], "max": s[-1],
                "over_128": sum(x>128 for x in a), "over_256": sum(x>256 for x in a), "over_512": sum(x>512 for x in a)}
    print("MiniLM tokens", stats(len_mini))
    print("Reranker tokens", stats(len_rer))

    per = []
    for q in qs:
        kw = norm(q["gold_keyword"])
        gold = q["gold_doc"]
        # gold docs / chunks containing keyword
        hit_docs = sorted({d for d, t in zip([x[1] for x in rows], rnorm) if kw in t})
        hit_chunks = sum(kw in t for t in rnorm)
        gold_chunks = sum(kw in t for d, t in zip([x[1] for x in rows], rnorm) if d == gold)
        q_toks = toks(q["query"])
        all_text = " ".join(t for d, t in zip([x[1] for x in rows], rtxt) if d == gold)
        doc_toks = set(toks(all_text))
        overlap = len(set(q_toks) & doc_toks) / max(len(set(q_toks)), 1)
        # random top-5 probability at least one chunk contains keyword
        p_rand = 0.0
        if N and hit_chunks:
            # 1 - C(N-M,5)/C(N,5)
            p_none = 1.0
            for i in range(5):
                p_none *= max((N - hit_chunks - i), 0) / max((N - i), 1)
            p_rand = 1 - p_none
        per.append({"id": q["id"], "gold_doc": gold, "keyword": q["gold_keyword"],
                    "chunks_with_keyword": hit_chunks, "docs_with_keyword": len(hit_docs),
                    "gold_doc_chunks_with_keyword": gold_chunks,
                    "query_doc_token_overlap": round(overlap, 3),
                    "random_evidence@5": round(p_rand, 4)})

    print("\nper-query diagnostics (keyword prevalence / random evidence@5 / query-doc overlap):")
    for x in per:
        print("{id} kw_chunks={chunks_with_keyword:>3} docs={docs_with_keyword} gold_chunks={gold_doc_chunks_with_keyword} rand@5={random_evidence@5:.3f} overlap={query_doc_token_overlap:.2f} kw={keyword!r}".format(**x))
    summary = {
        "n_chunks": N, "n_docs": len(docs),
        "minilm_max_len": mini_max,
        "reranker_max_len": int(tok_rer.model_max_length),
        "minilm_tokens": stats(len_mini), "reranker_tokens": stats(len_rer),
        "mean_query_doc_token_overlap": round(sum(x["query_doc_token_overlap"] for x in per)/len(per), 3),
        "mean_random_evidence@5": round(sum(x["random_evidence@5"] for x in per)/len(per), 4),
        "queries_with_random@5_gt_0.05": sum(x["random_evidence@5"] > 0.05 for x in per),
        "per_query": per,
    }
    (OUT / "diagnostics.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote diagnostics.json")


if __name__ == "__main__":
    main()
