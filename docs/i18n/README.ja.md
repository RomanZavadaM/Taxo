# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、整備、レポート、バックアップを扱います。

## 現在のリリース

**Stable / Latest: [Taxo 10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10).** 8 ファイル、正確な product source `020d507ba40f565eb2e225d8dcb538188a3909a0`、prerelease=false、GitHub Latest。前の Stable / rollback checkpoint: [10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9)。

10.25-r10 には、教育・安全指導の一連の流れ、通常の運転者割当とは独立した TCC 報告用の明示的な従業員↔車両割当、commit 前の read-back と失敗時の完全 rollback を備えた政府 XLSX/Diia の原子的な適用が含まれます。

**既知の UX 制限:** TCC 従業員割当は現在 TCC 帳票ウィンドウから管理します。次の製品リビジョン **10.26-r1** では、通常の運転者割当と混在させず、選択した車両から直接「TCC 従業員…」を管理できるようにします。

## ダウンロード

Windows 10/11 x64 · Windows 7 SP1 x64 · macOS Intel / Apple Silicon · [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.25-r10/Taxo_v10_25_candidate_r10_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.25-r10/SHA256SUMS_v10_25_r10.txt)

これより新しい Test リリースはまだありません。次に許可される製品リビジョンは 10.26-r1 です。

## データと文書

データベースと文書は別の作業フォルダーに保存し、更新前にバックアップしてください。[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート](../guides/QUICK_START.md)

開発は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
