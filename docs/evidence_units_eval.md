# Evidence-unit metrics (canonical per-unit definitions; synthetic LLM, human_certified=false)

## advisor12_single

| method | n | required_unit_recall@5 | all_required_units@5 | any_unit@5 | required_unit_recall@50 | all_required_units@50 | candidate_any_unit@50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 12 | 75.0% | 75.0% | 75.0% | 75.0% | 75.0% | 75.0% |
| bm25 | 12 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| hybrid_rrf | 12 | 91.67% | 91.67% | 91.67% | 91.67% | 91.67% | 91.67% |
| hybrid_rerank | 12 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

## multi39_AND_mmarco

| method | n | required_unit_recall@5 | all_required_units@5 | any_unit@5 | required_unit_recall@50 | all_required_units@50 | candidate_any_unit@50 | doc_coverage@50 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| dense | 39 | 21.79% | 2.56% | 41.03% | 46.15% | 17.95% | 74.36% | 33.33% |
| bm25 | 39 | 80.77% | 64.1% | 97.44% | 92.31% | 84.62% | 100.0% | 84.62% |
| hybrid_rrf | 39 | 58.97% | 28.21% | 89.74% | 91.03% | 82.05% | 100.0% | 87.18% |
| hybrid_rerank | 39 | 47.44% | 5.13% | 89.74% | 91.03% | 82.05% | 100.0% | 87.18% |

## multi39_AND_bge

| method | n | required_unit_recall@5 | all_required_units@5 | any_unit@5 | required_unit_recall@50 | all_required_units@50 | candidate_any_unit@50 | doc_coverage@50 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| dense | 39 | 21.79% | 2.56% | 41.03% | 46.15% | 17.95% | 74.36% | 33.33% |
| bm25 | 39 | 80.77% | 64.1% | 97.44% | 92.31% | 84.62% | 100.0% | 84.62% |
| hybrid_rrf | 39 | 58.97% | 28.21% | 89.74% | 91.03% | 82.05% | 100.0% | 87.18% |
| hybrid_rerank | 39 | 84.62% | 71.79% | 97.44% | 91.03% | 82.05% | 100.0% | 87.18% |

