#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
export HF_HUB_OFFLINE=1
export RAG_EMB_MODEL="C:/Users/<USER>/rag_experiment_20261223/models/bge-small-zh-v1.5"
export RAG_QUERY_PREFIX="为这个句子生成表示以用于检索相关文章："
export RAG_RERANK_DIR="C:/Users/<USER>/rag_experiment_20261223/models/mmarco-reranker"
for size in 300 800; do
  RAG_MAX_CHARS=$size RAG_DB=rag_${size}_bge_v2.db RAG_OUT_PREFIX=corpus_stats_${size}_bge_v2 py -3.11 -X utf8 build_corpus.py
  RAG_DB=rag_${size}_bge_v2.db RAG_QUERIES=queries.jsonl RAG_OUT_PREFIX=results_${size}_orig28_mmarco py -3.11 -X utf8 run_eval.py
done
