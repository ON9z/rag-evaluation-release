# -*- coding: utf-8 -*-
"""Build a small curated corpus + SQLite vector store for the RAG smoke test."""
from __future__ import annotations

import json
import os
import pathlib
import re
import sqlite3
import time

import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = pathlib.Path(r"C:/Users/<USER>")
FIN = ROOT / "finagent"
DOCS = FIN / "docs"
OUT = pathlib.Path(__file__).resolve().parent
DB = OUT / os.environ.get("RAG_DB", "rag.db")
OUT_PREFIX = os.environ.get("RAG_OUT_PREFIX", "corpus_stats")
EMB_MAX = int(os.environ.get("RAG_EMB_MAX", "512"))

MODEL_NAME = os.environ.get("RAG_EMB_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
MAX_CHARS = int(os.environ.get("RAG_MAX_CHARS", "1000"))
MIN_CHARS = int(os.environ.get("RAG_MIN_CHARS", "10"))
OVERLAP_CHARS = int(os.environ.get("RAG_OVERLAP_CHARS", "100"))  # 0 or 100 for ablation

SELECTED = [
    "mc4-face-register-20261210.md",
    "mc4-capability-matrix.md",
    "adaptation-path-decision-20261130.md",
    "mc4-data-pipeline-sources-20261217.md",
    "mc4-distill-e2e-20261215.md",
    "mc4-distill-training-framework-20261215.md",
    "mc4-true-test-20261212.md",
    "mc4-surpass-round-20261213.md",
    "mc4-anatomy-r-20261212.md",
    "mc4-anatomy-causal-20261209.md",
    "mc4-conclusion-ledger-20261214.md",
    "mc4-audit-20261214.md",
    "mc4-master-index-20261216.md",
    "mc4-eval-preregistration-20261216.md",
    "mc4-anti-cheat-dirty-data-v1-20261216.md",
    "mc4-dirty-data-report-20261217.md",
    "mc4-preflight-error-buckets-20261217.md",
    "mc4-face-corrections-20261212.md",
    "mc4-framework-20261212.md",
    "mc4-local-model-training-plan.md",
    "mc4-selection-definition-audit-20261212.md",
    "mc4-surpass-teacher-caliber-20261019.md",
    "mc4-experiment-ledger-20261027.md",
    "mc4-audit-schema-map.md",
    "mc4-pit-calibre-map-20261216.md",
    "ARCHITECTURE.md",
    "beta-guide.md",
    "benchmark-20261209.md",
    "anatomy-verdict-20261212.md",
    "allocation-engine-riskbudget.md",
    "allocation-backtest-report.md",
    "pead-result-20261002.md",
    "futures-cup-RESULT-SUMMARY-20261013.md",
    "futures-cup-RESEARCH-ESSENCE-20261014.md",
    "futures-cup-STATE-OF-LINE-20261016.md",
    "futures-cup-STRATEGY-20261014.md",
    "futures-cup-ROUNDTRIPS-20261014.md",
    "llm-lifecycle-marathon-20261028.md",
]


def listed_docs():
    docs = []
    for name in SELECTED:
        p = DOCS / name
        if p.exists():
            docs.append((f"finagent/docs/{name}", p))
    for p in sorted((DOCS / "thesis").glob("*.md")):
        docs.append((f"finagent/docs/thesis/{p.name}", p))
    for name in ["PAPER-DRAFT.md", "PAPER-STATUS-20261031.md",
                 "FACES-COVERAGE-MATRIX-20261101.md", "LIFECYCLE-FACES.md"]:
        p = DOCS / "llm-lifecycle-paper-20261029" / name
        if p.exists():
            docs.append((f"finagent/docs/llm-lifecycle-paper-20261029/{name}", p))
    for p in [FIN / "README.md"]:
        docs.append(("finagent/README.md", p))
    for p in [(ROOT / "factor-falsification" / "README.md"),
              (ROOT / "factor-falsification" / "validation-standard.md")]:
        docs.append((f"factor-falsification/{p.name}", p))
    for p in [pathlib.Path(r"D:\Documents\Downloads\thesis_results_20261030\thesis_paper.md"),
              pathlib.Path(r"D:\Documents\Downloads\thesis_results_20261030\FINAL_README.md")]:
        docs.append((f"futures_thesis/{p.name}", p))
    # de-dupe by doc_id
    seen = set()
    out = []
    for doc_id, p in docs:
        if doc_id in seen or not p.exists():
            continue
        seen.add(doc_id)
        out.append((doc_id, p))
    return out


def split_sections(text: str):
    text = text.replace("\r\n", "\n")
    parts = re.split(r"(?m)^(?=#{1,4} )", text)
    for part in parts:
        part = part.strip()
        if part:
            yield part


def chunk_section(section: str):
    if len(section) <= MAX_CHARS:
        return [section]
    # Split by blank lines, then pack to max chars; keep 100-char overlap by sentence/paragraph.
    paras = [x.strip() for x in re.split(r"\n\s*\n", section) if x.strip()]
    chunks, cur = [], ""
    for para in paras:
        if len(para) > MAX_CHARS:
            if cur:
                chunks.append(cur)
                cur = ""
            # hard split long paragraph
            step = max(1, MAX_CHARS - OVERLAP_CHARS)
            for i in range(0, len(para), step):
                chunks.append(para[i:i + MAX_CHARS])
            continue
        if cur and len(cur) + len(para) + 2 > MAX_CHARS:
            chunks.append(cur)
            # overlap: tail of previous chunk; guard OVERLAP_CHARS==0 (cur[-0:] would be whole string)
            tail = cur[-OVERLAP_CHARS:] if OVERLAP_CHARS > 0 else ""
            cur = (tail + "\n\n" + para) if tail else para
        else:
            cur = para if not cur else cur + "\n\n" + para
    if cur:
        chunks.append(cur)
    return chunks


def heading_only(ch: str) -> bool:
    return all((not ln.strip()) or ln.lstrip().startswith("#") for ln in ch.splitlines())


def build():
    docs = listed_docs()
    rows = []
    skipped_heading_only = 0
    for doc_id, path in docs:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for sec in split_sections(text):
            heading = sec.splitlines()[0][:120]
            for ch in chunk_section(sec):
                ch = ch.strip()
                if len(ch) >= MIN_CHARS and not heading_only(ch):
                    rows.append((doc_id, heading, ch))
                elif len(ch) >= MIN_CHARS:
                    skipped_heading_only += 1
    print(f"docs={len(docs)} chunks={len(rows)} skipped_heading_only={skipped_heading_only}")
    t = time.time()
    model = SentenceTransformer(MODEL_NAME, device="cpu")
    model.max_seq_length = EMB_MAX
    texts = [f"{h}\n{ch}" for _, h, ch in rows]
    emb = model.encode(texts, batch_size=64, normalize_embeddings=True,
                       show_progress_bar=True)
    emb = np.asarray(emb, dtype=np.float32)
    print("encode_sec=%.1f dim=%d" % (time.time() - t, emb.shape[1]))

    if DB.exists():
        DB.unlink()
    conn = sqlite3.connect(DB)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)")
    for i, ((doc_id, heading, ch), vec) in enumerate(zip(rows, emb), 1):
        conn.execute("INSERT INTO chunks (id, doc_id, heading, text, embedding) VALUES (?,?,?,?,?)",
                     (i, doc_id, heading, ch, vec.astype(np.float32).tobytes()))
    conn.commit()
    conn.close()
    meta = {"model": MODEL_NAME, "ndocs": len(docs), "nchunks": len(rows),
            "dim": int(emb.shape[1]), "db": str(DB), "max_chars": MAX_CHARS, "emb_max_seq_length": EMB_MAX,
            "min_chars": MIN_CHARS, "overlap_chars": OVERLAP_CHARS,
            "skipped_heading_only": skipped_heading_only}
    (OUT / f"{OUT_PREFIX}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", DB)


if __name__ == "__main__":
    build()
