# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo は運送事業者向けのデスクトップシステムです。従業員と車両、勤務表と労働時間、運行書類、命令書、文書、通信文書、整備、レポート、TCC 車両帳票、バックアップを扱います。

<!-- TAXO_RELEASE_STATE_START -->
> **[安定版 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [前のバージョン 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

## ダウンロード · 10.29-r9

[Windows x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows_x64_Portable.zip) · [Windows x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows_x64.exe) · [Windows 7 x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows7_x64_Portable.zip) · [Windows 7 x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows7_x64.exe) · [macOS Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_arm64_Portable.zip) · [macOS Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_x86_64_Portable.zip) · [START](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_START.zip) · [SHA-256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/SHA256SUMS_v10_29_r9.txt)

Windows ではポータブル版の ZIP 全体を別のフォルダーに展開し、Taxo.exe を起動します。Windows 7 には専用版があります。Mac は Apple Silicon なら arm64、Intel なら x86_64 を選びます。

更新前に作業フォルダーをバックアップしてください。データベースの構造は変わらず、データ移行は不要です。

## Taxo 10.29-r9

車両書類レポートで PDF または Excel を選んで保存します。「最新のファイルを開く」で、このウィンドウで最後に保存に成功したファイルを開けます。形式の変更や保存のキャンセル後も同じファイルを開けます。

指示書のプレビューでは本文をスクロールしても、文書作成、印刷、閉じるボタンを利用できます。編集が許可された指示書だけに編集ボタンが表示されます。

経路、整備、修理、タコグラフの区間を変更して閉じるかキャンセルすると、確認画面が表示されます。「いいえ」で編集を続け、「はい」で変更を破棄します。

## 言語サポート

Taxo 10.29-r9 はアプリケーション UI を **ウクライナ語、英語、ドイツ語、スペイン語、フランス語、韓国語、日本語、簡体字中国語**で提供します。言語セレクターはアプリケーションメニューにあり、選択内容は保存され、Taxo の再起動後に適用されます。

保存される業務値の正規言語は引き続きウクライナ語です。ローカライズは表示専用で、SQLite の値、計画/実績データ、ユーザーファイルを書き換えません。Windows / Windows 7 インストーラーも同じ 8 言語に対応します。現在のユーザー/管理者向けドキュメントは、すべてのプロジェクト言語で維持されます。

## データと文書

データベースと文書は別のワークスペースに保存し、更新前にバックアップしてください。ユーザーデータベース、スキャン、個人文書は release に含まれません。

[ユーザーガイド（ウクライナ語）](../guides/USER_MANUAL.md) · [クイックスタート（ウクライナ語）](../guides/QUICK_START.md) · [リリース履歴](../releases/RELEASE_INDEX.md)

開発/recovery は [START_HERE.md](../../START_HERE.md) から開始します。ウクライナ語 README と実際の GitHub 状態が正本です。

[日本語ドキュメント](ja/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).

<details>
<summary>更新履歴</summary>

## 10.28-r6 の変更

10.28-r6 は Issue #164 の限定的な UX ステップです。人事領域の最上位には **従業員** 入口を1つだけ表示し、その中で **登録 / 計画 / 勤務表 / レポート** を切り替えます。既存の運転者スケジュールは **従業員 → 計画** から引き続き利用できます。互換性のため legacy/core/service route は内部に保持します。DB/schema、plan/fact、勤務時間計算、storage/backup、レポート内容、ファイル名 helper、公式フォームは変更していません。Issue #164 は後続の簡易/詳細モード分離と手動 UI 受入れのため開いたままです。

## 10.28-r3 の変更

10.28-r3 は動作を変えない Issue #290 のアーキテクチャ分割です。`time_to_minutes`、`parse_hhmm`、`ROUTE_POINT_TYPES`、`parse_route_schedule_text`、`route_schedule_to_text` を `main.py` から純粋な `src/taxo/route_schedule.py` へまとめて移し、時間ロジックの重複を避けました。従来の `main.<name>` は import/re-export により引き続き利用できます。`main.py` は 15,580 行から 15,473 行に減少しました。UI/業務動作、DB/schema、plan/fact、storage/backup、ユーザーデータ、公式ウクライナ語出力フォームは変更していません。

## 10.28-r2 の変更点

準備済み DOCX のエクスポート時、提案ファイル名に内部 `snapshot_id` の末尾 8 文字を表示しなくなりました。新形式は `<タイトル>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`、古い・不正な時刻は `дата-невідома` を使用します。2 つのエクスポート画面は検証済み snapshot の `created_at` と `edit_revision` を使用します。Snapshot/provenance、store/index/catalog、DB/schema、DOCX 内容は変更されません。
## 10.27-r10 の変更点

**文書 → 編集用 DOCX コピーを作成**で、Taxo は `_edit` または `Taxo_document_edit.docx` を提案しなくなりました。元ファイルが分かる場合は `<元の名前>_копія-для-редагування.docx`、不明な場合は `Підготовлений_документ_копія-для-редагування.docx` を使用します。DOCX 内容、snapshot、カタログ/保存、DB/スキーマ、計画/実績は変更されません。

## 10.27-r9 の変更点

**人事 → 簡易勤務表**で、氏名が空の単一従業員に提案される PDF/XLSX ファイル名から技術的な `ID-...` を廃止しました。人事番号がある場合は `працівник-<人事番号>`、氏名も人事番号もない場合は `працівник-<Taxo-ID>` を使用します。氏名がある従業員と複数従業員のファイル名規則は変更されません。勤務表データ、PDF/XLSX 内容、DB/スキーマ、計画/実績、保存/バックアップ、公式ウクライナ語出力フォームも変更されません。

## r8 の変更内容

**Control №340 / 1人の運転者バランス**で、提案される PDF ファイル名が機能名と共通 UX 規則に一致するようになりました: `Контроль_340_YYYY-MM_<氏名>.pdf`（従来は `Аналіз_340_<氏名>_YYYY_MM.pdf`）。計算、PDF 内容、運転者/月の選択、DB/schema、plan/fact、storage/backup、公式ウクライナ語出力様式は変更されません。Issue #164 はより広い UX/レポート名改善のため OPEN のままです。

## r7 の変更内容

**車両文書 → 状態レポート**で、提案される PDF/XLSX ファイル名に基準日、車両範囲（稼働中/全車両）、状態範囲（問題/すべて）が含まれるようになりました。4 つのフィルター組み合わせは異なる読みやすい名前を使うため、別の選択結果を誤って上書きする危険を減らします。レポート内容/フィルター、DB/schema、業務ルール、storage/backup、公式ウクライナ語出力様式は変更しません。Issue #164 はより広い UX/レポート命名作業のため OPEN のままです。

## r6 の変更内容

**命令 → 参加者 / 車両**で、選択ヒントと編集ダイアログの identity が実際のコンテナ幅に合わせて動的に折り返されます。Live Tk regression は picker 760×520、edit dialog 520×240 で主要ボタンが引き続き到達可能であることを確認します。UI のみの変更で、DB/schema、業務ロジック、storage、公式ウクライナ語出力様式は変更しません。Issue #556 はより広い手動 DPI/ナビゲーション受入のため OPEN のままです。

## r5 の変更内容

**人員 → レポート → P-5 勤怠表**で、2 種類の対象範囲に別々のファイル名を使います: `Табель_П5_YYYY-MM_активні-працівники.*` と `Табель_П5_YYYY-MM_усі-працівники.*`。変更されるのは提案される出力ファイル名だけで、P-5 内容、plan/fact、DB、storage、backup は変わりません。Issue #164 は広い UX ラインのため OPEN のままです。

## r4 の変更内容

r4 は **命令 → 参加者 / 車両** の編集を強化します。役割またはメモを保存する直前に、Taxo はアクティブな命令を再確認します。編集ダイアログを開いたままレジストリの選択が別の命令へ変わった場合、古いダイアログは書き込みを拒否し、元の行を保持して編集を開き直すよう案内します。既存 regression は追加/検索/編集/削除/再オープン/preview/DOCX/PDF/JPG/backup→restore をすでにカバーしています。Issue #553 は所有者の明示的な受入と Stable 昇格後、completed として CLOSED になりました。

## r2 の変更内容

r2 は動作を変更しません。`parse_attestation_period` と `format_attestation_period` を `main.py` から `src/taxo/attestation_period.py` に移しました。`main.py` は 15,597 行から 15,579 行へ減少しました。ルート parser は移動せず、共有 `time_to_minutes` ロジックも複製していません。

## r1 の変更内容

r1 は動作を変えない分離です。`waybill_date_range_label` と `waybill_time_label` を `main.py` から `src/taxo/waybill_datetime.py` へ移しました。`main.py` は 15,617 行から 15,597 行へ減少しました。既存の `main.<function>` 名は import/re-export により引き続き利用できます。

r1 では DB schema、plan/fact、storage、ユーザーデータは変更されません。前の r10 のオドメーター/走行距離分離は `src/taxo/waybill_odometer.py` に残り、文書カタログと source-owned 文書機能も変更されません。

</details>
