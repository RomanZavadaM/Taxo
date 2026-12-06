# 運行と STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-06:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r8**、exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`、8 assets で、START 1931/1931、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47681414488 SUCCESS です。r8 は小さい viewport で **車両書類の状態** レポートのコントロールが切れることを確認した問題を修正し、日付、フィルター、概要、操作を別々の行に配置します。レポートデータ、PDF/XLSX 内容、DB/schema、plan/fact、ファイル名 helper、storage/backup は変更していません。Issue #556 は実機/手動 DPI とより広い UI 受け入れ確認のため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

運行領域はルート、運転者–車両ペア、運行票、命令、準備文書を扱います。

命令には複数の従業員/車両と明示ペアを含め、参加者を編集できます。会社手順が定める場合、署名済み紙文書が一次資料です。

運行票は計画/ルートから作成する出力文書で、日付ナビゲーション、複数日ルート、計画/実走行距離、割当、文書警告を扱います。

STOIR は整備/修理実績と別の修理依頼を保存します。イベント/依頼へ添付した実ファイルは `Data/STOIRDocuments` にコピーされ、正確な車両/レコードと結びます。原本を移動/削除せず、サイズ/ハッシュ/ワークスペース境界を検査します。完全バックアップはファイルとメタデータを含みます。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
