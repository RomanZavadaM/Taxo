# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、canonical assets 8 個、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10)、prerelease=true、canonical assets 8 個、正確な immutable product/tag target `8fd14f9a1fea053176e7d71422e79eb95cea7b90`。exact-source START は 1835/1835、Windows、Windows 7、macOS Intel/ARM、Windows/Win7 Defender・integrity gate は成功し、publisher #46639423269 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** r10 は Issue #290 の最初の behavior-preserving architecture slice で、Stable のダウンロードリンクは引き続き r4 を指します。

## r10 の追加内容

r10 は新しい業務機能を追加しません。運行書類の odometer/mileage ブロックを巨大な `main.py` から `src/taxo/waybill_odometer.py` に分離します。

- `main.py`: 15,738 → 15,617 行;
- 新しいモジュールが odometer/予定距離 parsing、予測/表示、整合性警告、値の保存/読込を担当します;
- 既存の `main.<function>` 名は互換 import として維持されます;
- 新モジュールは Tk や `main` に依存しません;
- regression guard が ownership と extraction 後の no-growth budget を固定します;
- schema、plan/fact、ユーザーファイル、backup、Stable は変更されません。

fresh post-r9 inventory の後、Issue #289 は completed として終了しました。`Output` の生成ファイルは存在するだけではカタログ source になりません。OCR/AI は明示的 APPLY の前に ANALYZE → PROPOSE → REVIEW を維持します。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
