# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、整備、レポート、バックアップを扱います。

## 現在のリリース

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).** 8 ファイル、正確な product source `5bf46477780f86de5e5ad42276a29bfdee70ed10`、prerelease=false、GitHub Latest。

**Current Test: [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)。** 8 ファイル、正確な product source `956f7804a34218f7264561a3c1e07a7965965cf0`、prerelease=true。r4 では柔軟な many-to-many の TCC 割当を復元しました。1 人の従業員を複数車両に割り当てることができ、自社/貸借対照表上の車両には TCC 従業員が 0/1/複数人でも構いません。従業員がいない車両も帳票/PDF/XLSX に残り、従業員欄は空欄のままで、出力はブロックされません。Issue #710 は手動受入まで OPEN のままです。前の Test / rollback: [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3)。

10.26-r2 では TCC の従業員↔車両割当と業務用の運転者↔車両割当を分離したまま維持します。既存の TCC 割当の有効期間とメモは **「編集…」** またはダブルクリックで削除・再追加せずに変更でき、重複する期間は引き続き拒否されます。

## ダウンロード

Stable: [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt) · [完全なリリース](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2)。

## データと文書

データベースと文書は別の作業フォルダーに保存し、更新前にバックアップしてください。[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)。

開発は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
