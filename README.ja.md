# RAG 評価：検索カバレッジは回答の正しさを意味しない

[English](README.md) | [中文](README.zh.md) | 日本語

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#ライセンス)
[![Verify](https://github.com/ON9z/rag-evaluation-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/rag-evaluation-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.5-blue)
![Status](https://img.shields.io/badge/status-exploratory-orange)

ライフサイクル： 研究リリース v0.2.5（2027-01-01、日付は UTC+8）。状態：凍結済み（正誤表のみ）。著者： Jiadong Lin（林嘉栋）、独立研究者。ご指摘は GitHub issues へ。

> この研究が問うこと。 検索拡張生成（RAG）システムは文書チャンクを検索し、それを言語モデルに渡して質問に答えさせます。RAG の評価では「必要な根拠をどれだけ検索できたか」、たとえば上位 k 件のチャンクに必須の根拠ユニット（回答に必要な引用やキーワード）が含まれるか、を報告し、そのスコアを回答品質の代理として読むことがよくあります。この研究はその読み方を直接確かめます。カバレッジが揃うとき、LLM 判定者は回答を「合格」と採点するのか。揃わないとき、判定者は減点するのか。

このデータが示す短い答え： カバレッジが揃うと判定者の合格点は付きやすくなりますが、カバレッジは合格の必要条件でも十分条件でもありません。文書の存在だけを見る指標は、タイトルのみのチャンク（title-only chunk：文書見出しだけで本文を含まないチャンク）一つで満たされてしまうことさえあります。さらに判定者自身のスコアは、判定モデルの系列、ルーブリック、生成時の文脈を見せるかどうか、同じプロンプトの再実行によって動きます。

このリポジトリは、そうした反例を中心に据えた小規模・探索的 RAG 評価の公開版です。厳密な指標定義、ラウンド P2R-2〜P2R-38 の凍結済み結果、停止・破損した実行の記録、パッケージ検証スクリプトを収録しています。

対象読者：検索カバレッジ指標がどこまで信頼できるかを確認したい人、小規模な LLM 判定評価を設計する人。リポジトリサイズは展開後約 85 MB（3,177 ファイル）。

![RAG 評価カウントの概要](assets/overview.svg)

## 要点

- **何を測ったか。** 検索 228 行（6 バンク合計 76 問 × 3 アーム）と、LLM 判定 126 行（見出しの 2×2 用：42 問 × 3 アーム、判定は H1 = Hy4.1 flash）。ほかに変動性確認用の判定実行も収録しています。3 アームは BASE（密ベクトル MiniLM と BM25 の逆順位融合）、RERANK（BASE 候補を BGE cross-encoder でリランキング）、FUSE（BASE と RERANK の順位をさらに逆順位融合）です。報告ラウンドの文書バンクは 77〜255 本の arXiv 風文書のスナップショットです（監査済みの 6 バンク構成が使うのは 150〜255 本文書のスナップショット）。
- **何が分かったか。**
  - カバレッジと判定ラベルは関連しますが、決定的な関係ではありません（H1、126 行）：完全カバー 47 行のうち 44 行が 2 点、3 行が 2 点未満（44/47）。不完全カバー 79 行のうち 31 行が 2 点、48 行が 2 点未満（31/79）。人工的に構成した oracle 文脈（`ORACLE2`）でも 6/42 行が 2 点未満でした。
  - `doc_represented@5` はタイトルのみのチャンク 1 つで満たせます：BASE 2/76、RERANK 5/76、FUSE 3/76。
  - 判定スコアは判定モデルの系列、文脈の可視性、ルーブリック、再実行で動きます。同じプロンプトの再実行 1 回で 17/48 項目が変わりました。
  - カバレッジ指標の間の 3 つの「含意」は定義から直接に成り立ちます（実装チェックであり、検索器の良さの証拠ではありません）：`all_required_units@5 ⇒ doc_represented@5`（前提が真の行 80 / 反例 0）、`all_required_units@5 ⇒ candidate_all@100`（80/0）、`any_unit@5 = 0 ⇒ all_required_units@5 = 0`（27/0）。
- **示さないこと。** どの検索器・RAG システムが検証済みだということ。カバレッジを回答の正しさの代理にできるということ。ここでのどの数も確認的だということ。結果はすべて探索的で、`confirmatory_supported = 0` です。

## なぜ重要か

RAG 評価は通常、2 種類の数値を出します。検索指標（上位 k 件に正解文書や必須の根拠ユニットが含まれるか）と生成指標（回答が合格と判定されるか）です。両者は並べて報告され、前者のスコアが後者を支えるかのように読まれがちです。この研究が問うのはもっと狭い点です。検索指標の定義は実際に何を含意し、何を含意しないのか。比較対象となる回答側のラベル自体はどれだけ安定しているのか。証拠は小さな連続的プログラムから来ています。後のラウンドは前の結果に依存でき、バンクは小さく（各 8〜24 問）、いくつかのバンクは文書と事実を再利用しています。そのため結果は定義の帳簿合わせや失敗形態の特定には役立ちますが、検索器・生成器について確認的な主張を支えるものではありません。

## 主な知見

### 1. 3 つの関係は定義から成り立つ（検索アーム 228 行）

| 関係 | 前提が真の行 | 反例 | 位置づけ |
|---|---:|---:|---|
| `all_required_units@5` ⇒ `doc_represented@5` | 80 | 0 | 実装チェック |
| `all_required_units@5` ⇒ `candidate_all@100` | 80 | 0 | 実装チェック |
| `any_unit@5 = 0` ⇒ `all_required_units@5 = 0` | 27 | 0 | 実装チェック |

指標定義から導かれるもので、検索器が優れている証拠ではありません。出典：`results/p2r32_results.json` → `retrieval.*.implications`、`docs/p2r32_report.md`。

### 2. カバレッジと判定ラベルは関連するが、必要でも十分でもない（H1、126 行）

| | 判定 2 点 | 判定 2 点未満 | 行合計 |
|---|---:|---:|---:|
| 必須ユニットをすべてカバー（`all_required_units@5 = 1`） | 44 | 3 | 47 |
| 完全にはカバーしていない（`all_required_units@5 = 0`） | 31 | 48 | 79 |

- **一致数：** 126 行のうち 92 行がカバレッジ判定と一致（44 行は 2 点かつカバー、48 行は 2 点未満かつ非カバー）、34 行が不一致（3 + 31）。概要図の脚注もこの数値を繰り返します。
- **十分性の反例：** 完全カバー 47 行のうち 3 行が 2 点未満（すべて `HQ36`、P2R-23C の各アームに 1 行ずつ）。
- **必要性の反例：** 不完全カバー 79 行のうち 31 行が 2 点でした。
- **Oracle 検査：** 必須 2 ユニットを含むよう構成した `ORACLE2` は、H1 で 36/42 行が 2 点、6/42 行が 2 点未満でした。
- 別の判定者（D1）で同じ 126 行を見ると、47/0 対 37/42 です（完全カバーは 47 行すべて 2 点・0 行が 2 点未満、不完全カバーは 37 行が 2 点・42 行が 2 点未満。同じファイルの `judges.D1` から再計算）。

### 3. `doc_represented@5` はタイトルのみのチャンクで満たせる

| アーム | 「タイトルのみのチャンクだけで `doc_represented@5` を満たす」行数 |
|---|---:|
| BASE | 2/76 |
| RERANK | 5/76 |
| FUSE | 3/76 |

タイトルのみのチャンクとは、正規化後のテキストが文書の見出しと一致するチャンクです。255 本文書の旧コーパスでは、255 本中 253 本に存在します。タイトルのみのチャンクをインデックスから除く（body-only インデックス、P2R-37）と、6 バンクの `all@5` の方向は一様ではありません：BASE 5 上昇 / 1 同値 / 0 下降、RERANK 3 上昇 / 2 同値 / 1 下降、FUSE 3 上昇 / 2 同値 / 1 下降。したがって body-only インデックスは「コーパス構築の修正候補」であって、確立された修正ではありません。

### 4. 判定スコアは判定者・ルーブリック・再実行で動く

- **判定モデルの系列：** 同じ 120 項目で H1 と D1 の完全一致は 109/120（QWK 0.875、P2R-21）。P2R-18B の 48 項目では DeepSeek と Hy4.1 の完全一致は 34/48（QWK 0.4079、P2R-19）。
- **文脈の可視性：** 生成時の passages を判定者にも見せるとスコアは動きます（P2R-20：文脈考慮型のルーブリック 2 変種は 48/48 で同一スコア、一方、以前のルーブリックで文脈を加えると 18 上昇 / 30 同値 / 0 下降、平均 +0.6875）。
- **同じプロンプトの再実行：** 1 回の再実行で 17/48 項目が変化（P2R-20：完全一致 31/48、QWK 0.4088）。P2R-22 の同一条件 3 回反復では、D1 が 114〜119/120、H1 が 106〜108/120 一致。
- **人手校正なし：** 判定者は LLM で、人手のアンカーも人手 κ もありません。複数ラウンドで生成器・参照回答・判定者の一部が同一モデル系列です。

出典：`results/p2r19_results.json`、`results/p2r20_results.json`、`results/p2r21_results.json`、`results/p2r22_results.json`、`results/p2r33_results.json`。報告は `docs/p2r19_report.md` … `p2r22_report.md`、`p2r33_report.md`。

## 研究の流れ

```mermaid
flowchart LR
    Q[質問 + 必須根拠ユニット 2 個] --> B[BASE: 密ベクトル MiniLM + BM25 の RRF]
    B --> X[RERANK: BGE cross-encoder]
    B --> F[FUSE: BASE + RERANK の RRF]
    X --> F
    B --> M[カバレッジ指標 @5 / @100]
    X --> M
    F --> M
    M --> G[生成器: DeepSeek v4 flash]
    G --> J[LLM 判定者: 0 / 1 / 2 ルーブリック]
    J --> T[カバレッジと 2 点を比較]
```

1. 文書と設問バンク。 凍結済みの設問バンク 6 件（各 8〜24 問）。回答層の 2×2 は 3 バンクから 42 問を使います。各問には 2 文書から来た必須根拠ユニットが 2 つ付きます。報告範囲の外には、より初期の探索的スナップショット（例：55・330・480 本文書）もあります。監査済みの 6 バンク構成は 255 本と 150 本のスナップショットです。
2. 根拠ユニット。 ユニットはアンカー（必須引用または正解キーワード）と、単一文書に限られた許可文書集合からなります。照合には v3 正規化器（NFKC → casefold → Unicode 空白の全削除）を使います。定義は `definitions_spec.md`、`definitions_v3.py`、`metric_registry.md`。
3. 検索アーム（候補深度 B = 100）。 密ベクトル候補は `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`（最大系列長 256、コサイン上位 100 件）、BM25 は見出し＋本文を jieba でトークン化（k1 = 1.5、b = 0.75、上位 100 件）。
   - **BASE** = 密ベクトルと BM25 の上位 100 件どうしの逆順位融合（RRF、k = 60）。
   - **RERANK** = `BAAI/bge-reranker-base` cross-encoder（最大長 512）で BASE 候補にスコアを付け、並べ替え。
   - **FUSE** = BASE の順位と RERANK の順位をさらに RRF（k = 60）で融合。
   凍結済みの 6 バンク表が報告するのはこの 3 アームです。密ベクトルのみ・BM25 のみのリストは中間入力です。
   - **世代の注記。** `definitions_spec.md` §2 の `dense_B` は BGE-small-zh-v1.5 で、以前の `rag_expanded_bge_v2.db` 系の定義です。報告ラウンド（P2R）では `paraphrase-multilingual-MiniLM-L12-v2`（最大系列長 256）を使い、検索時にチャンク本文をその場で再エンコードします（`scripts/eval_p2r28_retrieval.py:24-28`、クエリとチャンクの類似度は `:57`）。ビルドスクリプトがコーパス SQLite に保存した BGE 埋め込みは、これらのラウンドでは使われません。
4. 指標。 `all_required_units@k`：必須 2 ユニットが上位 k 件に含まれる。`any_unit@k`：少なくとも 1 つ含まれる。`doc_represented@k`：正解 2 文書が上位 k 件に現れる（任意のチャンク）。`candidate_all@B`：両ユニットが深度 B の候補プール内にある。
5. 回答層。 回答は DeepSeek v4 flash が生成し、ルーブリック（`score` 0/1/2 と 6 フィールド：both_sides、difference_correct、hallucinated_or_unsupported、refusal_or_empty、missing_key_points、reason）で採点します。判定の返答は `jid` を含む 8 個の JSON キーを持ちます。`score 2` は判定者がルーブリック上で合格と判定したという意味で、回答の正確さや事実の正しさではありません。判定者には Hy4.1 flash（H 系列）、DeepSeek v4 flash（D 系列、生成器と同系列）、ローカルの Qwen2.5-3B-Instruct 単一数値プローブ（P2R-33）があります。
6. ラウンド。 結果は P2R-2 … P2R-38 で番号付けされています（ほかに pilot と pre-P2R の成果物）。リポジトリは P2R という略語の展開を示していません。停止した実行やプロトコル違反は記録として残しています（P2R-17、17B、18、23、23B、35、36）。P2R-38 は 96 個の要約フィールドを元ファイルと照合する最終監査（closure audit）で、不一致 0 件です（転記の整合性チェックであり、再現ではありません）。

## リポジトリ案内

ファイルは種類別に整理し、主要な定義ファイルはルートに残しています。

| パス | 収録内容 | 最初に開く人 |
|---|---|---|
| `definitions_spec.md`、`definitions_v3.py`、`metric_registry.md` | 操作定義、v3 正規化器、指標レジストリ | 正確な数式を見たい人 |
| `results/`（トップレベル 715 エントリ = 709 ファイル + 6 サブフォルダ、合計 762 ファイル） | 凍結済み JSON/JSONL 結果、各ラウンドの manifest/preflight/self-check。`p2r32_results.json` に 228 行・126 行の表、`p2r38_claims_audit.json` に 96 個の要約数値と元フィールドの対応 | 上の数値を元ファイルから再計算したい人 |
| `docs/`（1,392 ファイル、主に Markdown） | 各ラウンドの報告、事前登録、停止報告、監査、顧問の質問・回答、凍結済み主張台帳 `claims_ledger_v3_1.md`、最終監査報告 `p2r38_closure_report.md`。21 本の外部プロンプト/返信ログ（`docs/ext_answerability_*` と sealed-b 著者ログ 3 本）は Release 添付 `rag-eval-ext-logs.zip` にあります | 経緯・限界・撤回内容を読みたい人 |
| `scripts/`（449 ファイル） | プロンプト生成、検証器、検索・リランキング評価、判定実行、manifest/preflight/self-check | ラウンドの作り方を見たい人 |
| `prompts/`（560 ファイル、62 フォルダ） | ラウンドごとの author / audit / judge / 翻訳プロンプト | 実際のプロンプトを見たい人 |
| `verify.py`、`MANIFEST.json` | 標準ライブラリのみのパッケージ整合性チェックとファイル別 SHA-256 一覧 | 1 コマンドで確認したい人 |

推奨の読む順：`definitions_spec.md` → `docs/p2r32_report.md` → `docs/p2r38_closure_report.md` → `docs/claims_ledger_v3_1.md`。

## クイックスタート

パッケージ検査はこのリポジトリ単体で動きます（Python 3.10+、標準ライブラリのみ。CI は 3.12）：

```bash
python -X utf8 verify.py
```

期待される出力（実測）：

```json
{
  "ok": true,
  "package": "rag",
  "files": 3177,
  "bytes": 83887015,
  "errors": [],
  "error_count": 0
}
```

検査する内容：全ファイルの `MANIFEST.json` との照合（SHA-256）、禁止パス断片・禁止ファイル種別、認証情報・PII パターンのスキャン。検査しない内容：検索指標や判定スコアの再計算。合格はパッケージが無傷であることを意味するだけで、研究が独立に再現されたことを意味しません。2027-01-01 の監査マシンでは 3,177 ファイルで約 26 秒かかりました（時間はマシン依存）。補助スクリプト `scripts/check_overview_svg.py` が凍結結果から概要図の数値を再計算し、CI で実行されます。

凍結済みの元ファイルから最初の表を再計算するには：

```bash
python -X utf8 -c "import json; d=json.load(open('results/p2r32_results.json', encoding='utf-8')); imp=d['retrieval']; print({r: sum(v['implications'][r][0] for v in imp.values()) for r in ['all5_implies_docrep','all5_implies_cand_all','any0_implies_all0']})"
# {'all5_implies_docrep': 80, 'all5_implies_cand_all': 80, 'any0_implies_all0': 27}
```

## 再現できること・できないこと

| できること | できないこと |
|---|---|
| 正確な定義と指標レジストリを読む | このリポジトリだけで検索・リランキング・生成・判定を再実行する |
| `results/p2r32_results.json` から 228 行・126 行の表を再計算する | コーパスの再構築：SQLite/埋め込み DB（22 ファイル、約 407 MB）は除外済み |
| すべての停止記録と主張台帳を読む | モデル重み（約 1.7 GB）の読み込みや判定 API の呼び出し（除外済み） |
| `verify.py` でパッケージの整合性を確認する | `verify.py` の合格を科学的再現とみなす |

コーパスは元の arXiv 配信元の条件に従って再構築する必要があります。ビルドスクリプトは `scripts/` に同梱されています：`scripts/build_arxiv_public_corpus.py` は同梱の生アブストラクト `results/arxiv_public_corpus_raw.json` を読み（実行時はカレントディレクトリに `arxiv_public_corpus_raw.json` として置く）、500 文字・オーバーラップ 100・最小 10 文字でチャンク化（見出しのみのチャンクは除外）して SQLite ストアに埋め込みます。以前のコーパスは `scripts/build_corpus.py`、`scripts/build_chunkmatched.py`、`scripts/build_p2_fresh_corpus.py` で構築します（一部はローカルのソースチェックアウト内のファイルを前提）。いずれも sentence-transformers の重み（約 1.7 GB、非同梱）を別途用意する必要があり、GPU を推奨します。除外された 22 個の DB は合計約 407 MB です。

## 範囲と限界

- **探索的に限る。** ラウンドは連続的で、バンクは小さく独立ではなく、後の選択は前の結果の影響を受けています。結果は記述的な度数です。主張台帳は状態を `frozen_no_confirmatory` と記録し、最終監査報告は `confirmatory_supported = 0` と記録しています。
- **ベンチマークでもリーダーボードでも、検証済みの RAG 手法でもない。** 3 つの構造的含意は実装チェックです。
- **3 つの別の量。** ユニット被覆（`all_required_units@k`）、文書出現（`doc_represented@k`）、判定者が定義する合格（`score 2`）は分けて報告すべきです。
- **判定者は人手校正されていない。** 人手アンカーも人手 κ もなく、ブラインド化はアームラベルのみに対してです。
- **body-only インデックス（本文のみの索引）は候補の修正であって確立された修正ではない。** バンク間で `all@5` を上下させました。
- **停止した実行も記録の一部。** P2R-35 と P2R-36 は結果を出しておらず、停止記録として残しています。

## 用語集

| 用語 | 意味 |
|---|---|
| BASE / RERANK / FUSE | 報告される 3 つの検索アーム：RRF(密ベクトル, BM25)、BASE 候補の cross-encoder リランキング、RRF(BASE, RERANK) |
| RRF | 逆順位融合：融合する各順位について `score(c) = Σ 1 / (60 + rank(c))` |
| QWK | 二次重み付き kappa。2 人の判定者間の記述的な一致度（人手の基準なし） |
| `all_required_units@k` | 必須根拠ユニット 2 つが上位 k 件のチャンクで覆われている |
| `any_unit@5` | 必須ユニットの少なくとも 1 つが上位 5 件にある |
| `doc_represented@5` | 正解文書 2 本が上位 5 件に現れる（任意のチャンク） |
| `candidate_all@100` | 必須ユニット 2 つが深度 100 の候補プール内にある |
| タイトルのみのチャンク | 正規化テキストが正規化済み文書見出しと一致するチャンク |
| `score 2` | LLM 判定ルーブリックの「ルーブリック上で合格」というラベル。正確さではない |
| H1 / D1 | 回答層で使う判定設定（Hy4.1 flash / DeepSeek v4 flash）。ラベルは凍結済み結果ファイルの記録どおり |
| `ORACLE2` | 必須 2 ユニットの許容チャンクを含むよう構成した文脈（2 チャンク。等予算の上界ではない） |
| P2R | ラウンド番号の接頭辞（P2R-2 … P2R-38）。リポジトリ内に略語の展開なし |
| BM25 | 語彙的なキーワード順位付け（語の一致）。BASE で融合される 2 つの順位の 1 つ |
| Cross-encoder（クロスエンコーダ） | クエリとチャンクのペアを同時にスコアリングして候補を再ランキングするモデル（RERANK アーム）。バイエンコーダより遅い |
| 密ベクトル・バイエンコーダ | クエリとチャンクを別々にベクトル化し、類似度で検索する（BASE の密ベクトル側） |
| MiniLM | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`。報告ラウンド P2R の検索スクリプトがクエリ時に使う密ベクトル・エンコーダ（最大系列長 256）で、`scripts/build_corpus.py` の既定モデルでもある。重みと埋め込み DB は含まれない |

## よくある質問

<details>
<summary><b>RAG のベンチマークやリーダーボードですか？</b></summary>

いいえ。探索的な測定研究です。バンクは小さく（8〜24 問）連続的で、確認的な結果はなく、検索器の順位付けもしていません。
</details>

<details>
<summary><b>80/0、80/0、27/0 は恒等式なのに、なぜ結果として載せるのですか？</b></summary>

実装チェックだからです。論文は「定義から直接に出るもの」と「経験的な観察」を分けるために、あえてこれを報告しています。
</details>

<details>
<summary><b>「score 2」とは？</b></summary>

LLM 判定ルーブリック（score 0/1/2 と 6 フィールド）が付けるラベルで、示されたルーブリックの下で回答が合格と判断されたことを意味します。回答の正確さではなく、判定者に人手校正はありません。
</details>

<details>
<summary><b>タイトルのみのチャンクとは何で、なぜ重要ですか？</b></summary>

正規化テキストが文書見出しと一致するチャンクです。本文の根拠を持たないまま `doc_represented@5` を「文書が現れた」と判定させてしまいます。255 本文書のスナップショットでは 255 本中 253 本に存在します。BASE 2/76、RERANK 5/76、FUSE 3/76 の行はタイトルのみのチャンクだけで満たされています。
</details>

<details>
<summary><b>検索や判定を再実行できますか？</b></summary>

このリポジトリだけではできません。コーパス（22 個の DB、約 407 MB）、モデル重み（約 1.7 GB）、スクリーンショット、ログ、判定 API の認証情報は除外されています。すぐ動くのは `verify.py` だけです。
</details>

<details>
<summary><b>なぜ判定の数値は実行ごとに変わるのですか？</b></summary>

同じプロンプトの再実行で P2R-20 では 17/48 項目が変わりました。P2R-22 の 3 回反復では H1 が 12〜14/120、D1 が 1〜6/120 変化しました。判定モデルの系列、文脈の可視性、ルーブリックの文言でもスコアは動きます（「主な知見」4 節参照）。
</details>

<details>
<summary><b>回答層の 2×2 には何問ありますか？</b></summary>

42 問（24 + 8 + 10）× 3 アーム = 126 行です。この 42 問は 42 個の独立した事実ではなく、文書や事実はバンク間で再利用されています。
</details>

<details>
<summary><b>`verify.py` の合格は何を証明しますか？</b></summary>

ファイルが `MANIFEST.json` と一致し、禁止ファイル種別・パスがなく、認証情報・PII パターンに当たらないことだけです。検索指標や判定スコアの再計算はしません。
</details>

## 引用

```bibtex
@software{lin_rag_evaluation_2026,
  author  = {Lin, Jiadong},
  title   = {RAG Evaluation Release: Retrieval Coverage Is Not Answer Correctness},
  year    = {2026},
  version = {0.2.5},
  url     = {https://github.com/ON9z/rag-evaluation-release},
  note    = {Exploratory research release; confirmatory_supported = 0}
}
```

論文タイトルは *Retrieval Coverage Is Not Answer Correctness: Counterexamples from a Small RAG Evaluation*（著者 Jiadong Lin、林嘉栋）。arXiv 投稿は保留中（endorser が必要）で、arXiv 番号はまだありません。機械可読な引用メタデータは `CITATION.cff` にあります。

## ライセンス

コードは MIT License（`LICENSE`）、文書は CC BY 4.0（`LICENSE-CC-BY-4.0`）です。適用範囲・除外物・免責事項は `LICENSING.md` を参照。GitHub はルートの `LICENSE` を MIT として認識します。

## 関連リリース

この 4 つのリポジトリは 1 つの研究プログラムからの独立したリリースです。数値はリポジトリ間で合算しません。

| リポジトリ | 内容 | 領域 |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | 中国金融市場のペーパートレーディング研究用プロトタイプ + 28 件の主張台帳 | LLM エージェントと評価ガバナンス |
| RAG 評価（本リポジトリ） | 検索カバレッジは回答の正しさではない：小規模 RAG 評価 | LLM 評価と測定 |
| [Factor Falsification](https://github.com/ON9z/factor-falsification-release) | A 株ファクター 42 事前指定セルの 10 ゲート検証：生存 0 | ファクター研究 |
| [PandaAI Mining](https://github.com/ON9z/pandaai-mining-release) | PandaAI ファクター探索：5 ファクターのプール、alpha は主張しない | ファクター研究 |

`-release` はこの研究プログラムの除染済み・バージョン付き公開リリースを表します。Factor Falsification の 2026-09-05 の旧スナップショットは[旧スナップショットリポジトリ](https://github.com/ON9z/factor-falsification-legacy)にアーカイブ済みで、`-release` リポジトリに置き換えられています。同著者の別プロジェクト：[agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) —— 長期的な AI エージェント協働の失敗モードとエンジニアリングガイドライン（アクティブ）。
