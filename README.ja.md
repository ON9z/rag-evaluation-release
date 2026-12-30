# RAG 評価リポジトリ：検索カバレッジは回答の正しさではない

[English](README.md) | [中文](README.zh.md) | **日本語**

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-exploratory-orange)

検索スコアは、回答の質を測っているかのように読まれがちです。このリポジトリは、その読み方がどこで成立し、どこで誤解を招くかを確かめるための小さな RAG 評価を固定して公開しています。

コーパスは 77–255 本の arXiv 風文書からなる凍結スナップショットです（個別のスナップショットは結果 manifest とレポートに記載）。証拠はユニット単位で注釈し、検索は chunk 単位の dense MiniLM、BM25、RRF、BGE cross-encoder リランカー。回答層は人手校正のない LLM judge です。結果はすべて探索的で、台帳には `confirmatory_supported = 0` と記録されています。

## 数字が示すこと
- 228 行の検索結果では、三つの関係が定義から成り立ちます。`all_required_units@5 ⇒ doc_represented@5` は支持 80 行・反例 0、`all_required_units@5 ⇒ candidate_all@100` は 80/0、`any_unit@5 = 0 ⇒ all_required_units@5 = 0` は 27/0。これは実装のチェックであり、検索器の良さの証明ではありません。
- 126 行の H1 judge データの 2×2 は、完全カバーが 44 件でスコア 2、3 件が 2 未満、未完全カバーが 31 件でスコア 2、48 件が 2 未満（44/47 対 31/79）。カバレッジと judge スコアは関連しますが、必要でも十分でもありません。構成的な oracle 文脈でも 6/42 件が 2 未満でした。
- `doc_represented@5` は title-only chunk だけで満たせます（BASE 2/76、RERANK 5/76、FUSE 3/76）。title-only chunk を索引から除くと、バンクによって `all@5` が上がったり下がったりします。
- judge スコアは judge ファミリ、文脈が見えるかどうか、rubric、再実行で変わります。同じプロンプトの再測定で 17/48 件が変わりました。

ファイルは種類別に整理しています。Markdown は `docs/`、JSON/JSONL は `results/`、Python/shell は `scripts/`、プロンプト集は `prompts/` に置き、主要な定義ファイルはルートに残しています。

## 中身
- 定義とチェック：`definitions_v3.py`、`definitions_spec.md`、指標レジストリ、監査・再計算スクリプト。
- 凍結結果：P2R-2〜P2R-38 の JSON/Markdown、自己チェック、manifest。
- パッケージ確認：`python -X utf8 verify.py`（Python 3.10 以上、標準ライブラリのみ）は、manifest のハッシュ、禁止されたファイル種別・パス、認証情報・PII パターンを検査し、JSON（`ok: true`、ファイル数、バイト数、errors）を出力します。検索指標や judge スコアの再計算はしません。緑のバッジはパッケージが壊れていないという意味で、科学的な再現を意味しません。

含めていないもの：arXiv コーパスの SQLite/embedding ストア（22 ファイル、約 407 MB）、モデル重み（約 1.7 GB）、スクリーンショット、ログ。コーパスは上流の条件に従って元データから再構築してください。コードは MIT、文書は CC BY 4.0 です。

## 使える部分・使えない部分
定義、結果ファイル、失敗事例を読むことと、パッケージ確認を実行することはできます。このリポジトリだけで検索や judge を再実行することはできません。コーパス、モデル重み、judge API が含まれていないからです。探索的な計測研究であり、ベンチマークの順位表でも検証済みの RAG 手法でもありません。検索カバレッジ、文書の出現、judge が定義する「まあ十分」は別物です。

関連リポジトリ：[FinAgent](https://github.com/ON9z/finagent-paper-release) · [factor-falsification](https://github.com/ON9z/factor-falsification-release) · [PandaAI](https://github.com/ON9z/pandaai-mining-release)。論文：arXiv 投稿は保留中（endorser が必要）。
