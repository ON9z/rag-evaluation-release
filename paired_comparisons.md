# 配对比较（gold_doc_keyword_chunk_hit@5，bootstrap 5000 次，McNemar exact）

> 所有比较均为探索性：未按 fact-family 聚类（orig28 与 paraphrase28 共享事实）、未做独立盲测；`q_BH(all)` 是对本表所有比较的 BH 校正，不能替代预注册。

| corpus | set | comparison | file A | file B | n | A% | B% | diff pp | 95% CI | a_only/b_only | McNemar p | q_BH(all) |
|---|---|---|---|---|---:|---:|---:|---:|---|---|---:|---:|
| old55 | orig28 | hybrid_rerank vs hybrid_rrf | results_500_bge.json | results_500_bge.json | 28 | 85.71% | 64.29% | +21.43 | [+7.14, +35.71] | 6/0 | 0.0312 | 0.1384 |
| old55 | orig28 | hybrid_rerank vs bm25 | results_500_bge.json | results_500_bge.json | 28 | 85.71% | 75.0% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| old55 | orig28 | bm25 vs dense | results_500_bge.json | results_500_bge.json | 28 | 75.0% | 53.57% | +21.43 | [+3.57, +39.29] | 7/1 | 0.0703 | 0.1849 |
| old55 | orig28 | hybrid_rrf vs dense | results_500_bge.json | results_500_bge.json | 28 | 64.29% | 53.57% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| old55 | orig28 | hybrid_rerank vs hybrid_rrf | results_500_bge_bgererank.json | results_500_bge_bgererank.json | 28 | 89.29% | 64.29% | +25.0 | [+10.71, +39.29] | 7/0 | 0.0156 | 0.1272 |
| old55 | orig28 | hybrid_rerank vs bm25 | results_500_bge_bgererank.json | results_500_bge_bgererank.json | 28 | 89.29% | 75.0% | +14.29 | [+0.0, +32.14] | 5/1 | 0.2188 | 0.3452 |
| old55 | orig28 | bm25 vs dense | results_500_bge_bgererank.json | results_500_bge_bgererank.json | 28 | 75.0% | 53.57% | +21.43 | [+3.57, +39.29] | 7/1 | 0.0703 | 0.1849 |
| old55 | orig28 | hybrid_rrf vs dense | results_500_bge_bgererank.json | results_500_bge_bgererank.json | 28 | 64.29% | 53.57% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| old55 | paraphrase28 | hybrid_rerank vs hybrid_rrf | results_500_bge_paraphrase.json | results_500_bge_paraphrase.json | 28 | 85.71% | 71.43% | +14.29 | [+0.0, +32.14] | 5/1 | 0.2188 | 0.3452 |
| old55 | paraphrase28 | hybrid_rerank vs bm25 | results_500_bge_paraphrase.json | results_500_bge_paraphrase.json | 28 | 85.71% | 67.86% | +17.86 | [+7.14, +32.14] | 5/0 | 0.0625 | 0.1849 |
| old55 | paraphrase28 | bm25 vs dense | results_500_bge_paraphrase.json | results_500_bge_paraphrase.json | 28 | 67.86% | 42.86% | +25.0 | [+0.0, +50.0] | 10/3 | 0.0923 | 0.2184 |
| old55 | paraphrase28 | hybrid_rrf vs dense | results_500_bge_paraphrase.json | results_500_bge_paraphrase.json | 28 | 71.43% | 42.86% | +28.57 | [+10.71, +46.43] | 9/1 | 0.0215 | 0.1272 |
| old55 | paraphrase28 | hybrid_rerank vs hybrid_rrf | results_500_bge_bgererank_paraphrase.json | results_500_bge_bgererank_paraphrase.json | 28 | 85.71% | 71.43% | +14.29 | [-3.57, +32.14] | 6/2 | 0.2891 | 0.4462 |
| old55 | paraphrase28 | hybrid_rerank vs bm25 | results_500_bge_bgererank_paraphrase.json | results_500_bge_bgererank_paraphrase.json | 28 | 85.71% | 67.86% | +17.86 | [+3.57, +35.71] | 6/1 | 0.125 | 0.2336 |
| old55 | paraphrase28 | bm25 vs dense | results_500_bge_bgererank_paraphrase.json | results_500_bge_bgererank_paraphrase.json | 28 | 67.86% | 42.86% | +25.0 | [+0.0, +50.0] | 10/3 | 0.0923 | 0.2184 |
| old55 | paraphrase28 | hybrid_rrf vs dense | results_500_bge_bgererank_paraphrase.json | results_500_bge_bgererank_paraphrase.json | 28 | 71.43% | 42.86% | +28.57 | [+10.71, +46.43] | 9/1 | 0.0215 | 0.1272 |
| old55 | new22 | hybrid_rerank vs hybrid_rrf | results_new22_mmarco.json | results_new22_mmarco.json | 22 | 86.36% | 54.55% | +31.82 | [+9.09, +54.55] | 8/1 | 0.0391 | 0.1542 |
| old55 | new22 | hybrid_rerank vs bm25 | results_new22_mmarco.json | results_new22_mmarco.json | 22 | 86.36% | 77.27% | +9.09 | [-9.09, +27.27] | 3/1 | 0.625 | 0.6623 |
| old55 | new22 | bm25 vs dense | results_new22_mmarco.json | results_new22_mmarco.json | 22 | 77.27% | 31.82% | +45.45 | [+27.27, +68.18] | 10/0 | 0.002 | 0.071 |
| old55 | new22 | hybrid_rrf vs dense | results_new22_mmarco.json | results_new22_mmarco.json | 22 | 54.55% | 31.82% | +22.73 | [+4.55, +40.91] | 5/0 | 0.0625 | 0.1849 |
| old55 | new22 | hybrid_rerank vs hybrid_rrf | results_new22_bgererank.json | results_new22_bgererank.json | 22 | 95.45% | 54.55% | +40.91 | [+22.73, +63.64] | 9/0 | 0.0039 | 0.0923 |
| old55 | new22 | hybrid_rerank vs bm25 | results_new22_bgererank.json | results_new22_bgererank.json | 22 | 95.45% | 77.27% | +18.18 | [+4.55, +36.36] | 4/0 | 0.125 | 0.2336 |
| old55 | new22 | bm25 vs dense | results_new22_bgererank.json | results_new22_bgererank.json | 22 | 77.27% | 31.82% | +45.45 | [+27.27, +68.18] | 10/0 | 0.002 | 0.071 |
| old55 | new22 | hybrid_rrf vs dense | results_new22_bgererank.json | results_new22_bgererank.json | 22 | 54.55% | 31.82% | +22.73 | [+4.55, +40.91] | 5/0 | 0.0625 | 0.1849 |
| old77 | expanded22 | hybrid_rerank vs hybrid_rrf | results_expanded22_mmarco.json | results_expanded22_mmarco.json | 21 | 80.95% | 71.43% | +9.52 | [-9.52, +28.57] | 3/1 | 0.625 | 0.6623 |
| old77 | expanded22 | hybrid_rerank vs bm25 | results_expanded22_mmarco.json | results_expanded22_mmarco.json | 21 | 80.95% | 66.67% | +14.29 | [-4.76, +33.33] | 4/1 | 0.375 | 0.4754 |
| old77 | expanded22 | bm25 vs dense | results_expanded22_mmarco.json | results_expanded22_mmarco.json | 21 | 66.67% | 52.38% | +14.29 | [-9.52, +38.1] | 5/2 | 0.4531 | 0.5453 |
| old77 | expanded22 | hybrid_rrf vs dense | results_expanded22_mmarco.json | results_expanded22_mmarco.json | 21 | 71.43% | 52.38% | +19.05 | [+0.0, +42.86] | 5/1 | 0.2188 | 0.3452 |
| old77 | orig28 | hybrid_rerank vs hybrid_rrf | results_expanded_original28_mmarco.json | results_expanded_original28_mmarco.json | 28 | 82.14% | 60.71% | +21.43 | [+7.14, +35.71] | 6/0 | 0.0312 | 0.1384 |
| old77 | orig28 | hybrid_rerank vs bm25 | results_expanded_original28_mmarco.json | results_expanded_original28_mmarco.json | 28 | 82.14% | 71.43% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| old77 | orig28 | bm25 vs dense | results_expanded_original28_mmarco.json | results_expanded_original28_mmarco.json | 28 | 71.43% | 53.57% | +17.86 | [+0.0, +35.71] | 6/1 | 0.125 | 0.2336 |
| old77 | orig28 | hybrid_rrf vs dense | results_expanded_original28_mmarco.json | results_expanded_original28_mmarco.json | 28 | 60.71% | 53.57% | +7.14 | [-7.14, +21.43] | 3/1 | 0.625 | 0.6623 |
| v2_55 | orig28 | hybrid_rerank vs hybrid_rrf | results_v2_55_orig28_mmarco.json | results_v2_55_orig28_mmarco.json | 28 | 85.71% | 64.29% | +21.43 | [+7.14, +35.71] | 6/0 | 0.0312 | 0.1384 |
| v2_55 | orig28 | hybrid_rerank vs bm25 | results_v2_55_orig28_mmarco.json | results_v2_55_orig28_mmarco.json | 28 | 85.71% | 75.0% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| v2_55 | orig28 | bm25 vs dense | results_v2_55_orig28_mmarco.json | results_v2_55_orig28_mmarco.json | 28 | 75.0% | 53.57% | +21.43 | [+3.57, +39.29] | 7/1 | 0.0703 | 0.1849 |
| v2_55 | orig28 | hybrid_rrf vs dense | results_v2_55_orig28_mmarco.json | results_v2_55_orig28_mmarco.json | 28 | 64.29% | 53.57% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| v2_55 | paraphrase28 | hybrid_rerank vs hybrid_rrf | results_v2_55_para28_mmarco.json | results_v2_55_para28_mmarco.json | 28 | 85.71% | 71.43% | +14.29 | [+0.0, +32.14] | 5/1 | 0.2188 | 0.3452 |
| v2_55 | paraphrase28 | hybrid_rerank vs bm25 | results_v2_55_para28_mmarco.json | results_v2_55_para28_mmarco.json | 28 | 85.71% | 67.86% | +17.86 | [+7.14, +32.14] | 5/0 | 0.0625 | 0.1849 |
| v2_55 | paraphrase28 | bm25 vs dense | results_v2_55_para28_mmarco.json | results_v2_55_para28_mmarco.json | 28 | 67.86% | 42.86% | +25.0 | [+0.0, +50.0] | 10/3 | 0.0923 | 0.2184 |
| v2_55 | paraphrase28 | hybrid_rrf vs dense | results_v2_55_para28_mmarco.json | results_v2_55_para28_mmarco.json | 28 | 71.43% | 42.86% | +28.57 | [+10.71, +46.43] | 9/1 | 0.0215 | 0.1272 |
| v2_55 | new22 | hybrid_rerank vs hybrid_rrf | results_v2_55_new22_mmarco.json | results_v2_55_new22_mmarco.json | 22 | 86.36% | 54.55% | +31.82 | [+9.09, +54.55] | 8/1 | 0.0391 | 0.1542 |
| v2_55 | new22 | hybrid_rerank vs bm25 | results_v2_55_new22_mmarco.json | results_v2_55_new22_mmarco.json | 22 | 86.36% | 77.27% | +9.09 | [-9.09, +27.27] | 3/1 | 0.625 | 0.6623 |
| v2_55 | new22 | bm25 vs dense | results_v2_55_new22_mmarco.json | results_v2_55_new22_mmarco.json | 22 | 77.27% | 36.36% | +40.91 | [+18.18, +63.64] | 10/1 | 0.0117 | 0.1272 |
| v2_55 | new22 | hybrid_rrf vs dense | results_v2_55_new22_mmarco.json | results_v2_55_new22_mmarco.json | 22 | 54.55% | 36.36% | +18.18 | [+0.0, +40.91] | 5/1 | 0.2188 | 0.3452 |
| v2_77 | expanded22 | hybrid_rerank vs hybrid_rrf | results_v2_77_expanded22_mmarco.json | results_v2_77_expanded22_mmarco.json | 22 | 81.82% | 72.73% | +9.09 | [-9.09, +27.27] | 3/1 | 0.625 | 0.6623 |
| v2_77 | expanded22 | hybrid_rerank vs bm25 | results_v2_77_expanded22_mmarco.json | results_v2_77_expanded22_mmarco.json | 22 | 81.82% | 68.18% | +13.64 | [-4.55, +31.82] | 4/1 | 0.375 | 0.4754 |
| v2_77 | expanded22 | bm25 vs dense | results_v2_77_expanded22_mmarco.json | results_v2_77_expanded22_mmarco.json | 22 | 68.18% | 54.55% | +13.64 | [-9.09, +36.36] | 5/2 | 0.4531 | 0.5453 |
| v2_77 | expanded22 | hybrid_rrf vs dense | results_v2_77_expanded22_mmarco.json | results_v2_77_expanded22_mmarco.json | 22 | 72.73% | 54.55% | +18.18 | [+0.0, +40.91] | 5/1 | 0.2188 | 0.3452 |
| v2_77 | orig28 | hybrid_rerank vs hybrid_rrf | results_v2_77_orig28_mmarco.json | results_v2_77_orig28_mmarco.json | 28 | 82.14% | 60.71% | +21.43 | [+7.14, +35.71] | 6/0 | 0.0312 | 0.1384 |
| v2_77 | orig28 | hybrid_rerank vs bm25 | results_v2_77_orig28_mmarco.json | results_v2_77_orig28_mmarco.json | 28 | 82.14% | 71.43% | +10.71 | [-3.57, +25.0] | 4/1 | 0.375 | 0.4754 |
| v2_77 | orig28 | bm25 vs dense | results_v2_77_orig28_mmarco.json | results_v2_77_orig28_mmarco.json | 28 | 71.43% | 53.57% | +17.86 | [+0.0, +35.71] | 6/1 | 0.125 | 0.2336 |
| v2_77 | orig28 | hybrid_rrf vs dense | results_v2_77_orig28_mmarco.json | results_v2_77_orig28_mmarco.json | 28 | 60.71% | 53.57% | +7.14 | [-7.14, +21.43] | 3/1 | 0.625 | 0.6623 |
| c300_55 | orig28 | hybrid_rerank vs hybrid_rrf | results_300_orig28_mmarco.json | results_300_orig28_mmarco.json | 28 | 82.14% | 60.71% | +21.43 | [+0.0, +42.86] | 8/2 | 0.1094 | 0.2336 |
| c300_55 | orig28 | hybrid_rerank vs bm25 | results_300_orig28_mmarco.json | results_300_orig28_mmarco.json | 28 | 82.14% | 75.0% | +7.14 | [-10.71, +25.0] | 4/2 | 0.6875 | 0.7178 |
| c300_55 | orig28 | bm25 vs dense | results_300_orig28_mmarco.json | results_300_orig28_mmarco.json | 28 | 75.0% | 50.0% | +25.0 | [+3.57, +46.43] | 9/2 | 0.0654 | 0.1849 |
| c300_55 | orig28 | hybrid_rrf vs dense | results_300_orig28_mmarco.json | results_300_orig28_mmarco.json | 28 | 60.71% | 50.0% | +10.71 | [-7.14, +28.57] | 5/2 | 0.4531 | 0.5453 |
| c800_55 | orig28 | hybrid_rerank vs hybrid_rrf | results_800_orig28_mmarco.json | results_800_orig28_mmarco.json | 28 | 89.29% | 60.71% | +28.57 | [+14.29, +46.43] | 8/0 | 0.0078 | 0.1272 |
| c800_55 | orig28 | hybrid_rerank vs bm25 | results_800_orig28_mmarco.json | results_800_orig28_mmarco.json | 28 | 89.29% | 75.0% | +14.29 | [+0.0, +32.14] | 5/1 | 0.2188 | 0.3452 |
| c800_55 | orig28 | bm25 vs dense | results_800_orig28_mmarco.json | results_800_orig28_mmarco.json | 28 | 75.0% | 53.57% | +21.43 | [+3.57, +39.29] | 7/1 | 0.0703 | 0.1849 |
| c800_55 | orig28 | hybrid_rrf vs dense | results_800_orig28_mmarco.json | results_800_orig28_mmarco.json | 28 | 60.71% | 53.57% | +7.14 | [+0.0, +17.86] | 2/0 | 0.5 | 0.582 |
| ov0_55 | orig28 | hybrid_rerank vs hybrid_rrf | results_ov0_orig28_mmarco.json | results_ov0_orig28_mmarco.json | 28 | 85.71% | 53.57% | +32.14 | [+10.71, +50.0] | 10/1 | 0.0117 | 0.1272 |
| ov0_55 | orig28 | hybrid_rerank vs bm25 | results_ov0_orig28_mmarco.json | results_ov0_orig28_mmarco.json | 28 | 85.71% | 67.86% | +17.86 | [+0.0, +35.71] | 6/1 | 0.125 | 0.2336 |
| ov0_55 | orig28 | bm25 vs dense | results_ov0_orig28_mmarco.json | results_ov0_orig28_mmarco.json | 28 | 67.86% | 53.57% | +14.29 | [-7.14, +35.71] | 7/3 | 0.3438 | 0.4754 |
| ov0_55 | orig28 | hybrid_rrf vs dense | results_ov0_orig28_mmarco.json | results_ov0_orig28_mmarco.json | 28 | 53.57% | 53.57% | +0.0 | [-14.29, +14.29] | 2/2 | 1.0 | 1.0 |
| ov0_55 | paraphrase28 | hybrid_rerank vs hybrid_rrf | results_ov0_para28_mmarco.json | results_ov0_para28_mmarco.json | 28 | 82.14% | 64.29% | +17.86 | [+0.0, +35.71] | 6/1 | 0.125 | 0.2336 |
| ov0_55 | paraphrase28 | hybrid_rerank vs bm25 | results_ov0_para28_mmarco.json | results_ov0_para28_mmarco.json | 28 | 82.14% | 67.86% | +14.29 | [+3.57, +28.57] | 4/0 | 0.125 | 0.2336 |
| ov0_55 | paraphrase28 | bm25 vs dense | results_ov0_para28_mmarco.json | results_ov0_para28_mmarco.json | 28 | 67.86% | 39.29% | +28.57 | [+10.71, +46.43] | 9/1 | 0.0215 | 0.1272 |
| ov0_55 | paraphrase28 | hybrid_rrf vs dense | results_ov0_para28_mmarco.json | results_ov0_para28_mmarco.json | 28 | 64.29% | 39.29% | +25.0 | [+10.71, +42.86] | 7/0 | 0.0156 | 0.1272 |
| old55 | new22 | hybrid_rerank (file A vs file B) | results_new22_mmarco.json | results_new22_bgererank.json | 22 | 86.36% | 95.45% | -9.09 | [-22.73, +0.0] | 0/2 | 0.5 | 0.582 |
| old55 | orig28 | hybrid_rerank (file A vs file B) | results_500_bge.json | results_500_bge_bgererank.json | 28 | 85.71% | 89.29% | -3.57 | [-14.29, +7.14] | 1/2 | 1.0 | 1.0 |
| old55 | paraphrase28 | hybrid_rerank (file A vs file B) | results_500_bge_paraphrase.json | results_500_bge_bgererank_paraphrase.json | 28 | 85.71% | 85.71% | +0.0 | [-10.71, +10.71] | 1/1 | 1.0 | 1.0 |
