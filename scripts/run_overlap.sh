#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
export HF_HUB_OFFLINE=1
export RAG_EMB_MODEL="C:/Users/<USER>/rag_experiment_20261223/models/bge-small-zh-v1.5"
export RAG_QUERY_PREFIX="为这个句子生成表示以用于检索相关文章："
export RAG_RERANK_DIR="C:/Users/<USER>/rag_experiment_20261223/models/mmarco-reranker"
export RAG_MAX_CHARS=500
export RAG_OVERLAP_CHARS=0
export RAG_DB=rag_500_ov0_bge_v2.db
RAG_OUT_PREFIX=corpus_stats_500_ov0_bge_v2 py -3.11 -X utf8 build_corpus.py
RAG_QUERIES=queries.jsonl RAG_OUT_PREFIX=results_ov0_orig28_mmarco py -3.11 -X utf8 run_eval.py
RAG_QUERIES=queries_paraphrase.jsonl RAG_OUT_PREFIX=results_ov0_para28_mmarco py -3.11 -X utf8 run_eval.py
