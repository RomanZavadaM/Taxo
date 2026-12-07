# 運行と STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

運行領域はルート、運転者–車両ペア、運行票、命令、準備文書を扱います。

命令には複数の従業員/車両と明示ペアを含め、参加者を編集できます。会社手順が定める場合、署名済み紙文書が一次資料です。

運行票は計画/ルートから作成する出力文書で、日付ナビゲーション、複数日ルート、計画/実走行距離、割当、文書警告を扱います。

STOIR は整備/修理実績と別の修理依頼を保存します。イベント/依頼へ添付した実ファイルは `Data/STOIRDocuments` にコピーされ、正確な車両/レコードと結びます。原本を移動/削除せず、サイズ/ハッシュ/ワークスペース境界を検査します。完全バックアップはファイルとメタデータを含みます。

## Stable 10.29-r1 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
