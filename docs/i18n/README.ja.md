# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

## 現在の状態

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)、8 個の canonical assets、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=false、GitHub Latest。

**Current Test:** [Taxo 10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6)、prerelease=true、8 個の canonical assets、正確な immutable product/tag target `f1ff1428b350f4b6d6879f94c94cfe1375531f63`。最終 exact-source の Windows、Windows 7、macOS Intel/ARM、および Windows/Win7 Defender・integrity gate は成功し、publisher #46443441180 も成功しました。

**Stable / Latest は v10.26-r4 のままです。** 統合文書カタログと正確な source record への移動機能の検証には r6 を使用し、Stable のダウンロード先は意図的に r4 のままにします。

## r6 の変更点

統合「Documents」カタログは、ファイルを移動・複製せずに次の 3 つの既存ソースを read-only で索引化します。

- correspondence レジストリと検証済み管理添付ファイル；
- `employee_documents` の従業員文書；
- `vehicle_documents` の車両文書。

ファイルとメタデータの所有者は元のモジュールのままです。名前の一致ではなく安定した Taxo ID を使います。r6 では独立した **「ソースへ移動」** 操作を追加し、correspondence は正確な書簡、従業員文書は正確なレジストリ行（必要ならアーカイブ済みも含む）、車両文書は正確な車両と文書行を開きます。車両の管理コピーは size/SHA256 で検証され、correspondence 添付は既存の integrity 検証を使い、「My folders」は論理的な所属だけを保存します。r6 では OCR/AI APPLY、自動重複統合、物理ファイルの再配置は有効化されません。

Stable r4 には柔軟な TCC モデルも含まれます。1 人を複数車両に割り当てることができ、1 台には TCC 担当者が 0 人・1 人・複数人でもよく、担当者なしの車両も帳票に残り空欄で出力できます。

## 言語の状態

**Taxo アプリケーションの UI は現在ウクライナ語です。** 実行時の UI 言語切替/i18n 機構はありません。Windows インストーラーはウクライナ語と英語をサポートします。このページは日本語の文書/README 翻訳であり、日本語のアプリケーション UI を意味しません。

## ダウンロード — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
