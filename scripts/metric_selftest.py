# -*- coding: utf-8 -*-
"""Self-test for metric semantics in run_eval.eval_method (synthetic cases)."""
from __future__ import annotations
import importlib.util, pathlib, sys
OUT = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("re", OUT / "run_eval.py")
re_mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(re_mod)

chunks = {
    0: {"doc_id": "A", "heading": "h", "text": "alpha keyword answer"},
    1: {"doc_id": "B", "heading": "h", "text": "beta other"},
    2: {"doc_id": "C", "heading": "h", "text": "gamma noise"},
}
q = [{"id": "t", "query": "q", "gold_doc": "A", "gold_keyword": "keyword"}]

def run(ids):
    m, d = re_mod.eval_method("t", [(ids, 0.0)], chunks, q)
    return m, d[0]

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

m, d = run([0, 1])
check("top1: doc_first_occ_hit@1=100", m["doc_first_occ_hit@1"] == 100)
check("top1: doc_first_occ_hit@5=100", m["doc_first_occ_hit@5"] == 100)
check("top1: keyword_in_top1=100", m["keyword_in_topk@1"] == 100)
check("top1: MRR=1", m["doc_first_occ_mrr@10"] == 1.0)

m, d = run([1, 0])
check("rank2: doc_first_occ_hit@1=0", m["doc_first_occ_hit@1"] == 0)
check("rank2: doc_first_occ_hit@5=100", m["doc_first_occ_hit@5"] == 100)
check("rank2: keyword_in_top1=0", m["keyword_in_topk@1"] == 0)
check("rank2: keyword_in_top5=100", m["keyword_in_topk@5"] == 100)
check("rank2: MRR=0.5", m["doc_first_occ_mrr@10"] == 0.5)

m, d = run([])
check("empty: doc_first_occ_hit@5=0", m["doc_first_occ_hit@5"] == 0)
check("empty: keyword_in_top5=0", m["keyword_in_topk@5"] == 0)
check("empty: MRR=0", m["doc_first_occ_mrr@10"] == 0)

m, d = run([1, 1, 0])
check("dup docs: first_gold_rank=2 (dedup)", d["doc_first_occ_rank"] == 2)
check("dup docs: doc_first_occ_hit@1=0", m["doc_first_occ_hit@1"] == 0)
check("dup docs: doc_first_occ_hit@5=100", m["doc_first_occ_hit@5"] == 100)

# keyword in wrong doc: evidence could fire while gold doc is rank2; demonstrates proxy limit
chunks2 = {0: {"doc_id": "A", "heading": "h", "text": "alpha answer"},
           1: {"doc_id": "B", "heading": "h", "text": "beta keyword"}}
m, d = re_mod.eval_method("t", [([1, 0], 0.0)], chunks2, q)
check("wrong-doc keyword: keyword_in_top1=100 (proxy limit)", m["keyword_in_topk@1"] == 100)
check("wrong-doc keyword: doc_first_occ_hit@1=0", m["doc_first_occ_hit@1"] == 0)

print("ALL_PASS" if ok else "FAILED")
sys.exit(0 if ok else 1)
