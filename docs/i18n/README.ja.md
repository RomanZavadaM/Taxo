# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、8 個の canonical assets、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7)、prerelease=true、canonical assets 8 個、正確な immutable product/tag target `b411ba4e982a97fa2892e8b9dfcef7785959cb05`。最終 exact-source の START、Windows、Windows 7、macOS Intel/ARM、および Windows/Win7 Defender・integrity gate は成功し、publisher #46474095549 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** r7 は統合ドキュメントカタログとタコグラフ・スキャン source の検証用で、Stable のダウンロードリンクは意図的に r4 のままです。

## r7 の追加内容

r7 は **タコグラフ・スキャン**を統合ドキュメントカタログの read-only source として追加します。bytes は `Data/TachographScans` に残り、metadata の所有者はタコグラフ DB のまま、stable identity は `discs.id` です。「選択を開く」は既存スキャンを開き、**「ソースへ移動」**はタコグラフ・タブで exact record を選択しますが、自動認識を開始せず intervals/status も変更しません。「マイフォルダ」は `tachograph_scan:<id>` の論理キーだけを保存します。

backup モデルは変更しません。タコグラフ DB は従来どおりバックアップされ、full backup で tachograph scan オプションを有効にした場合に scan bytes が含まれます。講習/指示および prepared template outputs はすでに PaperDocuments/DocumentVault 経由なので重複させません。STOIR には独立した managed file tree がなく、waybill files は exact persistent file↔row ownership を証明してから別 slice で扱います。

OCR/AI は明示的 APPLY の前に ANALYZE → PROPOSE → REVIEW を維持します。自動 APPLY、自動 duplicate merge、物理的なファイル再配置はありません。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
