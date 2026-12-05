# タコグラフガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-05:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r7**、exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`、8 assets で、START 1929/1929、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47552575001 SUCCESS です。r7 は **「セクション」** メニューを人事 navigation と統一します。通常 navigation には **「従業員」** → 登録 の canonical route だけを残し、重複した **「勤務表」** と **「運転者スケジュール」** の section entry はこのメニューからのみ削除します。legacy/core/service route と実機能は従業員/compatibility route 経由で保持されます。DB/schema、plan/fact、計算、storage/backup、レポート内容、ファイル名 helper、公式フォームは変更していません。
<!-- TAXO_RELEASE_STATE_END -->

Taxo はアナログタコグラフチャートのスキャンを独立したソースドメインとして扱います。

手順: 運転者/車両/日付を選択 → スキャン追加/表示 → 自動認識は候補として利用 → 区間を確認/編集 → 確定 → レポート/統計に利用。

スキャンは安定 ID で保存され、統合文書カタログから read-only で参照し、正確なタコグラフレコードへ移動できます。

自動認識だけでは確定実績ではありません。労働時間分析へ使う前に担当者が確認します。タコグラフ DB とスキャンファイルは既存バックアップ規則に従います。


## データ安全性と言語表示

Taxo の言語切替は画面表示だけを変更します。運行種別、作業状態、活動種別など、データベースへ保存される業務上の値は従来のウクライナ語の正規値を維持します。日本語画面で項目を選択しても、保存・復元・集計・監査に使われる内部値は変更されません。公式のウクライナ語出力様式も自動翻訳しません。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
