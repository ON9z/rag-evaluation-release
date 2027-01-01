#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assert that assets/overview.svg numbers match the frozen result files (stdlib only)."""
import json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    raw = (ROOT / "assets" / "overview.svg").read_text(encoding="utf-8")
    ET.fromstring(raw)
    text = " ".join(t.strip() for t in re.findall(r">([^<]*)<", raw) if t.strip())
    d = json.loads((ROOT / "results" / "p2r32_results.json").read_text(encoding="utf-8"))
    al = d["answer_layer"]
    keys = ("cov1_score2", "cov1_score_lt2", "cov0_score2", "cov0_score_lt2")
    def sums(judge, arm):
        out = {k: 0 for k in keys}
        for v in al.values():
            h = v["judges"][judge][arm]
            for k in keys:
                out[k] += h.get(k, 0)
        return out
    h = sums("H1", "BASE_RERANK_FUSE_combined")
    assert h == {"cov1_score2": 44, "cov1_score_lt2": 3, "cov0_score2": 31, "cov0_score_lt2": 48}, h
    total = sum(h.values()); agree = h["cov1_score2"] + h["cov0_score_lt2"]
    disagree = h["cov1_score_lt2"] + h["cov0_score2"]
    assert total == 126 and agree == 92 and disagree == 34
    o = sums("H1", "ORACLE2")
    assert sum(o.values()) == 42 and o["cov1_score_lt2"] == 6, o
    ret = d["retrieval"]
    titles = {arm: sum(v["title_docrep"][arm]["docrep5_title_only_only"] for v in ret.values()) for arm in ("BASE", "RERANK", "FUSE")}
    assert titles == {"BASE": 2, "RERANK": 5, "FUSE": 3}, titles
    for s in [f"{agree}/{total}", f"{disagree} rows disagree", "44 scored 2 / 3 below 2 (of 47)",
              "31 scored 2 / 48 below 2 (of 79)", "36/42 scored 2", "6/42 below 2",
              "BASE 2 / RERANK 5 / FUSE 3 (of 76)"]:
        assert s in text, s
    print("overview.svg matches results: 92/126 agree, 34 disagree, ORACLE2 6/42, title-only 2/5/3")
    return 0

if __name__ == "__main__":
    sys.exit(main())
