# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、canonical assets 8 個、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9)、prerelease=true、canonical assets 8 個、正確な immutable product/tag target `c2e3b26c0c7a172ce697886930f8a5135eebe722`。exact-source START は 1831/1831、Windows、Windows 7、macOS Intel/ARM、Windows/Win7 Defender・integrity gate は成功し、publisher #46610755341 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** r9 は exact STOIR 故障/修理依頼に紐づく実際の写真/文書を検証する Test 版です。

## r9 の追加内容

r9 は exact repair request の source-owned ファイルドメインを追加します。故障/損傷写真、欠陥記録/リスト、診断/所見、見積/請求書、その他の依頼文書を保存できます。bytes は `Data/STOIRDocuments/request_<request_id>`、metadata と stable ID は既存の `vehicle_repair_request_documents` テーブルに保存されます。元ファイルはコピーされ、移動・削除されません。

統合カタログには read-only source `stoir_request_document` を追加します。「選択を開く」は検証済みファイルを開き、**「ソースへ移動」**は exact vehicle と exact request を開きます。「マイフォルダ」は `stoir_request_document:<id>` だけを保存します。backup/restore はこれらを含めて検証します。

r9 はモジュール化も継続します。storage は `stoir_request_documents.py`、STOIR 文書ダイアログは `stoir_documents_ui.py`、機能接続は別モジュールです。`main.py` はバージョンのみ変更され、大きな maintenance UI は小さくなりました。

`Output` の生成ファイルは存在するだけではカタログ source になりません。OCR/AI は明示的 APPLY の前に ANALYZE → PROPOSE → REVIEW を維持します。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
