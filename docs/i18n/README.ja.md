# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、canonical assets 8 個、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10)、prerelease=true、canonical assets 8 個、正確な immutable product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`。exact-source START は 1835/1835、Windows、Windows 7、macOS Intel/ARM、Windows/Win7 Defender・integrity gate は成功し、publisher #46639423269 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** r10 はアーキテクチャ専用の Test リリースで、Stable のダウンロード先は r4 のままです。

## r10 の変更内容

r10 は Issue #290 の最初の behavior-preserving extraction です。運行書類のオドメーター/走行距離について、検証、予測/表示、整合性警告、保存処理を `main.py` から `src/taxo/waybill_odometer.py` へ移しました。`main.py` は 15,738 行から 15,617 行へ減少しました。既存の `main.<function>` 名は import/re-export により引き続き利用できます。

r10 では DB schema、plan/fact、storage、ユーザーデータは変更されません。r5–r9 の統合文書カタログと source-owned 文書機能も変更されません。新しい inventory で追加すべき実在の file-bearing source domain が見つからなかったため Issue #289 は完了しました。`Output` の生成ファイルは存在するだけでは catalog source になりません。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
