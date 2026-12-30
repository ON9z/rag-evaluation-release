# -*- coding: utf-8 -*-
"""Extractive reader over top-5 retrieved chunks (smoke-test extractive keyword hit (NOT answer accuracy))."""
from __future__ import annotations

import json
import pathlib
import re
import sqlite3

import jieba

OUT = pathlib.Path(__file__).resolve().parent
DB = OUT / "rag.db"
QUERIES = OUT / "queries.jsonl"
RESULTS = OUT / "results.json"
STOP = set("的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它 什么 多少 哪些 分别 怎么".split())


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower()).strip()


def toks(s: str):
    out = []
    for t in jieba.lcut(s.lower()):
        t = t.strip()
        if t and t not in STOP and (len(t) >= 2 or re.fullmatch(r"[0-9a-z]", t)):
            out.append(t)
    return out


def sentences(text: str):
    lines = re.split(r"[\n。！？!?]+", text)
    return [re.sub(r"^[#*\->\s]+", "", x).strip() for x in lines if len(x.strip()) >= 8]


def main():
    conn = sqlite3.connect(DB)
    chunks = {r[0] - 1: {"doc_id": r[1], "text": r[2]} for r in
              conn.execute("SELECT id, doc_id, text FROM chunks").fetchall()}
    conn.close()
    queries = {q["id"]: q for q in (json.loads(l) for l in QUERIES.read_text(encoding="utf-8").splitlines() if l.strip())}
    results = json.loads(RESULTS.read_text(encoding="utf-8"))
    out = {}
    for name in ["dense", "bm25", "hybrid_rrf", "hybrid_rerank"]:
        hits = 0
        details = []
        for d in results[name]["details"]:
            q = queries[d["id"]]
            qset = set(toks(q["query"]))
            best, best_s = "", -1.0
            for cid in d.get("top5_ids", []):
                for sent in sentences(chunks[cid]["text"]):
                    st = set(toks(sent))
                    score = len(qset & st) / max(len(qset), 1)
                    if score > best_s:
                        best_s, best = score, sent
            ok = norm(q["gold_keyword"]) in norm(best)
            hits += int(ok)
            details.append({"id": q["id"], "extractive_answer": best[:240],
                            "evidence_ok": ok, "score": round(best_s, 3)})
        out[name] = {"n": len(details), "extractive_keyword_hit": round(100 * hits / len(details), 2),
                     "details": details}
        print(name, out[name]["extractive_keyword_hit"])
    (OUT / "answer_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Extractive reader accuracy (smoke test)", "",
             "| method | extractive_keyword_hit |", "|---|---:|"]
    for name in ["dense", "bm25", "hybrid_rrf", "hybrid_rerank"]:
        lines.append(f"| {name} | {out[name]['extractive_keyword_hit']}% |")
    (OUT / "answer_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
