# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)、canonical assets 8 個、正確な product source `2aed24532792c5c94a6a235ab69961891f1e30da`、prerelease=false、GitHub Latest。exact-source START は 1839/1839、Windows、Windows 7、macOS Intel/ARM、Windows/Win7 Defender・integrity gate は成功しました。

**Current Test:** [Taxo 10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4)、canonical assets 8 個、正確な product source `10ee33ff66d8f79757ab40291ea7f709951421bb`、prerelease=true、draft=false。START 1876/1876、Windows、Windows 7、macOS Intel/ARM、Windows/Win7 Defender・integrity gate は成功し、publisher #47074674630 も成功しました。Stable/Latest は v10.27-r1 のままです。

**Stable / Latest は現在 v10.27-r1 です。** 以前の Stable v10.26-r4 は不変のロールバック・チェックポイントとして保持されます。

## r4 の変更内容

r4 は **命令 → 参加者 / 車両** の編集を強化します。役割またはメモを保存する直前に、Taxo はアクティブな命令を再確認します。編集ダイアログを開いたままレジストリの選択が別の命令へ変わった場合、古いダイアログは書き込みを拒否し、元の行を保持して編集を開き直すよう案内します。既存 regression は追加/検索/編集/削除/再オープン/preview/DOCX/PDF/JPG/backup→restore をすでにカバーしています。Issue #553 は所有者の手動受入まで OPEN のままです。

## r2 の変更内容

r2 は動作を変更しません。`parse_attestation_period` と `format_attestation_period` を `main.py` から `src/taxo/attestation_period.py` に移しました。`main.py` は 15,597 行から 15,579 行へ減少しました。ルート parser は移動せず、共有 `time_to_minutes` ロジックも複製していません。

## r1 の変更内容

r1 は動作を変えない分離です。`waybill_date_range_label` と `waybill_time_label` を `main.py` から `src/taxo/waybill_datetime.py` へ移しました。`main.py` は 15,617 行から 15,597 行へ減少しました。既存の `main.<function>` 名は import/re-export により引き続き利用できます。

r1 では DB schema、plan/fact、storage、ユーザーデータは変更されません。前の r10 のオドメーター/走行距離分離は `src/taxo/waybill_odometer.py` に残り、文書カタログと source-owned 文書機能も変更されません。

## 言語サポート

Taxo 10.27-r4 はアプリケーション UI を **ウクライナ語、英語、ドイツ語、スペイン語、フランス語、韓国語、日本語、簡体字中国語**で提供します。言語セレクターはアプリケーションメニューにあり、選択内容は保存され、Taxo の再起動後に適用されます。

保存される業務値の正規言語は引き続きウクライナ語です。ローカライズは表示専用で、SQLite の値、計画/実績データ、ユーザーファイルを書き換えません。Windows / Windows 7 インストーラーも同じ 8 言語に対応します。現在のユーザー/管理者向けドキュメントは、すべてのプロジェクト言語で維持されます。

## ダウンロード — Stable 10.27-r1

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/Taxo_v10_27_candidate_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/SHA256SUMS_v10_27_r1.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

[日本語ドキュメント](ja/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
