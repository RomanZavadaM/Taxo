# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、canonical assets 8 個、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8)、prerelease=true、canonical assets 8 個、正確な immutable product/tag target `a4e135f5a620b131d981649090dd31f7da731103`。exact-source START は 1823/1823、Windows、Windows 7、macOS Intel/ARM、および Windows/Win7 Defender・integrity gate は成功し、publisher #46495365505 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** r8 は統合ドキュメントカタログで、STOIR の整備/修理イベントに実際に保存された文書を検証する Test 版です。Stable のダウンロードリンクは意図的に r4 のままです。

## r8 の追加内容

r8 は、すでに記録された STOIR の整備/修理イベントにユーザーが実際に添付するファイルのための source-owned ドメインを追加します。対象は整備/修理の記録、プロトコル/所見、請求書/納品書、作業/状態写真、その他の STOIR 文書です。bytes は `Data/STOIRDocuments` にコピーされ、metadata と stable document ID は既存のメイン DB の `vehicle_maintenance_documents` テーブルに保存されます。選択した元ファイルは移動も削除もしません。

統合カタログには read-only source `stoir_document` を 1 つだけ追加します。「選択を開く」は整合性確認済みの保存ファイルを開き、**「ソースへ移動」**は STOIR で exact vehicle と exact maintenance event を開きます。「マイフォルダ」は `stoir_document:<id>` の論理キーだけを保存します。full workspace backup/restore はこれらのファイルを含め、size/SHA-256 を検証します。

`Output` に生成される運行書類、活動確認フォーム、レポート、勤務表などの PDF/DOCX は、Taxo が生成したという理由だけではカタログ source になりません。OTK プロトコルは引き続き車両文書、返却された紙のスキャンは DocumentVault のまま、修理依頼の添付は今回の r8 slice の対象外です。

OCR/AI は明示的 APPLY の前に ANALYZE → PROPOSE → REVIEW を維持します。自動 APPLY、自動 duplicate merge、source ファイルの物理的な再配置はありません。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
