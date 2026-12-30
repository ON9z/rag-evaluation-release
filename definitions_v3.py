# -*- coding: utf-8 -*-
"""Canonical v3 definitions helpers (rag-def-v3-20261224).

Single source for the frozen normalizer and B-tagged metric ids. Historical
result files remain legacy; new evaluation code should import these helpers.
"""
from __future__ import annotations
import unicodedata

DEFINITION_VERSION = "rag-def-v3-20261224"
STATS_DEFINITION_VERSION = "rag-stats-v3.1-20261224"
NORMALIZER_ID = "NFKC_casefold_remove_unicode_ws_v1"
UNICODE_VERSION = unicodedata.unidata_version


def N(s: str) -> str:
    """Frozen v3 normalizer: NFKC -> casefold -> remove Unicode whitespace."""
    s = unicodedata.normalize("NFKC", str(s)).casefold()
    return "".join(ch for ch in s if not ch.isspace())


def metric_id(name: str, k: int | None = None, B: int | None = None) -> str:
    """B-tagged canonical metric id, e.g. all_required_units@5;B=50."""
    n = name
    if k is not None:
        n += f"@{k}"
    if B is not None:
        n += f";B={B}"
    return n


def unit_coverage(unit_acceptable: set[int], top_ids: list[int]) -> int:
    return int(bool(set(top_ids) & set(unit_acceptable)))


def all_required_units(units: list[dict], top_ids: list[int]) -> int | None:
    """unit-atomic coverage; returns None (NA) when m==0."""
    if not units:
        return None
    return int(all(unit_coverage(u.get("acceptable_chunks", u.get("v3_acceptable", [])), top_ids) for u in units))


def unit_recall(units: list[dict], top_ids: list[int]) -> float | None:
    if not units:
        return None
    return sum(unit_coverage(u.get("acceptable_chunks", u.get("v3_acceptable", [])), top_ids) for u in units) / len(units)


def doc_first_occ_docrank(docs_in_order: list[str], gold_doc: str, k: int = 5, mrr_k: int = 10) -> tuple[int, int, float]:
    """docs_in_order = dedup docs by first occurrence in full candidate list length B.
    Returns (hit@k, hit@mrr_k, mrr@mrr_k)."""
    rank = docs_in_order.index(gold_doc) + 1 if gold_doc in docs_in_order else 0
    hit = int(1 <= rank <= k)
    hit_m = int(1 <= rank <= mrr_k)
    mrr = (1.0 / rank) if 1 <= rank <= mrr_k else 0.0
    return hit, hit_m, mrr
