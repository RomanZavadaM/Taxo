# タコグラフガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-10:** **Stable/Latest = v10.29-r8**、不変の正確なソースは `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、クリーンな Stable アセットは 8 個、prerelease=false、GitHub Latest です。**以前の Stable / rollback = v10.29-r1**。現在、より新しい Current Test はありません。Stable promotion publisher #48631111429 / run #159 SUCCESS。tag と product source は移動せず、再ビルドもしていません。Exact-source START **2007/2007 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS。r8 は動作を変えない Issue #290 のステップで、UI、DB/schema、plan/fact、計算/レポート、storage/backup、公式帳票、ユーザーデータは変更していません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

Taxo はアナログタコグラフチャートのスキャンを独立したソースドメインとして扱います。

手順: 運転者/車両/日付を選択 → スキャン追加/表示 → 自動認識は候補として利用 → 区間を確認/編集 → 確定 → レポート/統計に利用。

スキャンは安定 ID で保存され、統合文書カタログから read-only で参照し、正確なタコグラフレコードへ移動できます。

自動認識だけでは確定実績ではありません。労働時間分析へ使う前に担当者が確認します。タコグラフ DB とスキャンファイルは既存バックアップ規則に従います。


## データ安全性と言語表示

Taxo の言語切替は画面表示だけを変更します。運行種別、作業状態、活動種別など、データベースへ保存される業務上の値は従来のウクライナ語の正規値を維持します。日本語画面で項目を選択しても、保存・復元・集計・監査に使われる内部値は変更されません。公式のウクライナ語出力様式も自動翻訳しません。

## Stable 10.29-r8 — 更新

- Stable/Latest は **v10.29-r8**、exact product source は `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- GitHub 上の Stable asset のファイル名はクリーンな `Taxo_v10_29_r8_...` 形式ですが、公開済みの **portable ZIP** を展開すると、最上位フォルダー名にはまだ `candidate_r8` が含まれます。これは最終 release-readiness 監査で確認された 10.29-r8 の既知のパッケージング問題です。`Taxo.exe` / `Taxo.app` 自体のバージョンは引き続き 10.29-r8 です。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r8 ではデータ移行は不要です。
