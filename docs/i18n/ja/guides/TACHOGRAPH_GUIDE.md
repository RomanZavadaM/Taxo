# タコグラフガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

Taxo はアナログタコグラフチャートのスキャンを独立したソースドメインとして扱います。

手順: 運転者/車両/日付を選択 → スキャン追加/表示 → 自動認識は候補として利用 → 区間を確認/編集 → 確定 → レポート/統計に利用。

スキャンは安定 ID で保存され、統合文書カタログから read-only で参照し、正確なタコグラフレコードへ移動できます。

自動認識だけでは確定実績ではありません。労働時間分析へ使う前に担当者が確認します。タコグラフ DB とスキャンファイルは既存バックアップ規則に従います。


## データ安全性と言語表示

Taxo の言語切替は画面表示だけを変更します。運行種別、作業状態、活動種別など、データベースへ保存される業務上の値は従来のウクライナ語の正規値を維持します。日本語画面で項目を選択しても、保存・復元・集計・監査に使われる内部値は変更されません。公式のウクライナ語出力様式も自動翻訳しません。

## Stable 10.29-r1 — 更新

- Stable/Latest は **v10.29-r1**、exact product source は `f91b204013de3eed8ce475dd88cfb422e39dffdf`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- 公開済み Stable パッケージは内部用 `candidate` 表記のない `Taxo_v10_29_r1_...` 名を使用します。7 個の ZIP/EXE/START asset は再ビルドせず同じ asset ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r1 ではデータ移行は不要です。
