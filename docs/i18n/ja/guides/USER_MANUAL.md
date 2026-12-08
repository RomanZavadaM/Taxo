# Taxo ユーザーマニュアル

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-08:** **Stable/Latest = v10.29-r1**、exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、整理済み名称の Stable assets 8 個です。**Current Test = v10.29-r2**、exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`、8 assets、prerelease=true。exact-source START **1961/1961 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS、publisher #48036247867 SUCCESS。r2 は Issue #290 の限定的な behavior-preserving ステップで、`MONTH_NAMES_UA`、`fmt_date`、`month_dates`、`month_name_ua` を `main.py` から `src/taxo/calendar_values.py` へ分離し、`main.py` は 15,141 → 15,120 行になりました。UI、DB/schema、plan/fact、レポート、storage/backup、公式帳票、ユーザーデータは変更ありません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->


## ナビゲーション
人員、勤務時間、スケジュール、車両、ルート、文書、タコグラフ、レポート、設定。運行領域には命令、文書通信、安全教育、実習、STOIR があります。

## 人員
従業員は一度だけ作成し、役割に有効期間を持たせます。文書の「必須」と「有効期限管理」は独立です。選択ファイルは管理ワークスペースへコピーされます。対応する公式 XLSX は適用前にプレビューし、空の外部値でローカル値を削除しません。

## 計画/実績
計画と実績は別です。月次計画、詳細勤務、勤務制度、不在は確定実績を黙って上書きしません。運転者ルート計画は一般人員計画と分離されます。

## 車両/TCC
車両カードには登録、所有/使用、走行距離、文書があります。複数の有効文書が可能で、アーカイブは明示的です。TCC と運用運転者割当は別です。

## 運行
ルートは正確な時間シナリオを持ちます。運行票は計画/ルートから作成し、複数日、走行距離、文書警告を扱います。命令は従業員、車両/ペア、DOCX/PDF/JPG を扱います。

## 文書/通信
カタログはファイルを複製しません。**選択項目を開く** はファイル、**ソースへ移動** はレコードを開きます。紙署名とスキャンは別事実です。通信は受信/送信、添付、実送受信、状態、期限、案件を管理します。

## 教育/STOIR/タコグラフ
文書作成だけで教育完了にはなりません。STOIR はイベント/依頼と実ファイルを保存します。タコグラフ自動認識は手動確認前は候補です。

## バックアップ
定期バックアップを行い、PC 移行前には完全コピーを作成し、新しい/試験場所で復元を検証します。

## Stable 10.29-r1 — 更新

- Stable/Latest は **v10.29-r1**、exact product source は `f91b204013de3eed8ce475dd88cfb422e39dffdf`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- 公開済み Stable パッケージは内部用 `candidate` 表記のない `Taxo_v10_29_r1_...` 名を使用します。7 個の ZIP/EXE/START asset は再ビルドせず同じ asset ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r1 ではデータ移行は不要です。
