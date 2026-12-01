# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、canonical assets 8 個、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)、prerelease=true、canonical assets 8 個、正確な immutable product/tag target `2aed24532792c5c94a6a235ab69961891f1e30da`。exact-source START は 1839/1839、Windows、Windows 7、macOS Intel/ARM、Windows/Win7 Defender・integrity gate は成功し、publisher #46648148140 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** r1 は Issue #290 の 2 番目のアーキテクチャ専用 Test スライスで、Stable のダウンロード先は r4 のままです。

## r1 の変更内容

r1 は動作を変えない分離です。`waybill_date_range_label` と `waybill_time_label` を `main.py` から `src/taxo/waybill_datetime.py` へ移しました。`main.py` は 15,617 行から 15,597 行へ減少しました。既存の `main.<function>` 名は import/re-export により引き続き利用できます。

r1 では DB schema、plan/fact、storage、ユーザーデータは変更されません。前の r10 のオドメーター/走行距離分離は `src/taxo/waybill_odometer.py` に残り、文書カタログと source-owned 文書機能も変更されません。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
