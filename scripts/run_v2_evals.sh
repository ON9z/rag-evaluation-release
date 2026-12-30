#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
export HF_HUB_OFFLINE=1
export RAG_EMB_MODEL="C:/Users/<USER>/rag_experiment_20261223/models/bge-small-zh-v1.5"
export RAG_QUERY_PREFIX="为这个句子生成表示以用于检索相关文章："
MMARCO="C:/Users/<USER>/rag_experiment_20261223/models/mmarco-reranker"
BGER="C:/Users/<USER>/rag_experiment_20261223/models/bge-reranker-base"
run() { RAG_DB="$1" RAG_QUERIES="$2" RAG_OUT_PREFIX="$3" RAG_RERANK_DIR="$4" py -3.11 -X utf8 run_eval.py; }
run rag_500_bge_v2.db queries.jsonl results_v2_55_orig28_mmarco "$MMARCO"
run rag_500_bge_v2.db queries_paraphrase.jsonl results_v2_55_para28_mmarco "$MMARCO"
run rag_500_bge_v2.db queries_new22.jsonl results_v2_55_new22_mmarco "$MMARCO"
run rag_expanded_bge_v2.db queries_expanded22.jsonl results_v2_77_expanded22_mmarco "$MMARCO"
run rag_expanded_bge_v2.db queries.jsonl results_v2_77_orig28_mmarco "$MMARCO"
run rag_500_bge_v2.db queries.jsonl results_v2_55_orig28_bgererank "$BGER"
