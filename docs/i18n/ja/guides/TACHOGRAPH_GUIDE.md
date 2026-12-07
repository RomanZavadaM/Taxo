# タコグラフガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** Stable/Latest は **v10.28-r3**。Current Test は **v10.28-r10**、exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`、8 assets、START 1944/1944、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47789161383 SUCCESS。r10 は Issue #290 の限定的なアーキテクチャ抽出で、`_merge_dt_intervals` と `_subtract_dt_intervals` を `main.py` から `src/taxo/datetime_intervals.py` へ移動し、`main.py` は 15,172 → 15,141 行。UI/DB/schema/plan/fact/attestation rules/storage/backup/公式帳票/ユーザー動作は変更なし。Issue #290 は OPEN のままです。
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
